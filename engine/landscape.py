"""CPU-only, deterministic landscape motion from one still image.

This is a conventional image-warping renderer, not a generative video model.
It uses Pillow and NumPy only; all maps and frames are held in ordinary RAM
buffers (no mmap and no model weights).
"""
from __future__ import annotations

import math
import subprocess
import wave
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageFilter, ImageOps


def _luma(rgb: np.ndarray) -> np.ndarray:
    return (rgb[..., 0].astype(np.float32) * 0.2126 +
            rgb[..., 1].astype(np.float32) * 0.7152 +
            rgb[..., 2].astype(np.float32) * 0.0722)


def _dilate(mask: np.ndarray, radius: int = 7) -> np.ndarray:
    """Small Pillow max-filter to protect the full silhouette of boats/buildings."""
    image = Image.fromarray(mask.astype(np.uint8) * 255, mode="L")
    size = radius * 2 + 1
    return np.asarray(image.filter(ImageFilter.MaxFilter(size))) > 0


def detect_landscape_regions(rgb: np.ndarray) -> dict[str, Any]:
    """Estimate sky, open water, and protected foreground/object masks.

    The detector finds the sky/water transition from a change in horizontal
    texture, then finds the first strong lower-scene color transition as the
    shore. High-contrast contours inside the water band are dilated and never
    receive local wave displacement. The bounds are deliberately conservative.
    """
    h, w, _ = rgb.shape
    gray = _luma(rgb)
    x0, x1 = int(w * 0.08), max(int(w * 0.92), int(w * 0.08) + 1)
    gx = np.zeros_like(gray)
    gy = np.zeros_like(gray)
    gx[:, 1:-1] = np.abs(gray[:, 2:] - gray[:, :-2]) * 0.5
    gy[1:-1] = np.abs(gray[2:] - gray[:-2]) * 0.5
    row_texture = (gx[:, x0:x1] + gy[:, x0:x1]).mean(axis=1)

    horizon_search = (np.arange(h) >= int(h * 0.30)) & (np.arange(h) <= int(h * 0.70))
    upper_reference = row_texture[int(h * 0.15):int(h * 0.42)]
    baseline = float(np.median(upper_reference)) if upper_reference.size else 1.0
    horizon_candidates = np.flatnonzero(horizon_search & (row_texture > max(2.5, baseline * 3.2)))
    if horizon_candidates.size:
        horizon = int(horizon_candidates[0])
    else:
        candidates = np.flatnonzero(horizon_search)
        horizon = int(candidates[np.argmax(row_texture[candidates])]) if candidates.size else int(h * 0.55)

    # Central color profile suppresses beach umbrellas near the side edges.
    cx0, cx1 = int(w * 0.16), max(int(w * 0.84), int(w * 0.16) + 1)
    profile = rgb[:, cx0:cx1].astype(np.float32).mean(axis=1)
    color_step = np.zeros(h, dtype=np.float32)
    color_step[1:] = np.linalg.norm(profile[1:] - profile[:-1], axis=1)
    shore_low = min(h - 2, max(horizon + int(h * 0.07), int(h * 0.64)))
    shore_high = min(h - 1, max(shore_low + 1, min(int(h * 0.81), horizon + int(h * 0.45))))
    shore_candidates = np.arange(shore_low, shore_high)
    shore = int(shore_candidates[np.argmax(color_step[shore_candidates])]) if shore_candidates.size else int(h * 0.73)
    # If no strong shoreline transition is visible, keep a modest, safe band.
    if float(color_step[shore]) < 2.5:
        shore = min(h - 1, horizon + int(h * 0.19))

    rows = np.arange(h, dtype=np.float32)[:, None]
    horizon_guard = max(2, int(h * 0.006))
    shore_guard = max(2, int(h * 0.008))
    water_box = ((rows >= horizon + horizon_guard) & (rows < shore - shore_guard))
    water_box = np.broadcast_to(water_box, (h, w)).copy()
    edge_magnitude = np.hypot(gx, gy)
    local = edge_magnitude[water_box]
    edge_threshold = max(18.0, float(np.percentile(local, 99.5)) if local.size else 18.0)
    contours = edge_magnitude >= edge_threshold
    # Local color outliers catch dark hull interiors, not only their outlines.
    blur_radius = max(8.0, min(h, w) * 0.02)
    blurred_rgb = np.asarray(Image.fromarray(rgb, mode="RGB").filter(
        ImageFilter.GaussianBlur(blur_radius)), dtype=np.float32)
    local_color_outlier = np.max(np.abs(rgb.astype(np.float32) - blurred_rgb), axis=2) > 60.0
    object_edges = contours | (local_color_outlier & water_box)
    protected = _dilate(object_edges, radius=max(4, min(8, round(min(h, w) * 0.009))))
    # More aggressive protection around dark, compact structures and clipped shoreline clutter.
    water = water_box & ~protected
    if int(water.sum()) < int(h * w * 0.025):
        # Texture-heavy footage still gets conservative water motion, while strong contours remain fixed.
        water = water_box & ~protected & (edge_magnitude < max(22.0, edge_threshold * 1.35))
    sky = np.broadcast_to((rows[:, 0] < horizon - horizon_guard)[:, None], (h, w)).copy()
    cloud_texture = np.abs(gray - np.asarray(
        Image.fromarray(np.clip(gray, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)),
        dtype=np.float32))
    cloud_edges = edge_magnitude >= max(14.0, float(np.percentile(edge_magnitude[sky], 94)) if sky.any() else 14.0)
    clouds = sky & (cloud_texture > 1.8) & ~cloud_edges
    # Smooth alpha protects the water's boundaries from visible seams.
    water_alpha = np.asarray(Image.fromarray(water.astype(np.uint8) * 255, mode="L").filter(
        ImageFilter.GaussianBlur(max(1.0, min(h, w) * 0.004))), dtype=np.float32) / 255.0
    cloud_alpha = np.asarray(Image.fromarray(clouds.astype(np.uint8) * 255, mode="L").filter(
        ImageFilter.GaussianBlur(max(1.0, min(h, w) * 0.004))), dtype=np.float32) / 255.0
    return {"horizon_y": horizon, "shore_y": shore, "water_mask": water,
            "protected_mask": protected, "cloud_mask": clouds,
            "water_alpha": water_alpha, "cloud_alpha": cloud_alpha,
            "water_fraction": float(water.mean()),
            "protected_water_fraction": float((water_box & protected).sum() / max(1, water_box.sum()))}


