"""The scheduler: FSRS (py-fsrs) plus the brief's custom layer; the only writer of schedule.json.

Custom layer (brief section 8), applied by `update_from_attempt`:
  rating mapping       the graded cold attempt's fsrs_rating (never the user's self-rating)
  assisted attempts    no rating; the item comes back cold soon (1 day)
  prerequisite credit  a cold pass whose quoted evidence names a confirmed prerequisite moves
                       that prerequisite a fraction of the way toward a Good review
  lapse propagation    a gap attributed to a prerequisite records an Again on that prerequisite
  misconception items  a must_not hit creates or renews a misconception item due in 1 day, then
                       3 days, retired after two cold passes
  leech rule           after N consecutive cold failures the item stops being rescheduled and a
                       proposal is written to inbox/leeches.json
  concept state        unseen -> introduced -> demonstrated (cold pass) -> retained (cold pass
                       again after retained_after_days); a fail drops demonstrated to introduced

Spoken explanations are day-scale events, so FSRS runs without its minute-scale learning steps
and without fuzz; every number here is deterministic for a given input and date.
"""

from __future__ import annotations

import json
import math
import re
from datetime import UTC, datetime, timedelta
from pathlib import Path

from fsrs import Card, Rating, Scheduler, State

from . import records
from .config import load_coach, setting
from .grade import INLINE_MODES
from .paths import Paths
from .records import Concept

RATING = {"again": Rating.Again, "hard": Rating.Hard, "good": Rating.Good, "easy": Rating.Easy}
STATE_NAME = {State.Learning: "learning", State.Review: "review", State.Relearning: "relearning"}
PASS_OUTCOMES = ("pass_with_gaps", "solid", "complete")


class ScheduleError(Exception):
    pass


# --- file ---------------------------------------------------------------------------------------


def now_utc() -> datetime:
    return datetime.now(UTC).replace(microsecond=0)


def parse_when(value: str | None) -> datetime | None:
    return records.parse_when(value)


