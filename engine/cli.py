"""Lệnh CLI cho Video Hàng Loạt."""
from __future__ import annotations

import argparse
import csv
import json
import logging
import os
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Callable

from .alignment import transcribe_word_timings
from .config import PRESETS, choose_workers, load_config
from .renderer import render_one
from .speech import script_for_row, synthesize_batch

ROOT = Path(__file__).resolve().parents[1]
LOG = logging.getLogger("video_hang_loat")
REQUIRED_COLUMNS = {"tieu_de", "mo_ta", "gia"}
TEMPLATES = {"slideshow", "product_card", "text_video", "phong_canh"}


def read_rows(csv_path: Path) -> list[dict[str, str]]:
    csv_path = Path(csv_path)
    with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        headers = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - headers
        if missing:
            raise ValueError(f"CSV thiếu cột bắt buộc: {', '.join(sorted(missing))}")
        rows = []
        for index, row in enumerate(reader, 1):
            cleaned = {str(k): (v or "").strip() for k, v in row.items() if k}
            cleaned["_index"] = str(index)
            if not any(cleaned.get(key, "") for key in REQUIRED_COLUMNS):
                continue
            rows.append(cleaned)
        if not rows:
            raise ValueError("CSV không có dòng dữ liệu hợp lệ.")
        return rows