def _bilinear_rgb(source: np.ndarray, map_x: np.ndarray, map_y: np.ndarray) -> np.ndarray:
    """Low-memory NumPy bilinear sampler; coordinates are source pixel centers."""
    h, w = source.shape[:2]
    np.clip(map_x, 0, w - 1.001, out=map_x)
    np.clip(map_y, 0, h - 1.001, out=map_y)
    x0 = map_x.astype(np.int32)
    y0 = map_y.astype(np.int32)
    x1 = np.minimum(x0 + 1, w - 1)
    y1 = np.minimum(y0 + 1, h - 1)
    fx = (map_x - x0)[..., None]
    fy = (map_y - y0)[..., None]
    a = source[y0, x0].astype(np.float32)
    b = source[y0, x1].astype(np.float32)
    c = source[y1, x0].astype(np.float32)
    d = source[y1, x1].astype(np.float32)
    top = a + (b - a) * fx
    bottom = c + (d - c) * fx
    return top + (bottom - top) * fy


def _sun_column(rgb: np.ndarray, horizon: int) -> float:
    h, w = rgb.shape[:2]
    gray = _luma(rgb)
    top, bottom = max(0, int(h * 0.35)), min(h, horizon)
    left, right = int(w * 0.25), int(w * 0.75)
    if bottom <= top:
        return w * 0.5
    patch = gray[top:bottom, left:right]
    py, px = np.unravel_index(int(np.argmax(patch)), patch.shape)
    return float(left + px)


