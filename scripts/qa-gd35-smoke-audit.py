#!/usr/bin/env python3
"""Audit one real Stage 3.5 preview already rendered through POST /api/previews."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import statistics
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from engine.cli import read_rows, verify_video  # noqa: E402
from engine.speech import script_for_row  # noqa: E402
from webapp.main import _prepare_rows  # noqa: E402
from webapp.video_library import load_video_library  # noqa: E402


def ass_seconds(value: str) -> float:
    hours, minutes, rest = value.split(":")
    seconds, centiseconds = rest.split(".")
    return int(hours) * 3600 + int(minutes) * 60 + int(seconds) + int(centiseconds) / 100


def read_ass_events(path: Path) -> list[dict[str, Any]]:
    events = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("Dialogue:"):
            continue
        parts = line[len("Dialogue:"):].strip().split(",", 9)
        if len(parts) != 10:
            raise ValueError(f"Dòng ASS không hợp lệ: {line[:180]}")
        events.append({"start": ass_seconds(parts[1]), "end": ass_seconds(parts[2]), "text": parts[9]})
    return events


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preview_id", help="preview_id trả về từ POST /api/previews")
    parser.add_argument("--data-root", type=Path, default=Path("/tmp/gd35qa-webdata"))
    parser.add_argument("--csv", type=Path, default=ROOT / "reports/gd35-integration/smoke-input.csv")
    parser.add_argument("--browser-report", type=Path, default=ROOT / "reports/gd35-integration/ui-evidence/browser-observations.json")
    parser.add_argument("--render-seconds", type=float, default=32.685682,
                        help="wall time do curl -w ghi nhận cho request preview")
    args = parser.parse_args()

    preview_root = args.data_root / "previews" / args.preview_id
    videos = list(preview_root.rglob("*.mp4"))
    if len(videos) != 1:
        raise RuntimeError(f"Cần đúng một MP4 preview trong {preview_root}, thấy {len(videos)}")
    video = videos[0]
    ass = video.with_suffix(".karaoke.ass")
    sidecar_path = video.with_suffix(".word-timings.json")
    if not ass.is_file() or not sidecar_path.is_file():
        raise FileNotFoundError("Thiếu ASS hoặc JSON timing cạnh preview MP4.")

    measurement = verify_video(video)
    sidecar = json.loads(sidecar_path.read_text(encoding="utf-8"))
    whisper_words = sidecar.get("whisper_word_timings") or []
    subtitle_words = sidecar.get("subtitle_words") or []
    events = read_ass_events(ass)
    if sidecar.get("timing_method") != "whisper.cpp":
        raise AssertionError(f"Timing không phải whisper.cpp: {sidecar.get('timing_method')}")
    if not whisper_words or len(whisper_words) != len(subtitle_words) or len(whisper_words) != len(events):
        raise AssertionError(f"Số từ/cue không khớp: {len(whisper_words)}/{len(subtitle_words)}/{len(events)}")

    errors_ms: list[float] = []
    for index, (word, cue, event) in enumerate(zip(whisper_words, subtitle_words, events), 1):
        if str(cue.get("word")) != str(word.get("text")):
            raise AssertionError(f"Từ cue {index} không khớp transcript Whisper.")
        if abs(float(cue["ass_start"]) - event["start"]) > 1e-8 or abs(float(cue["ass_end"]) - event["end"]) > 1e-8:
            raise AssertionError(f"Sidecar ASS không khớp file ASS thực ở cue {index}.")
        if str(word["text"]) not in event["text"]:
            raise AssertionError(f"Không thấy từ Whisper trong Dialogue ASS cue {index}.")
        errors_ms.extend([
            abs(event["start"] - float(word["start"])) * 1000,
            abs(event["end"] - float(word["end"])) * 1000,
        ])

    rows = read_rows(args.csv)
    if len(rows) != 1 or not rows[0].get("loi_thoai", "").strip():
        raise AssertionError("Smoke input phải có đúng một hàng và cột loi_thoai.")
    settings = {"hook_mode": "curiosity", "hook_text": ""}
    prepared = _prepare_rows(rows, settings)
    narration_config = {"text_column": "loi_thoai", "include_title": True,
                        "include_description": True, "include_price": False}
    expected_script = script_for_row(prepared[0], narration_config)
    tts_text = str(sidecar.get("tts_text", ""))
    if tts_text != expected_script:
        raise AssertionError("Văn bản TTS không trùng script được dựng từ CSV và hook cấu hình.")
    if not tts_text.endswith(rows[0]["loi_thoai"].strip()):
        raise AssertionError("Không tìm thấy nguyên lời thoại cột loi_thoai ở cuối TTS.")

    browser = json.loads(args.browser_report.read_text(encoding="utf-8"))
    library = load_video_library()
    prompt_id = browser["library"]["selected_prompt_id"]
    prompt = next(item for item in library["prompts"] if item["id"] == prompt_id)
    prompt_hash = browser["library"].get("selected_prompt_editor_sha256", "")
    if not prompt_hash or len(prompt_hash) != 64 or not browser["library"]["insert_preserves_exact_text_and_newlines"]["equal"]:
        raise AssertionError("Không có bằng chứng hash prompt đã chèn nguyên vẹn trong editor.")
    sentinel = "Viết kịch bản video dọc"
    prompt_absent_from_voiceover = sentinel not in tts_text and prompt["content"] not in tts_text
    if not prompt_absent_from_voiceover:
        raise AssertionError("Nội dung prompt xuất hiện trong TTS; luồng editor/voiceover bị trộn.")

    if measurement["stream_count"] != 2 or measurement["video_codec"] != "h264" or measurement["audio_codec"] != "aac":
        raise AssertionError(f"Stream/codec không đạt: {measurement}")
    if (measurement["width"], measurement["height"]) != (1080, 1920):
        raise AssertionError(f"Kích thước không đạt: {measurement}")
    if not -16 <= float(measurement["integrated_lufs"]) <= -14:
        raise AssertionError(f"Loudness ngoài [-16,-14]: {measurement['integrated_lufs']}")

    raw_probe = subprocess.run([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)
    ], check=True, capture_output=True, text=True)
    evidence_dir = ROOT / "reports/gd35-integration"
    media_dir = evidence_dir / "smoke-media"
    media_dir.mkdir(parents=True, exist_ok=True)
    stored: dict[str, str] = {}
    for source in (video, ass, sidecar_path):
        target = media_dir / source.name
        shutil.copy2(source, target)
        stored[source.suffix + ("-ass" if source == ass else "-timings" if source == sidecar_path else "-video")] = str(target.relative_to(ROOT))
    (evidence_dir / "smoke-ffprobe.json").write_text(raw_probe.stdout, encoding="utf-8")

    alignment = sidecar.get("alignment", {})
    report = {
        "status": "PASS",
        "preview_id": args.preview_id,
        "render_route": "POST /api/previews (real FastAPI/Uvicorn app)",
        "render_wall_seconds": round(args.render_seconds, 3),
        "preview_duration_seconds": measurement["duration_seconds"],
        "profile": {"width": measurement["width"], "height": measurement["height"],
                    "video_codec": measurement["video_codec"], "audio_codec": measurement["audio_codec"],
                    "stream_count": measurement["stream_count"], "audio_sample_rate": measurement["audio_rate"],
                    "audio_channels": measurement["audio_channels"]},
        "ffprobe_loudness": measurement,
        "whisper": {"provider": alignment.get("provider"), "version": alignment.get("version"),
                    "model": alignment.get("model"), "model_sha1": alignment.get("model_sha1"),
                    "language": alignment.get("language"), "audio_seconds": alignment.get("audio_seconds"),
                    "word_count": len(whisper_words), "ass_event_count": len(events),
                    "mean_absolute_boundary_drift_ms": round(statistics.fmean(errors_ms), 3),
                    "max_absolute_boundary_drift_ms": round(max(errors_ms), 3),
                    "definition": "Trị tuyệt đối start/end giữa Dialogue ASS parse trực tiếp (centisecond) và whisper_word_timings JSON thực."},
        "voiceover_source": {"csv": str(args.csv.relative_to(ROOT)), "column": "loi_thoai",
                             "csv_dialogue": rows[0]["loi_thoai"], "tts_text": tts_text,
                             "tts_matches_script_from_csv": tts_text == expected_script,
                             "csv_dialogue_is_tts_suffix": True,
                             "selected_prompt_id": prompt_id,
                             "selected_prompt_editor_sha256": prompt_hash,
                             "prompt_sentinel_absent_from_tts": sentinel not in tts_text,
                             "entire_prompt_absent_from_tts": prompt["content"] not in tts_text,
                             "prompt_is_not_voiceover": prompt_absent_from_voiceover},
        "review_gate": "Preview chưa được approve và chưa tạo batch job; người dùng vẫn phải phát/xem và duyệt preview.",
        "media_evidence": stored,
    }
    out = evidence_dir / "smoke-audit.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "preview_id": args.preview_id,
                      "render_wall_seconds": report["render_wall_seconds"],
                      "profile": report["profile"], "lufs_i": measurement["integrated_lufs"],
                      "whisper_words": len(whisper_words),
                      "mean_drift_ms": report["whisper"]["mean_absolute_boundary_drift_ms"],
                      "max_drift_ms": report["whisper"]["max_absolute_boundary_drift_ms"],
                      "prompt_id": prompt_id, "prompt_editor_sha256": prompt_hash,
                      "tts_matches_csv": report["voiceover_source"]["tts_matches_script_from_csv"],
                      "prompt_absent_from_tts": prompt_absent_from_voiceover,
                      "report": str(out)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
