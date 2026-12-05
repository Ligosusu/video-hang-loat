"""Word-level timestamps from whisper.cpp JSON output (never estimated from text length)."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

WHISPER_VERSION = "v1.9.0"
DEFAULT_MODEL = "small"


def _resolve(config: dict[str, Any], root: Path) -> tuple[Path, Path]:
    section = config.get("whisper", {})
    binary_text = str(section.get("binary") or os.getenv("WHISPER_CPP_BIN") or "")
    if binary_text:
        binary = Path(binary_text).expanduser()
    else:
        found = shutil.which("whisper-cli")
        binary = Path(found) if found else root / ".local/whisper.cpp/build/bin/whisper-cli"
    model_text = str(section.get("model_path") or os.getenv("WHISPER_MODEL_PATH") or "")
    model = Path(model_text).expanduser() if model_text else root / ".local/whisper.cpp/models/ggml-small.bin"
    if not binary.is_file():
        raise FileNotFoundError("Không thấy whisper-cli. Chạy scripts/setup-whisper.sh hoặc đặt WHISPER_CPP_BIN.")
    if not model.is_file():
        raise FileNotFoundError("Không thấy model multilingual ggml-small.bin. Chạy scripts/setup-whisper.sh hoặc đặt WHISPER_MODEL_PATH.")
    return binary.resolve(), model.resolve()


def _number_offset(value: Any) -> float | None:
    try:
        number = float(value)
        # whisper.cpp v1.9.0 JSON offsets are milliseconds (see cli.cpp times_o()).
        return number / 1000.0
    except (TypeError, ValueError):
        return None


def _clean_token(value: str) -> str:
    value = value.replace("\u2581", " ")
    return value.strip()


def _tokens_to_words(tokens: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Join timed Whisper BPE tokens into whitespace-delimited Vietnamese caption words."""
    groups: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    for token in tokens:
        raw = str(token.get("text", ""))
        if not raw or raw.startswith("[_") or raw.startswith("<|"):
            continue
        starts_word = bool(raw[:1].isspace() or raw.startswith("\u2581"))
        cleaned = _clean_token(raw)
        if not cleaned:
            continue
        if starts_word and current and current.get("text"):
            groups.append(current)
            current = None
        start = _number_offset((token.get("offsets") or {}).get("from"))
        end = _number_offset((token.get("offsets") or {}).get("to"))
        confidence = token.get("p")
        if current is None:
            current = {"text": cleaned, "start": start, "end": end, "confidences": []}
        else:
            current["text"] += cleaned
            if start is not None:
                current["start"] = start if current.get("start") is None else min(current["start"], start)
            if end is not None:
                current["end"] = end if current.get("end") is None else max(current["end"], end)
        if isinstance(confidence, (int, float)):
            current["confidences"].append(float(confidence))
    if current and current.get("text"):
        groups.append(current)
    return groups


def _parse_transcription(payload: dict[str, Any], duration: float) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for segment in payload.get("transcription", []):
        raw_text = str(segment.get("text", "")).strip()
        if not raw_text or raw_text.startswith("[_"):
            continue
        offsets = segment.get("offsets") or {}
        seg_start = _number_offset(offsets.get("from"))
        seg_end = _number_offset(offsets.get("to"))
        token_groups = _tokens_to_words(segment.get("tokens") or [])
        # The CLI is invoked with --max-len 1 --split-on-word. Normally one segment
        # is one orthographic word; full token timestamps provide a stricter fallback.
        candidates = token_groups or [{"text": raw_text, "start": seg_start, "end": seg_end, "confidences": []}]
        if len(candidates) == 1 and len(re.findall(r"\S+", str(candidates[0]["text"]))) > 1:
            # No timed word boundary was emitted. Failing is safer than inventing one.
            raise ValueError(f"whisper.cpp không tách được ranh giới từ trong segment: {raw_text!r}")
        for word in candidates:
            text = re.sub(r"\s+", " ", str(word.get("text", ""))).strip()
            if not text or text.startswith("[_"):
                continue
            start = word.get("start") if word.get("start") is not None else seg_start
            end = word.get("end") if word.get("end") is not None else seg_end
            if start is None or end is None:
                raise ValueError(f"whisper.cpp thiếu offsets cho từ {text!r}")
            start = min(max(0.0, float(start)), duration)
            end = min(max(start + 0.01, float(end)), duration)
            if end <= start:
                continue
            confidence_values = word.get("confidences") or []
            conf = sum(confidence_values) / len(confidence_values) if confidence_values else None
            # Standalone punctuation is visually joined to its preceding word.
            if re.fullmatch(r"[^\w\s]+", text, flags=re.UNICODE) and results:
                results[-1]["text"] += text
                results[-1]["end"] = max(results[-1]["end"], end)
                continue
            results.append({"text": text, "start": round(start, 4), "end": round(end, 4),
                            "confidence": round(conf, 5) if conf is not None else None,
                            "method": f"whisper.cpp-{WHISPER_VERSION}-{DEFAULT_MODEL}-vi"})
    if not results:
        raise ValueError("whisper.cpp không trả về từ có timestamp; không dùng ước lượng làm phương án thay thế.")
    return results


