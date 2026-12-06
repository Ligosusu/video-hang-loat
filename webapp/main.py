"""Self-hosted Vietnamese video batch studio; all media processing runs locally."""
from __future__ import annotations

import asyncio
import base64
import csv
import html
import hashlib
import hmac
import json
import os
import re
import secrets
import shutil
import sqlite3
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from uuid import uuid4

import markdown
from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from engine.cli import read_rows, run_batch, run_batches
from engine.config import PRESETS, choose_workers, load_config
from .video_library import get_video_library

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "knowledge-pack" / "extracted" / "video-hang-loat-knowledge-pack"
DATA = Path(os.getenv("VIDEO_APP_DATA_DIR", str(ROOT / ".video-hang-loat-data"))).expanduser().resolve()
UPLOADS = DATA / "uploads"
PREVIEWS = DATA / "previews"
OUTPUTS = DATA / "outputs"
TEMP = DATA / "tmp"
DB = DATA / "jobs.sqlite3"
TTL_SECONDS = 24 * 60 * 60
SESSION_COOKIE = "vhl_session"
SESSION_TTL_SECONDS = 12 * 60 * 60
MAX_CSV_ROWS = 500
QA_REFERENCE_SECONDS = 335.062
QA_REFERENCE_VIDEOS = 20
QA_REFERENCE_WORKERS = 2
MAX_PRESET_WORKERS = 4

LIMITS = {"csv_mb": 10, "image_mb": 20, "music_mb": 50, "logo_mb": 10,
          "max_images": 50, "total_images_mb": 200}
MAX_REQUEST_BYTES = 290 * 1024 * 1024
ALLOWED_IMAGES = {".jpg", ".jpeg", ".png", ".webp"}
ALLOWED_AUDIO = {".wav", ".mp3", ".aac", ".m4a", ".ogg", ".flac"}
PLATFORM_MAP = {
    "tiktok": ("9:16", 1080, 1920), "reels": ("9:16", 1080, 1920),
    "shorts": ("9:16", 1080, 1920), "youtube": ("16:9", 1920, 1080),
    "square": ("1:1", 1080, 1080),
}
TEMPLATES = [
    {"id": "product_card", "label": "Thẻ sản phẩm", "description": "Một ảnh sản phẩm, tên/mô tả/giá và logo; phù hợp giới thiệu một mặt hàng."},
    {"id": "slideshow", "label": "Trình chiếu ảnh", "description": "Chuyển động nhẹ trên chuỗi ảnh; phù hợp kể câu chuyện hoặc giới thiệu nhiều góc."},
    {"id": "text_video", "label": "Thông điệp chữ", "description": "Nền đồ họa chữ, không phụ thuộc bố cục ảnh sản phẩm."},
    {"id": "phong_canh", "label": "Phong cảnh chuyển động", "description": "Từ một ảnh duy nhất: gợn nước, mây trôi nhẹ, dolly chậm và nhạc ballad không lời 30 giây; không chữ, không voiceover. Khung dọc/ngang theo ảnh."},
]
INDUSTRIES = [
    {"id": "retail", "label": "Bán lẻ & sản phẩm", "template": "product_card", "description": "Bố cục thẻ sản phẩm. Lựa chọn của ứng dụng dựa trên pipeline video ngắn trong knowledge-pack; nhãn ngành là ánh xạ nội bộ."},
    {"id": "beauty", "label": "Mỹ phẩm & chăm sóc cá nhân", "template": "product_card", "description": "Bố cục thẻ sản phẩm; tránh tuyên bố công dụng không có căn cứ."},
    {"id": "food", "label": "Ẩm thực & đồ uống", "template": "slideshow", "description": "Trình chiếu nhiều ảnh món ăn/đồ uống; nội dung giá và mô tả lấy từ CSV."},
    {"id": "fashion", "label": "Thời trang & phụ kiện", "template": "slideshow", "description": "Trình chiếu nhiều góc sản phẩm; dùng ảnh do bạn sở hữu hoặc được phép sử dụng."},
    {"id": "home", "label": "Nhà cửa & phong cách sống", "template": "slideshow", "description": "Trình chiếu không gian/sản phẩm theo thứ tự ảnh đã nạp."},
    {"id": "education", "label": "Giáo dục & dịch vụ", "template": "text_video", "description": "Thông điệp chữ dùng tiêu đề, mô tả và giá/dòng phí trong CSV."},
    {"id": "travel", "label": "Du lịch & lưu trú", "template": "slideshow", "description": "Trình chiếu điểm đến/phòng nghỉ; sử dụng hình ảnh và thông tin được cấp quyền."},
    {"id": "landscape", "label": "Phong cảnh & điểm đến", "template": "phong_canh", "description": "Một ảnh phong cảnh; chuyển động thuật toán cục bộ, nhạc ballad không lời, 30 giây mặc định."},
]
HOOKS = [
    {"id": "curiosity", "label": "Gợi tò mò", "description": "Mở đầu bằng câu hỏi trung tính về sản phẩm; mô-típ từ khung hook trong knowledge-pack."},
    {"id": "contrast", "label": "Tạo tương phản", "description": "Gợi ý một góc nhìn/lựa chọn khác, không dùng tuyên bố so sánh thiếu chứng cứ."},
    {"id": "story", "label": "Kể chuyện", "description": "Mở bằng một câu dẫn kể chuyện ngắn và trung tính."},
    {"id": "evidence", "label": "Nêu thông tin", "description": "Dẫn vào thông tin có trong CSV, không tự thêm số liệu/chứng nhận."},
    {"id": "outcome", "label": "Nêu mục tiêu sử dụng", "description": "Gợi ra mục đích sử dụng ở mức khái quát, không cam kết hiệu quả."},
    {"id": "custom", "label": "Tùy chỉnh lời mở đầu", "description": "Dùng chính câu bạn nhập; hãy bảo đảm câu chữ chính xác và có quyền sử dụng."},
]
PLATFORMS = [
    {"id": "tiktok", "label": "TikTok · 1080 × 1920", "width": 1080, "height": 1920, "description": "Video dọc 9:16."},
    {"id": "reels", "label": "Instagram Reels · 1080 × 1920", "width": 1080, "height": 1920, "description": "Video dọc 9:16."},
    {"id": "shorts", "label": "YouTube Shorts · 1080 × 1920", "width": 1080, "height": 1920, "description": "Video dọc 9:16."},
    {"id": "youtube", "label": "YouTube ngang · 1920 × 1080", "width": 1920, "height": 1080, "description": "Video ngang 16:9."},
    {"id": "square", "label": "Khung vuông · 1080 × 1080", "width": 1080, "height": 1080, "description": "Video vuông 1:1."},
]
SUBTITLES = [
    {"id": "karaoke_yellow", "label": "Karaoke vàng", "description": "Chữ trắng, từ đang đọc vàng ấm; nền/viền tối." , "highlight_hex": "#FFD54F", "primary_hex": "#FFFFFF", "outline_hex": "#111111", "font_height_divisor": 42},
    {"id": "karaoke_cyan", "label": "Karaoke xanh sáng", "description": "Chữ trắng, từ đang đọc xanh lam sáng; viền tối.", "highlight_hex": "#71E6F6", "primary_hex": "#FFFFFF", "outline_hex": "#101820", "font_height_divisor": 42},
    {"id": "karaoke_coral", "label": "Karaoke san hô", "description": "Chữ trắng, từ đang đọc màu san hô; viền tối.", "highlight_hex": "#FF8B78", "primary_hex": "#FFFFFF", "outline_hex": "#251815", "font_height_divisor": 42},
]

