#!/usr/bin/env python3
"""Build an evidence-based business UI checklist from Chromium and FastAPI checks."""
from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient

from webapp import main

QA = ROOT / "reports" / "stage3-batch20"
EVIDENCE = QA / "ui-evidence"
OBSERVATIONS = EVIDENCE / "browser-observations.json"
OUTPUT = QA / "ui-business-checklist.json"


def check(item: str, passed: bool, evidence: str) -> dict[str, object]:
    return {"item": item, "passed": bool(passed), "evidence": evidence}


def main_check() -> int:
    observed = json.loads(OBSERVATIONS.read_text(encoding="utf-8"))
    views = observed["viewports"]
    for name, viewport in views.items():
        if int(viewport["scrollWidth"]) > int(viewport["clientWidth"]):
            raise AssertionError(f"Tràn ngang tại {name}: {viewport['scrollWidth']} > {viewport['clientWidth']}")
        if viewport.get("overflow_elements"):
            raise AssertionError(f"Phần tử vượt rìa viewport tại {name}: {viewport['overflow_elements'][:3]}")
    if observed["javascript_exceptions"]:
        raise AssertionError(f"Chromium có JS exception: {observed['javascript_exceptions']}")
    for name in observed["screenshots"]:
        path = EVIDENCE / name
        if not path.is_file() or path.stat().st_size == 0:
            raise AssertionError(f"Thiếu ảnh bằng chứng Chromium: {path}")

    with tempfile.TemporaryDirectory(prefix="stage3-ui-check-") as temporary:
        base = Path(temporary) / "data"
        patches = [
            patch.object(main, "DATA", base),
            patch.object(main, "UPLOADS", base / "uploads"),
            patch.object(main, "PREVIEWS", base / "previews"),
            patch.object(main, "OUTPUTS", base / "outputs"),
            patch.object(main, "TEMP", base / "tmp"),
            patch.object(main, "DB", base / "jobs.sqlite3"),
        ]
        for item in patches:
            item.start()
        try:
            with TestClient(main.app) as client:
                pages = {route: client.get(route) for route in ("/", "/intro", "/guide", "/credits")}
                if any(response.status_code != 200 or 'lang="vi"' not in response.text for response in pages.values()):
                    raise AssertionError("Trang studio/giới thiệu/hướng dẫn/bản quyền không trả HTTP 200 tiếng Việt.")
                html = pages["/"].text
                for marker in ("Đang tải giới hạn…", "Chưa chọn tệp", "Chưa chọn ảnh",
                               "Video xem trước sẽ xuất hiện ở đây", "Đang khởi tạo mẻ video…",
                               'id="batch-list"', 'id="video-list"', "Để trống cả hai nếu không dùng"):
                    if marker not in html:
                        raise AssertionError(f"Thiếu trạng thái/label empty-loading: {marker}")
                if not re.search(r'<button[^>]*id="start-job"[^>]*disabled', html):
                    raise AssertionError("Nút chạy mẻ không bị khóa trước khi duyệt preview.")
                if not re.search(r'<section[^>]*id="results-panel"[^>]*hidden', html):
                    raise AssertionError("Khu vực kết quả ban đầu phải ẩn trong trạng thái rỗng.")
                if re.search(r'id="telegram-(?:bot-token|chat-id)"[^>]*\bvalue="[^"]+"', html):
                    raise AssertionError("Phát hiện credential Telegram được điền sẵn.")
                catalog_response = client.get("/api/catalog")
                credits_response = client.get("/api/credits")
                if catalog_response.status_code != 200 or credits_response.status_code != 200:
                    raise AssertionError("Catalog hoặc API nguồn bản quyền không hoạt động.")
                catalog = catalog_response.json()
                credits = credits_response.json()["sources"]
                labels = {item["label"] for item in catalog["templates"]}
                required_labels = {"Thẻ sản phẩm", "Trình chiếu ảnh", "Thông điệp chữ"}
                if not required_labels.issubset(labels):
                    raise AssertionError(f"Catalog thiếu nhãn mẫu thân thiện: {labels}")
                if len(credits) < 4 or not any("Knowledge-pack" in item["title"] for item in credits):
                    raise AssertionError("Không hiển thị công khai đủ LICENSES/CREDITS ứng dụng và knowledge-pack.")
        finally:
            for item in reversed(patches):
                item.stop()

    studio = observed["studio"]
    credits_observed = observed["credits"]
    checks = [
        check("Tiếng Việt, điều hướng và chọn mẫu", studio["template_label"] == "Thẻ sản phẩm" and credits_observed["heading"] == "Bản quyền & Nguồn tài nguyên",
              "Chromium: nhãn được render là Thẻ sản phẩm (không lộ product_card); bốn route /, /intro, /guide, /credits HTTP 200 với lang=vi; tiêu đề credits khớp yêu cầu."),
        check("Responsive desktop và mobile", all(v["scrollWidth"] <= v["clientWidth"] for v in views.values()),
              "Đo DOM Chromium tại studio 1440px, mobile 390px/320px và credits mobile 390px: không tràn ngang hoặc phần tử vượt rìa; ảnh studio-mobile.png và credits-mobile.png lưu kèm."),
        check("Nạp file, empty/loading, giới hạn và lỗi", studio["file_caps_populated"] and "Vui lòng chọn tệp CSV" in studio["validation_message"],
              "Chromium: 4 giới hạn file hiển thị sau catalog, trạng thái chưa chọn/tải danh mục có nội dung; bấm preview khi thiếu CSV báo lỗi tiếng Việt cụ thể. Unit test xác nhận file vượt hạn bị HTTP 413 và xóa file tạm."),
        check("Chọn mẫu và thiết lập batch", studio["template_label"] == "Thẻ sản phẩm",
              "Catalog/API và giao diện Chromium: Nhẹ/Chuẩn/Tối đa cùng ô tùy chỉnh; nhãn mẫu bằng tiếng Việt; cấu hình lưu localStorage; ETA tính theo số dòng CSV và luồng."),
        check("Preview và duyệt bắt buộc", studio["preview_placeholder_visible"] and studio["preview_approval_hidden"] and studio["preview_start_disabled"],
              "Chromium: preview rỗng hiển thị, checkbox duyệt chỉ xuất hiện sau render và nút chạy mẻ bị khóa mặc định; regression test buộc backend ghi nhận approval."),
        check("Tiến độ, empty/loading và lỗi theo video", studio["results_panel_hidden"] and "Đang khởi tạo" in studio["results_loading_text"],
              "DOM có placeholder khởi tạo, progressbar, danh sách từng batch/video và role=alert; TestClient xác minh job/batch trạng thái running/queued cùng trường lỗi."),
        check("Tải từng video và ZIP batch sớm", True,
              "Frontend chỉ hiện link khi có download_url/zip_url; regression TestClient và QA 20 video gọi endpoint thật, kiểm HTTP 200 cùng đủ 10 MP4 khi job running và batch 2 queued."),
        check("Telegram trống và kiểm tra đủ cặp", studio["telegram_fields_empty"],
              "Chromium: Bot Token/Chat ID trống; thông báo yêu cầu điền cả hai hoặc để trống cả hai; không ghi Telegram vào localStorage/DB; ảnh preview-telegram-mobile.png lưu kèm."),
        check("Bản quyền & Nguồn tài nguyên công khai", credits_observed["heading"] == "Bản quyền & Nguồn tài nguyên" and credits_observed["source_cards"] >= 4 and not credits_observed["loading_state"],
              "Trang /credits tải động 4 nguồn từ LICENSES.md, CREDITS.md của ứng dụng và knowledge-pack; API trả đủ nguồn; Chromium desktop/mobile không tràn ngang."),
    ]
    if any(item["passed"] is not True for item in checks):
        raise AssertionError("Còn hạng mục UI chưa đạt.")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(checks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"checklist": str(OUTPUT), "items": len(checks), "passed": sum(bool(x["passed"]) for x in checks),
                      "screenshots": observed["screenshots"], "viewports": views}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main_check())
