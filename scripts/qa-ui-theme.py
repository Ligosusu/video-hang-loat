#!/usr/bin/env python3
"""Dark-theme browser regression and evidence capture for Video Hàng Loạt."""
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


def select_theme(page, theme: str) -> None:
    if page.locator("html").get_attribute("data-theme") != theme:
        page.locator("[data-theme-toggle]").click()
    page.wait_for_function("theme => document.documentElement.dataset.theme === theme", arg=theme)
    page.wait_for_timeout(240)
    assert page.locator("[data-theme-toggle]").get_attribute("aria-pressed") == ("true" if theme == "dark" else "false")


def page_metrics(page) -> dict[str, int]:
    return page.evaluate("""() => ({width:document.documentElement.clientWidth,
      scrollWidth:document.documentElement.scrollWidth})""")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    expires = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat().replace("+00:00", "Z")
    job = {
        "job_id": "qa-theme-job", "status": "running", "total": 10, "done": 4,
        "success_count": 3, "failure_count": 1, "progress": 40,
        "video_items": [
            {"index": i, "batch_number": 1,
             "title": ["Áo linen màu kem", "Túi cói thủ công", "Bình giữ nhiệt", "Nến thơm quà tặng"][i - 1]
                      if i < 5 else f"Sản phẩm {i}",
             "status": "Lỗi" if i == 3 else ("Thành công" if i < 4 else "Đang chờ"),
             **({"error": "QA minh họa: một mục cần thử lại."} if i == 3 else {})}
            for i in range(1, 11)
        ],
        "batches": [{"batch_number": 1, "batch_count": 1, "batch_size": 10,
                     "start_index": 1, "end_index": 10, "status": "running",
                     "success_count": 3, "failure_count": 1, "zip_ready": False}],
        "zip_url": None, "expires_at": expires, "error": None, "result": None,
    }
    report: dict[str, object] = {
        "captured_at_utc": datetime.now(timezone.utc).isoformat(),
        "screenshots": [], "viewports": {}, "informational_pages": {},
        "console_errors": [], "page_errors": [],
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, executable_path="/usr/bin/chromium",
                                    args=["--no-sandbox", "--disable-dev-shm-usage"])
        context = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1,
                                      is_mobile=True, has_touch=True)
        page = context.new_page()
        page.on("console", lambda message: report["console_errors"].append(message.text)
                if message.type == "error" else None)
        page.on("pageerror", lambda error: report["page_errors"].append(str(error)))

        # With an empty profile, first visit follows the OS. Test dark OS preference separately.
        system_context = browser.new_context(color_scheme="dark", viewport={"width": 390, "height": 844})
        system_page = system_context.new_page()
        system_page.goto(BASE_URL + "/login", wait_until="networkidle")
        assert system_page.locator("html").get_attribute("data-theme") == "dark"
        assert system_page.evaluate("localStorage.getItem('vhl-theme')") is None
        report["system_preference_default"] = "dark"
        system_context.close()

        page.goto(BASE_URL + "/", wait_until="networkidle")
        assert page.url.startswith(BASE_URL + "/login")
        assert page.locator("html").get_attribute("data-theme") == "light"
        assert page.evaluate("localStorage.getItem('vhl-theme')") is None
        target = page.locator("[data-theme-toggle]").bounding_box()
        assert target and target["width"] >= 44 and target["height"] >= 44, target
        report["theme_button_target_px"] = {"width": target["width"], "height": target["height"]}

        select_theme(page, "dark")
        assert page.evaluate("localStorage.getItem('vhl-theme')") == "dark"
        page.reload(wait_until="networkidle")
        assert page.locator("html").get_attribute("data-theme") == "dark"
        report["local_storage_survives_reload"] = True
        for width, height in ((390, 844), (1440, 1000)):
            page.set_viewport_size({"width": width, "height": height})
            page.screenshot(path=str(OUT / f"login-{width}-dark.png"), full_page=True)
            report["screenshots"].append(f"login-{width}-dark.png")
        select_theme(page, "light")
        page.set_viewport_size({"width": 390, "height": 844})

        page.locator("#login-password").fill(PASSWORD)
        page.locator(".submit-button").click()
        page.wait_for_url(BASE_URL + "/", timeout=10000)
        page.locator("#studio-form").wait_for(state="visible")
        page.wait_for_function("document.querySelector('#library-prompt-count')?.textContent === '85'", timeout=10000)
        select_theme(page, "dark")
        for width, height in ((390, 844), (1440, 1000)):
            page.set_viewport_size({"width": width, "height": height})
            page.evaluate("window.scrollTo(0,0)")
            page.wait_for_timeout(160)
            page.screenshot(path=str(OUT / f"studio-{width}-dark.png"), full_page=False)
            report["screenshots"].append(f"studio-{width}-dark.png")
        select_theme(page, "light")
        assert page.evaluate("localStorage.getItem('vhl-theme')") == "light"
        page.reload(wait_until="networkidle")
        assert page.locator("html").get_attribute("data-theme") == "light"
        page.wait_for_function("document.querySelector('#library-prompt-count')?.textContent === '85'", timeout=10000)
        select_theme(page, "dark")
        assert page.evaluate("localStorage.getItem('vhl-theme')") == "dark"

        # Check the full range requested, including the smallest 320px mobile width.
        for width, height in ((320, 720), (390, 844), (1440, 1000)):
            page.set_viewport_size({"width": width, "height": height})
            page.evaluate("window.scrollTo(0,0)")
            page.wait_for_timeout(120)
            metrics = page_metrics(page)
            assert metrics["scrollWidth"] <= width, f"Studio horizontal overflow at {width}px: {metrics}"
            report["viewports"][str(width)] = metrics
        for width, height in ((390, 844), (1440, 1000)):
            page.set_viewport_size({"width": width, "height": height})
            page.locator("#library-panel").scroll_into_view_if_needed()
            page.evaluate("""() => { const e=document.querySelector('#library-panel');
              document.activeElement?.blur(); window.scrollTo(0, Math.max(0,e.getBoundingClientRect().top+window.scrollY-78)); }""")
            page.wait_for_timeout(220)
            page.screenshot(path=str(OUT / f"library-{width}-dark.png"), full_page=False)
            report["screenshots"].append(f"library-{width}-dark.png")

        def mock_endpoints(route):
            request = route.request
            url = request.url
            if url.endswith("/api/previews") and request.method == "POST":
                route.fulfill(status=200, content_type="application/json", body=json.dumps({
                    "preview_id": "qa-theme-preview", "video_url": "https://qa.invalid/preview.mp4",
                    "row_title": "Áo linen màu kem", "expires_at": expires,
                }))
            elif url.endswith("/api/previews/qa-theme-preview/approve") and request.method == "POST":
                route.fulfill(status=200, content_type="application/json", body='{"approved":true}')
            elif url.endswith("/api/jobs") and request.method == "POST":
                route.fulfill(status=200, content_type="application/json", body='{"job_id":"qa-theme-job"}')
            elif url.endswith("/api/jobs/qa-theme-job") and request.method == "GET":
                route.fulfill(status=200, content_type="application/json", body=json.dumps(job, ensure_ascii=False))
            else:
                route.continue_()

        page.route("**/api/previews**", mock_endpoints)
        page.route("**/api/jobs**", mock_endpoints)
        page.route("https://qa.invalid/preview.mp4", lambda route: route.fulfill(status=200, content_type="video/mp4", body=b""))
        page.set_viewport_size({"width": 390, "height": 844})
        page.locator("#csv-file").set_input_files({"name": "qa.csv", "mimeType": "text/csv",
            "buffer": b"tieu_de,mo_ta,gia\nAo linen,Hang Viet Nam,350000\n"})
        page.locator("#images-file").set_input_files({"name": "product.png", "mimeType": "image/png",
            "buffer": bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000b49444154789c636000020000050001a5f645400000000049454e44ae426082")})
        page.locator("#create-preview").click()
        page.wait_for_function("document.querySelector('#preview-title')?.textContent.includes('Áo linen')", timeout=10000)
        page.evaluate("""(() => { const v=document.querySelector('#preview-video');
          Object.defineProperty(v,'ended',{configurable:true,get:()=>true}); v.dispatchEvent(new Event('ended')); })()""")
        page.wait_for_function("document.querySelector('#preview-approved') && !document.querySelector('#preview-approved').disabled", timeout=10000)
        page.locator("#preview-approved").check()
        page.locator("#start-job").click()
        page.locator("#results-panel").wait_for(state="visible")
        page.wait_for_function("document.querySelector('#job-progress-text')?.textContent === '40%'", timeout=10000)
        report["mocked_progress_flow"] = {"preview": "created and approved", "job": "running at 40%",
            "note": "Only preview/job responses are mocked; no video is rendered in this screenshot flow."}
        for width, height in ((390, 844), (1440, 1000)):
            page.set_viewport_size({"width": width, "height": height})
            page.locator("#results-panel").scroll_into_view_if_needed()
            page.evaluate("""() => { const e=document.querySelector('#results-panel'); document.activeElement?.blur();
              window.scrollTo(0, Math.max(0,e.getBoundingClientRect().top+window.scrollY-78)); }""")
            page.wait_for_timeout(220)
            page.screenshot(path=str(OUT / f"progress-{width}-dark.png"), full_page=False)
            report["screenshots"].append(f"progress-{width}-dark.png")

        report["informational_pages"] = {}
        for route in ("/intro", "/guide", "/credits"):
            page.goto(BASE_URL + route, wait_until="networkidle")
            assert page.locator("html").get_attribute("data-theme") == "dark", f"Theme missing on {route}"
            sizes = {}
            for width, height in ((320, 720), (390, 844), (1440, 1000)):
                page.set_viewport_size({"width": width, "height": height})
                page.wait_for_timeout(100)
                metrics = page_metrics(page)
                assert metrics["scrollWidth"] <= width, f"{route} horizontal overflow at {width}px: {metrics}"
                sizes[str(width)] = metrics
            report["informational_pages"][route] = sizes

        assert len(report["screenshots"]) == 8, report["screenshots"]
        assert not report["console_errors"], report["console_errors"]
        assert not report["page_errors"], report["page_errors"]
        (OUT / "theme-browser-observations.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        context.close()
        browser.close()


if __name__ == "__main__":
    main()
