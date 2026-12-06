"""FFmpeg rendering backend for three Vietnamese social-video templates."""
from __future__ import annotations

import json
import logging
import math
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

from .config import PRESETS
from .landscape import render_landscape_video, write_ballad_track
from .speech import wav_duration, write_karaoke_ass

LOG = logging.getLogger("video_hang_loat")
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def _safe_name(value: str, fallback: str = "video") -> str:
    import unicodedata
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value[:64] or fallback


def _write_text(path: Path, text: str) -> Path:
    path.write_text(text, encoding="utf-8")
    return path


def _filter_path(path: Path) -> str:
    return str(path.resolve()).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def _drawtext(font: Path, textfile: Path, size: int, x: str, y: str, *, box: bool = True,
              color: str = "white", align: str = "center") -> str:
    box_args = ":box=1:boxcolor=black@0.58:boxborderw=24" if box else ""
    return (f"drawtext=fontfile='{_filter_path(font)}':textfile='{_filter_path(textfile)}':fontcolor={color}:"
            f"fontsize={size}:x={x}:y={y}:text_align={align}{box_args}")


def _run(cmd: list[str], *, progress_label: str | None = None) -> tuple[int, str]:
    """Run FFmpeg and relay independent per-video progress updates to the console."""
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, encoding="utf-8", errors="replace", bufsize=1)
    captured: list[str] = []
    status: dict[str, str] = {}
    last_print = 0.0
    assert proc.stdout is not None
    for raw in proc.stdout:
        line = raw.strip()
        captured.append(line)
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        status[key] = value
        if key == "progress":
            now = time.monotonic()
            if progress_label and (now - last_print >= 1.5 or value == "end"):
                ts = status.get("out_time", "00:00:00.000")
                speed = status.get("speed", "?")
                print(f"{progress_label} | {ts} | tốc độ {speed}", flush=True)
                last_print = now
    code = proc.wait()
    proc.stdout.close()
    return code, "\n".join(captured)


def _ffmpeg(cmd: list[str], label: str | None = None) -> str:
    if "-progress" not in cmd:
        cmd = cmd[:1] + ["-hide_banner", "-nostats", "-progress", "pipe:1"] + cmd[1:]
    code, output = _run(cmd, progress_label=label)
    if code:
        raise RuntimeError(f"FFmpeg thất bại (mã {code}):\n{output[-3500:]}")
    return output


def _scale_crop(width: int, height: int) -> str:
    return f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1"


