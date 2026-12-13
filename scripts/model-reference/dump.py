#!/usr/bin/env python3
"""Dump the depictio pydantic models behind the YAML keys to JSON, for render.py.

Runs where depictio is installed (a release image, or a venv): it imports the
models and records, per model, every field (name, readable type, default,
description) and the models it nests. The docs build never imports depictio;
it only reads the JSON this writes.

    python scripts/model-reference/dump.py -o docs/_model-reference/model-reference.json
    python scripts/model-reference/dump.py -o - > model-reference.json

Exits non-zero when the result looks wrong (too few models or fields), so a
release job never commits a broken reference.
"""

from __future__ import annotations

import argparse
import enum
import inspect
import json
import os
import re
import sys
import types
import typing
from pathlib import Path

SCHEMA = 1
# Floors for the sanity check. v1.24.14 has 49 viz configs and ~2300 fields in all.
MIN_MODELS = 60
MIN_FIELDS = 1200
MIN_VIZ_KINDS = 40


def _groups() -> dict[str, dict]:
    """The models to cover, by page group. ``base`` fields are listed once, not per model."""
    from depictio.models.components import lite
    from depictio.models.components.advanced_viz import configs
    from depictio.models.models import branding, report_layer

    # The union is the authority on which viz kinds are live: retired kinds
    # (ma, qq, enrichment...) still have a class but are rewritten on load.
    union = typing.get_args(configs._VizConfigUnion)[0]
    viz_models = list(typing.get_args(union))

    return {
        "advanced_viz": {
            "base": configs._BaseVizConfig,
            "models": viz_models,
        },
        "components": {
            "base": lite.BaseLiteComponent,
            "models": [
                lite.FigureLiteComponent,
                lite.CardLiteComponent,
                lite.InteractiveLiteComponent,
                lite.TableLiteComponent,
                lite.MapLiteComponent,
                lite.TextLiteComponent,
                lite.ImageLiteComponent,
                lite.JBrowseLiteComponent,
            ],
        },
        "report": {
            "base": None,
            "models": [report_layer.ReportSettings, report_layer.ReportTile],
        },
        "branding": {
            "base": None,
            "models": [branding.BrandTheme, branding.InstanceLook],
        },
    }


# --- Types -----------------------------------------------------------------


def _models_in(annotation, found: list[type]) -> None:
    """Every pydantic model class mentioned in an annotation, in order."""
    from pydantic import BaseModel

    if inspect.isclass(annotation) and issubclass(annotation, BaseModel):
        if annotation not in found:
            found.append(annotation)
        return
    for arg in typing.get_args(annotation):
        _models_in(arg, found)


def type_str(annotation) -> str:
    """A type as a reader writes it in YAML: choices listed, Optional unwrapped."""
    from pydantic import BaseModel

    origin = typing.get_origin(annotation)
    args = typing.get_args(annotation)
    if annotation is None or annotation is type(None):
        return "null"
    if origin is typing.Annotated:
        return type_str(args[0])
    if origin is typing.Literal:
        return " | ".join(str(a) if isinstance(a, str) else json.dumps(a) for a in args)
    if origin in (typing.Union, types.UnionType):
        parts = [type_str(a) for a in args if a is not type(None)]
        seen = list(dict.fromkeys(parts))
        return " | ".join(seen)
    if origin in (list, set, frozenset, tuple):
        inner = ", ".join(type_str(a) for a in args if a is not Ellipsis)
        name = "list" if origin is not tuple else "tuple"
        return f"{name}[{inner}]" if inner else name
    if origin is dict:
        return f"dict[{', '.join(type_str(a) for a in args)}]" if args else "dict"
    if inspect.isclass(annotation):
        if issubclass(annotation, enum.Enum):
            return " | ".join(str(m.value) for m in annotation)
        if issubclass(annotation, BaseModel):
            return annotation.__name__
        return {"str": "str", "int": "int", "float": "float", "bool": "bool"}.get(
            annotation.__name__, annotation.__name__
        )
    if annotation is typing.Any:
        return "any"
    return str(annotation).replace("typing.", "")


def default_of(info):
    """The default as JSON, or None (key omitted) when there is none worth showing."""
    if info.is_required():
        return None
    if info.default_factory is not None:
        try:
            value = info.default_factory()
        except Exception:  # noqa: BLE001 - a factory needing arguments has no shown default
            return None
    else:
        value = info.default
    if value is None or value is ...:
        return None
    return jsonable(value)


def jsonable(value):
    if isinstance(value, enum.Enum):
        return jsonable(value.value)
    if isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, (list, tuple, set, frozenset)):
        return [jsonable(v) for v in value]
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    dump = getattr(value, "model_dump", None)
    if callable(dump):
        return jsonable(dump(mode="json"))
    return str(value)


# --- Descriptions ----------------------------------------------------------

_SENTENCE_END = re.compile(r"[.!?:;]\s*$")


def _squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def source_comments(cls: type) -> dict[str, str]:
    """Field name -> the comment block above it or the comment at the end of its line.

    The report models carry no ``description=``; their authors wrote ``#``
    comments instead. A one-line comment without a closing period is a section
    header ("# PDF", "# Layout"), not the field's description.
    """
    try:
        lines = inspect.getsource(cls).splitlines()
    except (OSError, TypeError):
        return {}
    out: dict[str, str] = {}
    field_re = re.compile(r"^    ([A-Za-z_]\w*)\s*[:=]")
    for i, line in enumerate(lines):
        m = field_re.match(line)
        if not m:
            continue
        name = m.group(1)
        block: list[str] = []
        j = i - 1
        while j >= 0 and lines[j].strip().startswith("#"):
            block.insert(0, lines[j].strip().lstrip("#").strip())
            j -= 1
        text = _squash(" ".join(block))
        if len(block) == 1 and not _SENTENCE_END.search(text) and ";" not in text:
            text = ""  # a section header
        if not text:
            tail = re.search(r"\s#\s+(.+)$", line)
            if tail and "=" in line:
                text = _squash(tail.group(1))
        if text:
            out[name] = text
    return out


