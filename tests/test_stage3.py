from __future__ import annotations

import asyncio
import json
import os
import subprocess
import tempfile
import unittest
import zipfile
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

from fastapi import HTTPException
from fastapi.testclient import TestClient

from engine.alignment import _parse_transcription, transcribe_word_timings
from engine.speech import write_karaoke_ass
from webapp import main
from webapp.video_library import LIBRARY_ROOT, load_video_library


class FakeUpload:
    filename = "large.png"

    def __init__(self, payload: bytes):
        self.payload = payload
        self.closed = False

    async def read(self, size: int = -1) -> bytes:
        data, self.payload = self.payload[:size], self.payload[size:]
        return data

    async def close(self) -> None:
        self.closed = True


class Stage3Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory(prefix="stage3-web-test-")
        self.env_patch = patch.dict(os.environ, {"VIDEO_APP_PASSWORD": "stage3-test-password",
                                                "VIDEO_DB_JOURNAL": "WAL"})
        self.env_patch.start()
        base = Path(self.tmp.name)
        self.patches = [
            patch.object(main, "DATA", base / "data"),
            patch.object(main, "UPLOADS", base / "data" / "uploads"),
            patch.object(main, "PREVIEWS", base / "data" / "previews"),
            patch.object(main, "OUTPUTS", base / "data" / "outputs"),
            patch.object(main, "TEMP", base / "data" / "tmp"),
            patch.object(main, "DB", base / "data" / "jobs.sqlite3"),
        ]
        for item in self.patches:
            item.start()
        self.client = TestClient(main.app)
        self.client.__enter__()
        login = self.client.post("/login", data={"password": "stage3-test-password"}, follow_redirects=False)
        if login.status_code != 303:
            raise AssertionError(f"Stage3 test setup login failed: HTTP {login.status_code}")

    def tearDown(self) -> None:
        self.client.__exit__(None, None, None)
        for item in reversed(self.patches):
            item.stop()
        self.env_patch.stop()
        self.tmp.cleanup()

    def test_login_cookie_wrong_password_logout_and_protected_routes(self) -> None:
        self.client.cookies.clear()
        denied_page = self.client.get("/", follow_redirects=False)
        self.assertEqual(denied_page.status_code, 303)
        self.assertTrue(denied_page.headers["location"].startswith("/login?"))
        self.assertEqual(self.client.get("/healthz").status_code, 200)
        self.assertEqual(self.client.get("/login").status_code, 200)

        denied_api = self.client.get("/api/catalog", follow_redirects=False)
        self.assertEqual(denied_api.status_code, 401)
        self.assertIn("Phiên đăng nhập", denied_api.json()["detail"])
        denied_static = self.client.get("/static/app.css", follow_redirects=False)
        self.assertEqual(denied_static.status_code, 303)

        wrong = self.client.post("/login", data={"password": "incorrect"}, follow_redirects=False)
        self.assertEqual(wrong.status_code, 401)
        self.assertIn("Mật khẩu chưa chính xác", wrong.text)
        self.assertIsNone(self.client.cookies.get(main.SESSION_COOKIE))

        accepted = self.client.post("/login", data={"password": "stage3-test-password", "next": "/guide"},
                                    follow_redirects=False)
        self.assertEqual(accepted.status_code, 303)
        self.assertEqual(accepted.headers["location"], "/guide")
        cookie_header = accepted.headers.get("set-cookie", "")
        self.assertIn("httponly", cookie_header.lower())
        self.assertIn("samesite=strict", cookie_header.lower())
        token = self.client.cookies.get(main.SESSION_COOKIE)
        self.assertTrue(main._valid_session_token(token))
        self.assertEqual(self.client.get("/api/catalog").status_code, 200)

        logout = self.client.post("/logout", follow_redirects=False)
        self.assertEqual(logout.status_code, 303)
        self.assertEqual(logout.headers["location"], "/login?signed_out=1")
        self.assertIsNone(self.client.cookies.get(main.SESSION_COOKIE))
        self.assertEqual(self.client.get("/", follow_redirects=False).status_code, 303)
        self.assertIn("Bạn đã đăng xuất an toàn", self.client.get("/login?signed_out=1").text)

    def test_sqlite_delete_journal_override(self) -> None:
        isolated_db = main.DATA / "delete-journal.sqlite3"
        with patch.object(main, "DB", isolated_db), patch.dict(os.environ, {"VIDEO_DB_JOURNAL": "DELETE"}):
            conn = main._db()
            try:
                mode = str(conn.execute("PRAGMA journal_mode").fetchone()[0]).upper()
            finally:
                conn.close()
        self.assertEqual(mode, "DELETE")

    def _preview_row(self) -> tuple[str, Path]:
        preview_id = "a" * 32
        upload = main.UPLOADS / preview_id
        output = main.PREVIEWS / preview_id
        upload.mkdir(parents=True)
        output.mkdir(parents=True)
        (upload / "products.csv").write_text("tieu_de,mo_ta,gia\nTên,Mô tả,100\n", encoding="utf-8")
        video = output / "preview.mp4"
        video.write_bytes(b"test")
        expires = main._iso(main._now() + timedelta(hours=1))
        with main._db() as conn:
            conn.execute("INSERT INTO previews(id,created_at,expires_at,status,approved,used,settings_json,upload_dir,output_dir,video_path,row_title,total) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                         (preview_id, main._iso(), expires, "ready", 0, 0,
                          json.dumps({"template": "text_video", "workers": 1}),
                          str(upload), str(output), str(video), "Tên", 1))
        return preview_id, video

    def test_pages_catalog_and_dynamic_credits(self) -> None:
        for route in ("/", "/intro", "/guide", "/credits"):
            response = self.client.get(route)
            self.assertEqual(response.status_code, 200, route)
            self.assertIn("lang=\"vi\"", response.text)
        catalog = self.client.get("/api/catalog").json()
        self.assertEqual(catalog["limits"]["csv_mb"], 10)
        self.assertEqual(catalog["limits"]["total_images_mb"], 200)
        landscape_industry = next(item for item in catalog["industries"] if item["id"] == "landscape")
        self.assertEqual(landscape_industry["template"], "phong_canh")
        self.assertIn("phong_canh", {item["id"] for item in catalog["templates"]})
        credits = self.client.get("/api/credits").json()["sources"]
        self.assertTrue(any("whisper.cpp" in str(source).lower() for source in credits))
        self.assertTrue(any("Roboto" in str(source) for source in credits))
        batch = catalog["batch_settings"]
        self.assertEqual(batch["qa_reference"], {"seconds": 335.062, "videos": 20, "workers": 2})
        self.assertEqual([(item["id"], item["batch_size"]) for item in batch["presets"]],
                         [("light", 5), ("standard", 10), ("maximum", 20)])
        self.assertLessEqual(batch["presets"][2]["workers"], batch["machine"]["max_workers"])
        self.assertEqual(batch["presets"][2]["workers"], min(4, batch["machine"]["max_workers"]))

    def test_landscape_preview_config_is_offline_silent_text_free_and_thirty_seconds(self) -> None:
        base = Path(self.tmp.name)
        settings = {"template": "phong_canh", "platform": "youtube", "workers": None}
        config = main._engine_config(settings, base / "uploads", base / "work")
        self.assertEqual(config["duration_seconds"], 30)
        self.assertEqual(config["fps"], 24)
        self.assertEqual(config["audio_lufs"], -15.0)
        self.assertFalse(config["narration"]["enabled"])
        self.assertFalse(config["subtitles"]["enabled"])
        self.assertIsNone(config["logo_file"])
        self.assertEqual(config["workers"], 1)
        self.assertFalse(Path(config["_music_path"]).exists())
        rows = main._prepare_rows([{"_index": "1", "tieu_de": "No overlay"}],
                                  {"template": "phong_canh", "hook_mode": "custom", "hook_text": ""})
        self.assertEqual(rows[0]["_hook_text"], "")

    def test_gd35_library_counts_qa_stable_ids_variables_and_special_assets(self) -> None:
        library = load_video_library()
        report = json.loads((LIBRARY_ROOT / "QA-REPORT.json").read_text(encoding="utf-8"))
        self.assertEqual(library["qa_status"], "PASS")
        self.assertEqual(library["counts"]["groups"], 16)
        self.assertEqual(library["counts"]["prompts"], 85)
        self.assertEqual(library["counts"]["skills"], 18)
        self.assertEqual(library["counts"]["source_occurrences"], 55)
        self.assertEqual(library["counts"]["unique_sources"], 54)
        self.assertEqual({g["id"]: g["prompt_count"] for g in library["groups"]},
                         report["prompt_counts_by_group"])
        self.assertEqual({g["id"]: g["skill_count"] for g in library["groups"]},
                         report["skill_counts_by_group"])
        self.assertTrue(all(g["qa_status"] == "PASS" for g in library["groups"]))

        items = library["prompts"] + library["skills"]
        ids = [item["id"] for item in items]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(ids, [item["id"] for item in load_video_library()["prompts"]
                               + load_video_library()["skills"]])
        self.assertTrue(all(item["qa_status"] == "PASS" for item in items))
        self.assertTrue(all(item["acceptance_status"] in {"PASS", "REVISED"} for item in items))
        for item in items:
            self.assertTrue(item["content"].strip(), item["id"])
            tokens = [field["token"] for field in item["variables"]]
            self.assertEqual(len(tokens), len(set(tokens)), item["id"])
            for field in item["variables"]:
                self.assertIn(field["token"], item["content"], item["id"])
                if field["has_example"]:
                    self.assertIsNotNone(field["example"], item["id"])

        character = next(group for group in library["groups"] if group["id"] == "character")
        self.assertEqual((character["prompt_count"], character["skill_count"]), (9, 3))
        self.assertTrue(character["details"]["character_lock"].strip())
        self.assertEqual(len(character["details"]["scene_examples"]), 5)
        reference = LIBRARY_ROOT / character["details"]["reference_image_path"]
        self.assertTrue(reference.is_file())
        lipsync = next(group for group in library["groups"] if group["id"] == "lipsync")
        self.assertEqual((lipsync["prompt_count"], lipsync["skill_count"]), (4, 3))
        self.assertTrue({5, 10, 15}.issubset({row["duration_seconds"] for row in lipsync["details"]["timing_table"]}))
        self.assertEqual({5, 10, 15},
                         {item["scene_duration_seconds"] for item in lipsync["details"]["worked_timing_examples"]})

    def test_gd35_library_api_reference_image_and_complete_credits(self) -> None:
        library_response = self.client.get("/api/video-library")
        self.assertEqual(library_response.status_code, 200)
        library = library_response.json()
        self.assertEqual(library["counts"]["groups"], 16)
        self.assertEqual(library["counts"]["prompts"], 85)
        self.assertEqual(library["counts"]["skills"], 18)
        character = next(group for group in library["groups"] if group["id"] == "character")
        self.assertEqual(character["details"]["reference_image_url"],
                         "/video-library/assets/linh-an-character-reference.png")
        image = self.client.get(character["details"]["reference_image_url"])
        self.assertEqual(image.status_code, 200)
        self.assertTrue(image.headers.get("content-type", "").startswith("image/png"))

        source_manifest = json.loads((LIBRARY_ROOT / "sources.json").read_text(encoding="utf-8"))
        self.assertEqual(source_manifest["unique_sources"], 54)
        credits_markdown = self.client.get("/credits/credits.md")
        licenses_markdown = self.client.get("/credits/licenses.md")
        self.assertEqual(credits_markdown.status_code, 200)
        self.assertEqual(licenses_markdown.status_code, 200)
        source_rows = [line for line in credits_markdown.text.splitlines()
                       if line.startswith("| ") and line.split("|", 2)[1].strip().isdigit()]
        self.assertEqual(len(source_rows), 54)
        for source in source_manifest["sources"]:
            self.assertIn(source["url"], credits_markdown.text)
            self.assertIn(source["title"].replace("|", r"\|"), credits_markdown.text)
            self.assertIn(source["license"], credits_markdown.text)
            self.assertIn(source["license_evidence"], credits_markdown.text)
            self.assertIn(source["use_class"], credits_markdown.text)
        self.assertIn("không được hiểu là giấy phép áp lên prompt mới", licenses_markdown.text.lower())
        self.assertIn("LICENSES.md", self.client.get("/credits").text)
        self.assertIn("CREDITS.md", self.client.get("/credits").text)
        api_credits = self.client.get("/api/credits")
        self.assertEqual(api_credits.status_code, 200)
        self.assertTrue(any("Giai đoạn 3.5" in source["html"]
                            for source in api_credits.json()["sources"]))

    def test_studio_business_empty_loading_and_approval_states(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        html = response.text
        for marker in ("Đang tải giới hạn…", "Chưa chọn tệp", "Chưa chọn ảnh",
                       "Video xem trước sẽ xuất hiện ở đây", "Đang khởi tạo mẻ video…",
                       'id="batch-list"', 'id="video-list"'):
            self.assertIn(marker, html)
        self.assertIn("Không tải được giới hạn dung lượng từ danh mục.",
                      self.client.get("/static/app.js").text)
        self.assertRegex(html, r'<button[^>]*id="start-job"[^>]*disabled')
        self.assertRegex(html, r'<section[^>]*id="results-panel"[^>]*hidden')
        self.assertIn('id="approval-wrap" for="preview-approved" hidden', html)
        self.assertIn('id="telegram-bot-token" type="password"', html)
        self.assertIn('id="telegram-chat-id" type="password"', html)
        self.assertNotRegex(html, r'id="telegram-(?:bot-token|chat-id)"[^>]*\bvalue="[^"]+"')
        self.assertIn("Để trống cả hai nếu không dùng", html)
        credits = self.client.get("/credits")
        self.assertIn("Bản quyền & Nguồn tài nguyên", credits.text)
        self.assertIn('id="credits-content"', credits.text)
        self.assertIn("Đang tải thông tin bản quyền", credits.text)

    def test_completed_batch_zip_downloads_while_job_is_running(self) -> None:
        job_id = "b" * 32
        output = main.OUTPUTS / job_id
        output.mkdir(parents=True)
        archive = output / "batch-001.zip"
        with zipfile.ZipFile(archive, "w") as bundle:
            for index in range(1, 11):
                bundle.writestr(f"video-{index:03d}.mp4", f"mp4-{index}")
        expires = main._iso(main._now() + timedelta(hours=1))
        progress = {"batch_size": 10, "current_batch": 2,
                    "video_items": [{"index": i, "title": f"Video {i}", "batch_number": 1,
                                     "status": "Thành công", "path": str(output / f"video-{i:03d}.mp4")}
                                    for i in range(1, 11)],
                    "batches": [{"batch_number": 1, "batch_count": 2, "batch_size": 10,
                                 "start_index": 1, "end_index": 10, "status": "completed",
                                 "success_count": 10, "failure_count": 0, "zip_ready": True},
                                {"batch_number": 2, "batch_count": 2, "batch_size": 10,
                                 "start_index": 11, "end_index": 20, "status": "queued",
                                 "success_count": 0, "failure_count": 0}]}
        with main._db() as conn:
            conn.execute("INSERT INTO jobs(id,preview_id,created_at,expires_at,status,total,done,success_count,failure_count,progress_json,result_json,error) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                         (job_id, "c" * 32, main._iso(), expires, "running", 20, 10, 10, 0,
                          json.dumps(progress, ensure_ascii=False), "{}", ""))
        job = self.client.get(f"/api/jobs/{job_id}")
        self.assertEqual(job.status_code, 200)
        self.assertEqual(job.json()["status"], "running")
        self.assertEqual(job.json()["batches"][1]["status"], "queued")
        self.assertIsNone(job.json()["zip_url"], "ZIP toàn mẻ không được cấp trước khi job kết thúc")
        early = self.client.get(f"/api/jobs/{job_id}/batches/1/zip")
        self.assertEqual(early.status_code, 200)
        with zipfile.ZipFile(__import__("io").BytesIO(early.content)) as bundle:
            self.assertEqual(len(bundle.namelist()), 10)
        not_ready = self.client.get(f"/api/jobs/{job_id}/batches/2/zip")
        self.assertEqual(not_ready.status_code, 409)
        whole_batch = self.client.get(f"/api/jobs/{job_id}/zip")
        self.assertEqual(whole_batch.status_code, 409)

    def test_job_requires_server_recorded_approval_and_explicit_flag(self) -> None:
        preview_id, _ = self._preview_row()
        without_flag = self.client.post("/api/jobs", json={"preview_id": preview_id})
        self.assertEqual(without_flag.status_code, 409)
        not_approved = self.client.post("/api/jobs", json={"preview_id": preview_id, "approved": True})
        self.assertEqual(not_approved.status_code, 409)
        acknowledged = self.client.post(f"/api/previews/{preview_id}/approve")
        self.assertEqual(acknowledged.status_code, 200)
        with main._db() as conn:
            row = conn.execute("SELECT approved FROM previews WHERE id=?", (preview_id,)).fetchone()
        self.assertEqual(row["approved"], 1)

    def test_preview_rejects_zero_render_workers(self) -> None:
        response = self.client.post(
            "/api/previews",
            data={"industry": "retail", "template": "text_video", "platform": "tiktok",
                  "hook_mode": "curiosity", "subtitle_preset": "karaoke_yellow",
                  "workers": "0", "batch_size": "10"},
            files=[("csv", ("products.csv", b"tieu_de,mo_ta,gia\nA,B,100\n", "text/csv")),
                   ("images", ("item.png", b"not-used", "image/png"))],
        )
        self.assertEqual(response.status_code, 422)
        self.assertIn("từ 1 đến 6", response.json()["detail"])

    def test_ttl_cleanup_removes_expired_upload_and_preview(self) -> None:
        preview_id, video = self._preview_row()
        upload = main.UPLOADS / preview_id
        old_expiry = main._iso(main._now() - timedelta(seconds=2))
        with main._db() as conn:
            conn.execute("UPDATE previews SET expires_at=? WHERE id=?", (old_expiry, preview_id))
        outcome = main.cleanup_expired()
        self.assertEqual(outcome["previews"], 1)
        self.assertFalse(upload.exists())
        self.assertFalse(video.exists())

    def test_upload_limit_refuses_oversized_file_and_deletes_partial_data(self) -> None:
        target = main.UPLOADS / "partial.png"
        upload = FakeUpload(b"x" * 32)
        with self.assertRaises(HTTPException) as caught:
            asyncio.run(main._store_upload(upload, target, 16, kind="image"))
        self.assertEqual(caught.exception.status_code, 413)
        self.assertIn("vượt giới hạn", str(caught.exception.detail))
        self.assertFalse(target.exists())
        self.assertTrue(upload.closed)

    def test_whisper_offsets_are_used_as_word_times(self) -> None:
        payload = {"transcription": [
            {"text": " Xin", "offsets": {"from": 120, "to": 340}, "tokens": []},
            {"text": " chào", "offsets": {"from": 350, "to": 720}, "tokens": []},
        ]}
        words = _parse_transcription(payload, 2.0)
        self.assertEqual([word["text"] for word in words], ["Xin", "chào"])
        self.assertEqual((words[0]["start"], words[0]["end"]), (0.12, 0.34))
        self.assertTrue(all(word["method"].startswith("whisper.cpp-") for word in words))

    def test_whisper_invalid_utf8_retries_without_prompt_and_keeps_measured_offsets(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            binary, model, audio = root / "whisper-cli", root / "model.bin", root / "voice.wav"
            binary.write_bytes(b"test")
            model.write_bytes(b"test")
            audio.write_bytes(b"test")
            retry_payload = {"transcription": [
                {"text": " Xin", "offsets": {"from": 120, "to": 340}, "tokens": []}
            ], "result": {"language": "vi"}}
            whisper_commands = []

            def fake_run(command, **kwargs):
                if command[0] == "ffmpeg":
                    return subprocess.CompletedProcess(command, 0, "", "")
                if command[0] == "ffprobe":
                    return subprocess.CompletedProcess(command, 0, "1.0\n", "")
                whisper_commands.append(command)
                output_base = Path(command[command.index("--output-file") + 1])
                output = output_base.with_suffix(".json")
                if "--prompt" in command:
                    output.write_bytes(b'{"transcription":[{"text":"\xffXin","offsets":{"from":120,"to":340}}]}')
                else:
                    output.write_text(json.dumps(retry_payload), encoding="utf-8")
                return subprocess.CompletedProcess(command, 0, "", "")

            with patch("engine.alignment.subprocess.run", side_effect=fake_run):
                result = transcribe_word_timings(
                    audio, {"whisper": {"binary": str(binary), "model_path": str(model),
                                         "threads": 1, "dtw": False}}, root,
                    expected_text="Xin chào")
            self.assertEqual(len(whisper_commands), 2)
            self.assertIn("--prompt", whisper_commands[0])
            self.assertNotIn("--prompt", whisper_commands[1])
            self.assertEqual(result["encoding_retry"], "rerun_without_prompt")
            self.assertEqual(result["words"][0]["start"], 0.12)
            self.assertEqual(result["words"][0]["end"], 0.34)

    def test_ass_cue_rounds_only_to_centiseconds(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "x.ass"
            boundaries = write_karaoke_ass(
                "Xin chào", 1.0, path, word_timings=[
                    {"text": "Xin", "start": 0.1234, "end": 0.3476, "method": "whisper.cpp"},
                    {"text": "chào", "start": 0.3544, "end": 0.7222, "method": "whisper.cpp"},
                ])
            lines = [line for line in path.read_text(encoding="utf-8-sig").splitlines() if line.startswith("Dialogue:")]
            self.assertEqual(len(lines), 2)
            self.assertIn("0:00:00.12,0:00:00.35", lines[0])
            self.assertEqual(boundaries[0]["method"], "whisper.cpp")
            self.assertEqual(boundaries[1]["ass_end"], 0.72)


if __name__ == "__main__":
    unittest.main()
