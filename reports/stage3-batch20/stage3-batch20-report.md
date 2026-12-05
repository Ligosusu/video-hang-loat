# Stage 3 — nghiệm thu 20 video, chia batch Chuẩn 10/2

## Phương pháp và điều kiện nghiệm thu

Mỗi dòng là một MP4 được đo lại bằng `ffprobe` và FFmpeg `loudnorm` (`input_i` là loudness tích hợp chính trên AAC thành phẩm); `ebur128` là phép đối chiếu độc lập. Nhánh narration dùng quy trình loudnorm hai lượt: đo AAC giao phẩm, áp dụng thông số đo trong một lượt encode AAC hiệu chỉnh, rồi đo lại đầu ra; chỉ lặp encode hiệu chỉnh nếu vẫn ngoài dải. Số lượt trong bảng là số lượt encode hiệu chỉnh (không tính lượt đo). Whisper.cpp nhận WAV VieNeu thực tế (mono 16 kHz sau khi resample) với ngôn ngữ Việt và prompt chỉ làm ngữ cảnh từ vựng lấy từ đúng câu TTS. Timestamp không được suy từ ký tự hoặc dấu câu. Mỗi cue karaoke trong file ASS được parse lại; sai số là trị tuyệt đối giữa start/end của cue ASS đã lượng tử hóa centisecond và start/end tương ứng Whisper, bù intro nếu có.

- Kết quả: **20/20 thành công**, lỗi: **0**.
- Batch setting: **10 video/đợt, 2 luồng yêu cầu**, chạy tuần tự **2 đợt**.
- Profile: **1080×1920**, H.264/AAC, 30 fps, mục tiêu −15 LUFS.
- Tổng thời gian engine (TTS + căn Whisper + render + callback đóng ZIP): **335.1 giây**.
- Sai số ranh giới Whisper→ASS: trung bình tuyệt đối **0.000 ms**, tối đa **0.000 ms**.
- Loudness đo bằng FFmpeg `loudnorm` trên AAC thành phẩm: trung bình **-15.08 LUFS-I**, min/max **-15.80/-14.69 LUFS-I** (đối chiếu thêm ebur128).
- Whisper.cpp v1.9.0 / model small (SHA-1 `55356645c2b361a969dfd0ef2c5a50d530afd8d5`).

## Bằng chứng tải ZIP đợt 1 trước đợt 2

Trong callback đồng bộ giữa hai đợt, endpoint `GET /api/jobs/77ac5ab02e674000911b5c426bc2cc91/batches/1/zip` trả HTTP **200** với **10 MP4** (1,831,935 byte; SHA-256 `ed12b09372705d990df5ecc304ec418a5dcca2bd6977dcd5f65478f8f39edfe2`). ZIP sẵn sàng UTC **2026-12-05T16:10:32.202379Z**, tải xong **2026-12-05T16:10:32.237376Z**; đợt 2 bắt đầu **2026-12-05T16:10:32.238625Z**. Tại đúng thời điểm tải, job tổng là **running**, đợt 1 **completed**, đợt 2 **queued**. Tải hoàn tất trước khi callback trả về và trước sự kiện bắt đầu đợt 2: **True**.

## Thời gian từng đợt

| Đợt | Video | Thành công | Lỗi | Luồng hiệu lực | TTS + Whisper + render (giây) | Tạo ZIP (giây) | Đợt xong + ZIP (giây) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1/2 | 10 | 10 | 0 | 2 | 171.071 | 0.076 | 171.147 |
| 2/2 | 10 | 10 | 0 | 2 | 163.780 | 0.076 | 163.856 |

Thời điểm UTC theo trạng thái engine:
- Đợt 1: bắt đầu `2026-12-05T16:07:41.048704Z`, ZIP sẵn sàng/đợt kết thúc `2026-12-05T16:10:32.202379Z`; tổng gồm ZIP **171.147 giây**.
- Đợt 2: bắt đầu `2026-12-05T16:10:32.239171Z`, ZIP sẵn sàng/đợt kết thúc `2026-12-05T16:13:16.099459Z`; tổng gồm ZIP **163.856 giây**.

## Checklist tự kiểm giao diện business

Checklist được đối chiếu với trang đã render ở desktop/mobile, DOM/CSS, API TestClient và regression tests; không đánh dấu đạt cho trạng thái chưa có cơ sở.

