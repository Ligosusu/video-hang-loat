# Phiên âm cục bộ thành phụ đề

## Quy trình

Kiểm tra thời lượng, ngôn ngữ, quyền sử dụng và chất lượng bản ghi. Giữ nguyên nguồn; chuẩn hóa định dạng mà đúng CLI hỗ trợ; WAV PCM 16-bit mono 16 kHz là điểm khởi đầu tương thích. Chọn mô hình theo ngôn ngữ và tài nguyên, thử đoạn đại diện. Chạy nhận dạng có dấu thời gian và xuất SRT/VTT. Đối chiếu âm thanh để sửa nội dung, tên riêng, dấu câu, ngắt dòng và mốc vào/ra. Kiểm tra cue rỗng, timestamp âm/chồng lấn, tổng thời lượng và mở thử bằng công cụ đích. Lưu bản đã duyệt và log.

## Tham số và lưu ý

`audio_input`, `normalized_audio`, `model_path`, `language`, `subtitle_format`, `output_basename`, giới hạn đoạn/dòng, `threads`, `device`. Khả năng định dạng tùy binary; thử trên bản cài thật. ASR có thể sai với nhiễu, giọng chồng lấn và thuật ngữ. MIT của repo không bao trùm trọng số mô hình, dữ liệu hay thành phần ngoài; xác minh giấy phép riêng.

## Nguồn và giấy phép

- Source URL: https://github.com/ggml-org/whisper.cpp
- License URL: https://github.com/ggml-org/whisper.cpp/blob/master/LICENSE
- Tên giấy phép: MIT License
- Phần đã dùng: README.md; examples/cli/README.md; models/README.md; LICENSE chỉ để xác minh giấy phép.
- Chỉ chưng cất ý tưởng, không sao chép code/tài nguyên; giấy phép model/dữ liệu cần kiểm tra riêng.
