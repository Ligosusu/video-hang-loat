# Stage 3 — Nguồn kỹ thuật và provenance

## whisper.cpp

- Repository upstream `ggml-org/whisper.cpp`: https://github.com/ggml-org/whisper.cpp — mô tả đây là triển khai C/C++ của Whisper, hỗ trợ CPU inference, Linux và ARM, có hướng dẫn CMake build/CLI. Repository hiển thị MIT license.
- MIT LICENSE chính thức: https://github.com/ggml-org/whisper.cpp/blob/master/LICENSE — cần giữ notice bản quyền và license khi tái phân phối source/binary.
- CLI README upstream: https://github.com/ggml-org/whisper.cpp/blob/master/examples/cli/README.md — các tuỳ chọn liên quan: `--split-on-word` (chia trên ranh giới từ thay vì token), `--output-json`, `--output-words`, language pin bằng `-l`, `--threads`. CLI có thể xử lý WAV/MP3/FLAC/OGG; upstream gợi ý PCM 16-bit mono 16 kHz khi chuẩn hoá audio.
- Knowledge-pack gốc có `templates/local-transcription-to-caption.json`, xác minh whisper.cpp MIT và quy trình local transcription; `templates/word-highlight-caption-pipeline.json` nêu schema token `text/start_s/end_s/confidence`, quy trình rà, karaoke, preview, TTL. `hooks/three-second-product-hook-framework.json` dùng phân loại curiosity/contrast/story/evidence/outcome và cảnh báo tránh khan hiếm giả hoặc tuyên bố thiếu căn cứ. Nguồn provenance đầy đủ ở `knowledge-pack/extracted/video-hang-loat-knowledge-pack/CREDITS.md` và `LICENSES.md`.

## Ảnh tham khảo thu thập cho định hướng giao diện

Image search trả về các ứng viên Unsplash (mục “Filming Studio Pictures”, “Video Production Pictures”, camera/editing studio), local thumbnails/full image files ở `/home/ubuntu/upload/search_images/`. Giao diện app có thể dùng CSS/UI components và logo nội bộ thay vì đóng gói stock image nếu không có trang ảnh gốc/photographer attribution được xác định rõ; không tuyên bố quyền cấp phép cho các thumbnail tìm kiếm.

## Kế hoạch kiểm chứng

Bản QA Stage3 phải dùng profile xuất 1080×1920, H.264/AAC, 48 kHz, mục tiêu −15 LUFS. Căn thời gian karaoke lấy transcript/timestamps do whisper.cpp suy ra từ file WAV TTS thực tế, đối chiếu cue ASS đã ghi với các mốc xuất, và báo lệch trung bình/tối đa theo đúng phương pháp đo. Transcript/timestamp của ASR là ước tính mô hình từ waveform, không phải ground truth thủ công.


## Phiên bản và word timestamps đã xác minh (05-12-2026)

- Upstream release page v1.9.0: https://github.com/ggml-org/whisper.cpp/releases/tag/v1.9.0 — phát hành 2026-06-17; source được checkout tại commit `86c40c3bd6fc86f1187fb751d111b49e0fc18e84` (tag v1.9.0), tránh phụ thuộc `master` trôi nổi.
- `examples/cli/cli.cpp` (upstream): https://github.com/ggml-org/whisper.cpp/blob/master/examples/cli/cli.cpp — xác minh JSON `transcription[]` có `offsets.from/to` theo mili-giây (`t0 * 10`), mỗi segment có `text`; với `--output-json-full`, `tokens[]` có `text`, `timestamps`, confidence `p`, và token timestamps. `--split-on-word` + giới hạn độ dài có thể rút các segment theo từ. Parser ưu tiên timestamps segment/token thực, giữ cả confidence, không dựng mốc dựa trên độ dài ký tự.
- Bảng model chính thức: https://github.com/ggml-org/whisper.cpp/blob/master/models/README.md — model multilingual `small` có dung lượng 466 MiB, checksum SHA-1 `55356645c2b361a969dfd0ef2c5a50d530afd8d5`; các model `.en` là English-only. `small` được chọn để tăng độ chính xác tiếng Việt trên batch.
- License upstream OpenAI Whisper: https://github.com/openai/whisper/blob/main/LICENSE — MIT; model weights được nạp từ ggml.org/whisper.cpp repository; nguồn/checksum và license được ghi riêng.
