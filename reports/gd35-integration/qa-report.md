# QA tích hợp thư viện video GĐ3.5 vào Stage3

**Kết luận QA tích hợp: PASS — sẵn sàng chạy gate đóng gói.** Smoke render và Chromium được chạy trên app trong repo `/home/ubuntu/video-hang-loat-stage2`; không push GitHub. Báo cáo Stage2 và báo cáo batch Stage3 lịch sử không bị ghi đè.

## 1. Kiểm tra dữ liệu và API

`GET /api/video-library` trả HTTP 200, `qa_status=PASS`: **16 nhóm, 85 prompt, 18 skill/checklist**; 55 lượt trích dẫn nguồn tương ứng **54 nguồn duy nhất**. Tất cả ID trong API là duy nhất; các nhóm đều QA PASS, các mục runtime ở trạng thái PASS/REVISED; tổng số theo `prompt_count`/`skill_count` khớp. Placeholder/biến được kiểm tra tồn tại trong nội dung prompt, không tạo biến giả.

Nhóm **Đồng nhất nhân vật** trả `character_lock`, đường dẫn ảnh tham chiếu hợp lệ và đủ **5 cảnh Linh An**. Nhóm **Khớp khẩu hình thoại** có bảng 5 hàng và ví dụ **5/10/15 giây**. Thời lượng lip-sync được ghi là ước lượng biên tập, không phải căn chỉnh thực hay cam kết viseme; cần duyệt preview. Engine không cam kết giữ nhất quán danh tính nhân vật.

Bằng chứng API chi tiết: [`api-check.json`](api-check.json).

## 2. Chromium desktop/mobile và checklist giao diện

Chromium headless điều khiển qua DevTools Protocol, kiểm tra giao diện tiếng Việt, DOM, tương tác và `scrollWidth`. Kết quả **8/8 mục đạt**, không có exception JavaScript hoặc lỗi console:

| Viewport | Rộng hiển thị | `scrollWidth` | Phần tử tràn |
|---|---:|---:|---:|
| Studio desktop | 1425 px | 1425 px | 0 |
| Studio mobile | 390 px | 390 px | 0 |
| Studio mobile hẹp | 320 px | 320 px | 0 |
| Credits desktop | 1425 px | 1425 px | 0 |
| Credits mobile | 390 px | 390 px | 0 |

| Hạng mục tự kiểm | Kết quả | Bằng chứng |
|---|:---:|---|
| Nhãn tiếng Việt; 16 nhóm, 85 prompt, 18 skill/checklist | Đạt | API và DOM Studio |
| Tìm theo token chỉ có trong nội dung prompt; lọc nhóm/ngành | Đạt | Prompt hiển thị lại sau search và lọc |
| Chọn, xem biến/ví dụ, chèn prompt; giữ nội dung và xuống dòng | Đạt | So sánh chính xác editor value với prompt đã thay biến |
| Ảnh tham chiếu tải được, `character_lock`, 5 cảnh Linh An | Đạt | Ảnh naturalWidth > 0; 5 hàng cảnh trong DOM |
| Bảng timing và ví dụ 5/10/15 giây | Đạt | 5 hàng và đủ 3 ví dụ |
| Loading, empty, error và thao tác thử tải lại | Đạt | Screenshot trạng thái và DOM |
| Note `loi_thoai` CSV, gate xem/duyệt preview; Telegram trống | Đạt | DOM Studio; hai trường Telegram rỗng |
| Trang “Bản quyền & Nguồn tài nguyên”, liên kết LICENSES/CREDITS và 54 nguồn | Đạt | DOM trang credits và bảng nguồn |
| Responsive, không tràn ngang | Đạt | Đo năm viewport trong bảng trên |

Prompt được chèn trong editor: `beauty-prompt-routine-skincare-gioi-thieu-mot-san-pham-trong-video-ngan`; SHA-256 nội dung editor sau khi chèn: `e609c3891702c38455ed30331ad8cae657ebbabd8156e6cb7a90a0583ce48602`.

Bằng chứng quan sát: [`browser-observations.json`](ui-evidence/browser-observations.json). Screenshot nằm trong [thư mục evidence Chromium](ui-evidence/), gồm Studio desktop/mobile, chi tiết prompt, trạng thái loading/rỗng/lỗi, chi tiết đặc biệt và credits desktop/mobile.

## 3. Smoke render thật, đo trên artifact

Một preview duy nhất được gửi qua `POST /api/previews` của app đang chạy, với một dòng CSV tổng hợp có cột `loi_thoai`, ảnh/nhạc demo, mẫu thẻ sản phẩm, preset TikTok dọc, VieNeu TTS và Whisper. Request hoàn tất trong **32,686 giây**. Đây là render preview thực, không phải mock/ước lượng. Preview vẫn chưa được duyệt và chưa khởi chạy batch; bắt buộc người dùng phát/xem và duyệt trước khi chạy mẻ.

