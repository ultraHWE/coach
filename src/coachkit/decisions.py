"""The user's decisions, applied the same way whether they come from chat or from the app.

Every function here is deterministic and writes through the same code the scripts use, so a
decision made with a button lands in the files exactly as one made in the session. Nothing here
calls a model. Decisions that need research (rewrite criteria, add a prerequisite, open a layer)
are recorded in inbox/requests.json and run as research jobs; the rest are applied at once.
"""

from __future__ import annotations

import json
import re
from datetime import UTC, datetime
from pathlib import Path

import yaml

from . import attemptfile, metrics, records, scheduler
from .paths import Paths


class DecisionError(Exception):
    pass


def _now() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def _log(paths: Paths, entry: dict) -> None:
    """Every decision is appended to inbox/decisions.log.jsonl for the session summary."""
    paths.inbox.mkdir(exist_ok=True)
    with (paths.inbox / "decisions.log.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"at": _now(), **entry}, ensure_ascii=False) + "\n")


# --- requests for research jobs -------------------------------------------------------------------


def load_requests(paths: Paths) -> list[dict]:
    data = records.load_json(paths.inbox / "requests.json")
    items = data.get("requests") if isinstance(data, dict) else data
    return [r for r in items or [] if isinstance(r, dict)]


def save_requests(paths: Paths, items: list[dict]) -> None:
    paths.inbox.mkdir(exist_ok=True)
    (paths.inbox / "requests.json").write_text(
        json.dumps({"requests": items}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def request(paths: Paths, kind: str, **fields) -> dict:
    """Queue something for the next session: deeper, leech-rewrite, leech-prerequisite, criteria."""
    items = [
        r
        for r in load_requests(paths)
        if not (
            r.get("kind") == kind
            and r.get("slug") == fields.get("slug")
            and r.get("key") == fields.get("key")
        )
    ]
    entry = {"kind": kind, "requested": _now(), "from": "app", **fields}
    items.append(entry)
    save_requests(paths, items)
    _log(paths, {"decision": "request", **entry})
    return entry


# --- proposals: concepts and links ---------------------------------------------------------------


def _set_confirmed(file: Path, value: bool) -> None:
    text = file.read_text(encoding="utf-8")
    new, n = re.subn(
        r"(?m)^confirmed:\s*\S+.*$", f"confirmed: {'true' if value else 'false'}", text, count=1
    )
    if n == 0:
        raise DecisionError(f"{file.name} has no confirmed: line")
    file.write_text(new, encoding="utf-8")


def approve_concept(paths: Paths, slug: str) -> str:
    file = paths.concepts / f"{slug}.md"
    if not file.is_file():
        raise DecisionError(f"no concept file concepts/{slug}.md")
    _set_confirmed(file, True)
    _log(paths, {"decision": "approve_concept", "slug": slug})
    return f"{slug}: confirmed"


def reject_concept(paths: Paths, slug: str) -> str:
    """A rejected proposal is removed, as the agent would remove it. Only unconfirmed concepts."""
    file = paths.concepts / f"{slug}.md"
    if not file.is_file():
        raise DecisionError(f"no concept file concepts/{slug}.md")
    concept = records.load_concept(file)
    if concept.confirmed:
        raise DecisionError(f"{slug} is already confirmed; retire it through a session instead")
    rejected = paths.inbox / "rejected"
    rejected.mkdir(parents=True, exist_ok=True)
    file.replace(rejected / file.name)
    _log(paths, {"decision": "reject_concept", "slug": slug})
    return f"{slug}: rejected (moved to inbox/rejected/)"


def _load_links_yaml(paths: Paths) -> dict:
    if not paths.links.is_file():
        return {"links": []}
    data = yaml.safe_load(paths.links.read_text(encoding="utf-8")) or {}
    data["links"] = data.get("links") or []
    return data


def _save_links_yaml(paths: Paths, data: dict) -> None:
    text = "# Typed links; written after the user's approval. Unconfirmed links are never used.\n"
    text += yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=120)
    paths.links.write_text(text, encoding="utf-8")


def _next_id(links: list[dict]) -> str:
    """One above the highest numeric id, so a list that shrank (a merge) never reuses an id."""
    nums = [
        int(m.group(1)) for lk in links if (m := re.fullmatch(r"l(\d+)", str(lk.get("id", ""))))
    ]
    return f"l{(max(nums) if nums else 0) + 1}"


def _match(link: dict, key: str) -> bool:
    return link.get("id") == key or f"{link.get('from')}|{link.get('type')}|{link.get('to')}" == key


def approve_link(paths: Paths, key: str) -> str:
    """key: the link id, or from|type|to. Looks in links.yaml, then in inbox/links-*.yaml."""
    data = _load_links_yaml(paths)
    for lk in data["links"]:
        if _match(lk, key):
            lk["confirmed"] = True
            _save_links_yaml(paths, data)
            _log(paths, {"decision": "approve_link", "link": key})
            return f"link {key}: confirmed"
    for file in sorted(paths.inbox.glob("links-*.yaml")):
        inbox = yaml.safe_load(file.read_text(encoding="utf-8")) or {}
        rows = inbox.get("links") or []
        for lk in rows:
            if _match(lk, key):
                rows.remove(lk)
                lk["confirmed"] = True
                lk.setdefault("id", _next_id(data["links"]))
                lk.setdefault("created", datetime.now(UTC).date().isoformat())
                lk["proposed_in"] = lk.get("proposed_in") or file.relative_to(paths.root).as_posix()
                data["links"].append(lk)
                _save_links_yaml(paths, data)
                file.write_text(
                    yaml.safe_dump({"links": rows}, sort_keys=False, allow_unicode=True),
                    encoding="utf-8",
                )
                _log(paths, {"decision": "approve_link", "link": key})
                return (
                    f"link {lk['from']} {lk['type']} {lk['to']}: confirmed and moved to links.yaml"
                )
    raise DecisionError(f"no proposed link matches {key}")


def reject_link(paths: Paths, key: str) -> str:
    data = _load_links_yaml(paths)
    for lk in list(data["links"]):
        if _match(lk, key) and not lk.get("confirmed"):
            data["links"].remove(lk)
            _save_links_yaml(paths, data)
            _log(paths, {"decision": "reject_link", "link": key})
            return f"link {key}: removed"
    for file in sorted(paths.inbox.glob("links-*.yaml")):
        inbox = yaml.safe_load(file.read_text(encoding="utf-8")) or {}
        rows = inbox.get("links") or []
        for lk in list(rows):
            if _match(lk, key):
                rows.remove(lk)
                file.write_text(
                    yaml.safe_dump({"links": rows}, sort_keys=False, allow_unicode=True),
                    encoding="utf-8",
                )
                _log(paths, {"decision": "reject_link", "link": key})
                return f"link {key}: removed from {file.name}"
    raise DecisionError(f"no proposed link matches {key} (confirmed links are not removed here)")


def approve_all_concepts(paths: Paths, subject: str | None = None) -> str:
    """Confirm every proposed concept (of one subject when given)."""
    done = []
    for c in records.list_concepts(paths):
        if c.confirmed or c.problem or (subject and subject not in c.subjects):
            continue
        approve_concept(paths, c.slug)
        done.append(c.slug)
    return f"{len(done)} concept(s) confirmed" + (f" ({subject})" if subject else "")


def approve_all_links(paths: Paths, file_name: str) -> str:
    """Move every link of one inbox/links-*.yaml into links.yaml as confirmed."""
    file = paths.inbox / file_name
    if not file.is_file() or not file_name.startswith("links-") or file.suffix != ".yaml":
        raise DecisionError(f"no proposal file inbox/{file_name}")
    rows = (yaml.safe_load(file.read_text(encoding="utf-8")) or {}).get("links") or []
    data = _load_links_yaml(paths)
    existing = {(lk.get("from"), lk.get("type"), lk.get("to")) for lk in data["links"]}
    moved = 0
    for lk in rows:
        key = (lk.get("from"), lk.get("type"), lk.get("to"))
        if key in existing or lk.get("from") == lk.get("to"):
            continue
        lk["confirmed"] = True
        lk["id"] = _next_id(data["links"])
        lk.setdefault("created", datetime.now(UTC).date().isoformat())
        lk["proposed_in"] = lk.get("proposed_in") or file.relative_to(paths.root).as_posix()
        data["links"].append(lk)
        existing.add(key)
        moved += 1
    _save_links_yaml(paths, data)
    file.unlink()
    _log(paths, {"decision": "approve_all_links", "file": file_name, "count": moved})
    return f"{moved} link(s) confirmed from {file_name}"


# --- revisions: a proposed copy of a confirmed concept (new criteria) ---------------------------


def list_revisions(paths: Paths) -> list[dict]:
    """Proposed revisions under inbox/*/{slug}.md, with what changes against the live file."""
    out = []
    for folder in sorted(
        p for p in paths.inbox.iterdir() if p.is_dir() and p.name not in ("rejected", "threads")
    ):
        for file in sorted(folder.glob("*.md")):
            proposed = records.load_concept(file)
            live_file = paths.concepts / file.name
            live = records.load_concept(live_file) if live_file.is_file() else None
            out.append(
                {
                    "folder": folder.name,
                    "slug": proposed.slug,
                    "name": proposed.name,
                    "path": file.relative_to(paths.root).as_posix(),
                    "version": proposed.front.get("criteria_version"),
                    "live_version": live.front.get("criteria_version") if live else None,
                    "points": sum(1 for c in proposed.criteria if not c.get("must_not")),
                    "live_points": sum(1 for c in live.criteria if not c.get("must_not"))
                    if live
                    else None,
                    "slots": sorted(
                        {str(c.get("slot")) for c in proposed.criteria if c.get("slot")}
                    ),
                    "problem": proposed.problem,
                }
            )
    return out


def apply_revision(paths: Paths, folder: str, slug: str) -> str:
    """Copy the proposed file over the live concept file; the old criteria stay in past grades."""
    src = paths.inbox / folder / f"{slug}.md"
    if not src.is_file():
        raise DecisionError(f"no revision inbox/{folder}/{slug}.md")
    proposed = records.load_concept(src)
    if proposed.problem:
        raise DecisionError(f"the revision does not parse: {proposed.problem}")
    dest = paths.concepts / f"{slug}.md"
    dest.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    src.unlink()
    try:
        src.parent.rmdir()
    except OSError:
        pass
    _log(paths, {"decision": "apply_revision", "slug": slug, "folder": folder})
    return f"{slug}: criteria version {proposed.front.get('criteria_version')} applied"


def reject_revision(paths: Paths, folder: str, slug: str) -> str:
    src = paths.inbox / folder / f"{slug}.md"
    if not src.is_file():
        raise DecisionError(f"no revision inbox/{folder}/{slug}.md")
    rejected = paths.inbox / "rejected"
    rejected.mkdir(parents=True, exist_ok=True)
    src.replace(rejected / f"{folder}-{slug}.md")
    _log(paths, {"decision": "reject_revision", "slug": slug, "folder": folder})
    return f"{slug}: revision rejected"


# --- deleting a concept ---------------------------------------------------------------------------


def delete_concept(paths: Paths, slug: str) -> str:
    """Remove a confirmed concept from the graph: the file goes to inbox/deleted/, its links
    leave links.yaml, other concepts' frontmatter lists and thread cells stop naming it, its
    schedule items and misconceptions go, pending requests for it go. Attempts stay (history).
    """
    file = paths.concepts / f"{slug}.md"
    if not file.is_file():
        raise DecisionError(f"no concept file concepts/{slug}.md")
    concept = records.load_concept(file)
    name = concept.name
    wiki = f"[[{name}]]"
    # links.yaml
    data = _load_links_yaml(paths)
    before = len(data["links"])
    data["links"] = [lk for lk in data["links"] if slug not in (lk.get("from"), lk.get("to"))]
    links_gone = before - len(data["links"])
    _save_links_yaml(paths, data)
    # other concept files and threads: drop the wikilink from frontmatter lists and cells
    touched = 0
    folders = [paths.concepts, paths.threads, paths.inbox / "threads"]
    for folder in folders:
        if not folder.is_dir():
            continue
        for f in folder.glob("*.md"):
            if f == file:
                continue
            text = f.read_text(encoding="utf-8")
            if wiki not in text:
                continue
            new = _drop_wikilink(text, wiki)
            if new != text:
                f.write_text(new, encoding="utf-8")
                touched += 1
    # schedule, misconceptions, requests
    items_gone = scheduler.remove_for_concept(paths, slug)
    mis_gone = 0
    if paths.misconceptions.is_file():
        mis = yaml.safe_load(paths.misconceptions.read_text(encoding="utf-8")) or {}
        rows = mis.get("misconceptions") if isinstance(mis, dict) else None
        if isinstance(rows, list):
            kept = [m for m in rows if m.get("concept") != slug]
            mis_gone = len(rows) - len(kept)
            if mis_gone:
                mis["misconceptions"] = kept
                paths.misconceptions.write_text(
                    yaml.safe_dump(mis, sort_keys=False, allow_unicode=True), encoding="utf-8"
                )
    save_requests(paths, [r for r in load_requests(paths) if r.get("slug") != slug])
    # the file itself is kept out of the way, not destroyed
    trash = paths.inbox / "deleted"
    trash.mkdir(parents=True, exist_ok=True)
    file.replace(trash / f"{slug}.md")
    _log(paths, {"decision": "delete_concept", "slug": slug, "links": links_gone, "files": touched})
    return (
        f"{name} deleted: {links_gone} link(s) removed, {touched} file(s) no longer name it, "
        f"{items_gone} schedule item(s) and {mis_gone} misconception(s) dropped; "
        f"the file is in inbox/deleted/{slug}.md"
    )


def _drop_wikilink(text: str, wiki: str) -> str:
    """Remove one [[Name]] from YAML flow lists and block lists in frontmatter, and from a
    thread's cells; the body keeps its prose. Analogy entries naming it are removed whole."""
    if not text.startswith("---"):
        return text
    head, sep, body = text[3:].partition("\n---")
    q = re.escape(wiki)
    quoted = r'(?:"' + q + r'"|\'' + q + r"'|" + q + r")"
    head = re.sub(quoted + r"\s*,\s*", "", head)  # first or middle element of a flow list
    head = re.sub(r",\s*" + quoted, "", head)  # the last element
    head = re.sub(r"\[\s*" + quoted + r"\s*\]", "[]", head)  # the only element
    head = re.sub(r"(?m)^[ \t]*-[ \t]*" + quoted + r"[ \t]*\n?", "", head)  # a block list item
    head = re.sub(  # an analogy entry: the target line and its indented continuation lines
        r"(?m)^[ \t]*-[ \t]*target:[ \t]*" + quoted + r"[ \t]*\n(?:[ \t]+(?!-)\S.*\n?)*",
        "",
        head,
    )
    return "---" + _empty_lists(head) + sep + body


_LIST_KEYS = (
    "requires|part_of|is_a|causes|neighbour|same_principle|analogy|concepts|tags|principles"
)


def _empty_lists(head: str) -> str:
    """A list key whose items were all removed is left as `key:` (YAML reads it as null); make it
    `key: []` so the schema still accepts the file."""
    lines = head.split("\n")
    out = []
    for i, line in enumerate(lines):
        m = re.match(r"^([ \t]*)(?:" + _LIST_KEYS + r"):[ \t]*$", line)
        if m:
            indent = len(m.group(1))
            nxt = next((ln for ln in lines[i + 1 :] if ln.strip()), None)
            nxt_indent = len(nxt) - len(nxt.lstrip()) if nxt is not None else -1
            empty = (
                nxt is None
                or nxt_indent < indent
                or (nxt_indent == indent and not nxt.lstrip().startswith("- "))
            )
            if empty:
                line = line.rstrip() + " []"
        out.append(line)
    return "\n".join(out)


# --- threads: a proposed route through the graph -----------------------------------------------


def approve_thread(paths: Paths, slug: str) -> str:
    """inbox/threads/{slug}.md becomes threads/{slug}.md with confirmed: true."""
    src = paths.inbox / "threads" / f"{slug}.md"
    if not src.is_file():
        raise DecisionError(f"no proposed thread inbox/threads/{slug}.md")
    paths.threads.mkdir(parents=True, exist_ok=True)
    dest = paths.threads / f"{slug}.md"
    dest.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    _set_confirmed(dest, True)
    src.unlink()
    _log(paths, {"decision": "approve_thread", "slug": slug})
    return f"thread {slug}: approved"


def reject_thread(paths: Paths, slug: str) -> str:
    src = paths.inbox / "threads" / f"{slug}.md"
    if not src.is_file():
        raise DecisionError(f"no proposed thread inbox/threads/{slug}.md")
    rejected = paths.inbox / "rejected"
    rejected.mkdir(parents=True, exist_ok=True)
    src.replace(rejected / f"thread-{slug}.md")
    _log(paths, {"decision": "reject_thread", "slug": slug})
    return f"thread {slug}: rejected"


# --- leeches -------------------------------------------------------------------------------------


def decide_leech(paths: Paths, key: str, choice: str) -> str:
    """retire: the item is retired now. rewrite / split / prerequisite: a research job proposes."""
    file = paths.inbox / "leeches.json"
    leeches = records.load_json(file)
    leeches = leeches if isinstance(leeches, list) else []
    entry = next((lc for lc in leeches if lc.get("key") == key), None)
    if entry is None:
        raise DecisionError(f"no leech proposal for {key}")
    if choice == "retire":
        data = scheduler.load_schedule(paths)
        item = scheduler.find_item(data, key, str(entry.get("item_type", "concept")))
        if item is not None:
            item["state"] = "retired"
            scheduler.save_schedule(paths, data)
        leeches.remove(entry)
        file.write_text(json.dumps(leeches, indent=2) + "\n", encoding="utf-8")
        _log(paths, {"decision": "leech", "key": key, "choice": choice})
        return f"{key}: retired"
    if choice not in ("rewrite", "split", "prerequisite"):
        raise DecisionError(f"unknown leech choice '{choice}'")
    request(paths, "leech", key=key, choice=choice, item_type=entry.get("item_type", "concept"))
    leeches.remove(entry)
    file.write_text(json.dumps(leeches, indent=2) + "\n", encoding="utf-8")
    return f"{key}: {choice} requested"


# --- attempts: dispute, dismiss a flag, postpone --------------------------------------------------


def dispute(paths: Paths, attempt_id: str, note: str, marks: dict | None = None) -> str:
    """Disagree with a grade. `marks` is the user's own present/partial/absent per criterion
    (the form starts from the grader's marks, so every criterion is there). The attempt is
    flagged and keeps the user's marks; a copy with its criteria inline joins
    benchmark/transcripts/ as a hand-graded case for the grader-agreement figure; a re-grade is
    requested."""
    attempt = records.find_attempt(paths, attempt_id)
    if attempt is None:
        raise DecisionError(f"no attempt {attempt_id}")
    file, data = attemptfile.load(paths, attempt.rel)
    grading = data.get("grading")
    if not grading:
        raise DecisionError("the attempt has no grade to dispute")
    grading["disputed"] = True
    grading["dispute_note"] = note.strip() or "disputed from the app"
    changed = 0
    if marks:
        grader = {m.get("id"): m.get("mark") for m in grading.get("marks") or []}
        mine = {cid: m for cid, m in marks.items() if cid in grader}
        grading["dispute_marks"] = mine
        changed = sum(1 for cid, m in mine.items() if grader.get(cid) != m)
        _gold_case(paths, data, mine)
    attemptfile.save(paths, file, data)
    request(paths, "regrade", attempt=data.get("id"), note=grading["dispute_note"])
    _log(paths, {"decision": "dispute", "attempt": attempt_id, "changed": changed})
    detail = f"; you differ on {changed} mark(s)" if marks else ""
    return f"{attempt_id}: disputed{detail}; your marks joined the grader-agreement set"


def _gold_case(paths: Paths, attempt: dict, marks: dict) -> None:
    """benchmark/transcripts/{id}.json with the criteria inline, and {id}.user_marks.json."""
    from .grade import INLINE_MODES

    case = {k: v for k, v in attempt.items() if k not in ("grading", "scores", "feedback")}
    if attempt.get("mode") not in INLINE_MODES:
        concept = records.concept_index(records.list_concepts(paths)).get(str(attempt.get("slug")))
        if concept is not None:
            case["criteria"] = concept.criteria
            case["mode"] = "defend"  # graded on the inline criteria, never the live file
            case["original_mode"] = attempt.get("mode")
    folder = paths.root / "benchmark" / "transcripts"
    folder.mkdir(parents=True, exist_ok=True)
    stem = str(attempt.get("id"))
    (folder / f"{stem}.json").write_text(
        json.dumps(case, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (folder / f"{stem}.user_marks.json").write_text(
        json.dumps(marks, indent=2) + "\n", encoding="utf-8"
    )


def dismiss_flag(paths: Paths, attempt_id: str, number: int) -> str:
    attempt = records.find_attempt(paths, attempt_id)
    if attempt is None:
        raise DecisionError(f"no attempt {attempt_id}")
    file, data = attemptfile.load(paths, attempt.rel)
    flag = metrics.dismiss(data, number)
    metrics.metrics_for(paths, data)
    attemptfile.save(paths, file, data)
    _log(paths, {"decision": "dismiss_flag", "attempt": attempt_id, "flag": number})
    return f"dismissed {flag['kind']} '{flag['text']}'"


def postpone(paths: Paths, key: str | None, days: int, whole_day: bool) -> list[str]:
    lines = scheduler.postpone(paths, key, days, whole_day)
    _log(paths, {"decision": "postpone", "key": key, "days": days, "day": whole_day})
    return lines