def render_landscape_video(image_path: str | Path, output_path: str | Path, *, duration: float = 30.0,
                           fps: int = 24, max_dimension: int = 960, crf: int = 21,
                           label: str = "landscape") -> dict[str, Any]:
    """Render a landscape still as a naturally animated, silent H.264 visual."""
    if duration <= 0 or fps <= 0:
        raise ValueError("duration và fps phải lớn hơn 0")
    image = ImageOps.exif_transpose(Image.open(image_path)).convert("RGB")
    portrait = image.height > image.width
    width, height = ((round(max_dimension * 9 / 16), max_dimension) if portrait
                     else (max_dimension, round(max_dimension * 9 / 16)))
    width -= width % 2
    height -= height % 2
    frame_image = ImageOps.fit(image, (width, height), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    source = np.asarray(frame_image, dtype=np.uint8)
    h, w = source.shape[:2]
    masks = detect_landscape_regions(source)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    water_alpha = masks["water_alpha"]
    cloud_alpha = masks["cloud_alpha"]
    sun_x = _sun_column(source, masks["horizon_y"])
    # Golden reflection follows the sun column and widens toward the foreground.
    reflection_width = w * (0.009 + 0.075 * np.clip(
        (yy - masks["horizon_y"]) / max(1, masks["shore_y"] - masks["horizon_y"]), 0, 1))
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    frame_count = max(1, round(duration * fps))
    command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{w}x{h}", "-r", str(fps), "-i", "pipe:0", "-an", "-frames:v", str(frame_count),
               "-c:v", "libx264", "-preset", "ultrafast", "-crf", str(crf), "-pix_fmt", "yuv420p",
               "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    try:
        for frame_index in range(frame_count):
            t = frame_index / fps
            progress = frame_index / max(1, frame_count - 1)
            zoom = 1.0 + 0.032 * progress
            pan_x = 1.15 * math.sin(progress * math.pi * 0.72)
            pan_y = -0.7 * progress
            map_x = (xx - (w - 1) * 0.5) / zoom + (w - 1) * 0.5 - pan_x
            map_y = (yy - (h - 1) * 0.5) / zoom + (h - 1) * 0.5 - pan_y
            # Two non-synchronous wave components create continuous, low-amplitude ripples.
            wave_x = (1.55 * np.sin(xx * 0.039 + yy * 0.018 - t * 1.65) +
                      0.82 * np.sin(xx * 0.017 - yy * 0.031 + t * 1.08))
            wave_y = 0.48 * np.sin(xx * 0.021 + yy * 0.035 - t * 1.28)
            cloud_dx = 1.9 * np.sin(yy * 0.018 + t * 0.34) + 0.6 * math.sin(t * 0.21)
            map_x += water_alpha * wave_x + cloud_alpha * cloud_dx
            map_y += water_alpha * wave_y
            frame = _bilinear_rgb(source, map_x, map_y)

            # Shimmering reflected light: a soft widening path with a traveling irregular glint.
            reflection_center = sun_x + (yy - masks["horizon_y"]) * 0.025 + math.sin(t * 0.32) * w * 0.004
            distance = (xx - reflection_center) / np.maximum(1.0, reflection_width)
            stripe = np.exp(-distance * distance * 2.2) * water_alpha
            glint = 0.5 + 0.5 * np.sin(xx * 0.11 + yy * 0.29 - t * 3.25 +
                                       0.35 * np.sin(yy * 0.047 + t * 0.7))
            strength = np.clip(stripe * glint * 24.0, 0, 17)
            frame[..., 0] += strength
            frame[..., 1] += strength * 0.72
            frame[..., 2] += strength * 0.30
            raw = np.clip(frame, 0, 255).astype(np.uint8, copy=False)
            try:
                proc.stdin.write(raw.tobytes())
            except BrokenPipeError:
                break
        proc.stdin.close()
        stderr = proc.stderr.read() if proc.stderr else b""
        if proc.stderr:
            proc.stderr.close()
        code = proc.wait()
        if code:
            raise RuntimeError(f"FFmpeg landscape render failed ({code}): {stderr.decode(errors='replace')[-2000:]}")
    except BaseException:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        raise
    return {"path": str(out), "width": w, "height": h, "fps": fps, "duration_seconds": frame_count / fps,
            "frames": frame_count, "horizon_y": masks["horizon_y"], "shore_y": masks["shore_y"],
            "water_fraction": round(masks["water_fraction"], 4),
            "protected_water_fraction": round(masks["protected_water_fraction"], 4),
            "model": "deterministic_numpy_image_warp", "label": label}


# Original offline instrumental motif: slow major/minor ballad chords, sine-string pad,
# plucked piano-like arpeggio and a sparse top line. No samples or network access.
_CHORDS = ((48, 55, 60, 64, 67), (43, 50, 55, 59, 62), (45, 52, 57, 60, 64), (41, 48, 53, 57, 60),
           (48, 55, 60, 64, 67), (43, 50, 55, 59, 62), (45, 52, 57, 60, 64), (41, 48, 53, 57, 60))
_MELODY = (72, 76, 79, 76, 74, 71, 67, 71, 72, 76, 79, 81, 79, 76, 72, 76,
           77, 76, 72, 69, 72, 76, 74, 72, 76, 79, 84, 81, 79, 76, 72, 71)


def write_ballad_track(path: str | Path, duration: float, *, sample_rate: int = 48000) -> Path:
    """Synthesize a soft, royalty-free-by-construction instrumental WAV locally."""
    if duration <= 0:
        raise ValueError("duration phải lớn hơn 0")
    count = int(round(duration * sample_rate))
    mono = np.zeros(count, dtype=np.float32)
    beat = 60.0 / 68.0
    bar = beat * 4
    # Warm held chord voicings, with a fundamental and gentle octave overtone.
    for bar_index, notes in enumerate(_CHORDS):
        start = int(bar_index * bar * sample_rate)
        end = min(count, int((bar_index + 1) * bar * sample_rate))
        if end <= start:
            continue
        t = np.arange(end - start, dtype=np.float32) / sample_rate
        env = (0.72 + 0.28 * np.sin(np.pi * np.clip(t / max(t[-1], 1e-4), 0, 1)))
        pad = np.zeros(end - start, dtype=np.float32)
        for note in notes[1:]:
            frequency = 440.0 * 2.0 ** ((note - 69) / 12.0)
            pad += np.sin(2 * np.pi * frequency * t + note * 0.013).astype(np.float32) * 0.006
            pad += np.sin(2 * np.pi * (frequency * 2.0) * t + 0.17).astype(np.float32) * 0.0011
        bass = 440.0 * 2.0 ** ((notes[0] - 69) / 12.0)
        pad += np.sin(2 * np.pi * bass * t).astype(np.float32) * 0.014
        mono[start:end] += pad * env

    # Gentle broken-chord notes, damped like a soft felted piano.
    arp_order = (0, 2, 1, 3, 2, 4, 3, 2)
    step = beat * 0.5
    arp_count = int(math.ceil(duration / step))
    for event in range(arp_count):
        start_time = event * step
        bar_index = int(start_time / bar) % len(_CHORDS)
        chord = _CHORDS[bar_index]
        note = chord[arp_order[event % len(arp_order)]] + 12
        start = int(start_time * sample_rate)
        length = min(count - start, int(sample_rate * 0.72))
        if length <= 0:
            continue
        t = np.arange(length, dtype=np.float32) / sample_rate
        frequency = 440.0 * 2.0 ** ((note - 69) / 12.0)
        envelope = np.exp(-t * 5.2) * np.minimum(1.0, t * 90.0)
        tone = np.sin(2 * np.pi * frequency * t) + 0.26 * np.sin(2 * np.pi * frequency * 2.01 * t)
        mono[start:start + length] += tone.astype(np.float32) * envelope * 0.035

    # Sparse, slow melody on top; phrase offsets avoid a metronomic feel.
    for event, note in enumerate(_MELODY):
        start_time = event * beat * 0.92 + (0.045 if event % 4 == 2 else 0.0)
        if start_time >= duration:
            break
        start = int(start_time * sample_rate)
        length = min(count - start, int(sample_rate * 0.62))
        t = np.arange(length, dtype=np.float32) / sample_rate
        frequency = 440.0 * 2.0 ** ((note - 69) / 12.0)
        envelope = np.exp(-t * 3.6) * np.minimum(1.0, t * 65.0)
        tone = np.sin(2 * np.pi * frequency * t) + 0.18 * np.sin(2 * np.pi * frequency * 2.0 * t)
        mono[start:start + length] += tone.astype(np.float32) * envelope * 0.020

    fade = min(int(sample_rate * 1.0), count // 3)
    if fade:
        mono[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
        mono[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    mono = np.tanh(mono * 2.4) * 0.78
    stereo = np.empty((count, 2), dtype=np.int16)
    stereo[:, 0] = np.clip(mono * 32767, -32768, 32767).astype(np.int16)
    # A fractional-sample-like micro-delay gives the synthesized pads a subtle stereo width.
    delayed = np.empty_like(mono)
    delayed[0] = mono[0]
    delayed[1:] = mono[:-1]
    stereo[:, 1] = np.clip(delayed * 32767, -32768, 32767).astype(np.int16)
    result = Path(path)
    result.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(result), "wb") as stream:
        stream.setnchannels(2)
        stream.setsampwidth(2)
        stream.setframerate(sample_rate)
        stream.writeframes(stereo.tobytes())
    return result
