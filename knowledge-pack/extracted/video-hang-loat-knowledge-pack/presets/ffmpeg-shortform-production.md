# Quy trình sản xuất video ngắn bằng FFmpeg

## Mục đích và quy trình

Biến video nguồn thành bản ngắn dọc có nhịp rõ, khung hình dễ xem, phụ đề đọc được và đầu ra kiểm chứng. Bảo toàn nguồn; probe độ dài, kích thước, fps, âm thanh và nội dung. Lập các đoạn cần giữ theo ý nghĩa lời nói. Chọn crop khi giữ được chủ thể/chữ; nếu không, cân nhắc pad hoặc bố cục nhiều vùng. Hiệu đính phụ đề, đồng bộ thời gian, đặt trong vùng an toàn và cân âm thanh. Xuất từng biến thể theo hồ sơ giao cập nhật. Kiểm tra metadata, xem hình/nghe tiếng; nếu sửa, xuất lại và kiểm tra đúng tệp cuối.

## Biến và lưu ý

Các đầu vào gồm `SOURCE`, `SEGMENTS`, `TARGET_DURATION`, `FRAME`, `REFRAME_MODE`, `CAPTIONS`, `AUDIO`, `DELIVERY_PROFILE`, `OUTPUT_DIR` và `OUTPUT_NAME`. Không ghi đè nguồn. Crop cố định không theo chủ thể; hiệu đính nhận dạng phụ đề, kiểm tra thông số nền tảng hiện hành và chỉ dùng tài nguyên có quyền.

## Nguồn và giấy phép

- Source URL: https://github.com/kajisho5/ffmpeg-skill
- License URL: https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE
- Tên giấy phép: MIT License
- Phần đã dùng: README.md; docs/use-cases/vertical-short.md; docs/use-cases/platforms.md; LICENSE (đã đọc nội dung thực tế). Ý tưởng khảo sát, tái định khung, phụ đề/âm thanh, xuất theo đích và rà soát.
- Chỉ chưng cất ý tưởng; không sao chép code, câu chữ, hình, font, nhạc, clip hoặc asset.
