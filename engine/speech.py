"""Local Vietnamese narration synthesis using VieNeu-TTS (optional dependency)."""
from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Any, Callable


def script_for_row(row: dict[str, str], cfg: dict[str, Any]) -> str:
    """Use an explicit CSV narration column, otherwise compose the chosen product fields."""
    hook = str(row.get("_hook_text", "")).strip().rstrip(".。!?… ")
    explicit = str(row.get(str(cfg.get("text_column", "loi_thoai")), "")).strip()
    if explicit:
        return f"{hook}. {explicit}" if hook else explicit
    fields: list[str] = []
    if cfg.get("include_title", True):
        fields.append(str(row.get("tieu_de", "")).strip())
    if cfg.get("include_description", True):
        fields.append(str(row.get("mo_ta", "")).strip())
    if cfg.get("include_price", False):
        price = str(row.get("gia", "")).strip()
        if price:
            fields.append(f"Giá {price}")
    if hook:
        fields.insert(0, hook)
    return ". ".join(part.rstrip(".。!? ") for part in fields if part).strip()


class LocalNarrator:
    """One long-lived VieNeu instance; instantiate in the parent before render workers."""

    def __init__(self, provider: str = "vieneu", voice: str = "Minh Quân", mode: str = "v3turbo"):
        if provider != "vieneu":
            raise ValueError(f"TTS provider chưa hỗ trợ: {provider}; hiện hỗ trợ vieneu.")
        try:
            from vieneu import Vieneu
        except ImportError as exc:
            raise RuntimeError(
                "Thiếu VieNeu-TTS. Cài bằng: pip install -r requirements-tts.txt"
            ) from exc
        self.voice = voice
        self.mode = mode
        self.engine = Vieneu(mode=mode) if mode != "v3turbo" else Vieneu()

    def synthesize(self, text: str, output: Path) -> dict[str, Any]:
        if not text.strip():
            raise ValueError("Không có nội dung để lồng tiếng.")
        started = time.perf_counter()
        audio = self.engine.infer(text, voice=self.voice)
        self.engine.save(audio, str(output))
        elapsed = time.perf_counter() - started
        sample_rate = int(getattr(self.engine, "sample_rate", 48000))
        duration = len(audio) / sample_rate
        return {"path": str(output), "text": text, "voice": self.voice,
                "provider": "VieNeu-TTS", "mode": self.mode,
                "sample_rate": sample_rate, "duration_seconds": round(duration, 4),
                "synthesis_seconds": round(elapsed, 3),
                "real_time_factor": round(elapsed / duration, 4) if duration else None}