app = FastAPI(title="Video Hàng Loạt", docs_url=None, redoc_url=None, openapi_url=None)
templates = Jinja2Templates(directory=str(ROOT / "webapp" / "templates"))
app.mount("/static", StaticFiles(directory=str(ROOT / "webapp" / "static")), name="static")
app.mount("/video-library/assets", StaticFiles(directory=str(ROOT / "knowledge" / "video-library" / "v1" / "references")), name="video-library-assets")


def _session_signing_key(password: str | None = None) -> bytes:
    configured = os.getenv("VIDEO_APP_PASSWORD", "") if password is None else password
    return hashlib.sha256(b"video-hang-loat/session-cookie/v1/" + configured.encode("utf-8")).digest()


def _create_session_token() -> str:
    password = os.getenv("VIDEO_APP_PASSWORD", "")
    if not password:
        raise RuntimeError("Cần cấu hình VIDEO_APP_PASSWORD trước khi đăng nhập.")
    payload = f"{int(time.time()) + SESSION_TTL_SECONDS}.{secrets.token_urlsafe(18)}"
    encoded = base64.urlsafe_b64encode(payload.encode("utf-8")).rstrip(b"=").decode("ascii")
    signature = hmac.new(_session_signing_key(password), encoded.encode("ascii"), hashlib.sha256).digest()
    signed = base64.urlsafe_b64encode(signature).rstrip(b"=").decode("ascii")
    return f"{encoded}.{signed}"


def _valid_session_token(token: str | None) -> bool:
    password = os.getenv("VIDEO_APP_PASSWORD", "")
    if not password or not token or len(token) > 512:
        return False
    try:
        encoded, supplied_signature = token.split(".", 1)
        expected = base64.urlsafe_b64encode(
            hmac.new(_session_signing_key(password), encoded.encode("ascii"), hashlib.sha256).digest()
        ).rstrip(b"=").decode("ascii")
        if not hmac.compare_digest(supplied_signature, expected):
            return False
        padding = "=" * (-len(encoded) % 4)
        expiry, nonce = base64.urlsafe_b64decode(encoded + padding).decode("utf-8").split(".", 1)
        return bool(nonce) and int(expiry) >= int(time.time())
    except (ValueError, UnicodeError, TypeError):
        return False


def _safe_next(value: str | None) -> str:
    candidate = str(value or "/")
    parsed = urllib.parse.urlsplit(candidate)
    if candidate.startswith("/") and not candidate.startswith("//") and not parsed.scheme and not parsed.netloc and "\\" not in candidate:
        return candidate
    return "/"


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _iso(value: datetime | None = None) -> str:
    return (value or _now()).isoformat(timespec="seconds").replace("+00:00", "Z")


def _iso_precise(value: datetime | None = None) -> str:
    return (value or _now()).isoformat(timespec="microseconds").replace("+00:00", "Z")


def _db() -> sqlite3.Connection:
    DATA.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB, timeout=30)
    conn.row_factory = sqlite3.Row
    requested = os.getenv("VIDEO_DB_JOURNAL", "WAL").strip().upper()
    if requested not in {"WAL", "DELETE"}:
        conn.close()
        raise ValueError("VIDEO_DB_JOURNAL chỉ nhận WAL hoặc DELETE.")
    if requested == "DELETE":
        try:
            actual = str(conn.execute("PRAGMA journal_mode=DELETE").fetchone()[0]).upper()
            if actual != "DELETE":
                raise sqlite3.OperationalError(f"Không áp dụng được journal_mode=DELETE (nhận {actual}).")
        except sqlite3.Error:
            conn.close()
            raise
    else:
        try:
            actual = str(conn.execute("PRAGMA journal_mode=WAL").fetchone()[0]).upper()
            if actual != "WAL":
                raise sqlite3.OperationalError(f"SQLite trả journal mode {actual} thay vì WAL.")
        except sqlite3.Error:
            try:
                fallback = str(conn.execute("PRAGMA journal_mode=DELETE").fetchone()[0]).upper()
                if fallback != "DELETE":
                    raise sqlite3.OperationalError(f"Không áp dụng được journal_mode=DELETE (nhận {fallback}).")
            except sqlite3.Error:
                conn.close()
                raise
    return conn


