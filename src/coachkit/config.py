"""Load and check config/models.yaml and config/coach.yaml.

`check_config` is the startup check from the brief: it lists every role, its provider and
whether the provider's key variable is set (yes/no, never the value), refuses a grader that
runs on the same model family as the tutor or prober, and checks that config/coach.yaml has
the settings the scripts depend on.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import yaml
from dotenv import load_dotenv

from .paths import Paths

GRADER_PLACEHOLDER = "FILL_IN_EXACT_MODEL_ID"

# Settings the core scripts read; a missing one is a config problem, not a runtime surprise.
COACH_REQUIRED: tuple[tuple[str, type | tuple[type, ...]], ...] = (
    ("session.minutes", (int, float)),
    ("session.one_item_minutes", (int, float)),
    ("session.assessment_minutes", (int, float)),
    ("session.probes_default", int),
    ("session.spoken_feedback_items", int),
    ("scheduler.desired_retention", float),
    ("scheduler.retention_floor", float),
    ("scheduler.retained_after_days", int),
    ("scheduler.leech_consecutive_failures", int),
    ("scheduler.prerequisite_credit_fraction", float),
    ("scheduler.rating_thresholds.again_below", float),
    ("scheduler.rating_thresholds.hard_below", float),
    ("scheduler.rating_thresholds.good_below", float),
    ("grading.rubric_version", int),
    ("grading.consensus_min_agreement", float),
    ("speech_metrics.filler_words", list),
    ("speech_metrics.hedge_phrases", list),
    ("speech_metrics.long_pause_seconds", (int, float)),
)


@dataclass
class RoleStatus:
    role: str
    provider: str
    model: str
    family: str
    key_env: str | None
    key_set: bool | None  # None when no key is needed


def load_models(paths: Paths) -> dict:
    with open(paths.config_models, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_coach(paths: Paths) -> dict:
    with open(paths.config_coach, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def setting(cfg: dict, dotted: str, default: Any = None) -> Any:
    """setting(cfg, "scheduler.rating_thresholds.again_below") -> 0.45"""
    node: Any = cfg
    for part in dotted.split("."):
        if not isinstance(node, dict) or part not in node:
            return default
        node = node[part]
    return node


def _family(provider_name: str, provider: dict, role: dict) -> str:
    if role.get("family"):
        return str(role["family"])
    if provider.get("family"):
        return str(provider["family"])
    # openai-compatible gateways: the vendor prefix of the model id ("google/gemini-..." -> google)
    model = str(role.get("model", ""))
    if "/" in model:
        return model.split("/", 1)[0].lower()
    return provider_name


def role_statuses(paths: Paths) -> list[RoleStatus]:
    load_dotenv(paths.dotenv)
    cfg = load_models(paths)
    providers = cfg.get("providers") or {}
    out: list[RoleStatus] = []
    for role_name, role in (cfg.get("roles") or {}).items():
        role = role or {}
        pname = role.get("provider")
        provider = providers.get(pname)
        if provider is None:
            raise SystemExit(
                f"coach check-config: role {role_name!r} names unknown provider {pname!r}"
            )
        key_env = provider.get("api_key_env")
        key_set: bool | None
        if provider.get("type") in ("runner", "claude-cli") or key_env in (None, "", "null"):
            key_set = None
        else:
            key_set = bool(os.environ.get(key_env))
        out.append(
            RoleStatus(
                role=role_name,
                provider=str(pname),
                model=str(role.get("model", "")),
                family=_family(str(pname), provider, role),
                key_env=key_env if key_set is not None else None,
                key_set=key_set,
            )
        )
    return out


def check_coach_settings(paths: Paths) -> list[str]:
    """Problems with config/coach.yaml: missing or mistyped settings, out-of-range values."""
    problems: list[str] = []
    try:
        cfg = load_coach(paths)
    except (OSError, yaml.YAMLError) as e:
        return [f"config/coach.yaml cannot be read: {e}"]
    missing = object()
    for dotted, types in COACH_REQUIRED:
        value = setting(cfg, dotted, missing)
        if value is missing:
            problems.append(f"config/coach.yaml: {dotted} is missing")
        elif isinstance(value, bool) or not isinstance(value, types):
            problems.append(
                f"config/coach.yaml: {dotted} has the wrong type ({type(value).__name__})"
            )
    retention = setting(cfg, "scheduler.desired_retention")
    floor = setting(cfg, "scheduler.retention_floor")
    if (
        isinstance(retention, float)
        and isinstance(floor, float)
        and not (floor <= retention <= 0.99)
    ):
        problems.append(
            f"config/coach.yaml: scheduler.desired_retention {retention} must be between "
            f"retention_floor {floor} and 0.99"
        )
    thresholds = setting(cfg, "scheduler.rating_thresholds") or {}
    try:
        a, h, g = thresholds["again_below"], thresholds["hard_below"], thresholds["good_below"]
        if not (0 < a < h < g <= 1):
            problems.append(
                "config/coach.yaml: rating_thresholds must satisfy "
                "0 < again_below < hard_below < good_below <= 1"
            )
    except (KeyError, TypeError):
        pass
    minutes = setting(cfg, "session.minutes")
    if isinstance(minutes, (int, float)) and not isinstance(minutes, bool) and minutes <= 0:
        problems.append("config/coach.yaml: session.minutes must be positive")
    return problems


def coach_settings_summary(paths: Paths) -> list[str]:
    try:
        cfg = load_coach(paths)
    except (OSError, yaml.YAMLError):
        return ["coach.yaml: unreadable"]
    samples = setting(load_models(paths), "roles.grader.samples", "?")

    def s(key: str):
        return setting(cfg, key, "?")

    return [
        f"session: {s('session.minutes')} min cap, {s('session.one_item_minutes')} min for /one, "
        f"{s('session.probes_default')} probes, "
        f"{s('session.spoken_feedback_items')} spoken feedback items",
        f"scheduler: desired retention {s('scheduler.desired_retention')} "
        f"(floor {s('scheduler.retention_floor')}), leech after "
        f"{s('scheduler.leech_consecutive_failures')} failures, "
        f"retained after {s('scheduler.retained_after_days')} days",
        f"grading: rubric v{s('grading.rubric_version')}, {samples} grader samples, "
        f"consensus >= {s('grading.consensus_min_agreement')}",
    ]


def check_config(paths: Paths) -> tuple[list[RoleStatus], list[str]]:
    """Return (statuses, problems). An empty problems list means the config is usable.
    A missing or unreadable config file is reported as a problem, never raised."""
    try:
        statuses = role_statuses(paths)
    except FileNotFoundError as e:
        return [], [f"config file is missing: {e.filename}"]
    except (yaml.YAMLError, AttributeError, TypeError) as e:
        return [], [f"config/models.yaml cannot be read: {e}"]
    except SystemExit as e:
        return [], [str(e)]
    by_role = {s.role: s for s in statuses}
    problems: list[str] = []

    for required in ("tutor", "prober", "grader"):
        if required not in by_role:
            problems.append(f"role {required!r} is missing from config/models.yaml")

    grader = by_role.get("grader")
    for other_name in ("tutor", "prober"):
        other = by_role.get(other_name)
        if grader and other and grader.family == other.family:
            problems.append(
                f"grader runs on the {other_name}'s model family ({grader.family}); "
                "the brief requires a different family, "
                "because a model does not catch its own flattery"
            )
            break
    if grader and grader.model in ("", GRADER_PLACEHOLDER, "None"):
        problems.append(
            "grader model id is not filled in (config/models.yaml -> roles.grader.model)"
        )
    for s in statuses:
        if s.key_set is False:
            problems.append(
                f"role {s.role!r}: environment variable {s.key_env} is not set (see .env.example)"
            )
    problems += check_coach_settings(paths)
    return statuses, problems