def run_batch(rows: list[dict[str, str]], template: str, config: dict[str, Any], images: Path | None,
              music: Path, out: Path, workers: int | None = None,
              progress_callback: Callable[[dict[str, Any]], None] | None = None) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if template not in TEMPLATES:
        raise ValueError(f"Mẫu không hợp lệ: {template}")
    chosen, detail = choose_workers(config, workers)
    config = dict(config)
    config["_dimensions"] = config.get("_dimensions", PRESETS[config["preset"]])
    out.mkdir(parents=True, exist_ok=True)
    temp_root = Path(config["temp_dir"])
    if not temp_root.is_absolute():
        temp_root = ROOT / temp_root
    temp_root.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    tts_elapsed = 0.0
    tts_map: dict[str, dict[str, Any]] = {}

    def notify(event: dict[str, Any]) -> None:
        if progress_callback:
            try:
                progress_callback(event)
            except Exception:
                LOG.exception("Không ghi được tiến độ batch")

    # Heavy speech model is initialized once in the parent and used serially. Render
    # processes receive ready WAVs; they never load a model or multiply its RAM use.
    if config.get("narration", {}).get("enabled", False) and template != "phong_canh":
        tts_started = time.perf_counter()
        with tempfile.TemporaryDirectory(prefix="batch-tts-", dir=temp_root) as batch_dir:
            try:
                tts_map, tts_errors = synthesize_batch(rows, config, Path(batch_dir), progress_callback=notify)
                errors.extend(tts_errors)
            except Exception as exc:
                errors.extend(f"{r.get('_index')}:{r.get('tieu_de', '')}: TTS không khởi tạo được: {exc}" for r in rows)
                print(f"LỖI khởi tạo TTS: {exc}", file=sys.stderr, flush=True)
            tts_elapsed = time.perf_counter() - tts_started
            if config.get("subtitles", {}).get("timing_provider") == "whisper.cpp":
                for position, row in enumerate(rows, 1):
                    index = str(row.get("_index", "0"))
                    narration = tts_map.get(index)
                    if not narration:
                        continue
                    try:
                        aligned = transcribe_word_timings(Path(narration["path"]), config, ROOT,
                                                          expected_text=str(narration.get("text", "")))
                        narration["word_timings"] = aligned["words"]
                        narration["alignment"] = {key: value for key, value in aligned.items() if key != "words"}
                        notify({"stage": "alignment", "index": int(index), "current": position, "total": len(rows),
                                "status": "done", "message": f"Đã căn từ bằng Whisper cho video {position}/{len(rows)}"})
                    except Exception as exc:
                        message = f"{index}:{row.get('tieu_de', '')}: Whisper không tạo được word timestamps: {exc}"
                        errors.append(message)
                        tts_map.pop(index, None)
                        notify({"stage": "alignment", "index": int(index), "current": position, "total": len(rows),
                                "status": "failed", "message": str(exc)})
            tasks = []
            for row in rows:
                narration = tts_map.get(str(row.get("_index", "0")))
                if config.get("narration", {}).get("enabled") and not narration:
                    continue
                task = {"row": row, "template": template, "config": config,
                        "images_dir": str(images) if images else None, "music": str(music),
                        "output_dir": str(out), "project_root": str(ROOT)}
                if narration:
                    task["narration"] = narration
                tasks.append(task)
            chosen = min(chosen, max(1, len(tasks)))
            detail.update({"effective_workers": chosen, "tts_provider": config["narration"].get("provider"),
                           "tts_jobs": len(tts_map), "tts_elapsed_seconds": round(tts_elapsed, 3)})
            print(f"Mẻ {len(rows)} video | mẫu={template} | preset={config['preset']} | worker={chosen}/{detail['cpu_count']} | RAM khả dụng={detail['available_ram_gb']} GiB", flush=True)
            for task in tasks:
                notify({"stage": "render", "index": int(task["row"].get("_index", "0")),
                        "status": "running", "message": "Đang dựng video"})
            if tasks:
                with ProcessPoolExecutor(max_workers=chosen) as pool:
                    futures = {pool.submit(render_one, task): task["row"] for task in tasks}
                    for future in as_completed(futures):
                        row = futures[future]
                        try:
                            item = future.result()
                            results.append(item)
                            print(f"Hoàn tất [{len(results)+len(errors)}/{len(rows)}] {Path(item['path']).name}", flush=True)
                            notify({"stage": "render", "index": int(item["index"]), "status": "done",
                                    "done": len(results) + len(errors), "total": len(rows), "result": item,
                                    "message": "Video đã hoàn tất"})
                        except Exception as exc:
                            message = f"{row.get('_index')}:{row.get('tieu_de')}: {exc}"
                            errors.append(message)
                            LOG.exception("Lỗi render dòng %s", row.get("_index"))
                            print(f"LỖI [{len(results)+len(errors)}/{len(rows)}] {message}", file=sys.stderr, flush=True)
                            notify({"stage": "render", "index": int(row.get("_index", "0")), "status": "failed",
                                    "done": len(results) + len(errors), "total": len(rows), "error": message,
                                    "message": "Không dựng được video"})
    else:
        tasks = [{"row": row, "template": template, "config": config,
                  "images_dir": str(images) if images else None, "music": str(music),
                  "output_dir": str(out), "project_root": str(ROOT)} for row in rows]
        chosen = min(chosen, max(1, len(tasks)))
        detail["effective_workers"] = chosen
        print(f"Mẻ {len(tasks)} video | mẫu={template} | preset={config['preset']} | worker={chosen}/{detail['cpu_count']} | RAM khả dụng={detail['available_ram_gb']} GiB", flush=True)
        for task in tasks:
            notify({"stage": "render", "index": int(task["row"].get("_index", "0")),
                    "status": "running", "message": "Đang dựng video"})
        with ProcessPoolExecutor(max_workers=chosen) as pool:
            futures = {pool.submit(render_one, task): task["row"] for task in tasks}
            for future in as_completed(futures):
                row = futures[future]
                try:
                    item = future.result()
                    results.append(item)
                    print(f"Hoàn tất [{len(results)+len(errors)}/{len(tasks)}] {Path(item['path']).name}", flush=True)
                    notify({"stage": "render", "index": int(item["index"]), "status": "done",
                            "done": len(results) + len(errors), "total": len(tasks), "result": item,
                            "message": "Video đã hoàn tất"})
                except Exception as exc:
                    message = f"{row.get('_index')}:{row.get('tieu_de')}: {exc}"
                    errors.append(message)
                    LOG.exception("Lỗi render dòng %s", row.get("_index"))
                    print(f"LỖI [{len(results)+len(errors)}/{len(tasks)}] {message}", file=sys.stderr, flush=True)
                    notify({"stage": "render", "index": int(row.get("_index", "0")), "status": "failed",
                            "done": len(results) + len(errors), "total": len(tasks), "error": message,
                            "message": "Không dựng được video"})
    elapsed = time.perf_counter() - started
    stats = {**detail, "elapsed_seconds": round(elapsed, 3), "jobs": len(rows),
             "rendered_jobs": len(results), "errors": errors,
             "queue_design": "VieNeu TTS serial parent preflight -> bounded ProcessPoolExecutor for per-video FFmpeg render"}
    return sorted(results, key=lambda r: r["index"]), stats