def _make_visual(row: dict[str, str], images: list[Path], template: str, config: dict[str, Any],
                 project_root: Path, work: Path, output: Path, dims: tuple[int, int],
                 fps: int, duration: float, label: str) -> Path:
    width, height = dims
    if template == "phong_canh":
        if not images:
            raise ValueError("Mẫu phong_canh cần đúng một ảnh phong cảnh.")
        info = render_landscape_video(images[0], work / "visual.mp4", duration=duration, fps=fps,
                                      max_dimension=int(config.get("landscape_max_dimension", 960)),
                                      crf=int(config.get("video_crf", 21)), label=label)
        config["_landscape_render"] = info
        return Path(info["path"])
    font = Path(config["font_file"])
    if not font.is_absolute():
        font = project_root / font
    if not font.is_file():
        raise FileNotFoundError(f"Không thấy font: {font}")
    title = row.get("tieu_de", "").strip() or "Video giới thiệu"
    desc = row.get("mo_ta", "").strip()
    price = row.get("gia", "").strip()
    hook = row.get("_hook_text", "").strip()
    brand = str(config.get("brand_name", "Cờ Đầu"))
    visual = work / "visual.mp4"

    if template == "slideshow":
        if not images:
            raise ValueError("Mẫu slideshow cần ít nhất một ảnh.")
        segment_duration = float(config.get("slide_seconds", 2.5))
        frames = max(1, round(segment_duration * fps))
        segments: list[Path] = []
        for i, image in enumerate(images):
            segment = work / f"slide-{i:03d}.mp4"
            zoom = f"zoompan=z='min(zoom+0.0008,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={width}x{height}:fps={fps}"
            cmd = ["ffmpeg", "-y", "-loop", "1", "-i", str(image), "-vf",
                   f"{_scale_crop(width, height)},{zoom},format=yuv420p", "-t", f"{segment_duration:.3f}",
                   "-an", "-c:v", "libx264", "-preset", str(config["x264_preset"]), "-crf", str(config["video_crf"]),
                   "-pix_fmt", "yuv420p", "-r", str(fps), "-movflags", "+faststart", str(segment)]
            _ffmpeg(cmd, f"{label} | ảnh {i+1}/{len(images)}")
            segments.append(segment)
        concat = work / "concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in segments), encoding="utf-8")
        _ffmpeg(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(visual)])
        duration = segment_duration * len(segments)
        overlay_lines = [text for text in (hook, title, desc) if text]
        overlay_file = _write_text(work / "overlay.txt", "\n".join(overlay_lines))
        vf = ",".join([
            _drawtext(font, overlay_file, max(28, width // 17), "(w-text_w)/2", "h*0.70", box=True),
            _drawtext(font, _write_text(work / "brand.txt", brand), max(18, width // 36), "(w-text_w)/2", "h*0.91", box=False),
        ])
        branded = work / "branded.mp4"
        _ffmpeg(["ffmpeg", "-y", "-i", str(visual), "-vf", vf, "-an", "-c:v", "libx264", "-preset",
                 str(config["x264_preset"]), "-crf", str(config["video_crf"]), "-pix_fmt", "yuv420p", "-r", str(fps), str(branded)], label)
        return branded

    if template == "product_card":
        if not images:
            raise ValueError("Mẫu thẻ sản phẩm cần ít nhất một ảnh trong thư mục ảnh.")
        image = images[(int(row.get("_index", "0")) - 1) % len(images)]
        title_file = _write_text(work / "title.txt", title)
        desc_file = _write_text(work / "description.txt", desc)
        price_file = _write_text(work / "price.txt", price)
        brand_file = _write_text(work / "brand.txt", brand)
        filters = [_scale_crop(width, height),
                   _drawtext(font, title_file, max(30, width // 18), "(w-text_w)/2", "h*0.62", box=True),
                   _drawtext(font, price_file, max(32, width // 15), "(w-text_w)/2", "h*0.78", box=True, color="0xFFE082")]
        if hook:
            filters.append(_drawtext(font, _write_text(work / "hook.txt", hook), max(24, width // 25),
                                     "(w-text_w)/2", "h*0.48", box=True, color="0x80DEEA"))
        if desc:
            filters.append(_drawtext(font, desc_file, max(22, width // 28), "(w-text_w)/2", "h*0.73", box=False))
        logo_setting = config.get("logo_file")
        logo = Path(logo_setting) if logo_setting else None
        if logo and not logo.is_absolute():
            logo = project_root / logo
        common = ["ffmpeg", "-y", "-loop", "1", "-framerate", str(fps), "-i", str(image)]
        if logo and logo.is_file():
            graph = (f"[0:v]{','.join(filters)}[base];[1:v]format=rgba,scale={max(120, width//4)}:-1[logo];"
                     "[base][logo]overlay=x=(W-w)/2:y=H*0.06:shortest=1[v]")
            cmd = common + ["-loop", "1", "-i", str(logo), "-filter_complex", graph, "-map", "[v]"]
        else:
            filters.append(_drawtext(font, brand_file, max(20, width // 38), "(w-text_w)/2", "h*0.91", box=False))
            cmd = common + ["-vf", ",".join(filters)]
        _ffmpeg(cmd + ["-t", f"{duration:.3f}", "-an", "-c:v", "libx264", "-preset", str(config["x264_preset"]),
                       "-crf", str(config["video_crf"]), "-pix_fmt", "yuv420p", "-r", str(fps), str(visual)], label)
        return visual

    if template == "text_video":
        title_file = _write_text(work / "title.txt", title)
        desc_file = _write_text(work / "description.txt", desc)
        price_file = _write_text(work / "price.txt", price)
        brand_file = _write_text(work / "brand.txt", brand)
        filters = [
            _drawtext(font, brand_file, max(22, width // 34), "(w-text_w)/2", "h*0.12", box=False, color="0x80CBC4"),
            _drawtext(font, title_file, max(36, width // 13), "(w-text_w)/2", "h*0.38" if hook else "h*0.34", box=True),
        ]
        if hook:
            filters.append(_drawtext(font, _write_text(work / "hook.txt", hook), max(25, width // 24),
                                     "(w-text_w)/2", "h*0.23", box=True, color="0x80DEEA"))
        if desc:
            filters.append(_drawtext(font, desc_file, max(24, width // 23), "(w-text_w)/2", "h*0.55", box=False))
        if price:
            filters.append(_drawtext(font, price_file, max(30, width // 17), "(w-text_w)/2", "h*0.76", box=True, color="0xFFE082"))
        bg = "0x13243A" if int(row.get("_index", "1")) % 2 else "0x20354C"
        _ffmpeg(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c={bg}:s={width}x{height}:r={fps}:d={duration}",
                 "-vf", ",".join(filters), "-t", f"{duration:.3f}", "-an", "-c:v", "libx264", "-preset",
                 str(config["x264_preset"]), "-crf", str(config["video_crf"]), "-pix_fmt", "yuv420p", "-r", str(fps), str(visual)], label)
        return visual
    raise ValueError(f"Mẫu không hỗ trợ: {template}")


def _measure_loudnorm(music: Path, duration: float, target: float, true_peak: float, lra: float) -> dict[str, str]:
    af = f"loudnorm=I={target}:TP={true_peak}:LRA={lra}:print_format=json"
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-stream_loop", "-1", "-i", str(music), "-t", f"{duration:.3f}",
           "-vn", "-af", af, "-f", "null", "-"]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    matches = re.findall(r"\{\s*\"input_i\".*?\n\s*\}", proc.stderr, flags=re.S)
    if proc.returncode or not matches:
        raise RuntimeError(f"Không phân tích được loudnorm cho {music}: {proc.stderr[-2000:]}")
    values = json.loads(matches[-1])
    if not all(values.get(k) not in (None, "-inf", "inf", "nan") for k in ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")):
        raise RuntimeError(f"Âm thanh không đo được LUFS hợp lệ: {values}")
    return values


def _two_pass_loudnorm_video(path: Path, work: Path, duration: float, target: float,
                             true_peak: float, lra: float, label: str
                             ) -> tuple[dict[str, str], int, str]:
    """Normalize the finished AAC track from measured input values, then verify it."""
    measured = _measure_loudnorm(path, duration, target, true_peak, lra)
    logs: list[str] = []
    for attempt in range(1, 3):
        af = (f"loudnorm=I={target}:TP={true_peak}:LRA={lra}"
              f":measured_I={measured['input_i']}:measured_TP={measured['input_tp']}"
              f":measured_LRA={measured['input_lra']}:measured_thresh={measured['input_thresh']}"
              f":offset={measured['target_offset']}:linear=true:print_format=summary")
        normalized = work / f"loudnorm-final-pass-{attempt}.mp4"
        cmd = ["ffmpeg", "-y", "-i", str(path), "-map", "0:v:0", "-map", "0:a:0",
               "-af", af, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
               "-movflags", "+faststart", str(normalized)]
        logs.append(_ffmpeg(cmd, label))
        os.replace(normalized, path)
        measured = _measure_loudnorm(path, duration, target, true_peak, lra)
        actual_i = float(measured["input_i"])
        if -16.0 <= actual_i <= -14.0:
            return measured, attempt, "\n".join(logs)
    raise RuntimeError(f"Loudness AAC vẫn ngoài [-16,-14] LUFS sau {attempt} pass: {measured['input_i']} LUFS")


def _probe_duration(path: Path) -> float:
    proc = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                           "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
                          capture_output=True, text=True, check=True)
    return float(proc.stdout.strip())


def _concat_quote(path: Path) -> str:
    return str(path.resolve()).replace("'", "'\\''")


def _normalise_clip(source: Path, target: Path, *, width: int, height: int, fps: int,
                    crf: int, preset: str, seconds: float | None = None) -> float:
    duration = seconds if seconds is not None else _probe_duration(source)
    cmd = ["ffmpeg", "-y"]
    if source.suffix.lower() in IMAGE_EXTS:
        cmd += ["-loop", "1", "-framerate", str(fps), "-i", str(source)]
        if seconds is None:
            duration = 2.0
    else:
        cmd += ["-i", str(source)]
    cmd += ["-vf", f"{_scale_crop(width, height)},fps={fps},format=yuv420p", "-an", "-t", f"{duration:.3f}",
            "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p", "-r", str(fps),
            "-movflags", "+faststart", str(target)]
    _ffmpeg(cmd)
    return duration


def _rms_dbfs(path: Path, start: float, duration: float, *, loop: bool = False) -> float | None:
    if duration <= 0:
        return None
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
    if loop:
        cmd += ["-stream_loop", "-1"]
    if start > 0:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(path), "-t", f"{duration:.3f}", "-vn", "-ac", "1", "-ar", "48000",
            "-f", "f32le", "-acodec", "pcm_f32le", "pipe:1"]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode or not proc.stdout:
        return None
    count = len(proc.stdout) // 4
    import array
    samples = array.array("f")
    samples.frombytes(proc.stdout[:count * 4])
    if os.sys.byteorder != "little":
        samples.byteswap()
    rms = math.sqrt(sum(float(sample) ** 2 for sample in samples) / max(1, len(samples)))
    return 20 * math.log10(max(rms, 1e-12))


def _render_voice_mix(*, visual: Path, music: Path, voice: Path, outfile: Path, work: Path,
                      output_dir: Path, config: dict[str, Any], root: Path, dims: tuple[int, int], fps: int,
                      body_duration: float, intro_duration: float, outro_duration: float,
                      voice_duration: float, label: str, subtitle_text: str,
                      word_timings: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    width, height = dims
    body_duration = max(body_duration, voice_duration)
    total_duration = intro_duration + body_duration + outro_duration
    settings = config.get("narration", {})
    dubcfg = config.get("audio_ducking", {})
    subcfg = config.get("subtitles", {})
    logo_setting = config.get("logo_file")
    logo = Path(logo_setting) if logo_setting else None
    if logo and not logo.is_absolute():
        logo = root / logo
    if logo and not logo.is_file():
        raise FileNotFoundError(f"Không thấy logo được cấu hình: {logo}")
    if logo and logo.suffix.lower() not in IMAGE_EXTS:
        raise ValueError("Logo phải là ảnh PNG/JPG/WebP; dùng PNG nếu cần nền trong suốt.")

    padded_body = work / "body-padded.mp4"
    tail_padding = max(0.0, body_duration - _probe_duration(visual))
    pad_filter = f"tpad=stop_mode=clone:stop_duration={tail_padding:.3f},fps={fps},format=yuv420p"
    _ffmpeg(["ffmpeg", "-y", "-i", str(visual), "-vf", pad_filter, "-an", "-c:v", "libx264",
             "-preset", str(config["x264_preset"]), "-crf", str(config["video_crf"]), "-pix_fmt", "yuv420p",
             "-r", str(fps), str(padded_body)])
    clips: list[Path] = []
    intro_path = config.get("intro_file")
    outro_path = config.get("outro_file")
    intro_seconds = None
    outro_seconds = None
    if intro_path:
        p = Path(intro_path)
        if not p.is_absolute():
            p = root / p
        if not p.is_file():
            raise FileNotFoundError(f"Không thấy intro: {p}")
        intro_seconds = float(config.get("intro_seconds", 2.0)) if p.suffix.lower() in IMAGE_EXTS else None
        intro_clip = work / "intro.mp4"
        intro_duration = _normalise_clip(p, intro_clip, width=width, height=height, fps=fps,
                                         crf=int(config["video_crf"]), preset=str(config["x264_preset"]), seconds=intro_seconds)
        clips.append(intro_clip)
    clips.append(padded_body)
    if outro_path:
        p = Path(outro_path)
        if not p.is_absolute():
            p = root / p
        if not p.is_file():
            raise FileNotFoundError(f"Không thấy outro: {p}")
        outro_seconds = float(config.get("outro_seconds", 2.0)) if p.suffix.lower() in IMAGE_EXTS else None
        outro_clip = work / "outro.mp4"
        outro_duration = _normalise_clip(p, outro_clip, width=width, height=height, fps=fps,
                                         crf=int(config["video_crf"]), preset=str(config["x264_preset"]), seconds=outro_seconds)
        clips.append(outro_clip)
    concat_list = work / "timeline.txt"
    concat_list.write_text("".join(f"file '{_concat_quote(clip)}'\n" for clip in clips), encoding="utf-8")
    timeline = work / "timeline.mp4"
    _ffmpeg(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(timeline)])

    font_path = Path(config["font_file"])
    if not font_path.is_absolute():
        font_path = root / font_path
    subtitle_path = work / "karaoke.ass"
    subtitle_archive = None
    if subcfg.get("enabled", True):
        if subcfg.get("timing_provider") == "whisper.cpp" and not word_timings:
            raise ValueError("Đã chọn căn phụ đề bằng Whisper nhưng không có word timestamps; từ chối dùng ước lượng.")
        font_size = max(24, height // int(subcfg.get("font_height_divisor") or 34))
        words = write_karaoke_ass(subtitle_text, voice_duration, subtitle_path,
                                  font_name=str(subcfg.get("font_name", "Roboto")), font_size=font_size,
                                  margin_v=int(subcfg.get("margin_v") or max(40, height // 14)),
                                  offset=intro_duration, playres_x=width, playres_y=height,
                                  word_timings=word_timings,
                                  highlight_hex=str(subcfg.get("highlight_hex", "#FFD54F")),
                                  primary_hex=str(subcfg.get("primary_hex", "#FFFFFF")),
                                  outline_hex=str(subcfg.get("outline_hex", "#111111")),
                                  outline_width=int(subcfg.get("outline_width", 3)))
        subtitle_archive = output_dir / f"{outfile.stem}.karaoke.ass"
        shutil.copy2(subtitle_path, subtitle_archive)
        ass_filter = f"ass=filename='{_filter_path(subtitle_path)}':fontsdir='{_filter_path(font_path.parent)}'"
    else:
        words = []
        ass_filter = "null"
    # Burn to video to retain exactly two delivery streams and avoid platform font drift.
    if logo:
        logo_w = int(config.get("logo_width") or max(90, width // 6))
        position = str(config.get("logo_position", "top_right"))
        coordinates = {"top_left": "W*0.04:H*0.04", "top_right": "W-w-W*0.04:H*0.04",
                       "bottom_left": "W*0.04:H-h-H*0.04", "bottom_right": "W-w-W*0.04:H-h-H*0.04"}
        if position not in coordinates:
            raise ValueError(f"logo_position không hợp lệ: {position}")
        x, y = coordinates[position].split(":")
        graph_v = (f"[0:v]{ass_filter}[captioned];[3:v]format=rgba,scale={logo_w}:-1[logo];"
                   f"[captioned][logo]overlay=x={x}:y={y}:shortest=1[v]")
    else:
        graph_v = f"[0:v]{ass_filter}[v]"

    delay_ms = round(intro_duration * 1000)
    music_gain = float(dubcfg.get("music_gain", 0.16))
    threshold = float(dubcfg.get("threshold", 0.05))
    ratio = float(dubcfg.get("ratio", 12.0))
    attack = float(dubcfg.get("attack_ms", 20.0))
    release = float(dubcfg.get("release_ms", 650.0))
    duck_stage = (f"[bg][voice_sc]sidechaincompress=threshold={threshold}:ratio={ratio}:attack={attack}:release={release}[duck0]"
                  if dubcfg.get("enabled", True) else "[bg]anull[duck0]")
    audio_graph = (f"[1:a]volume={music_gain}[bg];"
                   f"[2:a]aresample=48000,adelay={delay_ms}|{delay_ms},asplit=2[voice_sc][voice_mix];"
                   f"{duck_stage};[duck0]asplit=2[duck_mix][duck_stem];"
                   f"[duck_mix][voice_mix]amix=inputs=2:duration=longest:dropout_transition=0,"
                   f"loudnorm=I={config['audio_lufs']}:TP={config['audio_true_peak_db']}:LRA={config['audio_lra']}[mix]")
    graph = graph_v + ";" + audio_graph
    cmd = ["ffmpeg", "-y", "-i", str(timeline), "-stream_loop", "-1", "-i", str(music), "-i", str(voice)]
    if logo:
        cmd += ["-loop", "1", "-framerate", str(fps), "-i", str(logo)]
    duck_stem = work / "ducked-music.wav"
    cmd += ["-filter_complex", graph, "-map", "[v]", "-map", "[mix]", "-t", f"{total_duration:.3f}",
            "-c:v", "libx264", "-preset", str(config["x264_preset"]), "-crf", str(config["video_crf"]),
            "-pix_fmt", "yuv420p", "-r", str(fps), "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart", str(outfile), "-map", "[duck_stem]", "-t", f"{total_duration:.3f}",
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(duck_stem)]
    audio_log = _ffmpeg(cmd, label)
    baseline_db = _rms_dbfs(music, intro_duration, voice_duration, loop=True)
    duck_db = _rms_dbfs(duck_stem, intro_duration, voice_duration)
    baseline_after_gain = baseline_db + 20 * math.log10(max(music_gain, 1e-9)) if baseline_db is not None else None
    duck_reduction = round(duck_db - baseline_after_gain, 2) if duck_db is not None and baseline_after_gain is not None else None
    return {"duration": total_duration, "intro_seconds": intro_duration, "body_seconds": body_duration,
            "outro_seconds": outro_duration, "subtitle_words": words, "ducking_reduction_db": duck_reduction,
            "subtitle_ass_path": str(subtitle_archive) if subtitle_archive else None,
            "music_gain": music_gain, "voice_delay_ms": delay_ms, "ffmpeg_audio_log": audio_log[-1600:]}


def render_one(job: dict[str, Any]) -> dict[str, Any]:
    row = job["row"]
    config = job["config"]
    template = job["template"]
    root = Path(job["project_root"]).resolve()
    output_dir = Path(job["output_dir"]).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    images = sorted(Path(job["images_dir"]).resolve().glob("*")) if job.get("images_dir") else []
    images = [p for p in images if p.suffix.lower() in IMAGE_EXTS]
    music = Path(job["music"]).resolve()
    if template != "phong_canh" and not music.is_file():
        raise FileNotFoundError(f"Không thấy nhạc nền: {music}")
    if template == "phong_canh" and len(images) != 1:
        raise ValueError("Mẫu phong_canh chỉ nhận đúng một ảnh nguồn.")
    index = int(row.get("_index", "1"))
    title = row.get("tieu_de", "")
    outfile = output_dir / f"{index:03d}-{_safe_name(title)}-{template}.mp4"
    label = f"[{index:02d}] {outfile.name}"
    preset = config["_dimensions"]
    width, height = int(preset["width"]), int(preset["height"])
    if template == "phong_canh":
        with Image.open(images[0]) as source_image:
            oriented = ImageOps.exif_transpose(source_image)
            source_w, source_h = oriented.size
        max_dimension = int(config.get("landscape_max_dimension", 960))
        if source_h > source_w:
            width, height = round(max_dimension * 9 / 16), max_dimension
        else:
            width, height = max_dimension, round(max_dimension * 9 / 16)
        width -= width % 2
        height -= height % 2
    fps = int(config["fps"])
    requested_duration = float(config["duration_seconds"])
    work_root = Path(config["temp_dir"])
    if not work_root.is_absolute():
        work_root = root / work_root
    work_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f"job-{index:03d}-", dir=work_root) as temp_name:
        work = Path(temp_name)
        narration = job.get("narration")
        # Logo is applied once to the complete composed timeline when narration is enabled.
        visual_config = dict(config)
        if narration:
            visual_config["logo_file"] = None
        visual = _make_visual(row, images, template, visual_config, root, work, outfile,
                              (width, height), fps, requested_duration, label)
        visual_duration = float(config["slide_seconds"]) * len(images) if template == "slideshow" else requested_duration
        if template == "phong_canh":
            landscape_info = dict(visual_config.get("_landscape_render") or {})
            # The renderer derives the exact portrait/landscape canvas from the source image.
            width, height = int(landscape_info.get("width", width)), int(landscape_info.get("height", height))
            visual_duration = float(landscape_info.get("duration_seconds", visual_duration))
            track = write_ballad_track(work / "landscape-ballad.wav", visual_duration)
            _ffmpeg(["ffmpeg", "-y", "-i", str(visual), "-i", str(track), "-t", f"{visual_duration:.3f}",
                     "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                     "-ar", "48000", "-movflags", "+faststart", str(outfile)], label)
            measured, passes, loudnorm_log = _two_pass_loudnorm_video(
                outfile, work, visual_duration, float(config.get("audio_lufs", -15.0)),
                float(config.get("audio_true_peak_db", -1.5)), float(config.get("audio_lra", 11.0)), label)
            return {"index": index, "title": "", "template": template, "path": str(outfile),
                    "width": width, "height": height, "duration": round(visual_duration, 3),
                    "target_lufs": float(config.get("audio_lufs", -15.0)), "analysis": measured,
                    "loudnorm_passes": passes, "has_narration": False, "has_subtitles": False,
                    "audio_style": "offline-instrumental-ballad", "motion_engine": "numpy-image-warp",
                    "landscape": landscape_info, "ffmpeg_audio_log": loudnorm_log[-1600:]}
        if narration:
            voice_path = Path(narration["path"]).resolve()
            duration_from_file = wav_duration(voice_path)
            alignment = narration.get("alignment") or {}
            subtitle_text = str(alignment.get("transcript") or narration["text"])
            stage2 = _render_voice_mix(visual=visual, music=music, voice=voice_path, outfile=outfile,
                                       work=work, output_dir=output_dir, config=config, root=root, dims=(width, height), fps=fps,
                                       body_duration=visual_duration, intro_duration=0.0, outro_duration=0.0,
                                       voice_duration=duration_from_file, label=label, subtitle_text=subtitle_text,
                                       word_timings=narration.get("word_timings"))
            intro = float(stage2["intro_seconds"])
            outro = float(stage2["outro_seconds"])
            timing_method = str(alignment.get("provider") or "weighted_text_estimate")
            timing_path = output_dir / f"{outfile.stem}.word-timings.json"
            timing_path.write_text(json.dumps({"text": subtitle_text, "tts_text": narration.get("text"),
                                               "voice": narration.get("voice"), "provider": narration.get("provider"),
                                               "timing_method": timing_method,
                                               "alignment": alignment,
                                               "whisper_word_timings": narration.get("word_timings", []),
                                               "subtitle_words": stage2["subtitle_words"]},
                                              ensure_ascii=False, indent=2), encoding="utf-8")
            measured, loudnorm_passes, loudnorm_log = _two_pass_loudnorm_video(
                outfile, work, stage2["duration"], float(config["audio_lufs"]),
                float(config["audio_true_peak_db"]), float(config["audio_lra"]), label)
            audio_log = f"{stage2['ffmpeg_audio_log']}\n[loudnorm final AAC passes={loudnorm_passes}]\n{loudnorm_log}"
            return {"index": index, "title": title, "template": template, "path": str(outfile),
                    "width": width, "height": height, "duration": round(float(stage2["duration"]), 3),
                    "target_lufs": float(config["audio_lufs"]), "analysis": measured,
                    "loudnorm_passes": loudnorm_passes,
                    "has_narration": True, "narration_text": subtitle_text, "narration_voice": narration.get("voice"),
                    "narration_duration_seconds": round(duration_from_file, 3),
                    "subtitle_timing_method": timing_method, "subtitle_words": len(stage2["subtitle_words"]),
                    "intro_seconds": round(intro, 3), "outro_seconds": round(outro, 3),
                    "ducking_reduction_db": stage2["ducking_reduction_db"], "word_timings": str(timing_path),
                    "subtitle_ass": stage2["subtitle_ass_path"],
                    "alignment": alignment,
                    "ffmpeg_audio_log": audio_log[-3200:]}

        measured = _measure_loudnorm(music, visual_duration, float(config["audio_lufs"]),
                                     float(config["audio_true_peak_db"]), float(config["audio_lra"]))
        af = (f"loudnorm=I={config['audio_lufs']}:TP={config['audio_true_peak_db']}:LRA={config['audio_lra']}"
              f":measured_I={measured['input_i']}:measured_TP={measured['input_tp']}:measured_LRA={measured['input_lra']}"
              f":measured_thresh={measured['input_thresh']}:offset={measured['target_offset']}:linear=true:print_format=summary")
        mux_cmd = ["ffmpeg", "-y", "-i", str(visual), "-stream_loop", "-1", "-i", str(music), "-t", f"{visual_duration:.3f}",
                   "-map", "0:v:0", "-map", "1:a:0", "-af", af, "-c:v", "libx264", "-preset", str(config["x264_preset"]),
                   "-crf", str(config["video_crf"]), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                   "-ar", "48000", "-movflags", "+faststart", str(outfile)]
        audio_log = _ffmpeg(mux_cmd, label)
        return {"index": index, "title": title, "template": template, "path": str(outfile), "width": width,
                "height": height, "duration": visual_duration, "target_lufs": float(config["audio_lufs"]),
                "analysis": measured, "has_narration": False, "ffmpeg_audio_log": audio_log[-1600:]}