| Hạng mục | Trạng thái | Bằng chứng kiểm tra |
|---|:---:|---|
| Tiếng Việt, điều hướng và chọn mẫu | Đạt | Chromium: nhãn được render là Thẻ sản phẩm (không lộ product_card); bốn route /, /intro, /guide, /credits HTTP 200 với lang=vi; tiêu đề credits khớp yêu cầu. |
| Responsive desktop và mobile | Đạt | Đo DOM Chromium tại studio 1440px, mobile 390px/320px và credits mobile 390px: không tràn ngang hoặc phần tử vượt rìa; ảnh studio-mobile.png và credits-mobile.png lưu kèm. |
| Nạp file, empty/loading, giới hạn và lỗi | Đạt | Chromium: 4 giới hạn file hiển thị sau catalog, trạng thái chưa chọn/tải danh mục có nội dung; bấm preview khi thiếu CSV báo lỗi tiếng Việt cụ thể. Unit test xác nhận file vượt hạn bị HTTP 413 và xóa file tạm. |
| Chọn mẫu và thiết lập batch | Đạt | Catalog/API và giao diện Chromium: Nhẹ/Chuẩn/Tối đa cùng ô tùy chỉnh; nhãn mẫu bằng tiếng Việt; cấu hình lưu localStorage; ETA tính theo số dòng CSV và luồng. |
| Preview và duyệt bắt buộc | Đạt | Chromium: preview rỗng hiển thị, checkbox duyệt chỉ xuất hiện sau render và nút chạy mẻ bị khóa mặc định; regression test buộc backend ghi nhận approval. |
| Tiến độ, empty/loading và lỗi theo video | Đạt | DOM có placeholder khởi tạo, progressbar, danh sách từng batch/video và role=alert; TestClient xác minh job/batch trạng thái running/queued cùng trường lỗi. |
| Tải từng video và ZIP batch sớm | Đạt | Frontend chỉ hiện link khi có download_url/zip_url; regression TestClient và QA 20 video gọi endpoint thật, kiểm HTTP 200 cùng đủ 10 MP4 khi job running và batch 2 queued. |
| Telegram trống và kiểm tra đủ cặp | Đạt | Chromium: Bot Token/Chat ID trống; thông báo yêu cầu điền cả hai hoặc để trống cả hai; không ghi Telegram vào localStorage/DB; ảnh preview-telegram-mobile.png lưu kèm. |
| Bản quyền & Nguồn tài nguyên công khai | Đạt | Trang /credits tải động 4 nguồn từ LICENSES.md, CREDITS.md của ứng dụng và knowledge-pack; API trả đủ nguồn; Chromium desktop/mobile không tràn ngang. |

## Kết quả từng video

| # | Đợt | Tiêu đề | Video/Audio | Kích thước | LUFS-I | Lượt encode hiệu chỉnh | Từ | Sai số TB (ms) | Sai số max (ms) | TTS=CSV | Kết quả |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|:---:|:---:|
| 1 | 1 | Sản phẩm kiểm thử 01 | H264/AAC · 2 stream | 1080×1920 | -14.69 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 2 | 1 | Sản phẩm kiểm thử 02 | H264/AAC · 2 stream | 1080×1920 | -15.19 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 3 | 1 | Sản phẩm kiểm thử 03 | H264/AAC · 2 stream | 1080×1920 | -15.80 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 4 | 1 | Sản phẩm kiểm thử 04 | H264/AAC · 2 stream | 1080×1920 | -14.91 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 5 | 1 | Sản phẩm kiểm thử 05 | H264/AAC · 2 stream | 1080×1920 | -14.90 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 6 | 1 | Sản phẩm kiểm thử 06 | H264/AAC · 2 stream | 1080×1920 | -15.23 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 7 | 1 | Sản phẩm kiểm thử 07 | H264/AAC · 2 stream | 1080×1920 | -15.48 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 8 | 1 | Sản phẩm kiểm thử 08 | H264/AAC · 2 stream | 1080×1920 | -14.77 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 9 | 1 | Sản phẩm kiểm thử 09 | H264/AAC · 2 stream | 1080×1920 | -14.98 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 10 | 1 | Sản phẩm kiểm thử 10 | H264/AAC · 2 stream | 1080×1920 | -15.21 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 11 | 2 | Sản phẩm kiểm thử 11 | H264/AAC · 2 stream | 1080×1920 | -15.20 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 12 | 2 | Sản phẩm kiểm thử 12 | H264/AAC · 2 stream | 1080×1920 | -15.35 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 13 | 2 | Sản phẩm kiểm thử 13 | H264/AAC · 2 stream | 1080×1920 | -15.14 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 14 | 2 | Sản phẩm kiểm thử 14 | H264/AAC · 2 stream | 1080×1920 | -14.92 | 1 | 11 | 0.000 | 0.000 | Có | Đạt |
| 15 | 2 | Sản phẩm kiểm thử 15 | H264/AAC · 2 stream | 1080×1920 | -14.92 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 16 | 2 | Sản phẩm kiểm thử 16 | H264/AAC · 2 stream | 1080×1920 | -14.77 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 17 | 2 | Sản phẩm kiểm thử 17 | H264/AAC · 2 stream | 1080×1920 | -14.89 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |
| 18 | 2 | Sản phẩm kiểm thử 18 | H264/AAC · 2 stream | 1080×1920 | -14.93 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 19 | 2 | Sản phẩm kiểm thử 19 | H264/AAC · 2 stream | 1080×1920 | -14.99 | 1 | 17 | 0.000 | 0.000 | Có | Đạt |
| 20 | 2 | Sản phẩm kiểm thử 20 | H264/AAC · 2 stream | 1080×1920 | -15.38 | 1 | 16 | 0.000 | 0.000 | Có | Đạt |

## Ghi chú

- `*.karaoke.ass` là chính file phụ đề đã parse để đo; `timings/*.json` giữ transcript, confidence, timestamp từng từ, cue ASS và metadata model.
- Sai số ASS ở đây chủ yếu là lượng tử hóa timestamp sang centisecond; chất lượng nhận dạng chữ của Whisper là vấn đề khác. Transcript nhận dạng được lưu theo từng video để rà soát.
- LUFS-I là phép đo tích hợp trên AAC thành phẩm (không phải thông số đặt trong cấu hình).
