"""Load and validate the bundled Vietnamese video prompt library (GĐ3.5)."""
from __future__ import annotations

import json
import re
import unicodedata
from functools import lru_cache
from pathlib import Path
from typing import Any

LIBRARY_ROOT = Path(__file__).resolve().parents[1] / "knowledge" / "video-library" / "v1"
ACCEPTED_ITEM_STATUSES = {"PASS", "REVISED"}


def _slug(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-") or "item"


def _norm(value: Any) -> str:
    return unicodedata.normalize("NFKC", str(value)).strip().casefold()


def _jsonable(value: Any) -> Any:
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if isinstance(value, list):
        return [_jsonable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    return str(value)


def _variable_fields(text: str, declared: Any, examples: Any) -> list[dict[str, Any]]:
    """Expose only real placeholders in the prompt, matched to their examples.

    Some source records use bracket placeholders while declaring a combined
    variable label. Deriving controls from tokens in the actual text prevents
    fake fields and still maps all provided example values.
    """
    examples = examples if isinstance(examples, dict) else {}
    by_normalized = {_norm(key): (str(key), value) for key, value in examples.items()}
    declared_names: set[str] = set()
    if isinstance(declared, list):
        for item in declared:
            if isinstance(item, str):
                declared_names.add(_norm(item.strip().strip("{}[] ")))
            elif isinstance(item, dict) and item.get("name"):
                declared_names.add(_norm(item["name"]))

    fields: list[dict[str, Any]] = []
    seen: set[str] = set()
    for match in re.finditer(r"\{\{\s*([^{}]+?)\s*\}\}|\[([^\[\]]+)\]", text):
        token = match.group(0)
        label = (match.group(1) or match.group(2) or "").strip()
        normalized = _norm(label)
        if not normalized or normalized in seen:
            continue
        matched = by_normalized.get(normalized)
        # For declared variables that use {{name}} but whose example keys omit
        # braces, direct normalized matching above is exact. Bracketed editorial
        # markers such as [CẦN CHỐT] are intentionally excluded unless supplied.
        if matched is None and normalized not in declared_names:
            continue
        key, sample = matched if matched else (label, None)
        seen.add(normalized)
        fields.append({
            "token": token,
            "key": key,
            "label": label,
            "example": _jsonable(sample),
            "has_example": matched is not None,
        })
    return fields


def _accepted(group: dict[str, Any]) -> bool:
    status = group.get("acceptance", {})
    return status.get("qa_completed") is True and status.get("qa_status") == "PASS"


def load_video_library(root: Path | str = LIBRARY_ROOT) -> dict[str, Any]:
    root = Path(root)
    report_path = root / "QA-REPORT.json"
    source_path = root / "sources.json"
    if not report_path.is_file() or not source_path.is_file():
        raise FileNotFoundError(f"Thiếu manifest/QA thư viện tại {root}")
    report = json.loads(report_path.read_text(encoding="utf-8"))
    source_manifest = json.loads(source_path.read_text(encoding="utf-8"))
    groups: list[dict[str, Any]] = []
    prompts: list[dict[str, Any]] = []
    skills: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for path in sorted((root / "JSON").glob("*.json")):
        source_group = json.loads(path.read_text(encoding="utf-8"))
        if not _accepted(source_group):
            continue
        group_id = str(source_group.get("group_id") or path.stem)
        group_name = str(source_group.get("group_name") or group_id)
        group_details = {key: _jsonable(value) for key, value in source_group.items()
                         if key not in {"prompts", "skills", "sources", "acceptance", "research_note"}}
        group_details["reference_image_url"] = None
        reference_path = group_details.get("reference_image_path")
        if reference_path:
            safe_relative = Path(str(reference_path))
            if safe_relative.is_absolute() or ".." in safe_relative.parts:
                raise ValueError(f"Đường dẫn ảnh tham chiếu không an toàn: {reference_path}")
            if not (root / safe_relative).is_file():
                raise FileNotFoundError(f"Thiếu ảnh tham chiếu: {reference_path}")
            group_details["reference_image_url"] = "/video-library/assets/" + safe_relative.name

        prompt_count = skill_count = 0
        for kind, collection, destination in (
            ("prompt", source_group.get("prompts", []), prompts),
            ("skill", source_group.get("skills", []), skills),
        ):
            for index, item in enumerate(collection, 1):
                status = str(item.get("acceptance_status", "")).upper()
                if status not in ACCEPTED_ITEM_STATUSES:
                    continue
                name = str(item.get("name") or f"{kind.title()} {index}")
                item_id = f"{group_id}-{kind}-{_slug(name)}"
                if item_id in seen_ids:
                    raise ValueError(f"ID thư viện bị trùng: {item_id}")
                seen_ids.add(item_id)
                content = str(item.get("full_prompt") or item.get("content") or "")
                example_input = _jsonable(item.get("example_input") or item.get("worked_example") or {})
                record = {
                    "id": item_id,
                    "kind": kind,
                    "group_id": group_id,
                    "group_name": group_name,
                    "name": name,
                    "industry": str(item.get("industry") or item.get("category") or ""),
                    "purpose": str(item.get("purpose") or ""),
                    "platform": str(item.get("platform") or ""),
                    "content": content,
                    "variables": _variable_fields(content, item.get("variables"), example_input),
                    "declared_variables": _jsonable(item.get("variables") or []),
                    "example_input": example_input,
                    "example_output": _jsonable(item.get("example_output") or item.get("worked_example") or ""),
                    "checklist": _jsonable(item.get("checklist") or []),
                    "render_notes": _jsonable(item.get("render_notes") or []),
                    "reference_image_note": str(item.get("reference_image_note") or ""),
                    "use_class": str(item.get("use_class") or "tự viết mới theo ý tưởng"),
                    "acceptance_status": status,
                    "qa_status": source_group["acceptance"]["qa_status"],
                }
                destination.append(record)
                if kind == "prompt":
                    prompt_count += 1
                else:
                    skill_count += 1
        groups.append({
            "id": group_id,
            "name": group_name,
            "prompt_count": prompt_count,
            "skill_count": skill_count,
            "qa_status": source_group["acceptance"]["qa_status"],
            "details": group_details,
        })

    counts = {
        "groups": len(groups),
        "prompts": len(prompts),
        "skills": len(skills),
        "source_occurrences": int(source_manifest.get("source_occurrences", 0)),
        "unique_sources": int(source_manifest.get("unique_sources", 0)),
    }
    expected = {
        "groups": int(report.get("qa_groups", 0)),
        "prompts": int(report.get("prompt_count", 0)),
        "skills": int(report.get("skill_checklist_count", 0)),
        "source_occurrences": int(report.get("source_occurrences", 0)),
        "unique_sources": int(report.get("unique_sources", 0)),
    }
    if counts != expected:
        raise ValueError(f"Tổng thư viện không khớp QA report: {counts} != {expected}")
    return {
        "schema_version": "1.0.0",
        "qa_status": "PASS",
        "counts": counts,
        "groups": groups,
        "prompts": prompts,
        "skills": skills,
        "character": next((g["details"] for g in groups if g["id"] == "character"), {}),
        "lipsync": next((g["details"] for g in groups if g["id"] == "lipsync"), {}),
        "sources": source_manifest.get("sources", []),
    }


@lru_cache(maxsize=1)
def get_video_library() -> dict[str, Any]:
    return load_video_library()
