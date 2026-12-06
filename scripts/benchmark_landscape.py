#!/usr/bin/env python3
"""Reproducible 30-second CPU benchmark for the phong_canh template.

The benchmark intentionally labels itself as a sandbox measurement. It limits
CPU affinity where Linux supports it, samples summed RSS across the render
process tree, and records the host/container limits it can actually observe.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
DEFAULT_FIXTURE = ROOT / "tests" / "fixtures-landscape-sunset.jpg"
DEFAULT_OUTPUT = ROOT / "assets" / "demo"


def set_affinity(cpus: list[int]) -> None:
    if hasattr(os, "sched_setaffinity"):
        os.sched_setaffinity(0, set(cpus))


def _children(pid: int) -> list[int]:
    try:
        with open(f"/proc/{pid}/task/{pid}/children", encoding="ascii") as f:
            return [int(value) for value in f.read().split()]
    except (OSError, ValueError):
        return []


def _process_tree(root_pid: int) -> set[int]:
    pending = [root_pid]
    result: set[int] = set()
    while pending:
        pid = pending.pop()
        if pid in result:
            continue
        result.add(pid)
        pending.extend(_children(pid))
    return result


def _rss_bytes(pid: int) -> int:
    try:
        with open(f"/proc/{pid}/statm", encoding="ascii") as f:
            resident_pages = int(f.read().split()[1])
        return resident_pages * os.sysconf("SC_PAGE_SIZE")
    except (OSError, ValueError, IndexError):
        return 0


def _worker(fixture: Path, output: Path, cpus: list[int]) -> int:
    set_affinity(cpus)
    from engine.cli import run_batch
    from engine.config import load_config

    temp = Path(tempfile.mkdtemp(prefix="landscape-benchmark-input-"))
    image_dir = temp / "images"
    image_dir.mkdir()
    image = image_dir / fixture.name
    shutil.copy2(fixture, image)
    config = load_config(None)
    config.update({
        "preset": "9:16",
        "fps": 24,
        "duration_seconds": 30.0,
        "audio_lufs": -15.0,
        "audio_true_peak_db": -1.5,
        "audio_lra": 11.0,
        "landscape_max_dimension": 960,
        "video_crf": 21,
        "x264_preset": "ultrafast",
        "workers": 1,
        "temp_dir": str(output / ".landscape-tmp"),
    })
    config["narration"]["enabled"] = False
    config["subtitles"]["enabled"] = False
    started = time.perf_counter()
    results, stats = run_batch(
        [{"_index": "1", "tieu_de": "demo-sunset", "mo_ta": "", "gia": ""}],
        "phong_canh", config, image_dir, temp / "ignored-user-music.wav", output, workers=1,
    )
    elapsed = time.perf_counter() - started
    if stats.get("errors") or len(results) != 1:
        raise RuntimeError(f"Render batch failed: {stats}")
    result = {"elapsed_seconds": elapsed, "run_stats": stats, "render": results[0]}
    (output / ".landscape-worker-result.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    shutil.rmtree(temp, ignore_errors=True)
    return 0


def _mem_total_kib() -> int | None:
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                return int(line.split()[1])
    except OSError:
        pass
    return None


def _read_cgroup() -> dict[str, str]:
    locations = [Path("/sys/fs/cgroup"), Path("/sys/fs/cgroup/memory")]
    keys = ["memory.max", "memory.current", "memory.peak", "memory.limit_in_bytes"]
    for base in locations:
        values = {}
        for key in keys:
            try:
                values[key] = (base / key).read_text().strip()
            except OSError:
                continue
        if values:
            return values
    return {"status": "cgroup memory limit/peak files unavailable"}


def _ffprobe(path: Path) -> dict:
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,sample_rate,channels",
        "-of", "json", str(path),
    ], text=True)
    return json.loads(raw)


def _frame_at(path: Path, seconds: float, width: int, height: int) -> np.ndarray:
    raw = subprocess.check_output([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{seconds:.3f}",
        "-i", str(path), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
    ])
    return np.frombuffer(raw, dtype=np.uint8).reshape(height, width, 3)


def _measure_water_motion(media_path: Path, fixture: Path, width: int, height: int) -> dict[str, float]:
    from engine.landscape import detect_landscape_regions

    with Image.open(fixture) as original:
        image = ImageOps.exif_transpose(original).convert("RGB")
        image = ImageOps.fit(image, (width, height), method=Image.Resampling.LANCZOS,
                             centering=(0.5, 0.5))
        masks = detect_landscape_regions(np.asarray(image, dtype=np.uint8))
    first = _frame_at(media_path, 0.3, width, height).astype(np.int16)
    later = _frame_at(media_path, 2.3, width, height).astype(np.int16)
    delta = np.abs(first - later).astype(np.float32).mean(axis=2)
    sky = np.arange(height)[:, None] < masks["horizon_y"]
    return {
        "sample_interval_seconds": 2.0,
        "water_mask_fraction": float(masks["water_fraction"]),
        "mean_absolute_water_delta_rgb_0_255": float(delta[masks["water_mask"]].mean()),
        "mean_absolute_sky_control_delta_rgb_0_255": float(delta[np.broadcast_to(sky, delta.shape)].mean()),
    }


def benchmark(fixture: Path, output: Path) -> Path:
    if not fixture.is_file():
        raise FileNotFoundError(f"Missing fixture: {fixture}")
    output.mkdir(parents=True, exist_ok=True)
    available = sorted(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else []
    cpus = available[:2] if available else []
    log_path = None
    with tempfile.TemporaryDirectory(prefix="landscape-benchmark-log-") as log_dir:
        log_path = Path(log_dir) / "worker.log"
        command = [sys.executable, str(Path(__file__).resolve()), "--worker",
                   "--fixture", str(fixture), "--output", str(output),
                   "--cpus", ",".join(map(str, cpus))]
        preexec = (lambda: set_affinity(cpus)) if cpus and hasattr(os, "sched_setaffinity") else None
        started = time.perf_counter()
        proc = subprocess.Popen(command, cwd=ROOT, stdout=log_path.open("wb"),
                                stderr=subprocess.STDOUT, preexec_fn=preexec)
        peak_tree_rss = 0
        samples = 0
        while proc.poll() is None:
            total = sum(_rss_bytes(pid) for pid in _process_tree(proc.pid))
            peak_tree_rss = max(peak_tree_rss, total)
            samples += 1
            time.sleep(0.10)
        total = sum(_rss_bytes(pid) for pid in _process_tree(proc.pid))
        peak_tree_rss = max(peak_tree_rss, total)
        outer_elapsed = time.perf_counter() - started
        if proc.returncode:
            details = log_path.read_text(errors="replace")[-6000:]
            raise RuntimeError(f"Benchmark worker exited {proc.returncode}:\n{details}")

    worker_path = output / ".landscape-worker-result.json"
    result = json.loads(worker_path.read_text(encoding="utf-8"))
    worker_path.unlink(missing_ok=True)
    media_path = Path(result["render"]["path"])
    if not media_path.is_file():
        raise FileNotFoundError(f"Render output missing: {media_path}")
    canonical_media = output / "landscape-sunset.mp4"
    if media_path != canonical_media:
        canonical_media.unlink(missing_ok=True)
        media_path.replace(canonical_media)
        media_path = canonical_media
        result["render"]["path"] = str(media_path)
    media = _ffprobe(media_path)
    streams = media["streams"]
    video = next(stream for stream in streams if stream["codec_type"] == "video")
    audio = next(stream for stream in streams if stream["codec_type"] == "audio")
    water_motion = _measure_water_motion(media_path, fixture, int(video["width"]), int(video["height"]))
    stats = result["run_stats"]
    item = result["render"]
    summary = {
        "measurement_timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "measurement_scope": "Manus cloud sandbox; NOT the user's target VPS",
        "host": {
            "platform": platform.platform(),
            "python": sys.version.split()[0],
            "logical_cpus_visible": os.cpu_count(),
            "allowed_affinity_before_limit": available,
            "render_affinity_cpus": cpus,
            "host_mem_total_kib": _mem_total_kib(),
            "cgroup_memory": _read_cgroup(),
            "nvidia_smi_available": bool(shutil.which("nvidia-smi")),
            "nvidia_device_nodes": [str(p) for p in Path("/dev").glob("nvidia*")],
            "dev_shm_bytes": shutil.disk_usage("/dev/shm").total if Path("/dev/shm").exists() else None,
        },
        "benchmark": {
            "template": "phong_canh",
            "duration_requested_seconds": 30,
            "fps_requested": 24,
            "max_dimension": 960,
            "workers": 1,
            "video_crf": 21,
            "x264_preset": "ultrafast",
            "elapsed_run_batch_seconds": round(result["elapsed_seconds"], 3),
            "elapsed_parent_wall_seconds": round(outer_elapsed, 3),
            "run_stats": stats,
            "process_tree_peak_sampled_rss_bytes": peak_tree_rss,
            "process_tree_peak_sampled_rss_mib": round(peak_tree_rss / (1024 ** 2), 2),
            "rss_sampling_interval_seconds": 0.1,
            "rss_samples": samples,
            "rss_method": "sum of process RSS from /proc/<pid>/statm for worker and descendants; periodic samples, may miss sub-100ms spikes and counts shared pages per process",
            "limitations": [
                "Affinity limits the job to two logical CPUs but does not reproduce shared-host contention.",
                "The sandbox has no observable cgroup memory limit here; this does not simulate a 6 GB VPS cap.",
                "The sandbox filesystem, mmap behavior, /dev/shm size, memory, and CPU scheduling can differ from the target VPS.",
                "No diffusion image-to-video model was downloaded or benchmarked.",
            ],
        },
        "output": {
            "path": str(media_path.relative_to(ROOT)) if media_path.is_relative_to(ROOT) else str(media_path),
            "file_size_bytes": media_path.stat().st_size,
            "width": video.get("width"),
            "height": video.get("height"),
            "fps": video.get("avg_frame_rate"),
            "video_codec": video.get("codec_name"),
            "audio_codec": audio.get("codec_name"),
            "audio_sample_rate": audio.get("sample_rate"),
            "audio_channels": audio.get("channels"),
            "duration_seconds": float(media["format"]["duration"]),
            "integrated_lufs_measured_on_aac": float(item["analysis"]["input_i"]),
            "loudnorm_target_lufs": item["target_lufs"],
            "no_narration": not item.get("has_narration", True),
            "no_subtitles": not item.get("has_subtitles", True),
            "water_fraction": item["landscape"]["water_fraction"],
            "protected_water_fraction": item["landscape"]["protected_water_fraction"],
            "horizon_y": item["landscape"]["horizon_y"],
            "shore_y": item["landscape"]["shore_y"],
            "water_motion_sample": water_motion,
        },
        "input_fixture": str(fixture.relative_to(ROOT)) if fixture.is_relative_to(ROOT) else str(fixture),
    }
    benchmark_path = output / "landscape-sunset-benchmark.json"
    benchmark_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    shutil.rmtree(output / ".landscape-tmp", ignore_errors=True)
    return benchmark_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--cpus", default="")
    args = parser.parse_args()
    if args.worker:
        cpus = [int(value) for value in args.cpus.split(",") if value]
        return _worker(args.fixture.resolve(), args.output.resolve(), cpus)
    report = benchmark(args.fixture.resolve(), args.output.resolve())
    print(report.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
