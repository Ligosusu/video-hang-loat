#!/usr/bin/env python3
"""Render and audit 20 Stage 3 videos as sequential Standard batches (10/2)."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import zipfile
from contextlib import contextmanager
from datetime import timedelta
from pathlib import Path
from typing import Any
from unittest.mock import patch
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from engine.alignment import WHISPER_VERSION, DEFAULT_MODEL  # noqa: E402
from engine.cli import read_rows, run_batches, verify_video  # noqa: E402
from engine.config import load_config, choose_workers  # noqa: E402
from engine.speech import script_for_row  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from webapp import main as web_main  # noqa: E402

QA = ROOT / "reports" / "stage3-batch20"
UI_CHECKS = QA / "ui-business-checklist.json"
INPUT = ROOT / "reports" / "stage2-batch20" / "products-20.csv"
MUSIC = ROOT / "assets" / "demo" / "background-demo.wav"
VIDEO_DIR = QA / "videos"
CAPTION_DIR = QA / "captions"
TIMING_DIR = QA / "timings"
BATCH_SIZE = 10
REQUESTED_WORKERS = 2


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


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def make_title_clip(path: Path, text: str, color: str) -> None:
    font = ROOT / "assets" / "fonts" / "Roboto-Regular.ttf"
    txt = path.with_suffix(".txt")
    txt.write_text(text, encoding="utf-8")
    vf = f"drawtext=fontfile='{font}':textfile='{txt}':fontcolor=white:fontsize=38:x=(w-text_w)/2:y=(h-text_h)/2"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
         f"color=c={color}:s=540x960:r=30:d=0.8", "-vf", vf, "-an", "-c:v", "libx264",
         "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-r", "30", str(path)])


def render_intro_outro() -> tuple[Path, Path]:
    media = QA / "media"
    media.mkdir(parents=True, exist_ok=True)
    intro, outro = media / "intro.mp4", media / "outro.mp4"
    make_title_clip(intro, "VIDEO HÀNG LOẠT · GIAI ĐOẠN 3", "0x10243A")
    make_title_clip(outro, "CẢM ƠN BẠN ĐÃ XEM", "0x214D55")
    return intro, outro


@contextmanager
def prove_early_batch_download(rows: list[dict[str, str]]):
    """Keep a real FastAPI TestClient alive while the engine crosses batch boundary 1."""
    temp = tempfile.TemporaryDirectory(prefix="stage3-early-zip-")
    base = Path(temp.name) / "data"
    patches = [patch.object(web_main, "DATA", base),
               patch.object(web_main, "UPLOADS", base / "uploads"),
               patch.object(web_main, "PREVIEWS", base / "previews"),
               patch.object(web_main, "OUTPUTS", base / "outputs"),
               patch.object(web_main, "TEMP", base / "tmp"),
               patch.object(web_main, "DB", base / "jobs.sqlite3")]
    for item in patches:
        item.start()
    try:
        with TestClient(web_main.app) as client:
            job_id = uuid4().hex
            batch_count = (len(rows) + BATCH_SIZE - 1) // BATCH_SIZE
            video_items = [{"index": int(row["_index"]), "title": row.get("tieu_de", ""),
                            "batch_number": (position - 1) // BATCH_SIZE + 1, "status": "Đang chờ"}
                           for position, row in enumerate(rows, 1)]
            batches = []
            for number, offset in enumerate(range(0, len(rows), BATCH_SIZE), 1):
                chunk = rows[offset:offset + BATCH_SIZE]
                batches.append({"batch_number": number, "batch_count": batch_count,
                                "batch_size": len(chunk), "start_index": int(chunk[0]["_index"]),
                                "end_index": int(chunk[-1]["_index"]), "status": "queued",
                                "success_count": 0, "failure_count": 0})
            expiry = web_main._iso(web_main._now() + timedelta(days=1))
            with web_main._db() as conn:
                conn.execute("INSERT INTO jobs(id,preview_id,created_at,expires_at,status,total,done,success_count,failure_count,progress_json,result_json,error) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                             (job_id, "0" * 32, web_main._iso(), expiry, "running", len(rows), 0, 0, 0,
                              json.dumps({"video_items": video_items, "batches": batches,
                                          "batch_size": BATCH_SIZE, "batch_count": batch_count,
                                          "current_batch": None}, ensure_ascii=False), "{}", ""))
            persist = web_main._job_progress_callback(job_id)
            second_batch_started_at: float | None = None
            download_finished_at: float | None = None
            batch2_started_utc: str | None = None
            batch_timestamps: dict[int, dict[str, Any]] = {}
            proof: dict[str, Any] | None = None

            def callback(event: dict[str, Any]) -> None:
                nonlocal second_batch_started_at, download_finished_at, batch2_started_utc, proof
                is_batch_start = event.get("stage") == "batch" and event.get("status") == "running"
                if is_batch_start and int(event.get("batch_number", 0)) == 2:
                    second_batch_started_at = time.perf_counter()
                    batch2_started_utc = web_main._iso_precise()
                    if proof is not None:
                        proof["batch_2_started_at_utc"] = batch2_started_utc
                persist(event)
                if event.get("stage") == "batch":
                    number = int(event.get("batch_number", 0))
                    live = client.get(f"/api/jobs/{job_id}")
                    if live.status_code == 200:
                        live_batch = next((b for b in live.json().get("batches", [])
                                           if int(b.get("batch_number", 0)) == number), {})
                        batch_timestamps[number] = {"started_at_utc": live_batch.get("started_at"),
                                                    "finished_at_utc": live_batch.get("zip_ready_at") or live_batch.get("finished_at"),
                                                    "zip_ready_at_utc": live_batch.get("zip_ready_at")}
                if event.get("stage") == "batch" and event.get("status") == "completed" and int(event.get("batch_number", 0)) == 1:
                    if second_batch_started_at is not None:
                        raise AssertionError("Batch 2 đã khởi chạy trước khi callback batch 1 trả về.")
                    job_response = client.get(f"/api/jobs/{job_id}")
                    if job_response.status_code != 200:
                        raise AssertionError(f"Không đọc được trạng thái job lúc batch 1 xong: {job_response.status_code}")
                    live_job = job_response.json()
                    if live_job["status"] != "running":
                        raise AssertionError(f"Job không còn running tại thời điểm tải sớm: {live_job['status']}")
                    batch_states = {int(batch["batch_number"]): batch["status"] for batch in live_job["batches"]}
                    if batch_states.get(1) != "completed" or batch_states.get(2) != "queued":
                        raise AssertionError(f"Trạng thái batch không chứng minh được tải sớm: {batch_states}")
                    batch_one = next(batch for batch in live_job["batches"] if int(batch["batch_number"]) == 1)
                    zip_ready_utc = batch_one.get("zip_ready_at")
                    if not batch_one.get("zip_ready") or not zip_ready_utc or int(batch_one.get("zip_size_bytes", 0)) <= 0:
                        raise AssertionError(f"Backend chưa ghi nhận ZIP batch 1 sẵn sàng: {batch_one}")
                    response = client.get(f"/api/jobs/{job_id}/batches/1/zip")
                    if response.status_code != 200:
                        raise AssertionError(f"Endpoint tải ZIP sớm trả HTTP {response.status_code}: {response.text[:500]}")
                    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
                        names = sorted(archive.namelist())
                    expected_names = sorted(Path(item["path"]).name for item in event.get("results", []))
                    if len(names) != BATCH_SIZE or names != expected_names or any(not name.lower().endswith(".mp4") for name in names):
                        raise AssertionError(f"ZIP đợt 1 sai nội dung: {len(names)} entry; kỳ vọng {len(expected_names)}.")
                    if second_batch_started_at is not None:
                        raise AssertionError("Batch 2 bắt đầu trước khi kết thúc HTTP download ZIP đợt 1.")
                    download_finished_at = time.perf_counter()
                    proof = {"endpoint": f"GET /api/jobs/{job_id}/batches/1/zip",
                             "http_status": response.status_code,
                             "overall_job_status_at_download": live_job["status"],
                             "batch_1_status_at_download": batch_states[1],
                             "batch_2_status_at_download": batch_states[2],
                             "batch_1_zip_ready_at_utc": zip_ready_utc,
                             "download_finished_at_utc": web_main._iso_precise(),
                             "batch_2_started_at_utc": batch2_started_utc,
                             "zip_video_count": len(names), "zip_entries": names,
                             "download_bytes": len(response.content),
                             "downloaded_zip_sha256": hashlib.sha256(response.content).hexdigest(),
                             "completed_before_batch_2_started": True}

            yield {"job_id": job_id, "callback": callback, "client": client,
                   "get_proof": lambda: proof,
                   "get_batch_timestamps": lambda: batch_timestamps,
                   "get_order": lambda: (download_finished_at, second_batch_started_at)}
    finally:
        for item in reversed(patches):
            item.stop()
        temp.cleanup()


def audit_one(item: dict[str, Any], row: dict[str, str], narration_cfg: dict[str, Any]) -> dict[str, Any]:
    path = Path(item["path"])
    probe = verify_video(path)
    if probe["stream_count"] != 2 or probe["video_codec"] != "h264" or probe["audio_codec"] != "aac":
        raise AssertionError(f"Sai stream/codec: {probe}")
    if (probe["width"], probe["height"]) != (1080, 1920):
        raise AssertionError(f"Sai kích thước: {probe}")
    if not -16 <= probe["integrated_lufs"] <= -14:
        raise AssertionError(f"LUFS ngoài [-16,-14]: {probe['integrated_lufs']}")

    sidecar = json.loads(Path(item["word_timings"]).read_text(encoding="utf-8"))
    ass_path = Path(item["subtitle_ass"])
    whisper_words = sidecar.get("whisper_word_timings") or []
    subtitle_words = sidecar.get("subtitle_words") or []
    events = read_ass_events(ass_path)
    expected_script = script_for_row(row, narration_cfg)
    script_match = sidecar.get("tts_text") == expected_script
    if not script_match:
        raise AssertionError(f"TTS script không khớp CSV tại dòng {item['index']}.")
    method = sidecar.get("timing_method")
    if method != "whisper.cpp":
        raise AssertionError(f"Không dùng whisper.cpp tại dòng {item['index']}: {method}")
    if not whisper_words or len(whisper_words) != len(subtitle_words) or len(whisper_words) != len(events):
        raise AssertionError(f"Số từ Whisper/ASS không khớp: {len(whisper_words)}/{len(subtitle_words)}/{len(events)}")

    offset = float(item.get("intro_seconds", 0.0))
    checks = []
    abs_edges = []
    for number, (word, cue, event) in enumerate(zip(whisper_words, subtitle_words, events), 1):
        expected_start = offset + float(word["start"])
        expected_end = offset + float(word["end"])
        start_error_ms = (event["start"] - expected_start) * 1000
        end_error_ms = (event["end"] - expected_end) * 1000
        if abs(float(cue["ass_start"]) - event["start"]) > 1e-8 or abs(float(cue["ass_end"]) - event["end"]) > 1e-8:
            raise AssertionError(f"ASS dialogue lệch sidecar ở từ {number}, video {item['index']}.")
        if str(cue["word"]) != str(word["text"]):
            raise AssertionError(f"Từ phụ đề khác Whisper tại video {item['index']}, từ {number}.")
        abs_edges.extend([abs(start_error_ms), abs(end_error_ms)])
        checks.append({"word_index": number, "word": word["text"],
                       "whisper_start_s": round(float(word["start"]), 4),
                       "whisper_end_s": round(float(word["end"]), 4),
                       "ass_start_s": round(event["start"], 2), "ass_end_s": round(event["end"], 2),
                       "start_error_ms": round(start_error_ms, 3), "end_error_ms": round(end_error_ms, 3)})

    shutil.copy2(ass_path, CAPTION_DIR / ass_path.name)
    copied_timing = TIMING_DIR / f"{int(item['index']):03d}-word-timings.json"
    shutil.copy2(Path(item["word_timings"]), copied_timing)
    return {"index": int(item["index"]), "title": item["title"], "file": path.name,
            "ffprobe": probe, "lufs_in_range": True,
            "loudnorm_application_passes": int(item.get("loudnorm_passes", 0)),
            "tts_script_matches_csv": script_match,
            "whisper": sidecar.get("alignment", {}), "subtitle_method": method,
            "subtitle_word_count": len(whisper_words), "ass_event_count": len(events),
            "mean_absolute_boundary_drift_ms": round(statistics.fmean(abs_edges), 3),
            "max_absolute_boundary_drift_ms": round(max(abs_edges), 3),
            "intro_seconds": item.get("intro_seconds", 0.0),
            "outro_seconds": item.get("outro_seconds", 0.0),
            "voice_duration_seconds": item.get("narration_duration_seconds"),
            "word_boundary_checks": checks,
            "audit_files": {"ass": f"captions/{ass_path.name}", "timings": f"timings/{copied_timing.name}"}}


def write_markdown(report: dict[str, Any]) -> None:
    proof = report["early_batch_download"]
    rows = ["# Stage 3 — nghiệm thu 20 video, chia batch Chuẩn 10/2", "",
            "## Phương pháp và điều kiện nghiệm thu", "",
            "Mỗi dòng là một MP4 được đo lại bằng `ffprobe` và FFmpeg `loudnorm` (`input_i` là loudness tích hợp chính trên AAC thành phẩm); `ebur128` là phép đối chiếu độc lập. Nhánh narration dùng quy trình loudnorm hai lượt: đo AAC giao phẩm, áp dụng thông số đo trong một lượt encode AAC hiệu chỉnh, rồi đo lại đầu ra; chỉ lặp encode hiệu chỉnh nếu vẫn ngoài dải. Số lượt trong bảng là số lượt encode hiệu chỉnh (không tính lượt đo). Whisper.cpp nhận WAV VieNeu thực tế (mono 16 kHz sau khi resample) với ngôn ngữ Việt và prompt chỉ làm ngữ cảnh từ vựng lấy từ đúng câu TTS. Timestamp không được suy từ ký tự hoặc dấu câu. Mỗi cue karaoke trong file ASS được parse lại; sai số là trị tuyệt đối giữa start/end của cue ASS đã lượng tử hóa centisecond và start/end tương ứng Whisper, bù intro nếu có.", "",
            f"- Kết quả: **{report['success']}/20 thành công**, lỗi: **{report['failed']}**.",
            f"- Batch setting: **{report['batch_size']} video/đợt, {report['requested_workers']} luồng yêu cầu**, chạy tuần tự **{report['batch_count']} đợt**.",
            f"- Profile: **1080×1920**, H.264/AAC, {report['fps']} fps, mục tiêu −15 LUFS.",
            f"- Tổng thời gian engine (TTS + căn Whisper + render + callback đóng ZIP): **{report['elapsed_seconds']:.1f} giây**.",
            f"- Sai số ranh giới Whisper→ASS: trung bình tuyệt đối **{report['subtitle_timing']['mean_absolute_boundary_drift_ms']:.3f} ms**, tối đa **{report['subtitle_timing']['max_absolute_boundary_drift_ms']:.3f} ms**.",
            f"- Loudness đo bằng FFmpeg `loudnorm` trên AAC thành phẩm: trung bình **{report['subtitle_timing']['mean_lufs']:.2f} LUFS-I**, min/max **{report['subtitle_timing']['min_lufs']:.2f}/{report['subtitle_timing']['max_lufs']:.2f} LUFS-I** (đối chiếu thêm ebur128).",
            f"- Whisper.cpp {report['whisper']['version']} / model {report['whisper']['model']} (SHA-1 `{report['whisper']['model_sha1']}`).", "",
            "## Bằng chứng tải ZIP đợt 1 trước đợt 2", "",
            f"Trong callback đồng bộ giữa hai đợt, endpoint `{proof['endpoint']}` trả HTTP **{proof['http_status']}** với **{proof['zip_video_count']} MP4** ({proof['download_bytes']:,} byte; SHA-256 `{proof['downloaded_zip_sha256']}`). ZIP sẵn sàng UTC **{proof['batch_1_zip_ready_at_utc']}**, tải xong **{proof['download_finished_at_utc']}**; đợt 2 bắt đầu **{proof['batch_2_started_at_utc']}**. Tại đúng thời điểm tải, job tổng là **{proof['overall_job_status_at_download']}**, đợt 1 **{proof['batch_1_status_at_download']}**, đợt 2 **{proof['batch_2_status_at_download']}**. Tải hoàn tất trước khi callback trả về và trước sự kiện bắt đầu đợt 2: **{proof['completed_before_batch_2_started']}**.", "",
            "## Thời gian từng đợt", "",
            "| Đợt | Video | Thành công | Lỗi | Luồng hiệu lực | TTS + Whisper + render (giây) | Tạo ZIP (giây) | Đợt xong + ZIP (giây) |",
            "|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for batch in report["batches"]:
        rows.append(f"| {batch['batch_number']}/{report['batch_count']} | {batch['batch_size']} | {batch['success_count']} | {batch['failure_count']} | {batch['effective_workers']} | {batch['render_tts_whisper_seconds']:.3f} | {batch['zip_seconds']:.3f} | {batch['elapsed_including_zip_seconds']:.3f} |")
    rows += ["", "Thời điểm UTC theo trạng thái engine:"]
    for batch in report["batches"]:
        rows.append(f"- Đợt {batch['batch_number']}: bắt đầu `{batch['started_at_utc']}`, ZIP sẵn sàng/đợt kết thúc `{batch['finished_at_utc']}`; tổng gồm ZIP **{batch['elapsed_including_zip_seconds']:.3f} giây**.")
    rows += ["", "## Checklist tự kiểm giao diện business", "",
             "Checklist được đối chiếu với trang đã render ở desktop/mobile, DOM/CSS, API TestClient và regression tests; không đánh dấu đạt cho trạng thái chưa có cơ sở.", "",
             "| Hạng mục | Trạng thái | Bằng chứng kiểm tra |", "|---|:---:|---|"]
    for item in report["ui_business_checklist"]:
        rows.append(f"| {item['item']} | {'Đạt' if item['passed'] else 'Chưa đạt'} | {item['evidence']} |")
    rows += ["", "## Kết quả từng video", "",
            "| # | Đợt | Tiêu đề | Video/Audio | Kích thước | LUFS-I | Lượt encode hiệu chỉnh | Từ | Sai số TB (ms) | Sai số max (ms) | TTS=CSV | Kết quả |",
            "|---:|---:|---|---|---:|---:|---:|---:|---:|---:|:---:|:---:|"]
    for video in report["videos"]:
        probe = video["ffprobe"]
        rows.append(f"| {video['index']} | {video['batch_number']} | {video['title'].replace('|', '/')} | {probe['video_codec'].upper()}/{probe['audio_codec'].upper()} · {probe['stream_count']} stream | {probe['width']}×{probe['height']} | {probe['integrated_lufs']:.2f} | {video['loudnorm_application_passes']} | {video['subtitle_word_count']} | {video['mean_absolute_boundary_drift_ms']:.3f} | {video['max_absolute_boundary_drift_ms']:.3f} | {'Có' if video['tts_script_matches_csv'] else 'Không'} | Đạt |")
    rows += ["", "## Ghi chú", "",
             "- `*.karaoke.ass` là chính file phụ đề đã parse để đo; `timings/*.json` giữ transcript, confidence, timestamp từng từ, cue ASS và metadata model.",
             "- Sai số ASS ở đây chủ yếu là lượng tử hóa timestamp sang centisecond; chất lượng nhận dạng chữ của Whisper là vấn đề khác. Transcript nhận dạng được lưu theo từng video để rà soát.",
             "- LUFS-I là phép đo tích hợp trên AAC thành phẩm (không phải thông số đặt trong cấu hình).", ""]
    (QA / "stage3-batch20-report.md").write_text("\n".join(rows), encoding="utf-8")


def main() -> int:
    if not INPUT.is_file() or not MUSIC.is_file():
        raise FileNotFoundError(f"Thiếu input Stage2 hoặc nhạc demo: {INPUT}; {MUSIC}")
    rows = read_rows(INPUT)
    if len(rows) != 20:
        raise ValueError(f"CSV QA phải có 20 dòng, hiện có {len(rows)}.")
    QA.mkdir(parents=True, exist_ok=True)
    for stale in (QA / "stage3-batch20-report.json", QA / "stage3-batch20-report.md", QA / "stage3-run-stats.json"):
        stale.unlink(missing_ok=True)
    VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    CAPTION_DIR.mkdir(parents=True, exist_ok=True)
    TIMING_DIR.mkdir(parents=True, exist_ok=True)
    for directory in (VIDEO_DIR, CAPTION_DIR, TIMING_DIR):
        for path in directory.iterdir():
            if path.is_file():
                path.unlink()
    intro, outro = render_intro_outro()
    config = load_config(ROOT / "config.example.json")
    config.update({"preset": "9:16", "fps": 30, "duration_seconds": 5.0,
                   "intro_file": str(intro), "outro_file": str(outro),
                   "intro_seconds": 0.8, "outro_seconds": 0.8,
                   "x264_preset": "veryfast", "video_crf": 23,
                   "audio_lufs": -15.0, "audio_true_peak_db": -1.5,
                   "audio_lra": 11.0,
                   "font_file": str(ROOT / "assets" / "fonts" / "Roboto-Regular.ttf"),
                   "temp_dir": str(VIDEO_DIR / "tmp")})
    config["_dimensions"] = {"width": 1080, "height": 1920}
    config["narration"].update({"enabled": True, "provider": "vieneu", "mode": "v3turbo",
                                "voice": "Minh Quân", "include_title": True,
                                "include_description": True, "include_price": False})
    config["subtitles"].update({"enabled": True, "timing_provider": "whisper.cpp",
                                "font_height_divisor": 44, "margin_v": 125})
    config["whisper"] = {"threads": 4, "dtw": True}
    max_workers, machine = choose_workers(config, REQUESTED_WORKERS)
    if max_workers != REQUESTED_WORKERS:
        raise RuntimeError(f"QA yêu cầu Chuẩn 2 luồng nhưng máy chỉ cho phép {max_workers}; không chạy ngầm với mức khác.")

    with prove_early_batch_download(rows) as state:
        started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        started = time.perf_counter()
        result_items, stats = run_batches(rows, "text_video", config, None, MUSIC, VIDEO_DIR,
                                          batch_size=BATCH_SIZE, workers=REQUESTED_WORKERS,
                                          progress_callback=state["callback"])
        elapsed = time.perf_counter() - started
        if stats.get("errors") or len(result_items) != 20:
            raise RuntimeError(f"Render chưa hoàn tất đủ 20 video: {len(result_items)}/20; lỗi={stats.get('errors')}")
        proof = state["get_proof"]()
        batch_timestamps = state["get_batch_timestamps"]()
        download_time, second_batch_time = state["get_order"]()
        if proof is None or download_time is None or second_batch_time is None or not download_time < second_batch_time:
            raise AssertionError("Không chứng minh được ZIP đợt 1 tải xong trước khi đợt 2 bắt đầu.")
        if stats.get("batch_count") != 2 or len(stats.get("batches", [])) != 2:
            raise AssertionError(f"QA Chuẩn phải có đúng 2 batch: {stats.get('batch_count')}")
        if any(batch.get("effective_workers") != REQUESTED_WORKERS for batch in stats["batches"]):
            raise AssertionError(f"Worker hiệu lực khác 2: {[b.get('effective_workers') for b in stats['batches']]}")

        audited = []
        for item in result_items:
            row = rows[int(item["index"]) - 1]
            video = audit_one(item, row, config["narration"])
            video["batch_number"] = (int(item["index"]) - 1) // BATCH_SIZE + 1
            audited.append(video)
        all_drift = [value for video in audited for check in video["word_boundary_checks"]
                     for value in (abs(check["start_error_ms"]), abs(check["end_error_ms"]))]
        lufs = [video["ffprobe"]["integrated_lufs"] for video in audited]
        api_job = state["client"].get(f"/api/jobs/{state['job_id']}").json()
        batch_by_number = {int(batch["batch_number"]): batch for batch in api_job["batches"]}
        batch_report = []
        for record in stats["batches"]:
            number = int(record["batch_number"])
            web_batch = batch_by_number[number]
            batch_report.append({"batch_number": number, "batch_size": record["batch_size"],
                                 "start_index": record["start_index"], "end_index": record["end_index"],
                                 "success_count": record["success_count"], "failure_count": record["failure_count"],
                                 "effective_workers": record["effective_workers"],
                                 "render_tts_whisper_seconds": record["elapsed_seconds"],
                                 "tts_seconds": record["tts_elapsed_seconds"],
                                 "zip_seconds": float(web_batch.get("zip_seconds", 0.0)),
                                 "elapsed_including_zip_seconds": float(web_batch.get("elapsed_including_zip_seconds", record["elapsed_seconds"])),
                                 "zip_ready": bool(web_batch.get("zip_ready")),
                                 "zip_video_count": int(web_batch.get("success_count", 0)),
                                 "started_at_utc": batch_timestamps.get(number, {}).get("started_at_utc"),
                                 "finished_at_utc": batch_timestamps.get(number, {}).get("finished_at_utc"),
                                 "zip_ready_at_utc": batch_timestamps.get(number, {}).get("zip_ready_at_utc")})
            if any(not record["started_at_utc"] or not record["zip_ready_at_utc"] for record in batch_report):
                raise AssertionError(f"Thiếu timestamp UTC thật của batch: {batch_report}")
        if not UI_CHECKS.is_file():
            raise FileNotFoundError(f"Thiếu checklist UI business đã kiểm tra: {UI_CHECKS}")
        ui_checklist = json.loads(UI_CHECKS.read_text(encoding="utf-8"))
        if not ui_checklist or any(item.get("passed") is not True for item in ui_checklist):
            raise AssertionError("Checklist UI chưa có đủ mục hoặc còn mục chưa đạt.")
        proof.pop("_output_dir", None)
        report = {"stage": 3, "batch_size": BATCH_SIZE, "batch_count": stats["batch_count"],
                  "preset": "standard", "preset_label": "Chuẩn", "requested_workers": REQUESTED_WORKERS,
                  "success": len(audited), "failed": 0, "started_utc": started_utc,
                  "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                  "elapsed_seconds": round(elapsed, 3), "fps": 30,
                  "machine": {k: machine[k] for k in ("cpu_count", "available_ram_gb", "ram_reserve_gb", "ram_per_worker_gb", "ram_cap_workers")},
                  "profile": {"width": 1080, "height": 1920, "video_codec": "h264", "audio_codec": "aac",
                              "audio_lufs_target": -15.0, "audio_lufs_tolerance": [-16.0, -14.0]},
                  "whisper": {"version": WHISPER_VERSION, "model": DEFAULT_MODEL,
                              "model_sha1": "55356645c2b361a969dfd0ef2c5a50d530afd8d5",
                              "method": "whisper.cpp JSON word offsets from actual TTS WAV; prompt supplies only the known TTS script as vocabulary context; no character-duration estimates"},
                  "timing_drift_definition": "Mean/max absolute error over each word's start and end boundaries between parsed ASS Dialogue timestamps (centisecond precision) and whisper.cpp word offsets (seconds), shifted by actual intro duration.",
                  "verification_method": {"video_streams": "ffprobe JSON: exactly two streams, one H.264 video plus one AAC audio; dimensions read from final MP4",
                                          "loudness_rendering": "Two-pass loudnorm workflow: measure the AAC delivery file, apply those measurements in a correction AAC re-encode, then re-measure the output; repeat correction encoding only if still outside tolerance",
                                          "loudness_primary": "FFmpeg loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json; report input_i measured on final AAC stream",
                                          "loudness_cross_check": "FFmpeg ebur128 integrated loudness on the same final AAC stream; retained per video in ffprobe measurement object",
                                          "subtitles": "Parse each final ASS Dialogue start/end and compare with per-word whisper.cpp JSON offsets, adding measured intro offset; report mean/max absolute boundary error in milliseconds",
                                          "early_batch_zip": "FastAPI TestClient HTTP GET while overall job is running and batch 2 is queued; ZIP-ready UTC comes from backend immediately after archive creation; HTTP response fully read before batch-2 start event"},
                  "subtitle_timing": {"mean_absolute_boundary_drift_ms": round(statistics.fmean(all_drift), 3),
                                      "max_absolute_boundary_drift_ms": round(max(all_drift), 3),
                                      "mean_lufs": round(statistics.fmean(lufs), 3),
                                      "min_lufs": round(min(lufs), 3), "max_lufs": round(max(lufs), 3)},
                  "tts": {"provider": "VieNeu-TTS v3 Turbo", "voice": config["narration"]["voice"],
                          "tts_seconds": stats.get("tts_elapsed_seconds")},
                  "elapsed_components": {"tts_alignment_render_and_zip_seconds": round(elapsed, 3),
                                         "effective_workers": stats.get("effective_workers")},
                  "early_batch_download": proof, "batches": batch_report,
                  "ui_business_checklist": ui_checklist,
                  "source_csv": "reports/stage2-batch20/products-20.csv", "videos": audited}
        (QA / "stage3-run-stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
        (QA / "stage3-batch20-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        write_markdown(report)
        print(json.dumps({k: report[k] for k in ("success", "failed", "elapsed_seconds", "profile", "early_batch_download", "batches", "subtitle_timing")}, ensure_ascii=False, indent=2))
        print(f"Báo cáo: {QA / 'stage3-batch20-report.md'}")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
