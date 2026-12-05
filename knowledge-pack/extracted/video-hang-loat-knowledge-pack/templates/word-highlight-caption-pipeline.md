# Quy trình caption tô sáng theo từng từ

## Quy trình

Kiểm tra media, quyền xử lý và giới hạn đầu vào; tạo mã tác vụ. Tạo hoặc nhập transcript cấp từ với `text`, `start_s`, `end_s` và confidence tùy chọn. Rà soát chữ, dấu câu, tên riêng và mốc thời gian đồng bộ với media. Nhóm token theo khoảng lặng, số từ, thời lượng và giới hạn dòng. Tại thời điểm `t`, tô sáng token có `start_s ≤ t < end_s`; chọn chính sách hiển thị cho khoảng trống. Áp dụng style, preview vùng an toàn/độ đọc, rồi render video hoặc phụ đề rời. Nếu chỉ đổi transcript/style, tái sử dụng dữ liệu đã lưu thay vì nhận dạng lại. Kiểm tra đầu ra và dọn dữ liệu theo TTL/chính sách.

## Cấu hình và kiểm tra

Có thể đặt `language`, model/ngưỡng confidence, giới hạn upload/thời lượng, cách nhóm từ, số dòng, vùng an toàn, font, màu, hiệu ứng, định dạng SRT/VTT, mức đồng thời và TTL. Xác nhận timestamp hữu hạn, token đúng thứ tự, không tràn vùng an toàn, kiểm tra Unicode/font fallback, đồng bộ audio và nghe lại đoạn nhận dạng kém. Bảo vệ nội dung riêng tư, hạn chế log và không coi ASR là bản đã hiệu đính.

## Nguồn và giấy phép

- Source URL: https://github.com/muneebkhan08/Capite
- License URL: https://github.com/muneebkhan08/Capite/blob/main/LICENSE
- Tên giấy phép: MIT License
- Phần đã dùng: README.md: hướng dẫn sử dụng/transcript/kết xuất; docs/API.md: tác vụ, render lại, xuất phụ đề; ARCHITECTURE.md: các giai đoạn pipeline. Chỉ chắt lọc cấu trúc và ý tưởng.
- Chỉ chưng cất ý tưởng; không sao chép code, câu chữ mẫu, hình, font, nhạc, clip hay asset.
