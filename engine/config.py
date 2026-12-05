"""Cấu hình engine render."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

PRESETS = {
    "9:16": {"width": 1080, "height": 1920},
    "16:9": {"width": 1920, "height": 1080},
    "1:1": {"width": 1080, "height": 1080},
}

DEFAULTS: dict[str, Any] = {
    "preset": "9:16",
    "fps": 30,
    "duration_seconds": 5,
    "slide_seconds": 2.5,
    "workers": None,
    "ram_reserve_gb": 1.25,
    "ram_per_worker_gb": 1.5,
    "audio_lufs": -15.0,
    "audio_true_peak_db": -1.5,
    "audio_lra": 11.0,
    "x264_preset": "medium",
    "video_crf": 21,
    "font_file": "assets/fonts/Roboto-Regular.ttf",
    "brand_name": "Cờ Đầu",
    "logo_file": None,
    "logo_width": None,
    "logo_position": "top_right",
    "intro_file": None,
    "intro_seconds": 2.0,
    "outro_file": None,
    "outro_seconds": 2.0,
    "temp_dir": ".render-tmp",
    "narration": {
        "enabled": False,
        "provider": "vieneu",
        "mode": "v3turbo",
        "voice": "Minh Quân",
        "text_column": "loi_thoai",
        "include_title": True,
        "include_description": True,
        "include_price": False,
    },
    "subtitles": {
        "enabled": True,
        "font_name": "Roboto",
        "font_height_divisor": 34,
        "margin_v": None,
    },
    "audio_ducking": {
        "enabled": True,
        "music_gain": 0.16,
        "threshold": 0.05,
        "ratio": 12.0,
        "attack_ms": 20.0,
        "release_ms": 650.0,
    },
    "benchmark": {"width": 480, "height": 854, "fps": 24, "duration_seconds": 2},
}


def load_config(path: str | Path | None) -> dict[str, Any]:
    cfg = dict(DEFAULTS)
    # Nested maps are copied and merged to allow a small per-run override.
    for key in ("narration", "subtitles", "audio_ducking", "benchmark"):
        cfg[key] = dict(DEFAULTS[key])
    if path:
        loaded = json.loads(Path(path).read_text(encoding="utf-8"))
        for key, value in loaded.items():
            if key in ("narration", "subtitles", "audio_ducking", "benchmark") and isinstance(value, dict):
                cfg[key] = {**cfg[key], **value}
            else:
                cfg[key] = value
    if cfg["preset"] not in PRESETS:
        raise ValueError(f"Preset không hợp lệ: {cfg['preset']}. Chọn một trong {', '.join(PRESETS)}")
    return cfg


def available_ram_gb() -> float:
    """Return conservative available RAM, respecting a tighter container cgroup limit."""
    host_available: float | None = None
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                host_available = int(line.split()[1]) / 1024 / 1024
                break
    except OSError:
        pass
    if host_available is None:
        try:
            pages = os.sysconf("SC_AVPHYS_PAGES")
            page_size = os.sysconf("SC_PAGE_SIZE")
            host_available = pages * page_size / 1024**3
        except (ValueError, OSError, AttributeError):
            host_available = 2.0

    cgroup_available: float | None = None
    # cgroup v2: memory.max/current; cgroup v1: memory.limit_in_bytes/usage_in_bytes.
    cgroup_pairs = ((Path("/sys/fs/cgroup/memory.max"), Path("/sys/fs/cgroup/memory.current")),
                    (Path("/sys/fs/cgroup/memory/memory.limit_in_bytes"),
                     Path("/sys/fs/cgroup/memory/memory.usage_in_bytes")))
    for limit_path, current_path in cgroup_pairs:
        try:
            limit_text = limit_path.read_text().strip()
            if limit_text == "max":
                continue
            limit = int(limit_text)
            current = int(current_path.read_text().strip())
            # Huge v1 sentinel values mean "unlimited" rather than a real cap.
            if 0 < limit < 2**60:
                cgroup_available = max(0.0, limit - current) / 1024**3
                break
        except (OSError, ValueError):
            continue
    available = min(host_available, cgroup_available) if cgroup_available is not None else host_available
    return round(available, 2)


def choose_workers(config: dict[str, Any], requested: int | None = None) -> tuple[int, dict[str, float | int]]:
    cpus = max(1, os.cpu_count() or 1)
    ram = available_ram_gb()
    reserve = float(config["ram_reserve_gb"])
    per_worker = float(config["ram_per_worker_gb"])
    ram_cap = max(1, int(max(0.0, ram - reserve) // per_worker))
    asked = requested if requested is not None else config.get("workers")
    asked = cpus if asked in (None, 0) else max(1, int(asked))
    chosen = max(1, min(cpus, ram_cap, asked))
    return chosen, {"cpu_count": cpus, "available_ram_gb": round(ram, 2), "ram_reserve_gb": reserve,
                    "ram_per_worker_gb": per_worker, "ram_cap_workers": ram_cap, "requested_workers": asked}
