# Preset chuyển cảnh xfade cho chuỗi video

## Quy trình

Nhận danh sách clip có thứ tự, yêu cầu ít nhất hai clip và đo thời lượng từng clip `L_i`. Tạo `N−1` cấu hình chuyển tiếp, dùng cấu hình chung hoặc từng ranh giới. Chuẩn hóa video và thống nhất chính sách audio; xử lý rõ clip thiếu track. Với ranh giới `j`, tính `O_j = Σ(L_1..L_j) − Σ(D_1..D_j)`. Nối tuần tự đầu ra tích lũy với clip kế tiếp bằng hiệu ứng được bản FFmpeg đích hỗ trợ; tùy chọn crossfade audio cùng độ dài. Mã hóa theo profile, probe và phát thử các điểm nối. Thời lượng dự kiến `ΣL_i − ΣD_j` trước làm tròn/time base.

## Tham số và kiểm tra

`clips`, `presetMode` (`shared`/`per_boundary`), `transitions` (N−1 loại và thời lượng), `videoProfile`, `audioProfile`, `outputPath`, `qualityProfile`. Mỗi thời lượng dương, khả thi với clip kề; kiểm tra tổng overlap clip ngắn, offset không âm, filter hỗ trợ, luồng chuẩn hóa và chính sách audio.

## Nguồn và giấy phép

- Source URL: https://github.com/Rickkorsten/ffmpeg-transitions
- License URL: https://github.com/Rickkorsten/ffmpeg-transitions/blob/main/LICENSE
- Tên giấy phép: MIT
- Phần đã dùng: README.md (mục tiêu xfade/cấu hình chuyển tiếp); src/index.ts chỉ đọc để xác nhận quy trình; LICENSE và metadata repo main để xác minh MIT.
- Chỉ chưng cất ý tưởng; không sao chép code hay tài nguyên.
