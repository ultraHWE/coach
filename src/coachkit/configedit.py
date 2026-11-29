"""Edit the user's config files from the app without losing their comments.

`config/coach.yaml` and `config/models.yaml` are written by hand and commented; a YAML round trip
would drop every comment. These helpers change one value (or one role) in place, by line, keep
everything else byte for byte, check the result parses, and refuse otherwise.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml


class ConfigEditError(Exception):
    pass


def _scalar(value) -> str:
    if isinstance(value, list | tuple):
        return "[" + ", ".join(_scalar(v) for v in value) + "]"
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, int | float):
        return str(value)
    text = str(value)
    if re.fullmatch(r"[A-Za-z0-9_./-]+", text) and text.lower() not in ("true", "false", "null"):
        return text
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def set_value(path: Path, dotted: str, value) -> None:
    """Set `a.b.c: value` in a block-style YAML file, keeping the line's comment. The key path
    must exist, or its parent must (then the key is added under it)."""
    lines = path.read_text(encoding="utf-8").split("\n")
    keys = dotted.split(".")
    start, end, indent = 0, len(lines), -1
    for depth, key in enumerate(keys):
        found = None
        for i in range(start, end):
            line = lines[i]
            stripped = line.lstrip(" ")
            if not stripped or stripped.startswith("#"):
                continue
            ind = len(line) - len(stripped)
            if ind <= indent:
                end = i
                break
            if re.match(rf"{re.escape(key)}\s*:", stripped) and ind == (
                0 if indent < 0 else _child_indent(lines, start, end, indent)
            ):
                found = (i, ind)
                break
        if found is None:
            if depth == len(keys) - 1 and indent >= 0:
                child = _child_indent(lines, start, end, indent)
                lines.insert(end, " " * child + f"{key}: {_scalar(value)}")
                _write_checked(path, lines)
                return
            raise ConfigEditError(f"{dotted}: no '{key}' in {path.name}")
        i, ind = found
        if depth == len(keys) - 1:
            m = re.match(r"^(\s*[^:#]+:\s*)([^#]*?)(\s*(#.*)?)$", lines[i])
            if not m:
                raise ConfigEditError(f"{dotted}: cannot edit line {i + 1} of {path.name}")
            comment = m.group(3) or ""
            lines[i] = m.group(1) + _scalar(value) + (comment if comment.strip() else "")
            _write_checked(path, lines)
            return
        start, indent = i + 1, ind
        end = len(lines)


def _child_indent(lines: list[str], start: int, end: int, parent: int) -> int:
    for i in range(start, end):
        stripped = lines[i].lstrip(" ")
        if stripped and not stripped.startswith("#"):
            ind = len(lines[i]) - len(stripped)
            if ind > parent:
                return ind
            break
    return parent + 2


def set_role(path: Path, role: str, fields: dict) -> None:
    """Replace one role under `roles:` in models.yaml with a one-line mapping. Comment lines that
    stood above the role stay; comment lines inside a block-style role go with it."""
    lines = path.read_text(encoding="utf-8").split("\n")
    try:
        roles_at = next(i for i, ln in enumerate(lines) if re.match(r"^roles\s*:", ln))
    except StopIteration as e:
        raise ConfigEditError(f"no roles: section in {path.name}") from e
    begin = None
    for i in range(roles_at + 1, len(lines)):
        if re.match(rf"^  {re.escape(role)}\s*:", lines[i]):
            begin = i
            break
        if lines[i] and not lines[i].startswith(" ") and not lines[i].startswith("#"):
            break
    flow = (
        "{ "
        + ", ".join(f"{k}: {_scalar(v)}" for k, v in fields.items() if v not in (None, ""))
        + " }"
    )
    new_line = f"  {role}: {flow}"
    if begin is None:
        insert_at = roles_at + 1
        while insert_at < len(lines) and (
            lines[insert_at].startswith(" ") or lines[insert_at].startswith("#")
        ):
            insert_at += 1
        lines.insert(insert_at, new_line)
    else:
        end = begin + 1
        while end < len(lines) and (
            lines[end].startswith("    ")
            or (lines[end].strip().startswith("#") and lines[end].startswith("    "))
        ):
            end += 1
        lines[begin:end] = [new_line]
    _write_checked(path, lines)


def _write_checked(path: Path, lines: list[str]) -> None:
    text = "\n".join(lines)
    try:
        yaml.safe_load(text)
    except yaml.YAMLError as e:
        raise ConfigEditError(f"the edit would break {path.name}: {e}") from e
    path.write_text(text, encoding="utf-8")
