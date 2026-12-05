# Thẻ công thức video-look: sắc ấm dịu, giữ chi tiết

## Quy trình

Chọn cảnh có vùng sáng/tối và chủ thể; xác định tâm trạng. Cân bằng trắng và phơi sáng trước look. Tăng nhiệt độ nhẹ (điểm thử khoảng +250 K so với cân bằng trắng đã chỉnh), dùng tương phản vừa (1,05) và giảm bão hòa nhẹ (0,92). Bảo vệ vùng sáng; vignette/grain mặc định tắt. So sánh trước/sau trên cảnh sáng, tối và chuyển động; ghi ứng dụng/phiên bản. Khi đổi engine, ánh xạ tham số theo đơn vị đích và thử lại.

## Tham số và kiểm tra

`exposure_offset_ev` khởi điểm 0 (thử ±0,3), `temperature_delta_k` khoảng +250 K, `contrast_multiplier` 1,05 (0,95–1,10), `saturation_multiplier` 0,92 (0,80–1,05), `highlight_protection` 0,25, vignette/grain tùy chọn 0. Kiểm tra chi tiết sáng/tối, tông da và ổn định theo thời gian; giữ footage gốc để đối chiếu. Chỉ dùng media/nhạc/tài nguyên có quyền.

## Nguồn và giấy phép

- Source URL: https://github.com/moshspro-dev/video-effect-reel
- License URL: https://github.com/moshspro-dev/video-effect-reel/blob/main/LICENSE
- Tên giấy phép: MIT License
- Phần đã dùng: README.md; library/EFFECTS.md; CONTRIBUTING.md; integrations/editing-skill-snippet.md. Chỉ ý tưởng phân loại, cấu trúc thẻ, quy trình áp dụng/kiểm tra/tích hợp.
- Chỉ chưng cất ý tưởng; không sao chép code, câu chữ hay tài nguyên.
