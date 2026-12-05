# Báo cáo — Dự án Cờ Đầu “Video Hàng Loạt”, Tác vụ A

Engine cục bộ Python + FFmpeg đã được dựng và chạy thử trong sandbox. Chưa tạo giao diện web, chưa đẩy lên GitHub. Không cài thư viện Python bên thứ ba.

## Cấu trúc

- `engine/cli.py`: lệnh `render`, `sample`, `benchmark`, `verify` và `credits`.
- `engine/renderer.py`: ba mẫu video, chuyển động Ken Burns, ghép ảnh/chữ/logo, loudnorm hai lượt và H.264/AAC.
- `engine/config.py` và `config.example.json`: preset nền tảng, worker, dự trù RAM, codec và loudness.
- `engine/demo.py`: ảnh/nhạc/logo tổng hợp để kiểm thử, không lấy tài nguyên stock.
- `engine/credits.json`, `CREDITS.md`, `LICENSES.md`, `LICENSE`: manifest credits hiển thị qua CLI và hồ sơ giấy phép.
- `assets/fonts/Roboto-Regular.ttf`: font tiếng Việt đóng gói.
- `assets/demo/output/`: ba MP4 mẫu; `assets/demo/sample-verification.json`: dữ liệu xác minh máy đọc được.

## Kiểm chứng ba video mẫu

Từng MP4 được mở bằng `ffprobe` và phân tích loudness bằng filter `ebur128`. Cả ba có đúng 2 stream tổng cộng: H.264 video và AAC audio, âm thanh 48 kHz stereo. Đích loudnorm là −15 LUFS; từng tệp đo được −15.0 LUFS, sai lệch 0.0 LU.

- **Slideshow Ken Burns + chữ** — 1080×1920 (9:16), 7.5 giây, 2 stream, H.264/AAC, **−15.0 LUFS**. Tệp: `assets/demo/output/slideshow-9x16/001-binh-giu-nhiet-moc-slideshow.mp4`.
- **Thẻ sản phẩm + logo** — 1920×1080 (16:9), 5.0 giây, 2 stream, H.264/AAC, **−15.0 LUFS**. Tệp: `assets/demo/output/product_card-16x9/001-binh-giu-nhiet-moc-product_card.mp4`.
- **Video chữ** — 1080×1080 (1:1), 5.0 giây, 2 stream, H.264/AAC, **−15.0 LUFS**. Tệp: `assets/demo/output/text_video-1x1/001-binh-giu-nhiet-moc-text_video.mp4`.

Slideshow dùng ba ảnh, mỗi ảnh 2.5 giây, nên tổng thời lượng là 7.5 giây. Kết quả đo đầy đủ nằm trong `assets/demo/sample-verification.json`.

## Benchmark 20 video

So sánh cùng máy, cùng 20 dòng nội dung và cùng mẫu video chữ: tuần tự 1 worker so với song song 5 worker. Profile benchmark được cố ý đặt nhẹ hơn preset xuất nền tảng: 480×854, 24 fps, 2 giây mỗi MP4, H.264 CRF 21. Đây là phép đo throughput của hàng đợi, không phải đo thời gian xuất 20 MP4 1080p.

- Tuần tự: **17.965 giây**, 20/20 thành công.
- Song song: **5.059 giây**, 20/20 thành công.
- Tăng tốc đo được: **3.55×**; tổng thời gian giảm khoảng **71.8%**.
- Máy đo tại thời điểm benchmark: **6 CPU logic**; RAM khả dụng ghi nhận khoảng **9.73 GiB**; RAM cap cho worker là **5** theo dự trữ 1.25 GiB và 1.5 GiB/worker.
- Không có lỗi ở hai lượt. Kết quả máy đọc được ở `reports/benchmark-report.json`; 40 MP4 đo benchmark không được đưa vào gói phát hành để tránh phình gói.

## Worker, cấu hình và kiểm thử

Mặc định engine lấy số CPU logic, rồi áp trần RAM bằng công thức dựa trên RAM khả dụng, dung lượng giữ lại và dự trù từng worker. Có thể chỉnh `workers`, `ram_reserve_gb` và `ram_per_worker_gb` hoặc truyền `--workers`. Số worker thực tế cũng không vượt quá số video trong mẻ. Tiến độ FFmpeg được gắn nhãn riêng theo từng video.

Bốn unit test chạy qua (`python3 -m unittest discover -s tests -v`). Cấu hình tạo đầu ra 9:16 1080×1920, 16:9 1920×1080 và 1:1 1080×1080. Âm thanh được phân tích rồi chuẩn hoá hai lượt về −15 LUFS; verifier kiểm tra stream, kích thước và integrated LUFS.

## Bản quyền và phần thay thế

Be Vietnam Pro được cấp phép SIL Open Font License 1.1 theo repo nguồn, giấy phép không nằm trong allowlist MIT/Apache/BSD/public domain của yêu cầu. Vì vậy font này **không được đóng gói**. Engine dùng Roboto Regular theo Apache-2.0 thay thế; repo nguồn xác nhận giấy phép này. [1] [2]

Mã engine do dự án viết và cấp MIT. Python standard library thuộc runtime Python cài ngoài. FFmpeg cũng là executable cài ngoài, không nằm trong gói engine. Binary sandbox dùng trong lượt kiểm chứng là FFmpeg 6.1.1-3ubuntu5, bật `--enable-gpl` và `--enable-libx264`, và tự báo GNU GPL v2-or-later; điều này được liệt kê minh bạch trong `CREDITS.md` và `LICENSES.md`. Người triển khai cần tuân thủ giấy phép của binary FFmpeg mà họ tự cài; không có binary FFmpeg nào được tái phân phối trong gói. [3]

Lệnh `python3 -m engine.cli credits` hiển thị mục **Bản quyền & Nguồn tài nguyên** từ manifest `engine/credits.json`, để giao diện giai đoạn 3 có thể trình bày công khai.

## Chạy nhanh

```bash
python3 -m engine.cli sample
python3 -m engine.cli benchmark --count 20
python3 -m engine.cli credits
```

## References

[1]: https://github.com/bettergui/BeVietnamPro "Be Vietnam Pro project repository"
[2]: https://github.com/googlefonts/roboto-2/blob/main/LICENSE "Roboto font Apache License"
[3]: https://ffmpeg.org/legal.html "FFmpeg legal information"