def load_schedule(paths: Paths, cfg: dict | None = None) -> dict:
    cfg = cfg or load_coach(paths)
    if paths.schedule.is_file():
        try:
            data = json.loads(paths.schedule.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            raise ScheduleError(
                f"schedule.json is not readable JSON ({e}); fix or remove it"
            ) from e
        if not isinstance(data, dict):
            raise ScheduleError("schedule.json is not a JSON object")
        data.setdefault("items", [])
        data.setdefault("version", 1)
        data.setdefault(  # a hand-made or older file without it is healed, not refused on save
            "desired_retention", float(setting(cfg, "scheduler.desired_retention", 0.87))
        )
        return data
    return {
        "version": 1,
        "desired_retention": float(setting(cfg, "scheduler.desired_retention", 0.87)),
        "items": [],
    }


def save_schedule(paths: Paths, data: dict) -> None:
    tmp = paths.root / "schedule.validating.json"
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    probe = paths.root / "schedule.json"
    # validate the content under the real name by swapping files only after the check passes
    problems = _validate_schedule_text(paths, tmp)
    if problems:
        tmp.unlink()
        raise ScheduleError("refusing to write an invalid schedule.json: " + "; ".join(problems))
    tmp.replace(probe)


def _validate_schedule_text(paths: Paths, tmp: Path) -> list[str]:
    # classify() keys on the path, so validate a copy named schedule.json in a scratch folder
    scratch = paths.root / "inbox" / ".schedule-check"
    scratch.mkdir(parents=True, exist_ok=True)
    probe = scratch / "schedule.json"
    probe.write_text(tmp.read_text(encoding="utf-8"), encoding="utf-8")
    from .validate import _errors, _load_schema

    try:
        data = json.loads(probe.read_text(encoding="utf-8"))
        return _errors(_load_schema(paths, "schedule.schema.json"), data)
    finally:
        probe.unlink(missing_ok=True)
        try:
            scratch.rmdir()
        except OSError:
            pass


def make_scheduler(cfg: dict, data: dict, retention: float | None = None) -> Scheduler:
    params = data.get("fsrs_parameters")
    kwargs = {}
    if params:
        kwargs["parameters"] = list(params)
    return Scheduler(
        desired_retention=float(
            retention
            or data.get("desired_retention")
            or setting(cfg, "scheduler.desired_retention", 0.87)
        ),
        learning_steps=[],
        relearning_steps=[],
        enable_fuzzing=bool(setting(cfg, "scheduler.fuzz", False)),
        **kwargs,
    )


# --- items --------------------------------------------------------------------------------------


def find_item(data: dict, key: str, item_type: str) -> dict | None:
    for it in data["items"]:
        if it.get("key") == key and it.get("item_type") == item_type:
            return it
    return None


def new_item(key: str, item_type: str, due: datetime) -> dict:
    card = Card(due=due)
    return {
        "key": key,
        "item_type": item_type,
        "due": due.isoformat(),
        "state": "new",
        "reps": 0,
        "lapses": 0,
        "consecutive_failures": 0,
        "cold_passes": 0,
        "postponements": [],
        "card": card.to_dict(),
    }


def card_of(item: dict) -> Card:
    if item.get("card"):
        return Card.from_dict(item["card"])
    due = parse_when(item.get("due")) or now_utc()
    return Card(due=due)


def set_card(item: dict, card: Card) -> None:
    item["card"] = card.to_dict()
    item["due"] = card.due.isoformat()
    item["stability"] = card.stability
    item["difficulty"] = card.difficulty
    if card.last_review:
        item["last_review"] = card.last_review.isoformat()
    if item.get("state") not in ("leech", "retired"):
        item["state"] = "new" if card.last_review is None else STATE_NAME.get(card.state, "review")


def retrievability(scheduler: Scheduler, item: dict, when: datetime) -> float | None:
    card = card_of(item)
    if card.last_review is None or card.stability is None:
        return None
    return float(scheduler.get_card_retrievability(card, current_datetime=when))


# --- concept state in the concept file ------------------------------------------------------------


def set_concept_state(paths: Paths, slug: str, state: str) -> bool:
    """Rewrite only the `state:` line of the concept's frontmatter. Returns True if it changed."""
    file = paths.concepts / f"{slug}.md"
    if not file.is_file():
        return False
    text = file.read_text(encoding="utf-8")
    new, n = re.subn(r"(?m)^state:\s*\S+.*$", f"state: {state}", text, count=1)
    if n == 0 or new == text:
        return False
    file.write_text(new, encoding="utf-8")
    return True


# --- update from an attempt ---------------------------------------------------------------------


def _prerequisites(paths: Paths, slug: str) -> list[str]:
    return [
        str(lk["to"])
        for lk in records.load_links(paths)
        if lk.get("confirmed") and lk.get("type") == "requires" and lk.get("from") == slug
    ]


def _mentions(quotes: list[str], concept: Concept | None, slug: str) -> bool:
    if concept is None:
        return False
    names = {concept.name.lower(), slug.replace("-", " ")}
    text = " ".join(q.lower() for q in quotes)
    return any(n and n in text for n in names)


def update_from_attempt(paths: Paths, attempt: dict, now: datetime | None = None) -> list[str]:
    """Apply one graded attempt to the schedule. Returns the human-readable log lines."""
    now = now or now_utc()
    cfg = load_coach(paths)
    data = load_schedule(paths, cfg)
    scheduler = make_scheduler(cfg, data)
    log: list[str] = []
    item_type = str(attempt.get("item_type") or "concept")
    slug = str(attempt.get("slug") or "")
    if item_type == "concept":
        key = slug
    elif item_type == "link":
        key = str(attempt.get("link_id") or "")
    else:
        key = str(attempt.get("misconception_id") or "")
    if not key:
        raise ScheduleError(
            f"attempt has no key for item_type {item_type} (slug / link_id / misconception_id)"
        )
    attempt_id = str(attempt.get("id") or "")
    concepts = records.list_concepts(paths)
    index = records.concept_index(concepts)
    concept = index.get(slug)

    if str(attempt.get("mode")) in INLINE_MODES:
        log += _apply_evidence_only(paths, data, scheduler, attempt, index, now)
        save_schedule(paths, data)
        return log

    item = find_item(data, key, item_type)
    if item is None:
        item = new_item(key, item_type, now)
        data["items"].append(item)
    item["last_attempt"] = attempt_id

    if not attempt.get("cold", True):
        reason = str(attempt.get("assisted_reason") or "assisted")
        if item.get("state") in ("new",) or item.get("reps", 0) == 0:
            item["due"] = (now + timedelta(days=1)).isoformat()
            item["card"] = Card(due=now + timedelta(days=1)).to_dict()
        log.append(f"{key}: assisted ({reason}); no rating; comes back cold on {item['due'][:10]}")
        if concept and concept.state == "unseen" and set_concept_state(paths, slug, "introduced"):
            log.append(f"{slug}: state unseen -> introduced")
        save_schedule(paths, data)
        return log

    scores = attempt.get("scores") or {}
    rating_name = scores.get("fsrs_rating")
    if rating_name not in RATING:
        raise ScheduleError(
            "the attempt has no fsrs_rating; run coach score first (cold attempts only)"
        )
    if item.get("state") == "leech":
        log.append(
            f"{key}: is a leech; not rescheduled until the proposal in inbox/leeches.json "
            "is decided"
        )
        save_schedule(paths, data)
        return log

    outcome = str(scores.get("outcome"))
    card = card_of(item)
    card, _ = scheduler.review_card(card, RATING[rating_name], review_datetime=now)
    set_card(item, card)
    item["reps"] = int(item.get("reps", 0)) + 1
    passed = outcome in PASS_OUTCOMES
    if passed:
        item["consecutive_failures"] = 0
        item["cold_passes"] = int(item.get("cold_passes", 0)) + 1
    else:
        item["lapses"] = int(item.get("lapses", 0)) + 1
        item["consecutive_failures"] = int(item.get("consecutive_failures", 0)) + 1
    log.append(
        f"{key}: {outcome} -> {rating_name}; next review {item['due'][:10]} "
        f"(stability {card.stability:.1f} d)"
    )

    # leech rule
    leech_after = int(setting(cfg, "scheduler.leech_consecutive_failures", 3))
    if item["consecutive_failures"] >= leech_after:
        item["state"] = "leech"
        _write_leech(paths, item, attempt_id, now)
        log.append(
            f"{key}: LEECH after {item['consecutive_failures']} consecutive cold failures; "
            "proposal written to inbox/leeches.json"
        )

    # concept state
    if item_type == "concept" and concept:
        log += _advance_concept_state(paths, cfg, item, concept, passed, now)

    # misconception item passed or failed
    if item_type == "misconception":
        if passed and item["cold_passes"] >= 2:
            item["state"] = "retired"
            log.append(f"{key}: corrected on two cold attempts; retired")
        elif not passed:
            item["due"] = (now + timedelta(days=1)).isoformat()
            log.append(f"{key}: misconception still present; back in 1 day")

    # must_not hits -> misconception items
    grading = attempt.get("grading") or {}
    first, second = (setting(cfg, "scheduler.misconception_first_return_days", [1, 3]) or [1, 3])[
        :2
    ]
    for hit in grading.get("must_not_hits") or []:
        mkey = f"{slug}-{hit.get('id')}"
        m_item = find_item(data, mkey, "misconception")
        if m_item is None:
            m_item = new_item(mkey, "misconception", now + timedelta(days=int(first)))
            m_item["concept"] = slug
            data["items"].append(m_item)
            log.append(f"{mkey}: misconception seen; returns in {first} day(s)")
        else:
            m_item["due"] = (now + timedelta(days=int(second))).isoformat()
            m_item["cold_passes"] = 0
            if m_item.get("state") == "retired":
                m_item["state"] = "new"
            log.append(f"{mkey}: misconception seen again; returns in {second} day(s)")
        m_item["last_attempt"] = attempt_id

    # lapse propagation: a gap attributed to another concept
    for gap in grading.get("gaps") or []:
        target = gap.get("attributed_to")
        if not target or target == slug or target not in index:
            continue
        t_item = find_item(data, target, "concept")
        if t_item is None:
            t_item = new_item(target, "concept", now)
            data["items"].append(t_item)
        t_card, _ = scheduler.review_card(card_of(t_item), Rating.Again, review_datetime=now)
        set_card(t_item, t_card)
        t_item["lapses"] = int(t_item.get("lapses", 0)) + 1
        t_item["consecutive_failures"] = int(t_item.get("consecutive_failures", 0)) + 1
        t_item["last_attempt"] = attempt_id
        t_item.setdefault("propagated_lapses", []).append(
            {"from": slug, "attempt": attempt_id, "date": now.date().isoformat()}
        )
        log.append(
            f"{target}: lapse propagated from {slug} (gap on {gap.get('criterion')}); "
            f"next review {t_item['due'][:10]}"
        )
        if index[target].state == "demonstrated" and set_concept_state(paths, target, "introduced"):
            log.append(f"{target}: state demonstrated -> introduced")

    # prerequisite credit: a cold pass that quoted a prerequisite
    if passed and item_type == "concept":
        fraction = float(setting(cfg, "scheduler.prerequisite_credit_fraction", 0.25))
        quotes = [
            str(m.get("quote"))
            for m in grading.get("marks") or []
            if m.get("quote") and m.get("mark") in ("present", "partial")
        ]
        for pre in _prerequisites(paths, slug):
            p_item = find_item(data, pre, "concept")
            if (
                p_item is None
                or p_item.get("reps", 0) == 0
                or p_item.get("state") in ("leech", "retired")
            ):
                continue
            if not _mentions(quotes, index.get(pre), pre):
                continue
            p_card = card_of(p_item)
            good_card, _ = scheduler.review_card(p_card, Rating.Good, review_datetime=now)
            base_due = max(p_card.due, now)
            new_due = base_due + (good_card.due - base_due) * fraction
            if p_card.stability is not None and good_card.stability is not None:
                p_card.stability = (
                    p_card.stability + (good_card.stability - p_card.stability) * fraction
                )
            p_card.due = new_due
            set_card(p_item, p_card)
            p_item.setdefault("credits", []).append(
                {
                    "from": slug,
                    "attempt": attempt_id,
                    "date": now.date().isoformat(),
                    "fraction": fraction,
                }
            )
            log.append(
                f"{pre}: prerequisite credit from {slug} ({fraction:.0%} of a review); "
                f"next review {p_item['due'][:10]}"
            )

    save_schedule(paths, data)
    return log


def _apply_evidence_only(paths, data, scheduler, attempt, index, now) -> list[str]:
    """Defend, critique and compare attempts have no item of their own. Their gaps attributed to
    concepts record lapses there; a cold pass gives each concept they used a light review.
    """
    log: list[str] = []
    attempt_id = str(attempt.get("id") or "")
    grading = attempt.get("grading") or {}
    scores = attempt.get("scores") or {}
    passed = scores.get("outcome") in PASS_OUTCOMES and attempt.get("cold", True)
    cfg = load_coach(paths)
    fraction = float(setting(cfg, "scheduler.prerequisite_credit_fraction", 0.25))
    lapsed: set[str] = set()
    for gap in grading.get("gaps") or []:
        target = gap.get("attributed_to")
        if not target or target not in index or target in lapsed:
            continue
        lapsed.add(target)
        t_item = find_item(data, target, "concept")
        if t_item is None:
            t_item = new_item(target, "concept", now)
            data["items"].append(t_item)
        t_card, _ = scheduler.review_card(card_of(t_item), Rating.Again, review_datetime=now)
        set_card(t_item, t_card)
        t_item["lapses"] = int(t_item.get("lapses", 0)) + 1
        t_item["consecutive_failures"] = int(t_item.get("consecutive_failures", 0)) + 1
        t_item["last_attempt"] = attempt_id
        t_item.setdefault("propagated_lapses", []).append(
            {
                "from": str(attempt.get("mode")),
                "attempt": attempt_id,
                "date": now.date().isoformat(),
            }
        )
        log.append(
            f"{target}: lapse from the {attempt.get('mode')} attempt; "
            f"next review {t_item['due'][:10]}"
        )
        if index[target].state == "demonstrated" and set_concept_state(paths, target, "introduced"):
            log.append(f"{target}: state demonstrated -> introduced")
    if passed:
        for slug in attempt.get("concepts") or []:
            if slug in lapsed or slug not in index:
                continue
            p_item = find_item(data, slug, "concept")
            if (
                p_item is None
                or p_item.get("reps", 0) == 0
                or p_item.get("state") in ("leech", "retired")
            ):
                continue
            p_card = card_of(p_item)
            good_card, _ = scheduler.review_card(p_card, Rating.Good, review_datetime=now)
            base_due = max(p_card.due, now)
            p_card.due = base_due + (good_card.due - base_due) * fraction
            if p_card.stability is not None and good_card.stability is not None:
                p_card.stability = (
                    p_card.stability + (good_card.stability - p_card.stability) * fraction
                )
            set_card(p_item, p_card)
            p_item.setdefault("credits", []).append(
                {
                    "from": str(attempt.get("mode")),
                    "attempt": attempt_id,
                    "date": now.date().isoformat(),
                    "fraction": fraction,
                }
            )
            log.append(
                f"{slug}: credit from the {attempt.get('mode')} attempt; "
                f"next review {p_item['due'][:10]}"
            )
    if not log:
        log.append(
            f"{attempt.get('mode')} attempt recorded; no concept to update "
            "(add attributed_to or concepts)"
        )
    return log


def _advance_concept_state(
    paths: Paths, cfg: dict, item: dict, concept: Concept, passed: bool, now: datetime
) -> list[str]:
    log: list[str] = []
    slug = concept.slug
    current = concept.state
    retained_after = int(setting(cfg, "scheduler.retained_after_days", 21))
    if passed:
        first_pass = parse_when(item.get("demonstrated_at"))
        if first_pass is None:
            item["demonstrated_at"] = now.isoformat()
            target = "demonstrated" if current != "retained" else "retained"
        elif (now - first_pass).days >= retained_after:
            target = "retained"
        else:
            target = "demonstrated" if current != "retained" else "retained"
    else:
        item.pop("demonstrated_at", None)
        target = "introduced"
    if target != current and set_concept_state(paths, slug, target):
        log.append(f"{slug}: state {current} -> {target}")
    return log


def _write_leech(paths: Paths, item: dict, attempt_id: str, now: datetime) -> None:
    file = paths.inbox / "leeches.json"
    existing = records.load_json(file)
    leeches = existing if isinstance(existing, list) else []
    leeches = [
        lc
        for lc in leeches
        if not (lc.get("key") == item["key"] and lc.get("item_type") == item["item_type"])
    ]
    leeches.append(
        {
            "key": item["key"],
            "item_type": item["item_type"],
            "consecutive_failures": item["consecutive_failures"],
            "last_attempt": attempt_id,
            "date": now.date().isoformat(),
            "note": f"{item['consecutive_failures']} consecutive cold failures; not rescheduled",
            "options": [
                "rewrite or split the criteria",
                "insert a missing prerequisite",
                "retire the item",
            ],
        }
    )
    paths.inbox.mkdir(exist_ok=True)
    file.write_text(json.dumps(leeches, indent=2) + "\n", encoding="utf-8")


# --- link intake --------------------------------------------------------------------------------


def intake_links(paths: Paths, now: datetime | None = None) -> list[str]:
    """A confirmed link whose other end is already demonstrated enters the queue soon."""
    now = now or now_utc()
    cfg = load_coach(paths)
    data = load_schedule(paths, cfg)
    days = int(setting(cfg, "scheduler.new_link_first_return_days", 2))
    index = records.concept_index(records.list_concepts(paths))
    log: list[str] = []
    changed = False
    for lk in records.load_links(paths):
        if not lk.get("confirmed") or lk.get("type") not in (
            "requires",
            "causes",
            "same_principle",
            "neighbour",
        ):
            continue
        lid = str(lk.get("id") or "")
        if not lid or find_item(data, lid, "link"):
            continue
        ends = [index.get(str(lk.get("from"))), index.get(str(lk.get("to")))]
        if not any(c and c.state in ("demonstrated", "retained") for c in ends):
            continue
        created = parse_when(lk.get("created")) or now
        due = max(now, created + timedelta(days=days))
        item = new_item(lid, "link", due)
        item["from"] = lk.get("from")
        item["to"] = lk.get("to")
        item["link_type"] = lk.get("type")
        data["items"].append(item)
        changed = True
        log.append(
            f"{lid}: link {lk.get('from')} {lk.get('type')} {lk.get('to')} "
            f"enters the queue on {due.date().isoformat()}"
        )
    if changed:
        save_schedule(paths, data)
    return log


# --- removal (a deleted concept) -----------------------------------------------------------------


def remove_for_concept(paths: Paths, slug: str) -> int:
    """Drop every schedule item that belongs to a concept: its own item, its misconception items
    (`{slug}-{criterion}`) and link items with it at either end. Returns the count removed."""
    data = load_schedule(paths)
    keep = []
    for it in data.get("items") or []:
        key = str(it.get("key") or "")
        mine = (
            (it.get("item_type") == "concept" and key == slug)
            or (it.get("item_type") == "misconception" and key.startswith(slug + "-"))
            or (it.get("item_type") == "link" and slug in (it.get("from"), it.get("to")))
        )
        if not mine:
            keep.append(it)
    removed = len(data.get("items") or []) - len(keep)
    if removed:
        data["items"] = keep
        save_schedule(paths, data)
    return removed


# --- postpone -----------------------------------------------------------------------------------


def postpone(
    paths: Paths, target: str | None, days: int, whole_day: bool, now: datetime | None = None
) -> list[str]:
    now = now or now_utc()
    cfg = load_coach(paths)
    data = load_schedule(paths, cfg)
    scheduler = make_scheduler(cfg, data)
    if days < 1:
        raise ScheduleError("--days must be at least 1")
    end_of_today = now.replace(hour=23, minute=59, second=59)
    if whole_day:
        chosen = [
            it
            for it in data["items"]
            if (parse_when(it.get("due")) or now) <= end_of_today
            and it.get("state") not in ("leech", "retired")
        ]
        if not chosen:
            return ["nothing is due today; nothing postponed"]
    else:
        if not target:
            raise ScheduleError("say which item to postpone, or use --day for everything due today")
        chosen = [it for it in data["items"] if it.get("key") == target]
        if not chosen:
            raise ScheduleError(f"no schedule item with key '{target}'")
    log: list[str] = []
    total_drop = 0.0
    for it in chosen:
        old_due = parse_when(it.get("due")) or now
        new_due = max(old_due, now) + timedelta(days=days)
        r_old = retrievability(scheduler, it, max(old_due, now))
        r_new = retrievability(scheduler, it, new_due)
        drop = round((r_old - r_new), 4) if r_old is not None and r_new is not None else 0.0
        total_drop += drop
        it["due"] = new_due.isoformat()
        card = card_of(it)
        card.due = new_due
        it["card"] = card.to_dict()
        it.setdefault("postponements", []).append(
            {"date": now.date().isoformat(), "days": days, "predicted_retention_drop": drop}
        )
        log.append(
            f"{it['key']}: postponed {days} day(s) to {new_due.date().isoformat()}; "
            f"predicted retention {_pct(r_old)} -> {_pct(r_new)} (-{drop:.1%})"
        )
    save_schedule(paths, data)
    if len(chosen) > 1:
        log.append(
            f"{len(chosen)} items postponed; summed predicted retention drop {total_drop:.1%}"
        )
    return log


def _pct(v: float | None) -> str:
    return "n/a" if v is None else f"{v:.0%}"


# --- simulate -----------------------------------------------------------------------------------


def simulate(paths: Paths, retention: float, days: int = 90, now: datetime | None = None) -> dict:
    """Minutes per day over the next `days` days if every review is answered Good at the given
    desired retention. Returns the curve and prints nothing."""
    now = now or now_utc()
    cfg = load_coach(paths)
    floor = float(setting(cfg, "scheduler.retention_floor", 0.70))
    if not (floor <= retention <= 0.99):
        raise ScheduleError(f"--retention must be between the floor {floor} and 0.99")
    data = load_schedule(paths, cfg)
    scheduler = make_scheduler(cfg, data, retention=retention)
    from .durations import minutes_table

    minutes_for = minutes_table(paths, cfg)
    deadlines = load_deadlines(paths)
    index = records.concept_index(records.list_concepts(paths)) if deadlines else {}
    per_day = [0.0] * days
    reviews = 0
    horizon = now + timedelta(days=days)
    for it in data["items"]:
        if it.get("state") in ("leech", "retired"):
            continue
        card = card_of(it)
        due = max(card.due, now)
        if deadlines:
            hit = deadline_due(scheduler, it, item_subjects(it, index), deadlines, now)
            if hit:
                due = max(hit[0], now)
        minutes = float(minutes_for.get(it.get("item_type"), 5))
        guard = 0
        while due < horizon and guard < 400:
            per_day[(due - now).days] += minutes
            reviews += 1
            card.due = due
            card, _ = scheduler.review_card(card, Rating.Good, review_datetime=due)
            due = card.due
            guard += 1
    weekly = [round(sum(per_day[i : i + 7]), 1) for i in range(0, days, 7)]
    return {
        "retention": retention,
        "days": days,
        "items": len(data["items"]),
        "reviews": reviews,
        "minutes_total": round(sum(per_day), 1),
        "minutes_per_day_mean": round(sum(per_day) / days, 2),
        "minutes_per_day_max": round(max(per_day), 1) if per_day else 0.0,
        "weekly_minutes": weekly,
        "per_day": [round(m, 1) for m in per_day],
    }


# --- deadlines ------------------------------------------------------------------------------------
# "Hold X% of subject Y retained by date D". Read-only: an item whose predicted recall on D would
# fall below X comes up earlier, at the earliest day from which one more (Good) review still
# carries it to D at or above X. Nothing here writes schedule.json; the queue and the simulator
# use the earlier date, and the FSRS card itself is untouched.


def deadlines_file(paths: Paths) -> Path:
    return paths.config_dir / "deadlines.yaml"


def load_deadlines(paths: Paths) -> list[dict]:
    import yaml

    f = deadlines_file(paths)
    if not f.is_file():
        return []
    try:
        data = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return []
    out = []
    for d in data.get("deadlines") or []:
        if not isinstance(d, dict) or not d.get("subject") or not d.get("date"):
            continue
        when = parse_when(str(d["date"]) + "T23:59:59+00:00") if len(str(d["date"])) == 10 else None
        if when is None:
            continue
        retention = float(d.get("retention") or 0.9)
        out.append({"subject": str(d["subject"]), "retention": retention, "date": when})
    return out


def save_deadlines(paths: Paths, items: list[dict]) -> None:
    import yaml

    rows = [
        {
            "subject": d["subject"],
            "retention": round(float(d["retention"]), 2),
            "date": str(d["date"])[:10],
        }
        for d in items
    ]
    text = (
        "# Deadlines: hold this share of a subject retained by a date. Written by the app\n"
        "# (Settings > Schedule); read by the queue and the simulator; schedule.json unchanged.\n"
        + yaml.safe_dump({"deadlines": rows}, sort_keys=False)
    )
    deadlines_file(paths).write_text(text, encoding="utf-8")


def item_subjects(item: dict, index: dict[str, Concept]) -> set[str]:
    slugs = set()
    if item.get("item_type") == "concept":
        slugs.add(str(item.get("key")))
    elif item.get("item_type") == "link":
        slugs |= {str(item.get("from")), str(item.get("to"))}
    else:
        slugs.add(re.sub(r"-[a-z]+[0-9]+$", "", str(item.get("key"))))
    return {s for slug in slugs if slug in index for s in index[slug].subjects}


def deadline_due(
    sched: Scheduler,
    item: dict,
    subjects: set[str],
    deadlines: list[dict],
    now: datetime,
) -> tuple[datetime, dict] | None:
    """The earlier review date a deadline asks for, and the deadline, or None."""
    card = card_of(item)
    if card.last_review is None or card.stability is None:
        return None
    best: tuple[datetime, dict] | None = None
    for d in deadlines:
        if d["subject"] not in subjects or d["date"] <= now:
            continue
        target = d["date"]
        if float(sched.get_card_retrievability(card, current_datetime=target)) >= d["retention"]:
            continue
        if card.due <= target:  # FSRS reviews it before the date anyway: is that review enough?
            trial, _ = sched.review_card(
                Card.from_dict(card.to_dict()), Rating.Good, review_datetime=max(card.due, now)
            )
            if (
                float(sched.get_card_retrievability(trial, current_datetime=target))
                >= d["retention"]
            ):
                continue
        latest = min(card.due, target)
        day = now
        chosen = None
        while day <= latest:
            trial, _ = sched.review_card(
                Card.from_dict(card.to_dict()), Rating.Good, review_datetime=day
            )
            if (
                float(sched.get_card_retrievability(trial, current_datetime=target))
                >= d["retention"]
            ):
                chosen = day
                break
            day += timedelta(days=1)
        chosen = chosen or latest
        if chosen < card.due and (best is None or chosen < best[0]):
            best = (chosen, d)
    return best


def deadline_plan(paths: Paths, now: datetime | None = None) -> list[dict]:
    """Per deadline: items in the subject, how many are safe, how many come up earlier."""
    now = now or now_utc()
    cfg = load_coach(paths)
    data = load_schedule(paths, cfg)
    sched = make_scheduler(cfg, data)
    index = records.concept_index(records.list_concepts(paths))
    out = []
    for d in load_deadlines(paths):
        items = [it for it in data["items"] if d["subject"] in item_subjects(it, index)]
        earlier = []
        never = 0
        for it in items:
            if it.get("state") in ("leech", "retired"):
                continue
            if card_of(it).last_review is None:
                never += 1
                continue
            hit = deadline_due(sched, it, {d["subject"]}, [d], now)
            if hit:
                earlier.append({"key": it["key"], "due": hit[0].date().isoformat()})
        concepts = [c for c in index.values() if c.confirmed and d["subject"] in c.subjects]
        out.append(
            {
                "subject": d["subject"],
                "retention": d["retention"],
                "date": d["date"].date().isoformat(),
                "days_left": max(0, (d["date"] - now).days),
                "items": len(items),
                "concepts": len(concepts),
                "never_reviewed": never,
                "earlier": earlier,
            }
        )
    return out


def sparkline(values: list[float]) -> str:
    bars = "▁▂▃▄▅▆▇█"
    top = max(values) if values and max(values) > 0 else 1.0
    return "".join(bars[min(7, int(math.floor(v / top * 7.999)))] if v > 0 else " " for v in values)