def _init_db() -> None:
    for path in (UPLOADS, PREVIEWS, OUTPUTS, TEMP):
        path.mkdir(parents=True, exist_ok=True)
    with _db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS previews (
            id TEXT PRIMARY KEY, created_at TEXT NOT NULL, expires_at TEXT NOT NULL,
            status TEXT NOT NULL, approved INTEGER NOT NULL DEFAULT 0, used INTEGER NOT NULL DEFAULT 0,
            settings_json TEXT NOT NULL, upload_dir TEXT NOT NULL, output_dir TEXT NOT NULL,
            video_path TEXT NOT NULL, row_title TEXT NOT NULL, total INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS jobs (
            id TEXT PRIMARY KEY, preview_id TEXT NOT NULL, created_at TEXT NOT NULL, expires_at TEXT NOT NULL,
            status TEXT NOT NULL, total INTEGER NOT NULL, done INTEGER NOT NULL DEFAULT 0,
            success_count INTEGER NOT NULL DEFAULT 0, failure_count INTEGER NOT NULL DEFAULT 0,
            progress_json TEXT NOT NULL, result_json TEXT NOT NULL DEFAULT '{}', error TEXT NOT NULL DEFAULT ''
        );
        CREATE INDEX IF NOT EXISTS jobs_status_idx ON jobs(status);
        CREATE INDEX IF NOT EXISTS previews_expiry_idx ON previews(expires_at);
        """)
        conn.execute("UPDATE jobs SET status='failed', error='Ứng dụng đã khởi động lại khi mẻ còn đang xử lý.' WHERE status IN ('queued','running')")


def _safe_remove(path_text: str) -> None:
    try:
        path = Path(path_text).resolve()
        if path == DATA or DATA not in path.parents:
            return
        if path.is_dir():
            shutil.rmtree(path, ignore_errors=True)
        elif path.exists():
            path.unlink(missing_ok=True)
    except OSError:
        pass


def cleanup_expired(now: datetime | None = None) -> dict[str, int]:
    """Remove upload/preview/output files and DB rows after their 24-hour expiry."""
    now = now or _now()
    removed_previews = removed_jobs = 0
    stamp = _iso(now)
    with _db() as conn:
        active_preview_ids = {row[0] for row in conn.execute("SELECT preview_id FROM jobs WHERE status IN ('queued','running')")}
        for row in conn.execute("SELECT id,expires_at,upload_dir,output_dir FROM previews WHERE expires_at < ?", (stamp,)).fetchall():
            if row["id"] in active_preview_ids:
                continue
            _safe_remove(row["upload_dir"])
            _safe_remove(row["output_dir"])
            conn.execute("DELETE FROM previews WHERE id=?", (row["id"],))
            removed_previews += 1
        for row in conn.execute("SELECT id,expires_at FROM jobs WHERE expires_at < ? AND status NOT IN ('queued','running')", (stamp,)).fetchall():
            _safe_remove(str(OUTPUTS / row["id"]))
            conn.execute("DELETE FROM jobs WHERE id=?", (row["id"],))
            removed_jobs += 1
    return {"previews": removed_previews, "jobs": removed_jobs}


def _markdown_html(source: str) -> str:
    raw = markdown.markdown(source, extensions=["tables", "fenced_code", "sane_lists"])

    class Sanitizer(HTMLParser):
        allowed = {"h1", "h2", "h3", "h4", "p", "ul", "ol", "li", "table", "thead", "tbody", "tr", "th", "td", "a", "code", "pre", "blockquote", "strong", "em", "hr", "br"}
        void = {"hr", "br"}

        def __init__(self) -> None:
            super().__init__(convert_charrefs=True)
            self.parts: list[str] = []
            self.suppressed = 0

        def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
            if tag in {"script", "style", "iframe", "object", "svg"}:
                self.suppressed += 1
                return
            if self.suppressed or tag not in self.allowed:
                return
            if tag == "a":
                href = next((v for k, v in attrs if k == "href" and v), "")
                parsed = urllib.parse.urlparse(href)
                if parsed.scheme in {"https", "http", "mailto"}:
                    self.parts.append(f'<a href="{html.escape(href, quote=True)}" rel="noreferrer noopener">')
                else:
                    self.parts.append("<a>")
            else:
                self.parts.append(f"<{tag}>")

        def handle_endtag(self, tag: str) -> None:
            if tag in {"script", "style", "iframe", "object", "svg"} and self.suppressed:
                self.suppressed -= 1
                return
            if not self.suppressed and tag in self.allowed and tag not in self.void:
                self.parts.append(f"</{tag}>")

        def handle_data(self, data: str) -> None:
            if not self.suppressed:
                self.parts.append(html.escape(data))

    cleaner = Sanitizer()
    cleaner.feed(raw)
    cleaner.close()
    return "".join(cleaner.parts)


def _credits_sources() -> list[dict[str, str]]:
    candidates = [
        ("Thành phần của ứng dụng", ROOT / "LICENSES.md"),
        ("Ghi nhận của ứng dụng", ROOT / "CREDITS.md"),
        ("Knowledge-pack · giấy phép nguồn", PACK / "LICENSES.md"),
        ("Knowledge-pack · ghi nhận nguồn", PACK / "CREDITS.md"),
    ]
    result = []
    for title, path in candidates:
        if path.is_file():
            source = path.read_text(encoding="utf-8")
            result.append({"title": title, "html": _markdown_html(source), "source": path.relative_to(ROOT).as_posix()})
    return result


def _catalog() -> dict[str, Any]:
    config = load_config(ROOT / "config.example.json")
    max_workers, machine = choose_workers(config)
    max_workers = max(1, int(max_workers))
    preset_workers = min(MAX_PRESET_WORKERS, max_workers)
    return {"industries": INDUSTRIES, "templates": TEMPLATES, "hooks": HOOKS,
            "platforms": PLATFORMS, "subtitles": SUBTITLES, "limits": LIMITS,
            "batch_settings": {
                "max_batch_size": MAX_CSV_ROWS,
                "machine": {"logical_cpus": int(machine["cpu_count"]),
                            "available_ram_gb": float(machine["available_ram_gb"]),
                            "max_workers": max_workers,
                            "qa_reference_workers": QA_REFERENCE_WORKERS},
                "qa_reference": {"seconds": QA_REFERENCE_SECONDS,
                                 "videos": QA_REFERENCE_VIDEOS,
                                 "workers": QA_REFERENCE_WORKERS},
                "presets": [
                    {"id": "light", "label": "Nhẹ", "batch_size": 5, "workers": 1},
                    {"id": "standard", "label": "Chuẩn", "batch_size": 10, "workers": min(2, max_workers)},
                    {"id": "maximum", "label": "Tối đa an toàn", "batch_size": 20, "workers": preset_workers},
                ],
            },
            "ttl_hours": 24, "preset_sources": ["knowledge-pack/presets/ffmpeg-shortform-production.json",
                                                   "knowledge-pack/hooks/three-second-product-hook-framework.json",
                                                   "knowledge-pack/templates/word-highlight-caption-pipeline.json"]}


def _safe_public_url(value: str) -> str:
    value = (value or "").strip().rstrip("/")
    if not value:
        return ""
    parsed = urllib.parse.urlparse(value)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc or parsed.username or parsed.password:
        raise HTTPException(422, "Public Base URL cần là địa chỉ http(s) hợp lệ, không kèm thông tin đăng nhập.")
    return value


def _file_magic(path: Path, ext: str, kind: str) -> bool:
    with path.open("rb") as f:
        head = f.read(16)
    if kind == "image":
        return ((ext in {".jpg", ".jpeg"} and head.startswith(b"\xff\xd8\xff")) or
                (ext == ".png" and head.startswith(b"\x89PNG\r\n\x1a\n")) or
                (ext == ".webp" and len(head) >= 12 and head[:4] == b"RIFF" and head[8:12] == b"WEBP"))
    return bool(head)


async def _store_upload(upload: UploadFile | None, target: Path, max_bytes: int, *, kind: str) -> int:
    if upload is None or not upload.filename:
        raise HTTPException(422, "Thiếu tệp tải lên bắt buộc.")
    original = Path(upload.filename.replace("\\", "/")).name
    ext = Path(original).suffix.lower()
    if kind == "image" and ext not in ALLOWED_IMAGES:
        raise HTTPException(415, f"Ảnh {original}: chỉ nhận JPG, PNG hoặc WebP.")
    if kind == "audio" and ext not in ALLOWED_AUDIO:
        raise HTTPException(415, f"Nhạc {original}: định dạng chưa hỗ trợ; dùng WAV, MP3, AAC, M4A, OGG hoặc FLAC.")
    if kind == "csv" and ext != ".csv":
        raise HTTPException(415, "Tệp dữ liệu phải có định dạng .csv.")
    target.parent.mkdir(parents=True, exist_ok=True)
    size = 0
    try:
        with target.open("wb") as out:
            while True:
                chunk = await upload.read(1024 * 1024)
                if not chunk:
                    break
                size += len(chunk)
                if size > max_bytes:
                    out.close()
                    target.unlink(missing_ok=True)
                    cap = max_bytes // (1024 * 1024)
                    raise HTTPException(413, f"Tệp {original} vượt giới hạn {cap} MiB; đã từ chối tệp.")
                out.write(chunk)
    finally:
        await upload.close()
    if size == 0:
        target.unlink(missing_ok=True)
        raise HTTPException(422, f"Tệp {original} rỗng.")
    if kind in {"image", "audio"} and not _file_magic(target, ext, kind):
        target.unlink(missing_ok=True)
        raise HTTPException(415, f"Nội dung tệp {original} không khớp phần mở rộng; đã từ chối.")
    return size


def _make_silent_audio(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-t", "60", "-c:a", "pcm_s16le", str(path)], check=True)


def _make_hook(row: dict[str, str], settings: dict[str, Any]) -> str:
    title = (row.get("tieu_de") or "sản phẩm này").strip()
    choice = settings.get("hook_mode", "curiosity")
    custom = str(settings.get("hook_text", "")).strip()
    if choice == "custom":
        if not custom:
            raise HTTPException(422, "Bạn đã chọn lời mở đầu tùy chỉnh nhưng chưa nhập nội dung.")
        return custom
    templates_by_id = {
        "curiosity": f"Bạn đang tìm hiểu {title}?",
        "contrast": f"Một góc nhìn khác về {title}.",
        "story": f"Câu chuyện hôm nay: {title}.",
        "evidence": f"Thông tin nổi bật: {title}.",
        "outcome": f"Gợi ý sử dụng: {title}.",
    }
    return templates_by_id.get(choice, "").strip()


def _prepare_rows(rows: list[dict[str, str]], settings: dict[str, Any]) -> list[dict[str, str]]:
    result = []
    for row in rows:
        item = dict(row)
        item["_hook_text"] = "" if settings.get("template") == "phong_canh" else _make_hook(item, settings)
        result.append(item)
    return result


def _engine_config(settings: dict[str, Any], upload_dir: Path, work_dir: Path) -> dict[str, Any]:
    platform = str(settings.get("platform", "tiktok"))
    if platform not in PLATFORM_MAP:
        raise HTTPException(422, "Nền tảng video không hợp lệ.")
    preset, width, height = PLATFORM_MAP[platform]
    config = load_config(ROOT / "config.example.json")
    logo_path = next((str(p) for p in upload_dir.glob("logo.*") if p.is_file()), None)
    landscape_mode = settings.get("template") == "phong_canh"
    config.update({"preset": preset, "fps": 24 if landscape_mode else 30,
                   "duration_seconds": 30 if landscape_mode else 5, "audio_lufs": -15.0,
                   "audio_true_peak_db": -1.5, "audio_lra": 11.0,
                   "font_file": str(ROOT / "assets/fonts/Roboto-Regular.ttf"),
                   "brand_name": "Cờ Đầu", "logo_file": logo_path,
                   "temp_dir": str(work_dir / "tmp"), "_dimensions": {"width": width, "height": height}})
    voice = str(settings.get("voice") or "Minh Quân").strip()
    if len(voice) > 100:
        raise HTTPException(422, "Tên giọng đọc quá dài.")
    config["narration"].update({"enabled": not landscape_mode, "provider": "vieneu", "mode": "v3turbo", "voice": voice,
                                "include_title": True, "include_description": True, "include_price": False})
    style = next((item for item in SUBTITLES if item["id"] == settings.get("subtitle_preset")), SUBTITLES[0])
    config["subtitles"].update({"enabled": not landscape_mode, "timing_provider": "whisper.cpp",
                                "highlight_hex": style["highlight_hex"], "primary_hex": style["primary_hex"],
                                "outline_hex": style["outline_hex"], "font_height_divisor": style["font_height_divisor"],
                                "margin_v": max(50, height // 14)})
    config["whisper"] = {"threads": 4, "dtw": True}
    config["workers"] = 1 if landscape_mode else (int(settings.get("workers") or 0) or None)
    config["slide_seconds"] = 2.5
    config["logo_file"] = None if landscape_mode else logo_path
    config["x264_preset"] = "ultrafast" if landscape_mode else config["x264_preset"]
    config["landscape_max_dimension"] = 960
    music = work_dir / "landscape-ballad-is-synthesized-at-render.wav" if landscape_mode else upload_dir / "music" / "background"
    music_files = list((upload_dir / "music").glob("background.*"))
    if landscape_mode:
        pass
    elif music_files:
        music = music_files[0]
    else:
        music = upload_dir / "music" / "silence.wav"
        if not music.is_file():
            _make_silent_audio(music)
    if not landscape_mode and not music.is_file():
        raise HTTPException(422, "Không có nhạc nền hoặc không thể tạo track im lặng.")
    config["_music_path"] = str(music)
    return config


def _validate_base_url(value: str) -> str:
    return _safe_public_url(value)


def _get_preview(preview_id: str) -> sqlite3.Row | None:
    with _db() as conn:
        return conn.execute("SELECT * FROM previews WHERE id=?", (preview_id,)).fetchone()


def _create_zip(job_id: str) -> Path:
    output = OUTPUTS / job_id
    archive = output / "all-videos.zip"
    files = sorted(output.glob("*.mp4"))
    if not files:
        raise HTTPException(404, "Chưa có video thành công để đóng gói ZIP.")
    if not archive.is_file() or archive.stat().st_mtime < max(p.stat().st_mtime for p in files):
        tmp = output / "all-videos.zip.tmp"
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for path in files:
                zf.write(path, arcname=path.name)
        tmp.replace(archive)
    return archive


def _job_payload(row: sqlite3.Row, *, include_paths: bool = False) -> dict[str, Any]:
    progress = json.loads(row["progress_json"] or "{}")
    items = progress.get("video_items", [])
    batches = []
    for batch in progress.get("batches", []):
        public_batch = dict(batch)
        if public_batch.get("status") == "completed" and int(public_batch.get("success_count", 0)) > 0:
            public_batch["zip_url"] = f"/api/jobs/{row['id']}/batches/{int(public_batch['batch_number'])}/zip"
        batches.append(public_batch)
    job_id = row["id"]
    public_items = []
    for item in items:
        copy = {k: v for k, v in item.items() if k not in {"path"}}
        if item.get("path") and Path(item["path"]).is_file():
            copy["download_url"] = f"/files/jobs/{job_id}/{urllib.parse.quote(Path(item['path']).name)}"
        public_items.append(copy)
    finished = row["status"] in {"completed", "failed"}
    success_count = int(row["success_count"])
    return {"job_id": job_id, "status": row["status"], "total": int(row["total"]), "done": int(row["done"]),
            "success_count": success_count, "failure_count": int(row["failure_count"]),
            "progress": round((int(row["done"]) / max(1, int(row["total"]))) * 100),
            "video_items": public_items, "batches": batches,
            "batch_size": int(progress.get("batch_size", 0)),
            "current_batch": progress.get("current_batch"),
            "zip_url": f"/api/jobs/{job_id}/zip" if finished and success_count else None,
            "expires_at": row["expires_at"], "error": row["error"] or None,
            "result": json.loads(row["result_json"] or "{}") if include_paths else None}


def _update_progress(job_id: str, event: dict[str, Any]) -> None:
    with _db() as conn:
        row = conn.execute("SELECT progress_json,total,done,success_count,failure_count FROM jobs WHERE id=?", (job_id,)).fetchone()
        if not row:
            return
        data = json.loads(row["progress_json"] or "{}")
        items = data.get("video_items", [])
        batches = data.get("batches", [])
        index = int(event.get("index", 0))
        stage = event.get("stage")
        status = event.get("status")
        if stage == "batch":
            number = int(event.get("batch_number", 0))
            batch = next((candidate for candidate in batches
                          if int(candidate.get("batch_number", 0)) == number), None)
            if batch is None:
                return
            if status == "running":
                batch.update({"status": "running", "started_at": _iso_precise(),
                              "start_index": event.get("start_index", batch.get("start_index")),
                              "end_index": event.get("end_index", batch.get("end_index"))})
                data["current_batch"] = number
            elif status == "completed":
                batch.update({"status": "completed", "finished_at": _iso_precise(),
                              "success_count": int(event.get("success_count", 0)),
                              "failure_count": int(event.get("failure_count", 0)),
                              "elapsed_seconds": float(event.get("elapsed_seconds", 0.0)),
                              "effective_workers": int(event.get("effective_workers", 1)),
                              "zip_ready": bool(event.get("zip_ready", False)),
                              "zip_ready_at": event.get("zip_ready_at"),
                              "zip_size_bytes": int(event.get("zip_size_bytes", 0)),
                              "zip_seconds": float(event.get("zip_seconds", 0.0)),
                              "elapsed_including_zip_seconds": float(event.get("elapsed_including_zip_seconds", event.get("elapsed_seconds", 0.0))),
                              "error": "; ".join(event.get("errors", []))[:500]})
                data["current_batch"] = number if number < int(event.get("batch_count", len(batches))) else None
        else:
            item = next((candidate for candidate in items if int(candidate.get("index", 0)) == index), None)
            if item is None:
                return
            if stage == "tts":
                item["status"] = "Đang tạo giọng đọc" if status != "failed" else "Lỗi giọng đọc"
            elif stage == "alignment":
                item["status"] = "Đang căn phụ đề bằng Whisper" if status != "failed" else "Lỗi căn phụ đề"
                if status == "failed":
                    item["error"] = str(event.get("message", "Whisper thất bại"))[:500]
            elif stage == "render":
                if status == "running":
                    item["status"] = "Đang dựng video"
                elif status == "done":
                    result = event.get("result") or {}
                    item.update({"status": "Thành công", "title": result.get("title", item.get("title")),
                                 "path": result.get("path"), "duration": result.get("duration"),
                                 "width": result.get("width"), "height": result.get("height")})
                elif status == "failed":
                    item["status"] = "Lỗi"
                    item["error"] = str(event.get("error", "Render thất bại"))[:500]
        data["video_items"] = items
        data["batches"] = batches
        data["batch_size"] = int(data.get("batch_size", 0))
        reported_done = event.get("overall_done", event.get("done", row["done"]))
        done = max(int(row["done"]), min(int(row["total"]), int(reported_done)))
        success = sum(1 for item in items if item.get("status") == "Thành công")
        failed = sum(1 for item in items if str(item.get("status", "")).startswith("Lỗi"))
        conn.execute("UPDATE jobs SET progress_json=?,done=?,success_count=?,failure_count=? WHERE id=?",
                     (json.dumps(data, ensure_ascii=False), done, success, failed, job_id))


def _create_batch_zip(job_id: str, batch_number: int, results: list[dict[str, Any]]) -> tuple[Path | None, float]:
    started = time.perf_counter()
    paths = [Path(item["path"]) for item in results
             if item.get("path") and Path(item["path"]).is_file()]
    if not paths:
        return None, time.perf_counter() - started
    output = OUTPUTS / job_id
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"batch-{batch_number:03d}.zip"
    temporary = output / f"batch-{batch_number:03d}.zip.tmp"
    with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for path in sorted(paths, key=lambda p: p.name):
            zf.write(path, arcname=path.name)
    temporary.replace(archive)
    return archive, time.perf_counter() - started


def _job_progress_callback(job_id: str):
    def callback(event: dict[str, Any]) -> None:
        enriched = dict(event)
        if event.get("stage") == "batch" and event.get("status") == "completed":
            archive, zip_seconds = _create_batch_zip(job_id, int(event["batch_number"]),
                                                     event.get("results", []))
            enriched["zip_ready"] = bool(archive)
            enriched["zip_ready_at"] = _iso_precise() if archive else None
            enriched["zip_size_bytes"] = archive.stat().st_size if archive else 0
            enriched["zip_seconds"] = round(zip_seconds, 3)
            enriched["elapsed_including_zip_seconds"] = round(float(event.get("elapsed_seconds", 0.0)) + zip_seconds, 3)
        _update_progress(job_id, enriched)
    return callback


def _run_job_sync(job_id: str, preview: sqlite3.Row) -> dict[str, Any]:
    upload_dir = Path(preview["upload_dir"])
    csv_path = upload_dir / "products.csv"
    settings = json.loads(preview["settings_json"])
    rows = _prepare_rows(read_rows(csv_path), settings)
    output_dir = OUTPUTS / job_id
    output_dir.mkdir(parents=True, exist_ok=True)
    config = _engine_config(settings, upload_dir, output_dir)
    images_dir = upload_dir / "images"
    results, stats = run_batches(rows, settings["template"], config, images_dir,
                                 Path(config.pop("_music_path")), output_dir,
                                 int(settings.get("batch_size", 10)),
                                 int(settings["workers"]) if settings.get("workers") else None,
                                 progress_callback=_job_progress_callback(job_id))
    (output_dir / "render-summary.json").write_text(json.dumps({"results": results, "stats": stats}, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"results": results, "stats": stats}


async def _send_telegram(token: str, chat_id: str, text: str) -> bool:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    body = urllib.parse.urlencode({"chat_id": chat_id, "text": text, "disable_web_page_preview": "true"}).encode()
    request = urllib.request.Request(url, data=body, headers={"Content-Type": "application/x-www-form-urlencoded"}, method="POST")
    try:
        def send() -> bool:
            with urllib.request.urlopen(request, timeout=15) as response:
                data = json.loads(response.read(65536).decode("utf-8"))
                return response.status == 200 and bool(data.get("ok"))
        return await asyncio.to_thread(send)
    except Exception:
        # Never log/store the bot token or Telegram's request URL.
        return False


async def _background_job(job_id: str, preview_id: str, token: str, chat_id: str,
                          base_url: str) -> None:
    with _db() as conn:
        conn.execute("UPDATE jobs SET status='queued' WHERE id=?", (job_id,))
    try:
        async with app.state.batch_semaphore:
            with _db() as conn:
                conn.execute("UPDATE jobs SET status='running' WHERE id=?", (job_id,))
            preview = _get_preview(preview_id)
            if preview is None:
                raise RuntimeError("Preview đã hết hạn hoặc không còn tồn tại.")
            result = await asyncio.to_thread(_run_job_sync, job_id, preview)
            stats = result["stats"]
            with _db() as conn:
                row = conn.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
                data = json.loads(row["progress_json"] or "{}")
                items = data.get("video_items", [])
                error_by_index = {}
                for message in stats.get("errors", []):
                    match = re.match(r"^\s*(\d+):", str(message))
                    if match:
                        error_by_index[int(match.group(1))] = str(message).split(":", 2)[-1].strip()[:500]
                for item in items:
                    if item.get("status") != "Thành công":
                        item["status"] = "Lỗi"
                        item["error"] = item.get("error") or error_by_index.get(
                            int(item.get("index", 0)), "Tác vụ trước đó thất bại; video không được xuất.")
                data["video_items"] = items
                success = sum(1 for item in items if item.get("status") == "Thành công")
                failed = int(row["total"]) - success
                done = int(row["total"])
                final_status = "completed" if success else "failed"
                result_json = {"stats": stats, "elapsed_seconds": stats.get("elapsed_seconds"),
                               "notification": "đang gửi" if token and chat_id else "không cấu hình"}
                conn.execute("UPDATE jobs SET status=?,done=?,success_count=?,failure_count=?,progress_json=?,result_json=?,error=?,expires_at=? WHERE id=?",
                             (final_status, done, success, failed, json.dumps(data, ensure_ascii=False),
                              json.dumps(result_json, ensure_ascii=False), "" if success else "Không có video nào render thành công.",
                              _iso(_now() + timedelta(seconds=TTL_SECONDS)), job_id))
            if token and chat_id:
                link = f"{base_url}/api/jobs/{job_id}/zip" if base_url else ""
                message = (f"Mẻ Video Hàng Loạt đã kết thúc.\nThành công: {success}/{done}\nThất bại: {failed}/{done}" +
                           (f"\nTải ZIP: {link}" if link and success else "\nKhông có video thành công để tải."))
                sent = await _send_telegram(token, chat_id, message)
                with _db() as conn:
                    row = conn.execute("SELECT result_json FROM jobs WHERE id=?", (job_id,)).fetchone()
                    data = json.loads(row[0] or "{}")
                    data["notification"] = "đã gửi" if sent else "gửi thất bại; kiểm tra Bot Token, Chat ID và kết nối mạng"
                    conn.execute("UPDATE jobs SET result_json=? WHERE id=?", (json.dumps(data, ensure_ascii=False), job_id))
    except Exception as exc:
        # Keep errors useful without exposing request secrets or full local paths.
        safe_error = str(exc).replace(token, "[đã ẩn]")[:1000] if token else str(exc)[:1000]
        with _db() as conn:
            row = conn.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
            if row:
                data = json.loads(row["progress_json"] or "{}")
                for item in data.get("video_items", []):
                    if item.get("status", "Đang chờ") in {"Đang chờ", "Đang tạo giọng đọc", "Đang căn phụ đề bằng Whisper", "Đang dựng video"}:
                        item["status"] = "Lỗi"
                        item["error"] = safe_error[:500]
                for batch in data.get("batches", []):
                    if batch.get("status") in {"queued", "running"}:
                        batch.update({"status": "failed", "error": safe_error[:500], "finished_at": _iso()})
                successes = sum(1 for item in data.get("video_items", []) if item.get("status") == "Thành công")
                failures = int(row["total"]) - successes
                conn.execute("UPDATE jobs SET status='failed',done=total,success_count=?,failure_count=?,progress_json=?,error=?,expires_at=? WHERE id=?",
                             (successes, failures, json.dumps(data, ensure_ascii=False), safe_error,
                              _iso(_now() + timedelta(seconds=TTL_SECONDS)), job_id))


@app.on_event("startup")
async def startup() -> None:
    if not os.getenv("VIDEO_APP_PASSWORD"):
        raise RuntimeError("Cần đặt VIDEO_APP_PASSWORD để bật trang đăng nhập an toàn.")
    _init_db()
    app.state.batch_semaphore = asyncio.Semaphore(1)
    app.state.job_tasks = set()
    app.state.cleanup_task = asyncio.create_task(_cleanup_loop())


@app.on_event("shutdown")
async def shutdown() -> None:
    task = getattr(app.state, "cleanup_task", None)
    if task:
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass


async def _cleanup_loop() -> None:
    while True:
        await asyncio.sleep(900)
        await asyncio.to_thread(cleanup_expired)


@app.middleware("http")
async def protect_and_limit(request: Request, call_next):
    path = request.url.path
    public_theme_assets = {"/static/theme.css", "/static/theme.js"}
    if path not in {"/healthz", "/login", *public_theme_assets} and not _valid_session_token(request.cookies.get(SESSION_COOKIE)):
        if path.startswith("/api/"):
            return JSONResponse({"detail": "Phiên đăng nhập không hợp lệ hoặc đã hết hạn."}, status_code=401)
        requested = path + (f"?{request.url.query}" if request.url.query else "")
        location = "/login?" + urllib.parse.urlencode({"next": requested})
        return RedirectResponse(location, status_code=303)
    if request.url.path == "/api/previews":
        try:
            declared = int(request.headers.get("content-length", "0"))
        except ValueError:
            declared = 0
        if declared > MAX_REQUEST_BYTES:
            return JSONResponse({"detail": f"Tổng dung lượng đợt tải lên vượt {MAX_REQUEST_BYTES // (1024*1024)} MiB."}, status_code=413)
    response = await call_next(request)
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    response.headers.setdefault("Referrer-Policy", "no-referrer")
    if path == "/login":
        response.headers.setdefault("Cache-Control", "no-store")
    return response


@app.get("/healthz")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request, next: str = "/", signed_out: str = ""):
    if _valid_session_token(request.cookies.get(SESSION_COOKIE)):
        return RedirectResponse(_safe_next(next), status_code=303)
    message = "Bạn đã đăng xuất an toàn." if signed_out == "1" else ""
    return templates.TemplateResponse(request=request, name="login.html",
                                      context={"next": _safe_next(next), "error": "", "message": message})


@app.post("/login", response_class=HTMLResponse)
async def login_submit(request: Request):
    password = os.getenv("VIDEO_APP_PASSWORD", "")
    try:
        form = await request.form()
        supplied = str(form.get("password", ""))
        next_url = _safe_next(str(form.get("next", "/")))
    except Exception:
        supplied, next_url = "", "/"
    if not password:
        return templates.TemplateResponse(request=request, name="login.html",
                                          context={"next": next_url, "error": "Máy chủ chưa cấu hình mật khẩu truy cập.", "message": ""},
                                          status_code=503)
    if len(supplied) > 1024 or not hmac.compare_digest(supplied.encode("utf-8"), password.encode("utf-8")):
        return templates.TemplateResponse(request=request, name="login.html",
                                          context={"next": next_url, "error": "Mật khẩu chưa chính xác. Hãy thử lại.", "message": ""},
                                          status_code=401)
    response = RedirectResponse(next_url, status_code=303)
    forwarded_proto = request.headers.get("x-forwarded-proto", "").split(",", 1)[0].strip().lower()
    secure_cookie = request.url.scheme == "https" or forwarded_proto == "https"
    response.set_cookie(SESSION_COOKIE, _create_session_token(), max_age=SESSION_TTL_SECONDS,
                        httponly=True, secure=secure_cookie, samesite="strict", path="/")
    response.headers["Cache-Control"] = "no-store"
    return response


@app.post("/logout")
def logout(request: Request):
    forwarded_proto = request.headers.get("x-forwarded-proto", "").split(",", 1)[0].strip().lower()
    secure_cookie = request.url.scheme == "https" or forwarded_proto == "https"
    response = RedirectResponse("/login?signed_out=1", status_code=303)
    response.delete_cookie(SESSION_COOKIE, path="/", httponly=True, secure=secure_cookie, samesite="strict")
    return response


def _render_page(request: Request, page: str) -> HTMLResponse:
    return templates.TemplateResponse(request=request, name="studio.html", context={"page": page})


@app.get("/", response_class=HTMLResponse)
def studio_page(request: Request):
    return _render_page(request, "studio")


@app.get("/intro", response_class=HTMLResponse)
def intro_page(request: Request):
    return _render_page(request, "intro")


@app.get("/guide", response_class=HTMLResponse)
def guide_page(request: Request):
    return _render_page(request, "guide")


@app.get("/credits", response_class=HTMLResponse)
def credits_page(request: Request):
    return _render_page(request, "credits")


@app.get("/api/catalog")
def api_catalog() -> dict[str, Any]:
    return _catalog()


@app.get("/api/video-library")
def api_video_library() -> dict[str, Any]:
    data = get_video_library()
    return {key: value for key, value in data.items() if key != "sources"}


@app.get("/api/credits")
def api_credits() -> dict[str, Any]:
    return {"sources": _credits_sources()}


@app.get("/credits/licenses.md")
def download_licenses():
    return FileResponse(ROOT / "LICENSES.md", media_type="text/markdown", filename="LICENSES.md")


@app.get("/credits/credits.md")
def download_credits():
    return FileResponse(ROOT / "CREDITS.md", media_type="text/markdown", filename="CREDITS.md")


@app.post("/api/previews")
async def create_preview(
    csv: UploadFile = File(...), images: list[UploadFile] = File(...),
    music: UploadFile | None = File(None), logo: UploadFile | None = File(None),
    industry: str = Form(...), template: str = Form(...), platform: str = Form(...),
    hook_mode: str = Form("curiosity"), hook_text: str = Form(""),
    subtitle_preset: str = Form("karaoke_yellow"), voice: str = Form(""), workers: str = Form(""),
    batch_size: str = Form("10"),
) -> dict[str, Any]:
    if template not in {t["id"] for t in TEMPLATES}:
        raise HTTPException(422, "Mẫu video không hợp lệ.")
    if industry not in {i["id"] for i in INDUSTRIES}:
        raise HTTPException(422, "Ngành hàng không hợp lệ.")
    if platform not in PLATFORM_MAP:
        raise HTTPException(422, "Nền tảng không hợp lệ.")
    if hook_mode not in {h["id"] for h in HOOKS}:
        raise HTTPException(422, "Cách mở đầu không hợp lệ.")
    if subtitle_preset not in {s["id"] for s in SUBTITLES}:
        raise HTTPException(422, "Kiểu phụ đề không hợp lệ.")
    if not images or len(images) > LIMITS["max_images"]:
        raise HTTPException(422, f"Cần nạp 1–{LIMITS['max_images']} ảnh.")
    if workers and (not workers.isdigit() or not 1 <= int(workers) <= 6):
        raise HTTPException(422, "Số worker cần là số nguyên từ 1 đến 6.")
    if not batch_size.isdigit() or not 1 <= int(batch_size) <= MAX_CSV_ROWS:
        raise HTTPException(422, f"Số video mỗi đợt cần là số nguyên từ 1 đến {MAX_CSV_ROWS}.")
    preview_id = uuid4().hex
    upload_dir = UPLOADS / preview_id
    output_dir = PREVIEWS / preview_id
    image_dir = upload_dir / "images"
    try:
        await _store_upload(csv, upload_dir / "products.csv", LIMITS["csv_mb"] * 1024 * 1024, kind="csv")
        image_total = 0
        for n, image in enumerate(images, 1):
            filename = Path((image.filename or "image.png").replace("\\", "/")).name
            ext = Path(filename).suffix.lower()
            target = image_dir / f"{n:03d}{ext}"
            image_total += await _store_upload(image, target, LIMITS["image_mb"] * 1024 * 1024, kind="image")
        if image_total > LIMITS["total_images_mb"] * 1024 * 1024:
            raise HTTPException(413, f"Tổng dung lượng ảnh vượt {LIMITS['total_images_mb']} MiB; đã từ chối cả đợt nạp.")
        if music and template != "phong_canh":
            original = Path((music.filename or "music.wav").replace("\\", "/")).name
            await _store_upload(music, upload_dir / "music" / f"background{Path(original).suffix.lower()}",
                                LIMITS["music_mb"] * 1024 * 1024, kind="audio")
        if logo and template != "phong_canh":
            original = Path((logo.filename or "logo.png").replace("\\", "/")).name
            ext = Path(original).suffix.lower()
            if ext not in ALLOWED_IMAGES:
                raise HTTPException(415, "Logo chỉ nhận JPG, PNG hoặc WebP.")
            await _store_upload(logo, upload_dir / f"logo{ext}", LIMITS["logo_mb"] * 1024 * 1024, kind="image")
            if ext != ".png":
                (upload_dir / "logo.png").unlink(missing_ok=True)
                # Renderer accepts all supported raster formats; preserve the actual suffix in config below.
        rows = read_rows(upload_dir / "products.csv")
        if len(rows) > MAX_CSV_ROWS:
            raise HTTPException(422, f"CSV tối đa {MAX_CSV_ROWS} dòng dữ liệu cho mỗi mẻ.")
        if template in {"product_card", "slideshow"} and not list(image_dir.glob("*")):
            raise HTTPException(422, "Mẫu này cần ít nhất một ảnh.")
        if template == "phong_canh" and len(list(image_dir.glob("*"))) != 1:
            raise HTTPException(422, "Mẫu phong_canh chỉ nhận đúng một ảnh nguồn.")
        worker_count = 1 if template == "phong_canh" else (int(workers) if workers else None)
        settings = {"industry": industry, "template": template, "platform": platform, "hook_mode": hook_mode,
                    "hook_text": hook_text.strip(), "subtitle_preset": subtitle_preset,
                    "voice": voice.strip(), "workers": worker_count,
                    "batch_size": int(batch_size)}
        prepared = _prepare_rows(rows[:1], settings)
        config = _engine_config(settings, upload_dir, output_dir)
        config["logo_file"] = next((str(p) for p in upload_dir.glob("logo.*") if p.is_file()), None)
        results, stats = await asyncio.to_thread(
            run_batch, prepared, template, config, image_dir, Path(config.pop("_music_path")),
            output_dir / "rendered", worker_count)
        if stats.get("errors") or not results:
            raise HTTPException(422, "Preview thất bại: " + "; ".join(stats.get("errors", ["không có kết quả"]))[:1200])
        video_path = Path(results[0]["path"])
        if not video_path.is_file():
            raise HTTPException(500, "Preview không tạo được tệp video.")
        now = _now()
        expires = now + timedelta(seconds=TTL_SECONDS)
        with _db() as conn:
            conn.execute("INSERT INTO previews(id,created_at,expires_at,status,approved,used,settings_json,upload_dir,output_dir,video_path,row_title,total) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                         (preview_id, _iso(now), _iso(expires), "ready", 0, 0, json.dumps(settings, ensure_ascii=False),
                          str(upload_dir), str(output_dir), str(video_path), prepared[0].get("tieu_de", "Preview"), len(rows)))
        return {"preview_id": preview_id, "video_url": f"/files/previews/{preview_id}/preview.mp4",
                "expires_at": _iso(expires), "row_title": prepared[0].get("tieu_de", "Preview"),
                "settings": {"template": template, "platform": platform, "width": int(results[0]["width"]),
                             "height": int(results[0]["height"]), "duration_seconds": float(results[0]["duration"]),
                             "subtitle_preset": subtitle_preset,
                             "batch_size": int(batch_size), "workers": worker_count}}
    except HTTPException:
        _safe_remove(str(upload_dir))
        _safe_remove(str(output_dir))
        raise
    except Exception as exc:
        _safe_remove(str(upload_dir))
        _safe_remove(str(output_dir))
        raise HTTPException(500, f"Không tạo được preview: {str(exc)[:800]}") from exc


@app.post("/api/previews/{preview_id}/approve")
def approve_preview(preview_id: str) -> dict[str, Any]:
    if not re.fullmatch(r"[0-9a-f]{32}", preview_id):
        raise HTTPException(422, "Mã preview không hợp lệ.")
    with _db() as conn:
        row = conn.execute("SELECT status,approved,used,expires_at FROM previews WHERE id=?", (preview_id,)).fetchone()
        if not row or row["expires_at"] < _iso():
            raise HTTPException(404, "Preview đã hết hạn hoặc không tồn tại.")
        if row["status"] != "ready" or row["used"]:
            raise HTTPException(409, "Preview không còn khả dụng; hãy tạo preview mới.")
        conn.execute("UPDATE previews SET approved=1 WHERE id=? AND used=0", (preview_id,))
    return {"preview_id": preview_id, "approved": True}


@app.post("/api/jobs")
async def create_job(request: Request) -> dict[str, Any]:
    try:
        payload = await request.json()
    except Exception as exc:
        raise HTTPException(400, "Yêu cầu JSON không hợp lệ.") from exc
    preview_id = str(payload.get("preview_id", ""))
    if not re.fullmatch(r"[0-9a-f]{32}", preview_id):
        raise HTTPException(422, "Mã preview không hợp lệ.")
    if payload.get("approved") is not True:
        raise HTTPException(409, "Cần xem preview và xác nhận duyệt trước khi chạy cả mẻ.")
    token = str(payload.get("telegram_bot_token", "")).strip()
    chat_id = str(payload.get("telegram_chat_id", "")).strip()
    if bool(token) != bool(chat_id):
        raise HTTPException(422, "Để trống cả hai trường Telegram hoặc nhập đủ Bot Token và Chat ID.")
    if len(token) > 256 or len(chat_id) > 128:
        raise HTTPException(422, "Thông tin Telegram vượt giới hạn độ dài.")
    if chat_id and not re.fullmatch(r"[A-Za-z0-9_@-]+", chat_id):
        raise HTTPException(422, "Chat ID chỉ được gồm chữ, số, gạch dưới hoặc dấu gạch ngang.")
    base_url = _safe_public_url(str(payload.get("public_base_url", ""))) or str(request.base_url).rstrip("/")
    preview = _get_preview(preview_id)
    if not preview or preview["expires_at"] < _iso():
        raise HTTPException(404, "Preview đã hết hạn; hãy tạo preview mới.")
    if not preview["approved"]:
        raise HTTPException(409, "Cần phát hết preview và duyệt trước khi chạy cả mẻ.")
    if preview["used"]:
        raise HTTPException(409, "Preview này đã được dùng để chạy một mẻ; hãy tạo preview mới cho mẻ tiếp theo.")
    if preview["status"] != "ready":
        raise HTTPException(409, "Preview chưa sẵn sàng để chạy mẻ.")
    if not Path(preview["video_path"]).is_file():
        raise HTTPException(410, "Tệp preview đã bị dọn; hãy tạo preview mới.")
    settings = json.loads(preview["settings_json"])
    job_id = uuid4().hex
    rows = read_rows(Path(preview["upload_dir"]) / "products.csv")
    batch_size = int(settings.get("batch_size", 10))
    batch_count = (len(rows) + batch_size - 1) // batch_size
    video_items = [{"index": int(row["_index"]), "title": row.get("tieu_de", ""),
                    "batch_number": (position - 1) // batch_size + 1,
                    "status": "Đang chờ"} for position, row in enumerate(rows, 1)]
    batches = []
    for number, offset in enumerate(range(0, len(rows), batch_size), 1):
        chunk = rows[offset:offset + batch_size]
        batches.append({"batch_number": number, "batch_count": batch_count,
                        "batch_size": len(chunk), "start_index": int(chunk[0]["_index"]),
                        "end_index": int(chunk[-1]["_index"]), "status": "queued",
                        "success_count": 0, "failure_count": 0})
    now = _now()
    expires = now + timedelta(seconds=TTL_SECONDS)
    with _db() as conn:
        conn.execute("UPDATE previews SET approved=1,used=1 WHERE id=? AND used=0", (preview_id,))
        if conn.total_changes == 0:
            raise HTTPException(409, "Preview đã được sử dụng ở một yêu cầu khác.")
        conn.execute("INSERT INTO jobs(id,preview_id,created_at,expires_at,status,total,done,success_count,failure_count,progress_json,result_json,error) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                     (job_id, preview_id, _iso(now), _iso(expires), "queued", len(rows), 0, 0, 0,
                      json.dumps({"video_items": video_items, "batches": batches,
                                  "batch_size": batch_size, "batch_count": batch_count,
                                  "current_batch": None}, ensure_ascii=False), "{}", ""))
    # Tokens remain only in this task's memory; they are never written to disk or logs.
    task = asyncio.create_task(_background_job(job_id, preview_id, token, chat_id, base_url))
    app.state.job_tasks.add(task)
    task.add_done_callback(app.state.job_tasks.discard)
    return {"job_id": job_id, "status": "queued", "expires_at": _iso(expires)}


@app.get("/api/jobs/{job_id}")
def get_job(job_id: str) -> dict[str, Any]:
    with _db() as conn:
        row = conn.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Không tìm thấy mẻ video hoặc mẻ đã hết hạn.")
    return _job_payload(row)


@app.get("/api/jobs/{job_id}/zip")
def download_zip(job_id: str):
    with _db() as conn:
        row = conn.execute("SELECT status,success_count,expires_at FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Mẻ video đã hết hạn hoặc không tồn tại.")
    if row["status"] not in {"completed", "failed"}:
        raise HTTPException(409, "Mẻ đang xử lý; ZIP chưa sẵn sàng.")
    if row["expires_at"] < _iso():
        raise HTTPException(410, "Tệp đã hết hạn sau 24 giờ và được dọn tự động.")
    path = _create_zip(job_id)
    return FileResponse(path, media_type="application/zip", filename=f"video-hang-loat-{job_id[:8]}.zip")


@app.get("/api/jobs/{job_id}/batches/{batch_number}/zip")
def download_batch_zip(job_id: str, batch_number: int):
    if not re.fullmatch(r"[0-9a-f]{32}", job_id) or not 1 <= batch_number <= MAX_CSV_ROWS:
        raise HTTPException(422, "Mã job hoặc số đợt không hợp lệ.")
    with _db() as conn:
        row = conn.execute("SELECT status,expires_at,progress_json FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Không tìm thấy mẻ video hoặc mẻ đã hết hạn.")
    if row["expires_at"] < _iso():
        raise HTTPException(410, "Tệp đã hết hạn sau 24 giờ và được dọn tự động.")
    progress = json.loads(row["progress_json"] or "{}")
    batch = next((item for item in progress.get("batches", [])
                  if int(item.get("batch_number", 0)) == batch_number), None)
    if not batch or batch.get("status") != "completed":
        raise HTTPException(409, "Đợt này chưa hoàn tất; ZIP sẽ sẵn sàng ngay khi xử lý xong đợt.")
    if int(batch.get("success_count", 0)) < 1:
        raise HTTPException(404, "Đợt này không có video thành công để tải.")
    path = OUTPUTS / job_id / f"batch-{batch_number:03d}.zip"
    if not path.is_file():
        raise HTTPException(404, "Không tìm thấy ZIP của đợt đã hoàn tất.")
    return FileResponse(path, media_type="application/zip",
                        filename=f"video-hang-loat-{job_id[:8]}-dot-{batch_number:03d}.zip")


@app.get("/files/previews/{preview_id}/preview.mp4")
def preview_file(preview_id: str):
    row = _get_preview(preview_id)
    if not row or row["expires_at"] < _iso():
        raise HTTPException(404, "Preview đã hết hạn hoặc không tồn tại.")
    path = Path(row["video_path"])
    if not path.is_file():
        raise HTTPException(404, "Tệp preview đã được dọn.")
    return FileResponse(path, media_type="video/mp4", filename="preview.mp4")


@app.get("/files/jobs/{job_id}/{filename}")
def video_file(job_id: str, filename: str):
    with _db() as conn:
        row = conn.execute("SELECT status,expires_at FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not row or row["expires_at"] < _iso():
        raise HTTPException(404, "Video đã hết hạn sau 24 giờ hoặc không tồn tại.")
    if Path(filename).name != filename or not filename.lower().endswith(".mp4"):
        raise HTTPException(400, "Tên tệp không hợp lệ.")
    path = OUTPUTS / job_id / filename
    if not path.is_file():
        raise HTTPException(404, "Không tìm thấy video.")
    return FileResponse(path, media_type="video/mp4", filename=filename)


@app.get("/api/health")
def api_health() -> dict[str, str]:
    return {"status": "ok", "mode": "local/VPS"}


# A password is required for the signed-cookie login, even on loopback.
def serve(host: str = "127.0.0.1", port: int = 8000) -> None:
    import uvicorn
    if not os.getenv("VIDEO_APP_PASSWORD"):
        raise SystemExit("Cần đặt VIDEO_APP_PASSWORD trong môi trường/.env trước khi chạy ứng dụng.")
    uvicorn.run("webapp.main:app", host=host, port=port, reload=False, workers=1)