def clean_description(text: str | None) -> str:
    return _squash(text or "")


def summary_of(cls: type) -> str:
    return _squash((inspect.getdoc(cls) or "").split("\n\n")[0])


# --- Models ----------------------------------------------------------------


def field_sig(info) -> tuple:
    return (repr(info.annotation), repr(info.default), info.description)


def dump_model(cls: type, base: type | None, nested: list[type]) -> dict:
    comments = source_comments(cls)
    # A comment may sit on an ancestor's field the subclass inherits unchanged.
    for parent in cls.__mro__[1:]:
        if hasattr(parent, "model_fields") and parent is not base:
            for k, v in source_comments(parent).items():
                comments.setdefault(k, v)
    base_fields = base.model_fields if base is not None else {}
    fields = []
    for name, info in cls.model_fields.items():
        if name in base_fields and field_sig(base_fields[name]) == field_sig(info):
            continue
        refs: list[type] = []
        _models_in(info.annotation, refs)
        for ref in refs:
            if ref not in nested:
                nested.append(ref)
        entry = {
            "name": name,
            "type": type_str(info.annotation),
            "required": info.is_required(),
            "description": clean_description(info.description) or comments.get(name, ""),
        }
        default = default_of(info)
        if default is not None:
            entry["default"] = default
        if refs:
            entry["refs"] = [r.__name__ for r in refs]
        fields.append(entry)
    out = {"name": cls.__name__, "summary": summary_of(cls), "fields": fields}
    literal = cls.model_fields.get("viz_kind") or cls.model_fields.get("component_type")
    kind_field = "viz_kind" if "viz_kind" in cls.model_fields else "component_type"
    kind = cls.model_fields[kind_field].default if literal else None
    if isinstance(kind, str):
        out["kind"] = kind
    return out


def dump_group(spec: dict) -> dict:
    base = spec["base"]
    primary = spec["models"]
    nested: list[type] = []
    models = [dump_model(m, base, nested) for m in primary]
    done = set(primary) | ({base} if base else set())
    nested_models = []
    queue = [n for n in nested if n not in done]
    while queue:
        cls = queue.pop(0)
        if cls in done:
            continue
        done.add(cls)
        more: list[type] = []
        nested_models.append(dump_model(cls, None, more))
        queue.extend(m for m in more if m not in done)
    group = {"models": models, "nested": nested_models}
    if base is not None:
        group["base"] = dump_model(base, None, [])
    return group


def version_of_depictio() -> str:
    try:
        from depictio.version import get_version

        return get_version()
    except Exception:  # noqa: BLE001 - any failure falls back to the metadata
        from importlib.metadata import version

        return version("depictio")


def counts(data: dict) -> tuple[int, int]:
    models = fields = 0
    for g in data["groups"].values():
        every = [*g["models"], *g["nested"], *([g["base"]] if "base" in g else [])]
        models += len(every)
        fields += sum(len(m["fields"]) for m in every)
    return models, fields


def validate(data: dict) -> list[str]:
    errors = []
    models, fields = counts(data)
    if models < MIN_MODELS:
        errors.append(f"only {models} models (expected >= {MIN_MODELS})")
    if fields < MIN_FIELDS:
        errors.append(f"only {fields} fields (expected >= {MIN_FIELDS})")
    kinds = [m.get("kind") for m in data["groups"]["advanced_viz"]["models"]]
    if len([k for k in kinds if k]) < MIN_VIZ_KINDS:
        errors.append(f"only {len(kinds)} viz kinds (expected >= {MIN_VIZ_KINDS})")
    for needed in ("volcano", "genome_view", "ideogram"):
        if needed not in kinds:
            errors.append(f"missing viz kind: {needed}")
    for group, names in {
        "components": ("FigureLiteComponent", "JBrowseLiteComponent"),
        "report": ("ReportSettings", "ReportTile"),
        "branding": ("BrandTheme",),
    }.items():
        have = {m["name"] for m in data["groups"][group]["models"]}
        for n in names:
            if n not in have:
                errors.append(f"missing model: {n}")
    if not re.match(r"^\d+\.\d+\.\d+", data["version"]):
        errors.append(f"unexpected version {data['version']!r}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "-o",
        "--out",
        default="docs/_model-reference/model-reference.json",
        help="file, or - for stdout",
    )
    parser.add_argument("--version", help="override the recorded depictio version")
    args = parser.parse_args()

    # Quiet imports, and no telemetry from a docs job.
    os.environ.setdefault("DEPICTIO_TELEMETRY_ENABLED", "false")
    data = {
        "schema": SCHEMA,
        "version": (args.version or version_of_depictio()).lstrip("v"),
        "groups": {name: dump_group(spec) for name, spec in _groups().items()},
    }
    errors = validate(data)
    if errors:
        for e in errors:
            print(f"dump.py: {e}", file=sys.stderr)
        return 1

    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    if args.out == "-":
        sys.stdout.write(text)
    else:
        Path(args.out).write_text(text, encoding="utf-8")
    models, fields = counts(data)
    print(f"dump.py: depictio {data['version']}, {models} models, {fields} fields", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
