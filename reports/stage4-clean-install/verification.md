# Stage 4 — kiểm chứng cài đặt sạch và render mẫu

**Kết quả: PASS.** Tất cả phép thử bên dưới chạy trong Manus sandbox; không triển khai lên VPS thật. Nguồn đầu vào là `/home/ubuntu/video-hang-loat-stage3.zip`, SHA-256 `bf9781552086ad3ff3a1a26893b9cf98f48a84595f3f1f10c92b9c04ed052fbe` (209 mục trong ZIP). Commit được cài thử: `87719c1`.

## Cài đặt Ubuntu sạch

Đã clone repository công khai vào thư mục sandbox sạch và chạy `scripts/install-ubuntu.sh`. Installer cài FFmpeg/ffprobe, Python virtualenv, `vieneu==3.8.6`, biên dịch whisper.cpp tại commit `86c40c3bd6fc86f1187fb751d111b49e0fc18e84`, rồi tải model `ggml-small.bin` có SHA-1 `55356645c2b361a969dfd0ef2c5a50d530afd8d5`.

Đã chạy installer lần thứ hai trên cùng bản cài. Lần kiểm tra đầu phát hiện script installer đổi permission mode của `scripts/setup-whisper.sh`, khiến Git nhận thành thay đổi. Đã sửa và push commit `87719c1`, cập nhật clone sạch, chạy lại thành công: `.env` giữ nguyên SHA-256 `b184de666fbfd95cf3a475a01ca0577d920d0ae249730bc8e69c4e95559d0498`, tracked worktree không còn thay đổi, và endpoint `/healthz` trả `{"status":"ok"}`. Installer không tạo systemd service hoặc cron job.

## Render thực qua Web UI API

Sau khi khởi động ứng dụng từ script nền trên loopback, gửi CSV và hai ảnh sản phẩm qua `POST /api/previews`. API tạo preview ID `d7f82fb284b74483b1bc3a5c0368ea56`. Lời đọc được tạo từ cột `loi_thoai` trong CSV và khớp nguyên script; chưa duyệt preview nên không tạo batch job.

| Kiểm tra trên MP4 thật | Đo được | Tiêu chuẩn | Kết quả |
|---|---:|---:|---|
| Số stream | 2 | 2 (video + audio) | Đạt |
| Video | H.264, 1080×1920 | H.264, 1080×1920 | Đạt |
| Audio | AAC, 48 kHz, stereo | AAC | Đạt |
| Thời lượng | 7,44 giây | — | — |
| FFmpeg loudnorm `input_i` trên AAC thành phẩm | −15,09 LUFS-I | −16 đến −14 LUFS-I | Đạt |
| FFmpeg ebur128 đối chiếu | −15,00 LUFS-I | Sai khác kiểm tra chéo | Đạt |
| Whisper word cues / Dialogue ASS | 30 / 30 | Khớp số từ | Đạt |
| Sai số biên ASS so với JSON Whisper (trung bình / tối đa) | 0 / 0 ms | Đo từ tệp thật | Đạt |

Bản đo có cấu trúc nằm trong [`verification.json`](verification.json). Các giá trị stream/dimension lấy từ `ffprobe`; loudness lấy từ bộ xác minh FFmpeg `loudnorm` trên AAC cuối cùng, với `ebur128` làm phép đối chiếu; timing đối chiếu trực tiếp cue ASS đã parse với timestamp từ JSON whisper.cpp.

MP4, ASS và JSON timing chỉ dùng để audit trong sandbox rồi được xóa khỏi checkout. Không có smoke-test media nào được commit hoặc đưa vào repository công khai.
