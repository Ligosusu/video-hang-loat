#!/usr/bin/env python3
"""Browser QA for the business redesign and signed-cookie login.

Run with VIDEO_QA_PASSWORD set to the local-only password used by the QA server.
This script mocks preview/job responses only to capture the real progress UI; it does
not render a video or write fixture jobs to the application database.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "ui-redesign" / "evidence"
BASE_URL = os.getenv("UI_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
PASSWORD = os.environ["VIDEO_QA_PASSWORD"]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    observations: dict[str, object] = {
        "base_url": BASE_URL,
        "captured_at_utc": datetime.now(timezone.utc).isoformat(),
        "screenshots": [],
        "viewports": {},
        "auth": {},
        "library": {},
        "mocked_progress_flow": {},
        "console_errors": [],
        "page_errors": [],
    }
    expires = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat().replace("+00:00", "Z")
    job_payload = {
        "job_id": "qa-redesign-job",
        "status": "running",
        "total": 10,
        "done": 4,
        "success_count": 3,
        "failure_count": 1,
        "progress": 40,
        "video_items": [
            {"index": 1, "batch_number": 1, "title": "Áo linen màu kem", "status": "Thành công", "download_url": "/files/qa/linen.mp4"},
            {"index": 2, "batch_number": 1, "title": "Túi cói thủ công", "status": "Thành công", "download_url": "/files/qa/bag.mp4"},
            {"index": 3, "batch_number": 1, "title": "Bình giữ nhiệt", "status": "Lỗi", "error": "QA minh họa: một mục cần thử lại."},
            {"index": 4, "batch_number": 1, "title": "Nến thơm quà tặng", "status": "Thành công", "download_url": "/files/qa/candle.mp4"},
            {"index": 5, "batch_number": 1, "title": "Giỏ quà Tết", "status": "Đang dựng video"},
            {"index": 6, "batch_number": 1, "title": "Trà sen Tây Hồ", "status": "Đang chờ"},
            {"index": 7, "batch_number": 1, "title": "Cà phê rang xay", "status": "Đang chờ"},
            {"index": 8, "batch_number": 1, "title": "Sổ tay bìa vải", "status": "Đang chờ"},
            {"index": 9, "batch_number": 1, "title": "Bộ chăm sóc da", "status": "Đang chờ"},
            {"index": 10, "batch_number": 1, "title": "Hộp quà doanh nghiệp", "status": "Đang chờ"},
        ],
        "batches": [
            {"batch_number": 1, "batch_count": 1, "batch_size": 10, "start_index": 1, "end_index": 10,
             "status": "running", "success_count": 3, "failure_count": 1, "zip_ready": False}
        ],
        "zip_url": None,
        "expires_at": expires,
        "error": None,
        "result": None,
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox", "--disable-dev-shm-usage"])
        context = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1,
                                      is_mobile=True, has_touch=True)
        page = context.new_page()
        page.on("console", lambda message: observations["console_errors"].append(message.text)
                if message.type == "error" else None)
        page.on("pageerror", lambda error: observations["page_errors"].append(str(error)))

        page.goto(BASE_URL + "/", wait_until="networkidle")
        assert page.url.startswith(BASE_URL + "/login"), f"Root did not redirect to login: {page.url}"
        assert page.locator("#login-password").is_visible()
        assert page.locator("#toggle-password").is_visible()
        page.screenshot(path=str(OUT / "login-390.png"), full_page=True)
        observations["screenshots"].append("login-390.png")
        page.set_viewport_size({"width": 1440, "height": 1000})
        page.screenshot(path=str(OUT / "login-1440.png"), full_page=True)
        observations["screenshots"].append("login-1440.png")

        page.set_viewport_size({"width": 390, "height": 844})
        page.locator("#login-password").fill("not-the-password")
        page.locator(".submit-button").click()
        page.locator(".login-error").wait_for(state="visible")
        observations["auth"]["wrong_password_rejected"] = "Mật khẩu chưa chính xác" in page.locator(".login-error").inner_text()
        assert observations["auth"]["wrong_password_rejected"]
        observations["auth"]["expected_pre_auth_console_messages"] = len(observations["console_errors"])
        observations["console_errors"].clear()
        page.locator("#login-password").fill(PASSWORD)
        page.locator(".submit-button").click()
        page.wait_for_url(BASE_URL + "/", timeout=10000)
        page.locator("#studio-form").wait_for(state="visible")
        cookies = context.cookies(BASE_URL)
        session = next((item for item in cookies if item["name"] == "vhl_session"), None)
        assert session and session.get("httpOnly") is True and session.get("sameSite") == "Strict", "Session cookie flags missing"
        observations["auth"].update({"correct_password_redirected_to_studio": True,
                                     "cookie_http_only": session.get("httpOnly"),
                                     "cookie_same_site": session.get("sameSite"),
                                     "cookie_secure": session.get("secure")})
        page.wait_for_function("document.querySelector('#library-prompt-count')?.textContent === '85'", timeout=10000)
        counts = page.evaluate("fetch('/api/video-library').then(r=>r.json()).then(x=>x.counts)")
        observations["library"]["counts"] = counts
        assert {key: counts.get(key) for key in ("groups", "prompts", "skills")} == {"groups": 16, "prompts": 85, "skills": 18}, counts

        page.screenshot(path=str(OUT / "studio-390.png"), full_page=False)
        observations["screenshots"].append("studio-390.png")
        page.set_viewport_size({"width": 1440, "height": 1000})
        page.screenshot(path=str(OUT / "studio-1440.png"), full_page=False)
        observations["screenshots"].append("studio-1440.png")

        for width, height, mobile in [(320, 720, True), (390, 844, True), (1440, 1000, False)]:
            page.set_viewport_size({"width": width, "height": height})
            page.evaluate("window.scrollTo(0,0)")
            page.wait_for_timeout(150)
            metrics = page.evaluate("""() => {
              const w = document.documentElement.clientWidth;
              const offenders = [...document.querySelectorAll('body *')].map(e => {
                const r=e.getBoundingClientRect(); return {tag:e.tagName.toLowerCase(),id:e.id,
                  cls:String(e.className||'').slice(0,60),right:Math.round(r.right),width:Math.round(r.width)};
              }).filter((x,i,a)=>x.width>0 && x.right>w+1 && !document.querySelectorAll('body *')[i].closest('.workflow-nav')).slice(0,8);
              return {innerWidth,clientWidth:w,scrollWidth:document.documentElement.scrollWidth,offenders};
            }""")
            observations["viewports"][str(width)] = metrics
            assert metrics["scrollWidth"] <= metrics["clientWidth"], f"Horizontal overflow at {width}px: {metrics}"
            assert not metrics["offenders"], f"Elements exceed viewport at {width}px: {metrics['offenders']}"

        for width, height in [(390, 844), (1440, 1000)]:
            page.set_viewport_size({"width": width, "height": height})
            page.locator("#library-panel").scroll_into_view_if_needed()
            page.evaluate("""() => {
              const panel = document.querySelector('#library-panel');
              document.activeElement?.blur();
              document.querySelector('.skip-link')?.blur();
              window.scrollTo(0, Math.max(0, panel.getBoundingClientRect().top + window.scrollY - 78));
            }""")
            page.wait_for_timeout(200)
            page.screenshot(path=str(OUT / f"library-{width}.png"), full_page=False)
            observations["screenshots"].append(f"library-{width}.png")

        # Mock only the preview/job endpoints; the real app JS, forms and progress renderers run.
        def fake_endpoints(route):
            request = route.request
            url = request.url
            if url.endswith("/api/previews") and request.method == "POST":
                route.fulfill(status=200, content_type="application/json", body=json.dumps({
                    "preview_id": "qa-redesign-preview", "video_url": "https://qa.invalid/preview.mp4",
                    "row_title": "Áo linen màu kem", "expires_at": expires,
                }))
            elif url.endswith("/api/previews/qa-redesign-preview/approve") and request.method == "POST":
                route.fulfill(status=200, content_type="application/json", body='{"approved":true}')
            elif url.endswith("/api/jobs") and request.method == "POST":
                route.fulfill(status=200, content_type="application/json", body='{"job_id":"qa-redesign-job"}')
            elif url.endswith("/api/jobs/qa-redesign-job") and request.method == "GET":
                route.fulfill(status=200, content_type="application/json", body=json.dumps(job_payload, ensure_ascii=False))
            else:
                route.continue_()

        page.route("**/api/previews**", fake_endpoints)
        page.route("**/api/jobs**", fake_endpoints)
        page.route("https://qa.invalid/preview.mp4", lambda route: route.fulfill(status=200, content_type="video/mp4", body=b""))
        page.set_viewport_size({"width": 390, "height": 844})
        page.locator("#csv-file").set_input_files({"name": "qa.csv", "mimeType": "text/csv",
                                                      "buffer": b"tieu_de,mo_ta,gia\nAo linen,Hang Viet Nam,350000\n"})
        page.locator("#images-file").set_input_files({"name": "product.png", "mimeType": "image/png",
                                                         "buffer": bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000b49444154789c636000020000050001a5f645400000000049454e44ae426082")})
        page.locator("#create-preview").click()
        page.wait_for_function("document.querySelector('#preview-title')?.textContent.includes('Áo linen')", timeout=10000)
        page.evaluate("""(() => {
          const video = document.querySelector('#preview-video');
          Object.defineProperty(video, 'ended', { configurable: true, get: () => true });
          video.dispatchEvent(new Event('ended'));
        })()""")
        page.wait_for_function("document.querySelector('#preview-approved') && !document.querySelector('#preview-approved').disabled", timeout=10000)
        page.locator("#preview-approved").check()
        assert page.locator("#start-job").is_enabled()
        page.locator("#start-job").click()
        page.locator("#results-panel").wait_for(state="visible")
        page.wait_for_function("document.querySelector('#job-progress-text')?.textContent === '40%'", timeout=10000)
        assert page.locator("#results-content").is_visible()
        observations["mocked_progress_flow"] = {"preview_created": True, "preview_approval_recorded": True,
                                                   "job_started": True, "progress_percent": "40%",
                                                   "batch_cards": page.locator(".batch-progress-card").count(),
                                                   "video_rows": page.locator(".video-item").count(),
                                                   "note": "Preview/job endpoints mocked only for visual state; no real render performed."}
        for width, height in [(390, 844), (1440, 1000)]:
            page.set_viewport_size({"width": width, "height": height})
            page.locator("#results-panel").scroll_into_view_if_needed()
            panel_metrics = page.locator("#results-panel").evaluate("e => ({width:Math.round(e.getBoundingClientRect().width), parentWidth:Math.round(e.parentElement.getBoundingClientRect().width), right:Math.round(e.getBoundingClientRect().right)})")
            observations["mocked_progress_flow"][f"panel_{width}px"] = panel_metrics
            page.evaluate("""() => {
              const panel = document.querySelector('#results-panel');
              document.activeElement?.blur();
              document.querySelector('.skip-link')?.blur();
              window.scrollTo(0, Math.max(0, panel.getBoundingClientRect().top + window.scrollY - 78));
            }""")
            page.wait_for_timeout(200)
            page.screenshot(path=str(OUT / f"progress-{width}.png"), full_page=False)
            observations["screenshots"].append(f"progress-{width}.png")

        page.locator(".nav-logout").click()
        page.wait_for_url("**/login?signed_out=1", timeout=10000)
        observations["auth"]["logout_returns_to_login"] = page.locator(".login-message").is_visible()
        assert observations["auth"]["logout_returns_to_login"]
        assert not any("Uncaught" in item for item in observations["console_errors"])
        assert not observations["page_errors"], observations["page_errors"]

        (OUT / "browser-observations.json").write_text(json.dumps(observations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(observations, ensure_ascii=False, indent=2))
        context.close()
        browser.close()


if __name__ == "__main__":
    main()
