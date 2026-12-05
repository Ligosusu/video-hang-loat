# HƯỚNG DẪN TÍCH HỢP — Giai đoạn 3.5

## Phạm vi bàn giao

Gói này chỉ bàn giao dữ liệu thư viện và hướng dẫn. Không sửa mã nguồn/tool Video Hàng Loạt. Theo phạm vi hiện có, vị trí source code và knowledge-pack của tool **chưa xác minh/không có trong workspace**, vì vậy các đường dẫn dưới đây là cấu trúc đề xuất để Giai đoạn 2 đối chiếu với repository thực tế trước khi tích hợp.

## Tệp và định dạng

- `JSON/<group_id>.json`: dữ liệu có cấu trúc theo nhóm; UTF-8, JSON chuẩn, `schema_version: 1.0.0`.
- `Markdown/<group_id>.md`: bản đọc/duyệt của cùng nhóm.
- `references/linh-an-character-reference.png`: ảnh neo gốc dùng trong ví dụ đồng nhất nhân vật.
- `LICENSES.md`, `CREDITS.md`: danh mục giấy phép, nguồn và phân loại sử dụng.
- `sources.json`: chỉ mục máy đọc được của nguồn tham khảo.

Mỗi prompt có `name`, `industry`, `purpose`, `platform`, `content`/`full_prompt`, `variables`, `example_input`, `example_output`, `use_class`, và trạng thái QA. Mỗi skill có `full_prompt`, `variables`, `checklist`, `worked_example`/`example_output`, cùng ghi chú render nếu có. Các cấu trúc bổ sung về character sheet, lock, ảnh tham chiếu, continuity và lip-sync timing được giữ trong JSON chuyên sâu tương ứng.

## Vị trí tích hợp đề xuất cho GĐ2

Sau khi xác định repository thật, đặt dữ liệu theo một trong hai cách (chọn cách phù hợp kiến trúc hiện hành; không tạo song song hai nguồn chuẩn):

1. Nếu tool nạp tài nguyên tĩnh từ filesystem: `knowledge/video-library/v1/JSON/` và `knowledge/video-library/v1/references/`.
2. Nếu tool dùng module dữ liệu đóng gói: `src/data/video-library/` hoặc thư mục knowledge-pack hiện có, đồng thời giữ nguyên các ID nhóm và schema.

Các đường dẫn trên chỉ là gợi ý. Không có bằng chứng để khẳng định source tree hoặc loader thực tế nằm tại đây. Không sửa engine render, model, tool hay schema runtime trong GĐ3.5.

## Gợi ý loader và giao diện

- Đọc `schema_version`, duyệt danh sách `prompts`/`skills` và chỉ đưa mục có `acceptance_status: PASS` hoặc đã được duyệt tương đương vào lựa chọn của người dùng.
- Hiển thị tên nhóm, ngành, mục đích và nền tảng; khi người dùng chọn prompt, trình bày các biến cần điền, giá trị mặc định nếu được cung cấp, cùng nút xem ví dụ đầu ra.
- Với mục không có biến bắt buộc, không tạo ô nhập giả. Bảo toàn xuống dòng và tiếng Việt trong nội dung prompt.
- Với Character Consistency, kèm đúng `reference_image_path` và lặp `character_lock` nguyên văn trước chỉ dẫn cảnh. Không tuyên bố engine bảo đảm giữ danh tính nếu chưa được xác minh.
- Với Lip-sync, dùng bảng timing như ước lượng biên tập; không suy ra viseme chính xác từ ASR/forced alignment và yêu cầu duyệt preview.
- Nếu engine không hỗ trợ ảnh tham chiếu hoặc mốc thoại, nêu rõ giới hạn và không giả lập tính năng.

## Cập nhật giao diện “Bản quyền & Nguồn tài nguyên”

Trong GĐ2, thêm mục “Bản quyền & Nguồn tài nguyên” có thể mở rộng/tra cứu. Dữ liệu nên lấy từ `sources.json` hoặc từ `sources` từng nhóm và hiển thị ít nhất: tên nguồn, URL, giấy phép/trạng thái, phạm vi license đã xác minh, nhóm liên quan và phân loại chính xác. Dùng hai nhãn: **“dùng lại nguyên văn (giấy phép mở)”** chỉ khi có nội dung thật sự được sao chép và giấy phép mở đã xác minh; **“tự viết mới theo ý tưởng”** cho nội dung viết mới. Trong gói hiện tại, tất cả 55 lượt ghi nhận nguồn (54 nguồn duy nhất) thuộc nhãn **“tự viết mới theo ý tưởng”**; không có nội dung dùng lại nguyên văn. Không gắn MIT/BSD/GPL của nguồn tham khảo lên nội dung mới.

Đặt liên kết trực tiếp tới `LICENSES.md` và `CREDITS.md`; giữ nguyên ghi chú rằng license repo không mở rộng tới model, dịch vụ hoặc tài sản bên ngoài. Khi bổ sung/cập nhật prompt, cập nhật đồng thời nguồn, license evidence, use_class, JSON, Markdown và tài liệu nguồn; không đưa mục chưa xác minh hoặc chưa đạt QA vào bộ chọn prompt.

## Quy trình cập nhật/kiểm thử đề xuất

1. Xác nhận repository và loader thực tế; ghi nhận quyết định đường dẫn trong GĐ2.
2. Validate JSON parse, schema, ID không trùng và mọi biến có ví dụ đã điền.
3. So sánh số lượng giữa JSON và Markdown; kiểm tra ảnh tham chiếu có trong gói và đường dẫn tương đối hoạt động.
4. Kiểm tra nhãn bản quyền trong giao diện khớp với `use_class`, tên nguồn và URL.
5. Chạy thử ít nhất một prompt từng nhóm và cả hai mục chuyên sâu; kiểm tra không đổi nội dung khi thay biến.
6. Không gộp tích hợp runtime vào GĐ3.5; việc đó thuộc GĐ2 theo yêu cầu.