def transcribe_word_timings(audio_path: Path, config: dict[str, Any], root: Path,
                            *, expected_text: str = "", timeout_seconds: int = 180) -> dict[str, Any]:
    """Run local Whisper on the actual TTS waveform and return timestamped words."""
    binary, model = _resolve(config, root)
    section = config.get("whisper", {})
    threads = max(1, min(8, int(section.get("threads", 4))))
    with tempfile.TemporaryDirectory(prefix="whisper-align-") as temp:
        tmp = Path(temp)
        pcm = tmp / "input-16k-mono.wav"
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(audio_path),
                        "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(pcm)],
                       check=True, capture_output=True, text=True)
        base = tmp / "transcript"
        cmd = [str(binary), "-m", str(model), "-f", str(pcm), "-l", "vi", "-t", str(threads),
               "--no-prints", "--max-len", "1", "--split-on-word", "--output-json-full",
               "--output-file", str(base)]
        # Supplying the known script as a short vocabulary/context prompt helps Vietnamese
        # orthography and product names; it does not supply timestamps or bypass audio decoding.
        prompt = re.sub(r"\s+", " ", expected_text).strip()[:280]
        if prompt:
            cmd += ["--prompt", prompt]
        if bool(section.get("dtw", True)):
            cmd += ["--dtw", DEFAULT_MODEL]
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=timeout_seconds)
        output = base.with_suffix(".json")
        if proc.returncode or not output.is_file():
            raise RuntimeError(f"whisper.cpp thất bại (mã {proc.returncode}): {(proc.stderr or proc.stdout)[-3000:]}")
        encoding_retry = False
        try:
            payload = json.loads(output.read_bytes().decode("utf-8"))
        except UnicodeDecodeError:
            # A malformed UTF-8 transcript can be emitted sporadically for an
            # audio/model decode. Retry the same WAV without the lexical prompt;
            # never repair timings or synthesize offsets from text.
            retry_cmd = list(cmd)
            if "--prompt" in retry_cmd:
                prompt_index = retry_cmd.index("--prompt")
                del retry_cmd[prompt_index:prompt_index + 2]
            retry_base = tmp / "transcript-no-prompt"
            retry_cmd[retry_cmd.index("--output-file") + 1] = str(retry_base)
            retry_proc = subprocess.run(retry_cmd, capture_output=True, text=True, encoding="utf-8",
                                        errors="replace", timeout=timeout_seconds)
            retry_output = retry_base.with_suffix(".json")
            if retry_proc.returncode or not retry_output.is_file():
                raise RuntimeError(
                    f"Whisper JSON lỗi UTF-8; chạy lại không prompt thất bại (mã {retry_proc.returncode}): "
                    f"{(retry_proc.stderr or retry_proc.stdout)[-3000:]}"
                )
            try:
                payload = json.loads(retry_output.read_bytes().decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise RuntimeError(f"Whisper JSON vẫn không hợp lệ sau khi chạy lại không prompt: {exc}") from exc
            output = retry_output
            encoding_retry = True
        # ffprobe reads actual saved TTS WAV duration; resampling does not change timeline.
        duration_proc = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                        "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path)],
                                       capture_output=True, text=True, check=True)
        duration = float(duration_proc.stdout.strip())
        words = _parse_transcription(payload, duration)
        language = (payload.get("result") or {}).get("language", "vi")
        transcript = " ".join(word["text"] for word in words)
        return {"provider": "whisper.cpp", "version": WHISPER_VERSION, "model": DEFAULT_MODEL,
                "model_sha1": "55356645c2b361a969dfd0ef2c5a50d530afd8d5", "language": language,
                "audio_seconds": round(duration, 4), "transcript": transcript, "words": words,
                "encoding_retry": "rerun_without_prompt" if encoding_retry else None,
                "command": ("whisper-cli -l vi --max-len 1 --split-on-word --output-json-full --dtw small; retry without --prompt after invalid UTF-8"
                            if encoding_retry else
                            "whisper-cli -l vi --max-len 1 --split-on-word --output-json-full --dtw small --prompt <TTS script>")}
