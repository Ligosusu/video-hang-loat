# Công thức pipeline bộ lọc FFmpeg

## Mục đích và quy trình

Công thức khái quát để cấu hình xử lý âm thanh/video: xác nhận nguồn và môi trường; probe metadata; mô tả đồ thị nguồn → chọn luồng → biến đổi → đồng bộ/ghép nhánh → đầu ra. Tách audio/video khi filter không bảo toàn cả hai; áp dụng filter theo thứ tự phụ thuộc; chuẩn hóa định dạng, kích thước và thời gian trước khi ghép. Khai báo container, codec, ánh xạ luồng, chất lượng và chính sách ghi. Xem lệnh, chạy thử đoạn ngắn, xử lý đầy đủ và probe đầu ra. Khi lỗi, giữ stderr, khoanh vùng nhánh/bước lỗi và chỉ thay đầu ra sau khi xác minh lần chạy mới.

## Biến và kiểm tra

`inputs`, `streams`, `filter_steps`, `branches`, `sync_policy`, `output`, `execution` và `validation` lần lượt mô tả nguồn, luồng, các bước lọc, nhánh, đồng bộ, đích, thực thi và tiêu chí nghiệm thu. Xác nhận FFmpeg, codec/filter, ánh xạ và tương thích luồng trong môi trường đích; lưu stderr khi lỗi và probe kết quả. Thư viện liên kết không đảm bảo binary FFmpeg hay mọi filter/codec được cài; tham số phụ thuộc phiên bản.

## Nguồn và giấy phép

- Source URL: https://github.com/kkroening/ffmpeg-python
- License URL: https://github.com/kkroening/ffmpeg-python/blob/master/LICENSE
- Tên giấy phép: Apache License 2.0 (Apache-2.0)
- Phần đã dùng: README.md; examples/README.md; tài liệu API ffmpeg-python. Chỉ dùng ý tưởng về đồ thị xử lý, bộ lọc, nhánh âm thanh/video, nhập/xuất và kiểm thử.
- Chỉ chưng cất ý tưởng; không sao chép code hay tài nguyên từ repo.