| Phép đo trên file MP4 preview | Kết quả đo | Tiêu chí | Kết luận |
|---|---:|---:|:---:|
| Kích thước | 1080 × 1920 | 1080 × 1920 | Đạt |
| Video/Audio | H.264 / AAC, 2 stream | H.264 + AAC | Đạt |
| Thời lượng / audio | 7,533 s; 48 kHz stereo | Có stream audio | Đạt |
| FFmpeg `loudnorm` `input_i` trên AAC giao phẩm | **−15,32 LUFS-I** | −16 đến −14 | Đạt |
| FFmpeg `ebur128` đối chiếu | −15,00 LUFS-I | Đối chiếu độc lập | Đạt |
| Whisper → ASS | 30 từ / 30 Dialogue cue | Căn theo JSON whisper.cpp thật | Đạt |
| Sai số biên start/end ASS so với JSON Whisper | Trung bình **0,000 ms**, tối đa **0,000 ms** | Sai số đo từ artifact | Đạt |

Whisper.cpp **v1.9.0**, model `small`, ngôn ngữ `vi`, model SHA-1 `55356645c2b361a969dfd0ef2c5a50d530afd8d5`. Sai số được tính bằng cách parse timestamp trực tiếp từ file ASS đã render (độ phân giải centisecond) và so với `whisper_word_timings` trong sidecar JSON thực; không suy thời gian từ số ký tự/dấu câu.

**Tách prompt khỏi voiceover:** prompt ID nêu trên được xác nhận đã chèn vào ô editor (hash ở trên). Sidecar TTS khớp chính xác script dựng từ CSV và hook cấu hình; câu ở cột `loi_thoai` nằm nguyên vẹn ở cuối TTS. Cụm chỉ dẫn đặc trưng và toàn bộ nội dung prompt không xuất hiện trong TTS. Engine không đọc ô prompt làm voiceover. Lời thoại render lấy từ cột `loi_thoai` trong CSV; nếu dùng hook, hook cấu hình có thể đứng trước lời thoại CSV.

- [`smoke-audit.json`](smoke-audit.json): phép đo, ID preview, hash prompt và kết quả đối chiếu.
- [`smoke-ffprobe.json`](smoke-ffprobe.json): JSON `ffprobe` thô của MP4.
- [`smoke-input.csv`](smoke-input.csv): input tổng hợp một dòng.
- File MP4, ASS và JSON word timing ở [`smoke-media/`](smoke-media/) để kiểm tra lại; **không đưa vào ZIP**.

## 4. Regression, mã và tài liệu nguồn

- `PYTHONPATH=. .venv/bin/python tests/test_stage3.py` — **12/12 unittest đạt** (không cài `pytest`; dùng runner `unittest` tích hợp sẵn).
- `.venv/bin/python -m compileall -q engine webapp scripts` — đạt.
- `node --check webapp/static/app.js` và `node --check scripts/qa-ui-gd35-browser.js` — đạt.
- `bash -n scripts/package-stage3.sh` — đạt.
- LICENSES/CREDITS: đủ **54 nguồn duy nhất**, tên/URL/trạng thái và phạm vi license/nhóm/phân loại sử dụng; ghi prompt/skill được tự viết mới theo ý tưởng, không dùng nguyên văn. License repo không bao trùm model, dịch vụ hay tài sản bên ngoài; lưu ý quyền ảnh tham chiếu vẫn cần xác nhận riêng.

Báo cáo Stage2 được giữ nguyên. Hash hiện đối chiếu đúng baseline đã lưu: ZIP Stage2 `14487d6baf5f6b554b974d89a874ffbdfcc0c3576a2770e4e7c3e30752e8207f`; `stage2-batch20-report.json` `a794b8610173c7c4db0b817e39e7b26b47f8ccdf0abcc62bd7ca78cba05a0d11`. Báo cáo 20 video Stage3 lịch sử cũng giữ nguyên tại `reports/stage3-batch20/`.

## 5. Trạng thái đóng gói

QA tích hợp đạt. Script đóng gói được siết thêm để yêu cầu cả báo cáo/bằng chứng Stage3 lịch sử và QA GĐ3.5, đồng thời loại `reports/gd35-integration/smoke-media/` khỏi ZIP. ZIP Stage3 mới chỉ được tạo sau khi gate cuối chạy qua `zip -T`, xác minh exclusions/nội dung và SHA-256; không ghi đè ZIP Stage2, không push GitHub.