def run_batches(rows: list[dict[str, str]], template: str, config: dict[str, Any], images: Path | None,
                music: Path, out: Path, batch_size: int, workers: int | None = None,
                progress_callback: Callable[[dict[str, Any]], None] | None = None
                ) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Run bounded chunks sequentially, with a callback between completed batches.

    Each chunk completes TTS, Whisper alignment and its bounded render pool before
    the next chunk is submitted. The callback therefore has a safe point to persist
    progress and publish a per-batch download before later work starts.
    """
    if not rows:
        raise ValueError("Hàng đợi không có video để chạy.")
    if not isinstance(batch_size, int) or batch_size < 1:
        raise ValueError("Số video mỗi đợt phải là số nguyên dương.")
    batch_count = (len(rows) + batch_size - 1) // batch_size
    started = time.perf_counter()
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    batches: list[dict[str, Any]] = []
    last_stats: dict[str, Any] = {}
    completed_before = 0

    def emit(event: dict[str, Any]) -> None:
        if progress_callback:
            # Batch boundary callbacks are deliberately not swallowed: the caller
            # must persist/publish the finished batch before the next one begins.
            progress_callback(event)

    for batch_number, offset in enumerate(range(0, len(rows), batch_size), 1):
        batch_rows = rows[offset:offset + batch_size]
        start_index = int(batch_rows[0].get("_index", offset + 1))
        end_index = int(batch_rows[-1].get("_index", offset + len(batch_rows)))
        emit({"stage": "batch", "status": "running", "batch_number": batch_number,
              "batch_count": batch_count, "batch_size": len(batch_rows),
              "start_index": start_index, "end_index": end_index,
              "overall_done": completed_before})
        batch_started = time.perf_counter()

        def scoped_progress(event: dict[str, Any]) -> None:
            if not progress_callback:
                return
            enriched = {**event, "batch_number": batch_number, "batch_count": batch_count,
                        "batch_size": len(batch_rows), "start_index": start_index,
                        "end_index": end_index, "batch_offset": completed_before}
            if event.get("stage") == "render" and event.get("done") is not None:
                enriched["overall_done"] = completed_before + int(event["done"])
            progress_callback(enriched)

        batch_results, batch_stats = run_batch(batch_rows, template, config, images, music, out,
                                               workers, scoped_progress if progress_callback else None)
        batch_elapsed = time.perf_counter() - batch_started
        results.extend(batch_results)
        batch_errors = list(batch_stats.get("errors", []))
        errors.extend(batch_errors)
        batch_record = {
            "batch_number": batch_number, "batch_count": batch_count,
            "batch_size": len(batch_rows), "start_index": start_index, "end_index": end_index,
            "overall_done_start": completed_before,
            "overall_done_end": completed_before + len(batch_rows),
            "success_count": len(batch_results), "failure_count": len(batch_rows) - len(batch_results),
            "elapsed_seconds": round(batch_elapsed, 3),
            "tts_elapsed_seconds": round(float(batch_stats.get("tts_elapsed_seconds", 0.0)), 3),
            "effective_workers": int(batch_stats.get("effective_workers", 1)),
            "errors": batch_errors,
        }
        batches.append(batch_record)
        completed_before += len(batch_rows)
        last_stats = batch_stats
        emit({"stage": "batch", "status": "completed", **batch_record,
              "overall_done": completed_before, "results": batch_results})

    elapsed = time.perf_counter() - started
    stats = {**last_stats, "elapsed_seconds": round(elapsed, 3), "jobs": len(rows),
             "rendered_jobs": len(results), "errors": errors,
             "batch_size": batch_size, "batch_count": batch_count, "batches": batches,
             "tts_elapsed_seconds": round(sum(float(b.get("tts_elapsed_seconds", 0.0)) for b in batches), 3),
             "queue_design": "sequential bounded batches -> VieNeu TTS -> Whisper alignment -> bounded ProcessPoolExecutor per batch; completed-batch callback runs before the next batch starts"}
    stats["effective_workers"] = max((b["effective_workers"] for b in batches), default=1)
    return sorted(results, key=lambda item: item["index"]), stats


def verify_video(path: Path) -> dict[str, Any]:
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,sample_rate,channels",
                        "-show_entries", "format=duration", "-of", "json", str(path)], capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"ffprobe lỗi: {p.stderr}")
    data = json.loads(p.stdout)
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if len(streams) != 2 or not video or not audio:
        raise AssertionError(f"Cần đúng hai stream video+audio, thấy: {streams}")
    loudnorm = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0",
                               "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json",
                               "-f", "null", "-"], capture_output=True, text=True)
    measurements = re.findall(r"\{\s*\"input_i\"[\s\S]*?\}", loudnorm.stderr)
    if loudnorm.returncode or not measurements:
        raise RuntimeError(f"Không đọc được phép đo FFmpeg loudnorm: {loudnorm.stderr[-1200:]}")
    try:
        loudnorm_data = json.loads(measurements[-1])
        integrated = float(loudnorm_data["input_i"])
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Giá trị input_i loudnorm không hợp lệ: {measurements[-1]}") from exc
    ebur128 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0",
                              "-af", "ebur128=framelog=verbose", "-f", "null", "-"], capture_output=True, text=True)
    ebur_values = re.findall(r"\bI:\s*(-?\d+(?:\.\d+)?)\s*LUFS", ebur128.stderr)
    ebur_integrated = float(ebur_values[-1]) if ebur_values else None
    if video.get("codec_name") != "h264" or audio.get("codec_name") != "aac":
        raise AssertionError(f"Codec đầu ra không đúng H.264/AAC: {streams}")
    return {"file": str(path), "video_codec": video.get("codec_name"), "audio_codec": audio.get("codec_name"),
            "width": video.get("width"), "height": video.get("height"), "audio_rate": audio.get("sample_rate"),
            "audio_channels": audio.get("channels"), "duration_seconds": round(float(data["format"]["duration"]), 3),
            "stream_count": len(streams), "has_video_and_audio": True, "integrated_lufs": integrated,
            "loudness_method": "FFmpeg loudnorm input_i measurement on final AAC stream",
            "loudnorm_measurement": loudnorm_data, "ebur128_integrated_lufs": ebur_integrated}


def command_render(args: argparse.Namespace) -> int:
    config = load_config(args.config)
    config["preset"] = args.preset or config["preset"]
    music_path = Path(args.music).resolve() if args.music else ROOT / "assets" / "demo" / "landscape-music-generated.wav"
    if args.template == "phong_canh":
        if args.workers not in (None, 1):
            raise ValueError("Mẫu phong_canh dùng một worker để giữ tải CPU/RAM thấp.")
        config.update({"duration_seconds": args.duration if args.duration is not None else 30.0,
                       "fps": args.fps if args.fps is not None else 24,
                       "audio_lufs": -15.0, "audio_true_peak_db": -1.5, "audio_lra": 11.0,
                       "landscape_max_dimension": 960, "workers": 1})
        config.setdefault("narration", {})["enabled"] = False
        config.setdefault("subtitles", {})["enabled"] = False
    else:
        if not args.music:
            raise ValueError("Mẫu này cần --music; chỉ phong_canh tự tạo nhạc offline.")
        if args.duration is not None:
            config["duration_seconds"] = args.duration
        if args.fps is not None:
            config["fps"] = args.fps
    if args.narration is not None:
        config["narration"]["enabled"] = args.narration
    if args.voice:
        config["narration"]["voice"] = args.voice
    rows = read_rows(Path(args.csv).resolve())
    if args.limit:
        rows = rows[:args.limit]
    render_workers = 1 if args.template == "phong_canh" else args.workers
    results, stats = run_batch(rows, args.template, config, Path(args.images).resolve() if args.images else None,
                               music_path, Path(args.output).resolve(), render_workers)
    summary = {"results": results, "run": stats}
    (Path(args.output).resolve() / "render-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    return 1 if stats["errors"] else 0


def command_sample(args: argparse.Namespace) -> int:
    from .demo import create_demo
    demo = create_demo(ROOT / "assets" / "demo")
    base = load_config(args.config)
    base["narration"]["enabled"] = False
    plans = [("slideshow", "9:16"), ("product_card", "16:9"), ("text_video", "1:1")]
    all_results = []
    reports = []
    for template, preset in plans:
        cfg = dict(base)
        cfg["preset"] = preset
        cfg["duration_seconds"] = args.duration
        cfg["slide_seconds"] = args.duration / 2
        if template == "product_card":
            cfg["logo_file"] = demo["logo"]
        rows = read_rows(Path(demo["csv"]))[:1]
        out = ROOT / "assets" / "demo" / "output" / f"{template}-{preset.replace(':','x')}"
        result, stats = run_batch(rows, template, cfg, Path(demo["images"]), Path(demo["music"]), out, args.workers)
        if stats["errors"]:
            raise RuntimeError(f"Render demo thất bại: {stats['errors']}")
        check = verify_video(Path(result[0]["path"]))
        target = PRESETS[preset]
        if (check["width"], check["height"]) != (target["width"], target["height"]):
            raise AssertionError(f"Sai kích thước: {check}")
        if abs(check["integrated_lufs"] - cfg["audio_lufs"]) > 1:
            raise AssertionError(f"LUFS ngoài dung sai ±1: {check}")
        all_results.extend(result)
        reports.append({"template": template, "preset": preset, "run": stats, "verification": check,
                        "lufs_delta_from_target": round(check["integrated_lufs"]-cfg["audio_lufs"], 2)})
    report = {"description": "Ba video demo; một mẫu cho mỗi template và một preset khác nhau.", "videos": reports}
    report_path = ROOT / "assets" / "demo" / "sample-verification.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


def command_benchmark(args: argparse.Namespace) -> int:
    from .demo import create_demo
    demo = create_demo(ROOT / "assets" / "demo")
    cfg = load_config(args.config)
    cfg["narration"]["enabled"] = False
    bench = cfg["benchmark"]
    cfg.update({"preset": "9:16", "fps": int(bench["fps"]), "duration_seconds": float(bench["duration_seconds"]),
                "slide_seconds": float(bench["duration_seconds"])})
    cfg["_dimensions"] = {"width": int(bench["width"]), "height": int(bench["height"])}
    seed = read_rows(Path(demo["csv"]))[0]
    rows = []
    for i in range(args.count):
        row = dict(seed)
        row["_index"] = str(i + 1)
        row["tieu_de"] = f"{seed['tieu_de']} {i+1:02d}"
        rows.append(row)
    root = ROOT / "benchmarks" / time.strftime("%Y%m%d-%H%M%S")
    baseline, serial = run_batch(rows, "text_video", cfg, None, Path(demo["music"]), root / "sequential", 1)
    max_workers, detail = choose_workers(cfg, args.workers)
    parallel, concurrent = run_batch(rows, "text_video", cfg, None, Path(demo["music"]), root / "parallel", max_workers)
    speedup = round(serial["elapsed_seconds"] / concurrent["elapsed_seconds"], 2) if concurrent["elapsed_seconds"] else None
    report = {"batch_size": args.count, "template": "text_video", "profile": {"width": bench["width"], "height": bench["height"],
               "fps": bench["fps"], "duration_seconds": bench["duration_seconds"], "encoder_preset": cfg["x264_preset"], "crf": cfg["video_crf"]},
              "system": detail, "sequential": serial, "parallel": concurrent, "speedup": speedup,
              "outputs": {"sequential": len(baseline), "parallel": len(parallel)}, "output_dir": str(root)}
    (root / "benchmark-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if serial["errors"] or concurrent["errors"] else 0


def command_qa20(args: argparse.Namespace) -> int:
    """Render and measure one 20-video narrated batch, including intro/outro and ducking."""
    from .demo import create_demo
    demo = create_demo(ROOT / "assets" / "demo")
    qa_dir = ROOT / "reports" / "stage2-batch20"
    qa_dir.mkdir(parents=True, exist_ok=True)
    media_dir = qa_dir / "media"
    media_dir.mkdir(exist_ok=True)
    font = ROOT / "assets" / "fonts" / "Roboto-Regular.ttf"
    intro = media_dir / "intro.mp4"
    outro = media_dir / "outro.mp4"
    for target, colour, message in ((intro, "0x10243A", "CỜ ĐẦU · VIDEO HÀNG LOẠT"),
                                    (outro, "0x214D55", "CẢM ƠN BẠN ĐÃ XEM")):
        textfile = media_dir / f"{target.stem}.txt"
        textfile.write_text(message, encoding="utf-8")
        vf = f"drawtext=fontfile='{font}':textfile='{textfile}':fontcolor=white:fontsize=30:x=(w-text_w)/2:y=(h-text_h)/2"
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                        f"color=c={colour}:s=480x854:r=24:d=0.8", "-vf", vf, "-an", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-r", "24", str(target)], check=True)
    csv_path = qa_dir / "products-20.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["tieu_de", "mo_ta", "gia"])
        writer.writeheader()
        for i in range(1, 21):
            writer.writerow({"tieu_de": f"Sản phẩm kiểm thử {i:02d}",
                             "mo_ta": f"Mẻ hai mươi video, mô tả dòng {i:02d}, lồng tiếng tiếng Việt.",
                             "gia": f"{100+i}.000 đồng"})
    rows = read_rows(csv_path)
    config = load_config(args.config)
    config.update({"preset": "9:16", "fps": 24, "duration_seconds": 2.5,
                   "logo_file": demo["logo"], "intro_file": str(intro), "outro_file": str(outro),
                   "x264_preset": "ultrafast", "video_crf": 28, "audio_lufs": -15.0})
    config["_dimensions"] = {"width": 480, "height": 854}
    config["narration"].update({"enabled": True, "provider": "vieneu", "mode": "v3turbo",
                                "voice": args.voice or "Minh Quân", "include_title": True,
                                "include_description": True, "include_price": False})
    out = qa_dir / "videos"
    started = time.perf_counter()
    results, run = run_batch(rows, "text_video", config, None, Path(demo["music"]), out, args.workers)
    elapsed = time.perf_counter() - started
    summary_file = out / "render-summary.json"
    (out).mkdir(exist_ok=True, parents=True)
    (out / "render-summary.json").write_text(json.dumps({"results": results, "run": run}, ensure_ascii=False, indent=2), encoding="utf-8")
    if run["errors"] or len(results) != 20:
        raise RuntimeError(f"Mẻ QA thất bại: {len(results)}/20; lỗi={run['errors']}")
    csv_by_index = {int(row["_index"]): row for row in rows}
    checks = []
    for item in results:
        path = Path(item["path"])
        checked = verify_video(path)
        row = csv_by_index[item["index"]]
        expected_text = script_for_row(row, config["narration"])
        timing = json.loads(Path(item["word_timings"]).read_text(encoding="utf-8"))
        text_matches = item["narration_text"] == expected_text
        words_match = [w["word"] for w in timing["subtitle_words"]] == item["narration_text"].split()
        timing_contiguous = all(abs(timing["subtitle_words"][i]["end"] - timing["subtitle_words"][i+1]["start"]) < 0.02
                                for i in range(len(timing["subtitle_words"])-1))
        sync_window_ok = abs(timing["subtitle_words"][-1]["end"] -
                             (item["intro_seconds"] + item["narration_duration_seconds"])) < 0.03
        duck_ok = item["ducking_reduction_db"] is not None and item["ducking_reduction_db"] < -1.0
        if not (text_matches and words_match and timing_contiguous and sync_window_ok and duck_ok):
            raise AssertionError(f"Kiểm chứng thất bại ở video {item['index']}: text={text_matches}, words={words_match}, contiguous={timing_contiguous}, sync={sync_window_ok}, duck={item['ducking_reduction_db']}")
        if not checked["has_video_and_audio"] or checked["stream_count"] != 2:
            raise AssertionError(f"Video thiếu stream tại dòng {item['index']}: {checked}")
        checks.append({**checked, "index": item["index"], "csv_script_match": text_matches,
                       "subtitle_word_count": len(timing["subtitle_words"]), "subtitle_word_sequence_matches": words_match,
                       "subtitle_timing_contiguous": timing_contiguous, "subtitle_within_voice_interval": sync_window_ok,
                       "subtitle_timing_method": timing["timing_method"],
                       "ducking_reduction_db": item["ducking_reduction_db"],
                       "intro_seconds": item["intro_seconds"], "outro_seconds": item["outro_seconds"]})
    report = {"batch": 20, "success": len(checks), "failed": 0, "workers": run["effective_workers"],
              "system": {k: run[k] for k in ("cpu_count", "available_ram_gb", "ram_reserve_gb", "ram_per_worker_gb", "ram_cap_workers")},
              "tts": {"provider": "VieNeu-TTS v3 Turbo", "voice": config["narration"]["voice"],
                      "mode": config["narration"]["mode"], "tts_seconds": run.get("tts_elapsed_seconds")},
              "elapsed_seconds": round(elapsed, 3), "mean_integrated_lufs": round(sum(c["integrated_lufs"] for c in checks)/len(checks), 2),
              "min_lufs": min(c["integrated_lufs"] for c in checks), "max_lufs": max(c["integrated_lufs"] for c in checks),
              "mean_ducking_reduction_db": round(sum(c["ducking_reduction_db"] for c in checks)/len(checks), 2),
              "verification_method": {"streams": "ffprobe exactly one H.264 video and one AAC audio stream",
                                      "lufs": "FFmpeg ebur128 integrated loudness",
                                      "csv": "narration input string compared exactly with the configured script composed from CSV fields",
                                      "subtitles": "word sequence + gap-free timing window compared with measured WAV and intro offset; word edges are text-duration estimates, not forced alignment",
                                      "ducking": "sidechain-compressed music stem RMS compared with source music RMS times configured gain during narration"},
              "videos": checks, "output_dir": str(out), "csv": str(csv_path)}
    report_path = qa_dir / "stage2-batch20-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"Báo cáo kiểm thử: {report_path}")
    return 0


def command_credits(_: argparse.Namespace) -> int:
    data = json.loads((ROOT / "engine" / "credits.json").read_text(encoding="utf-8"))
    print(f"{data['title']}\n")
    for item in data["items"]:
        print(f"- {item['name']} | {item['license']} | {item['role']}\n  {item['url']}")
    print("\nFont Be Vietnam Pro theo SIL OFL 1.1 được phép nếu ghi nhận đầy đủ; dự án giữ Roboto Apache-2.0 hiện tại.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="video-hang-loat", description="Engine render video hàng loạt bằng Python + FFmpeg")
    parser.add_argument("--config", default=str(ROOT / "config.example.json"), help="File cấu hình JSON")
    sub = parser.add_subparsers(dest="command", required=True)
    render = sub.add_parser("render", help="Render CSV theo một mẫu")
    render.add_argument("--template", choices=sorted(TEMPLATES), required=True)
    render.add_argument("--csv", required=True)
    render.add_argument("--images", help="Thư mục ảnh (cần cho slideshow/thẻ sản phẩm)")
    render.add_argument("--music", help="Tệp nhạc đầu vào (không cần cho phong_canh)")
    render.add_argument("--output", required=True)
    render.add_argument("--preset", choices=sorted(PRESETS))
    render.add_argument("--workers", type=int)
    render.add_argument("--duration", type=float, help="Thời lượng giây; mặc định phong_canh là 30")
    render.add_argument("--fps", type=int, help="FPS; mặc định phong_canh là 24")
    render.add_argument("--limit", type=int)
    render.add_argument("--narration", action=argparse.BooleanOptionalAction, default=None,
                        help="Bật/tắt TTS theo cấu hình; --no-narration giữ nhánh Stage1")
    render.add_argument("--voice", help="Tên voice preset của VieNeu")
    render.set_defaults(func=command_render)
    sample = sub.add_parser("sample", help="Sinh tài nguyên demo, render và xác minh 3 video")
    sample.add_argument("--duration", type=float, default=5)
    sample.add_argument("--workers", type=int)
    sample.set_defaults(func=command_sample)
    bench = sub.add_parser("benchmark", help="So sánh queue tuần tự và song song")
    bench.add_argument("--count", type=int, default=20)
    bench.add_argument("--workers", type=int)
    bench.set_defaults(func=command_benchmark)
    qa = sub.add_parser("qa20", help="Tạo/kiểm chứng mẻ 20 video có TTS, subtitle, ducking và intro/outro")
    qa.add_argument("--workers", type=int)
    qa.add_argument("--voice")
    qa.set_defaults(func=command_qa20)
    credits = sub.add_parser("credits", help="Hiển thị Bản quyền & Nguồn tài nguyên")
    credits.set_defaults(func=command_credits)
    verify = sub.add_parser("verify", help="Kiểm tra đúng hai stream, codec, kích thước, thời lượng và LUFS")
    verify.add_argument("files", nargs="+", help="Một hoặc nhiều MP4")
    verify.set_defaults(func=lambda a: (print(json.dumps([verify_video(Path(p).resolve()) for p in a.files], ensure_ascii=False, indent=2)) or 0))
    return parser


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    args = build_parser().parse_args()
    try:
        return args.func(args)
    except KeyboardInterrupt:
        print("Đã dừng theo yêu cầu.", file=sys.stderr)
        return 130
    except Exception as exc:
        LOG.exception("Tác vụ thất bại")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
