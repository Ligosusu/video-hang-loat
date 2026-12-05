# Báo cáo nghiệm thu — Video Hàng Loạt, Giai đoạn 2

## Hạng mục hoàn thành

Giai đoạn 2 mở rộng engine Python + FFmpeg của Giai đoạn 1, không viết lại từ đầu. Giữ hàng đợi `ProcessPoolExecutor`, giới hạn worker theo CPU/RAM và tiến độ từng video; TTS được tổng hợp nối tiếp trong tiến trình cha bằng một model đã nạp một lần để tránh nạp nhiều bản model vào RAM. Sau đó các MP4 được render song song. Cấu hình ví dụ đặt reserve RAM 2.0 GiB và 1.5 GiB/worker; QA được chạy với 4 worker trên 6 CPU logic.

Bổ sung VieNeu-TTS v3 Turbo ONNX/CPU với giọng preset `Minh Quân`, karaoke subtitle burn-in có tô sáng từ, ducking nhạc sidechain, logo và intro/outro. Font Roboto được giữ cho glyph tiếng Việt; hồ sơ license và attribution đầy đủ trong `LICENSES.md`, `CREDITS.md` và `engine/credits.json`.

## Lựa chọn TTS

Chọn **VieNeu-TTS v3 Turbo** và pin SDK `vieneu==3.8.6` theo upstream SDK [2]. Model card mô tả hỗ trợ tiếng Việt, preset voices, chạy ONNX/CPU và Apache-2.0; upstream tuyên bố có thể dùng preset voices và audio sinh ra trong nội dung thương mại mà không phải trả phí hay license bổ sung [1]. Mẫu tiếng Việt đã chạy trên ARM64 và toàn bộ 20 lời thoại kiểm thử đã được tổng hợp trong một mẻ. Sau khi tải model lần đầu, tổng hợp chạy cục bộ; không tính phí API theo lượt. Cần dự trù CPU/RAM và license/chi phí hạ tầng VPS riêng.

Không chọn Edge TTS làm mặc định vì backend gọi dịch vụ online của Microsoft Edge thay vì tổng hợp hoàn toàn tại VPS; hướng dẫn upstream ghi nhận rate limit và chặn IP trong trường hợp chạy nhiều yêu cầu [3]. License LGPL-3.0-only của client không tự cấp quyền cho dịch vụ hay audio đầu ra [4].

## Kết quả QA20

Kết quả **20/20 đạt, 0 lỗi**, với 4 worker. TTS mất **80.685 giây**; tổng thời gian mẻ TTS + render là **96.529 giây**. Thời gian này không bao gồm bước verifier sau render. Máy ghi nhận 6 CPU logic và 21.13 GiB RAM khả dụng; reserve 2.0 GiB và 1.5 GiB/worker.

FFprobe xác nhận cả 20 video đều có đúng **2 stream**: H.264 video + AAC audio, 480×854, audio 48 kHz stereo. Integrated loudness đo bằng FFmpeg `ebur128`: trung bình **-14.79 LUFS**, khoảng **-15.2 đến -14.3 LUFS**. Mức giảm RMS của stem nhạc trong phần có narration trung bình **-7.20 dB** (mọi video đều giảm hơn 1 dB); sidechain đặt release 650 ms để nhạc hồi lại sau lời thoại.

Đối chiếu script narration với nội dung CSV theo các trường và cấu hình đã chọn: **20/20 khớp**. Thứ tự từ trong subtitle đúng với script; cue liền nhau và phủ đúng khoảng waveform cộng offset intro trong cả 20 tệp. Đây là kiểm tra văn bản đưa vào tổng hợp và timeline phụ đề, không phải ASR độc lập kiểm tra cách phát âm âm thanh.

### LUFS/ducking từng video