def synthesize_batch(rows: list[dict[str, str]], config: dict[str, Any], directory: Path,
                     progress_callback: Callable[[dict[str, Any]], None] | None = None) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Generate each row serially using one model instance; FFmpeg rendering stays parallel."""
    settings = config.get("narration", {})
    narrator = LocalNarrator(str(settings.get("provider", "vieneu")),
                             str(settings.get("voice", "Minh Quân")),
                             str(settings.get("mode", "v3turbo")))
    directory.mkdir(parents=True, exist_ok=True)
    result: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    manifest: list[dict[str, Any]] = []
    for position, row in enumerate(rows, 1):
        index = str(row.get("_index", "0"))
        text = script_for_row(row, settings)
        target = directory / f"voice-{int(index):04d}.wav"
        try:
            item = narrator.synthesize(text, target)
            item["index"] = int(index)
            result[index] = item
            manifest.append(item)
            print(f"TTS [{index}] {item['duration_seconds']:.2f}s | {text}", flush=True)
        except Exception as exc:
            message = f"{index}:{row.get('tieu_de', '')}: TTS lỗi: {exc}"
            errors.append(message)
            print(f"LỖI {message}", flush=True)
        if progress_callback:
            try:
                progress_callback({"stage": "tts", "index": int(index), "current": position,
                                   "total": len(rows), "status": "done" if index in result else "failed",
                                   "message": f"Đã xử lý giọng đọc {position}/{len(rows)}"})
            except Exception:
                pass
    (directory / "narration-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return result, errors


def wav_duration(path: Path) -> float:
    """Use ffprobe so the actual saved WAV duration, not model metadata, drives captions."""
    import subprocess
    proc = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                           "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
                          capture_output=True, text=True, check=True)
    return float(proc.stdout.strip())


def _ass_time(seconds: float) -> str:
    centiseconds = max(0, round(seconds * 100))
    hours, remainder = divmod(centiseconds, 360000)
    minutes, remainder = divmod(remainder, 6000)
    whole_seconds, cs = divmod(remainder, 100)
    return f"{hours}:{minutes:02d}:{whole_seconds:02d}.{cs:02d}"


def _ass_color(value: str, fallback: str) -> str:
    value = value.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{6}", value):
        value = fallback.lstrip("#")
    red, green, blue = value[0:2], value[2:4], value[4:6]
    return f"&H00{blue}{green}{red}&"


def write_karaoke_ass(text: str, duration: float, path: Path, *, font_name: str = "Roboto",
                      font_size: int = 54, margin_v: int = 150, offset: float = 0.0,
                      playres_x: int = 1080, playres_y: int = 1920,
                      word_timings: list[dict[str, Any]] | None = None,
                      highlight_hex: str = "#FFD54F", primary_hex: str = "#FFFFFF",
                      outline_hex: str = "#111111", outline_width: int = 3) -> list[dict[str, Any]]:
    """Write karaoke captions; Whisper timestamps are used verbatim when supplied.

    The legacy text-weight timing remains only for older Stage 2 CLI configurations.
    Stage 3 sets timing_provider=whisper.cpp and fails closed if no recognition timings exist.
    """
    if duration <= 0:
        raise ValueError("Không tạo được karaoke subtitle từ audio rỗng.")
    timings = word_timings or []
    method = str(timings[0].get("method", "whisper.cpp")) if timings else "weighted_text_estimate"
    if not timings:
        words = re.findall(r"\S+", text.strip())
        if not words:
            raise ValueError("Không tạo được karaoke subtitle từ nội dung rỗng.")
        weights = []
        for word in words:
            letters = sum(1 for c in word if c.isalnum())
            pause = 0.32 if word.endswith((".", "!", "?", "…")) else 0.14 if word.endswith((",", ";", ":")) else 0.0
            weights.append(max(1.0, letters) + pause * 12)
        total_weight = sum(weights)
        elapsed = 0.0
        timings = []
        for word, weight in zip(words, weights):
            span = duration * weight / total_weight
            timings.append({"text": word, "start": elapsed, "end": elapsed + span,
                            "confidence": None, "method": "weighted_text_estimate"})
            elapsed += span

    timings = [dict(t) for t in timings if str(t.get("text", "")).strip()]
    if not timings:
        raise ValueError("Không có từ nào để phụ đề karaoke.")
    words = [str(t["text"]).strip() for t in timings]
    words_per_line = max(3, int(playres_x / max(font_size, 1) * 0.35))
    wrapped: list[str] = []
    for begin in range(0, len(words), words_per_line):
        wrapped.append(" ".join(words[begin:begin + words_per_line]))
    line_assignments: list[int] = []
    for line_no, begin in enumerate(range(0, len(words), words_per_line)):
        line_assignments.extend([line_no] * len(words[begin:begin + words_per_line]))

    primary = _ass_color(primary_hex, "#FFFFFF")
    highlight = _ass_color(highlight_hex, "#FFD54F")
    outline = _ass_color(outline_hex, "#111111")
    dialogue: list[str] = []
    boundaries: list[dict[str, Any]] = []
    for index, item in enumerate(timings):
        start = max(0.0, min(duration, float(item.get("start", 0.0))))
        end = max(start + 0.01, min(duration, float(item.get("end", duration))))
        start_cs = max(0, round((offset + start) * 100))
        end_cs = max(start_cs + 1, round((offset + end) * 100))
        raw_parts: list[str] = []
        for j, word in enumerate(words):
            safe = word.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")
            if j == index:
                karaoke_cs = max(1, end_cs - start_cs)
                raw_parts.append(f"{{\\kf{karaoke_cs}}}{{\\1c{highlight}\\b1}}{safe}{{\\rKaraoke}}")
            else:
                raw_parts.append(safe)
        lines: list[str] = []
        for line_no in range(len(wrapped)):
            first = line_no * words_per_line
            last = min(len(words), first + words_per_line)
            lines.append(" ".join(raw_parts[first:last]))
        caption = r"\N".join(lines)
        dialogue.append(f"Dialogue: 0,{_ass_time(start_cs / 100)},{_ass_time(end_cs / 100)},Karaoke,,0,0,0,,{caption}")
        boundaries.append({"word": words[index], "start": round(offset + start, 4),
                           "end": round(offset + end, 4), "ass_start": start_cs / 100,
                           "ass_end": end_cs / 100, "confidence": item.get("confidence"),
                           "method": str(item.get("method", method))})
    script = """[Script Info]
ScriptType: v4.00+
WrapStyle: 2
ScaledBorderAndShadow: yes
PlayResX: %d
PlayResY: %d

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Karaoke,%s,%d,%s,%s,%s,&H88000000,1,0,0,0,100,100,0,0,1,%d,1,2,80,80,%d,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
%s
""" % (int(playres_x), int(playres_y), font_name, int(font_size), primary, highlight, outline,
       max(1, int(outline_width)), int(margin_v), "\n".join(dialogue))
    path.write_text(script, encoding="utf-8-sig")
    return boundaries