- **01 — 001-san-pham-kiem-thu-01-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.583s; -15.2 LUFS; nhạc giảm 7.18 dB; CSV/script, subtitle, timing đều đạt.
- **02 — 002-san-pham-kiem-thu-02-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.750s; -15.0 LUFS; nhạc giảm 8.00 dB; CSV/script, subtitle, timing đều đạt.
- **03 — 003-san-pham-kiem-thu-03-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.500s; -14.8 LUFS; nhạc giảm 7.79 dB; CSV/script, subtitle, timing đều đạt.
- **04 — 004-san-pham-kiem-thu-04-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.833s; -14.7 LUFS; nhạc giảm 6.31 dB; CSV/script, subtitle, timing đều đạt.
- **05 — 005-san-pham-kiem-thu-05-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.500s; -14.5 LUFS; nhạc giảm 6.98 dB; CSV/script, subtitle, timing đều đạt.
- **06 — 006-san-pham-kiem-thu-06-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.917s; -14.6 LUFS; nhạc giảm 6.25 dB; CSV/script, subtitle, timing đều đạt.
- **07 — 007-san-pham-kiem-thu-07-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.583s; -14.7 LUFS; nhạc giảm 7.95 dB; CSV/script, subtitle, timing đều đạt.
- **08 — 008-san-pham-kiem-thu-08-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.833s; -15.2 LUFS; nhạc giảm 6.76 dB; CSV/script, subtitle, timing đều đạt.
- **09 — 009-san-pham-kiem-thu-09-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.750s; -14.7 LUFS; nhạc giảm 7.60 dB; CSV/script, subtitle, timing đều đạt.
- **10 — 010-san-pham-kiem-thu-10-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.250s; -14.7 LUFS; nhạc giảm 7.03 dB; CSV/script, subtitle, timing đều đạt.
- **11 — 011-san-pham-kiem-thu-11-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.833s; -15.1 LUFS; nhạc giảm 7.35 dB; CSV/script, subtitle, timing đều đạt.
- **12 — 012-san-pham-kiem-thu-12-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.750s; -14.9 LUFS; nhạc giảm 7.26 dB; CSV/script, subtitle, timing đều đạt.
- **13 — 013-san-pham-kiem-thu-13-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.333s; -14.3 LUFS; nhạc giảm 7.07 dB; CSV/script, subtitle, timing đều đạt.
- **14 — 014-san-pham-kiem-thu-14-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.750s; -14.7 LUFS; nhạc giảm 7.56 dB; CSV/script, subtitle, timing đều đạt.
- **15 — 015-san-pham-kiem-thu-15-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.583s; -14.6 LUFS; nhạc giảm 7.12 dB; CSV/script, subtitle, timing đều đạt.
- **16 — 016-san-pham-kiem-thu-16-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.583s; -15.0 LUFS; nhạc giảm 6.66 dB; CSV/script, subtitle, timing đều đạt.
- **17 — 017-san-pham-kiem-thu-17-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.417s; -14.5 LUFS; nhạc giảm 6.74 dB; CSV/script, subtitle, timing đều đạt.
- **18 — 018-san-pham-kiem-thu-18-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.417s; -14.7 LUFS; nhạc giảm 7.42 dB; CSV/script, subtitle, timing đều đạt.
- **19 — 019-san-pham-kiem-thu-19-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.750s; -14.8 LUFS; nhạc giảm 7.43 dB; CSV/script, subtitle, timing đều đạt.
- **20 — 020-san-pham-kiem-thu-20-text_video.mp4:** H264/AAC, 480×854, 2 stream; 4.667s; -15.1 LUFS; nhạc giảm 7.54 dB; CSV/script, subtitle, timing đều đạt.

## Giới hạn đồng bộ karaoke

VieNeu trả waveform nhưng không cung cấp forced word timestamps. Engine ước tính thời lượng từng từ theo độ dài chữ và dấu câu, rồi co giãn để phủ đúng thời lượng WAV; định danh `weighted_text_estimate` được lưu trong từng `*.word-timings.json`. Vì vậy không tuyên bố đây là căn chỉnh âm vị chính xác hoặc bảo đảm sai số từng từ. Muốn căn chính xác cần thêm forced aligner hoặc TTS phát word-boundary events.

## Tương thích Giai đoạn 1 và benchmark

Unit tests: **6/6 đạt**; compileall đạt. Lệnh `sample` vẫn chạy khi narration tắt mặc định, sinh và xác minh 3 mẫu 9:16, 16:9, 1:1; cả ba có H.264/AAC đúng 2 stream và −15.0 LUFS. Queue/process-pool dựa trên engine Giai đoạn 1 vẫn được giữ. Con số tăng tốc **3.55×** là phép đo 20 video trong báo cáo Giai đoạn 1 (5 worker), không phải benchmark lại trong Giai đoạn 2; không dùng kết quả QA20 có TTS để tuyên bố tốc độ tăng tương đương.

## Tệp kiểm chứng và chạy

- JSON chi tiết (ffprobe, LUFS, ducking, subtitle từng video): `reports/stage2-batch20/stage2-batch20-report.json`.
- 20 MP4 và word timings: `reports/stage2-batch20/videos/`.
- CSV đầu vào: `reports/stage2-batch20/products-20.csv`.
- Chạy lại: `.venv/bin/python -m engine.cli --config config.example.json qa20 --workers 4`.
- Kiểm tra bản quyền: `python -m engine.cli credits`; hồ sơ: `LICENSES.md` và `CREDITS.md`.

## References

[1]: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo "VieNeu-TTS v3 Turbo model card"
[2]: https://github.com/pnnbao97/VieNeu-TTS "VieNeu-TTS SDK source repository"
[3]: https://github.com/rany2/edge-tts/blob/master/TROUBLESHOOTING.md "Edge TTS upstream troubleshooting guidance"
[4]: https://github.com/rany2/edge-tts/blob/master/LICENSE "Edge TTS client license"
