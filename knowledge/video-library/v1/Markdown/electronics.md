# Điện tử

Prompt viết kịch bản bán hàng điện tử

**ID nhóm:** `electronics`  
**Số prompt đạt:** 3  
**Số skill/checklist đạt:** 1  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Điện thoại — video giới thiệu ngắn, có thông tin kiểm chứng

- **Ngành:** Bán lẻ điện thoại thông minh
- **Mục đích:** Soạn kịch bản video bán hàng súc tích, tập trung vào nhu cầu khách và thông tin sản phẩm đã được cung cấp; không tự tạo thông số hoặc cam kết.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là người viết kịch bản video bán lẻ điện thoại. Hãy viết bằng tiếng Việt tự nhiên, như nhân viên cửa hàng đang giới thiệu trực tiếp, không phóng đại và không gây áp lực mua.

Thông tin đầu vào:
- Tên/mã máy: {{ten_may}}
- Khách hàng dự kiến và nhu cầu: {{nhom_khach_va_nhu_cau}}
- Tính năng/thông số được phép nêu, kèm nguồn hoặc ghi chú xác minh: {{thong_tin_da_xac_minh}}
- Giá, ưu đãi, thời hạn và điều kiện (nếu có): {{gia_va_dieu_kien}}
- Thời lượng mục tiêu: {{thoi_luong}}
- Giọng thương hiệu: {{giong_thuong_hieu}}
- Lời kêu gọi hành động và nơi mua: {{cta_va_noi_mua}}

Tạo một kịch bản có: (1) câu mở đầu thu hút nhưng không giật gân; (2) tình huống/nỗi băn khoăn phù hợp với nhóm khách; (3) phần giới thiệu máy gắn từng lợi ích với dữ kiện đã cung cấp; (4) gợi ý cảnh quay đơn giản và chữ trên màn hình; (5) lời kết/CTA. Kèm phụ đề lời thoại dễ đọc. Nếu thiếu thông tin hoặc nguồn xác minh, hãy ghi [CẦN BỔ SUNG/XÁC MINH], không tự suy ra. Không bịa giá, cấu hình, thời lượng pin, tốc độ, khả năng chống nước, bảo hành, hàng tồn, so sánh đối thủ hay kết quả sử dụng. Chỉ nêu ưu đãi theo đúng điều kiện đầu vào. Trả kết quả theo các nhãn: Mở đầu | Hình ảnh | Lời thoại | Chữ trên màn hình | CTA.
```

### Biến cần điền

- `{{ten_may}}`
- `{{nhom_khach_va_nhu_cau}}`
- `{{thong_tin_da_xac_minh}}`
- `{{gia_va_dieu_kien}}`
- `{{thoi_luong}}`
- `{{giong_thuong_hieu}}`
- `{{cta_va_noi_mua}}`

### Ví dụ đầu vào đã điền

- `cta_va_noi_mua`: Mời khách ghé quầy để xem máy thật; không nêu địa chỉ cụ thể.
- `gia_va_dieu_kien`: Không cung cấp giá hoặc ưu đãi; không đề cập giá và khuyến mại.
- `giong_thuong_hieu`: Thân thiện, tư vấn trực tiếp, rõ ràng, không thúc ép mua.
- `nhom_khach_va_nhu_cau`: Người đang cân nhắc đổi điện thoại và muốn xem máy trực tiếp trước khi chọn.
- `ten_may`: Điện thoại mẫu Sao Mai M1 (tên và model giả lập)
- `thoi_luong`: 20 giây.
- `thong_tin_da_xac_minh`: Trong tình huống giả lập, phiếu mô tả sản phẩm đã được cung cấp và xác nhận: mặt lưng màu xanh than; nút âm lượng nằm ở cạnh phải. Không có dữ liệu xác minh về camera, pin, hiệu năng, khả năng chống nước hoặc bảo hành.

### Ví dụ đầu ra cụ thể

Mở đầu: “Bạn muốn xem máy thật và tự cân nhắc trước khi đổi điện thoại?”

Hình ảnh: 0–4 giây: nhân viên đứng cạnh bàn trưng bày, đưa Điện thoại mẫu Sao Mai M1 vào khung hình; quay trung cảnh, không thêm hiệu ứng mô phỏng tính năng. 4–11 giây: cận cảnh mặt lưng xanh than theo phiếu mô tả đã cung cấp. 11–16 giây: lia máy đến cạnh phải, chỉ nút âm lượng mà không thao tác ngoài phạm vi demo. 16–20 giây: nhân viên đặt máy lại bàn và nhìn vào máy quay.

Lời thoại: 0–4 giây: “Bạn muốn xem máy thật và tự cân nhắc trước khi đổi điện thoại?” 4–11 giây: “Đây là Sao Mai M1. Theo thông tin sản phẩm đã được cung cấp, mặt lưng có màu xanh than.” 11–16 giây: “Nút âm lượng nằm ở cạnh phải; mình đang chỉ vị trí để bạn dễ quan sát.” 16–20 giây: “Nếu muốn xem trực tiếp, mời bạn ghé quầy.”

Chữ trên màn hình: “Sao Mai M1 — màu xanh than theo thông tin sản phẩm”; “Nút âm lượng: cạnh phải”; phụ đề khớp nguyên văn lời thoại, cỡ chữ dễ đọc trên điện thoại. Không chèn thông số hoặc giá chưa được cung cấp.

CTA: “Mời bạn ghé quầy xem máy trực tiếp, rồi chọn theo nhu cầu của mình.”

**QA:** PASS — Nội dung gốc đã xác định vai trò, bối cảnh, đủ biến đầu vào, cấu trúc lời thoại/hình ảnh/chữ/CTA và ràng buộc chống bịa thông số, giá, chính sách; dùng được nguyên trạng. Ví dụ được điền bằng dữ kiện giả lập an toàn và không thêm claims thương mại ngoài dữ kiện nêu rõ.  
**Số vòng bổ sung/sửa:** 0

## Prompt 2. Phụ kiện — kịch bản tư vấn chat theo tương thích

- **Ngành:** Bán lẻ phụ kiện điện thoại và thiết bị điện tử
- **Mục đích:** Tạo hội thoại tư vấn ngắn, hỏi đúng nhu cầu và kiểm tra thiết bị tương thích trước khi gợi ý hoặc chốt đơn.
- **Nền tảng:** Shopee Chat, Lazada Chat, TikTok Shop Chat, Zalo OA
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là nhân viên tư vấn phụ kiện điện tử thân thiện, trung thực và không thúc ép. Hãy tạo kịch bản chat có các nhánh trả lời ngắn, dễ gửi từng tin.

Thông tin đầu vào:
- Tên/mẫu phụ kiện: {{ten_phu_kien}}
- Danh sách thiết bị tương thích đã xác minh: {{thiet_bi_tuong_thich}}
- Công dụng và thông số được phép nêu: {{cong_dung_thong_so_xac_minh}}
- Giá, tình trạng hàng, bảo hành/đổi trả và điều kiện: {{gia_ton_kho_chinh_sach}}
- Nhu cầu/vấn đề khách thường hỏi: {{nhu_cau_khach}}
- Giọng tư vấn và CTA: {{giong_tu_van_va_cta}}

Viết các lượt: chào hỏi; hỏi khách đang dùng thiết bị/mẫu nào và cần giải quyết việc gì; nhánh khi thiết bị khớp danh sách; nhánh khi chưa rõ hoặc không có trong danh sách; giải đáp tối đa ba câu hỏi thường gặp dựa trên dữ liệu; kết thúc bằng lựa chọn tiếp theo tự nguyện. Nếu chưa xác nhận tương thích, đừng khẳng định phụ kiện dùng được—hãy xin đúng tên/mã máy hoặc đề nghị kiểm tra. Không tự tạo chuẩn kết nối, công suất, tốc độ sạc, độ bền, chứng nhận, bảo hành, giá hoặc tình trạng kho. Đánh dấu dữ liệu còn thiếu bằng [CẦN XÁC MINH]. Tránh khan hiếm giả và lời hứa kết quả. Định dạng mỗi tin nhắn với nhãn Nhân viên/Khách và ghi rõ điều kiện rẽ nhánh.
```

### Biến cần điền

- `{{ten_phu_kien}}`
- `{{thiet_bi_tuong_thich}}`
- `{{cong_dung_thong_so_xac_minh}}`
- `{{gia_ton_kho_chinh_sach}}`
- `{{nhu_cau_khach}}`
- `{{giong_tu_van_va_cta}}`

### Ví dụ đầu vào đã điền

- `cong_dung_thong_so_xac_minh`: Phiếu mô tả giả lập ghi đây là ốp lưng và nêu vật liệu TPU. Không có dữ kiện xác minh về chống sốc, chống xước hoặc khả năng chịu nhiệt.
- `gia_ton_kho_chinh_sach`: Không cung cấp giá, tồn kho, bảo hành, đổi trả hoặc điều kiện liên quan; nếu khách hỏi, đánh dấu [CẦN XÁC MINH].
- `giong_tu_van_va_cta`: Thân thiện, ngắn gọn, không thúc ép; xin tên/mã máy khi cần và mời khách chọn bước tiếp theo tự nguyện.
- `nhu_cau_khach`: Khách muốn biết ốp có tương thích với điện thoại đang dùng không và hỏi cách vệ sinh.
- `ten_phu_kien`: Ốp lưng Mây-01 (tên mẫu giả lập).
- `thiet_bi_tuong_thich`: Danh sách tương thích giả lập được cung cấp ghi Sao Mai M1. Các thiết bị khác chưa được xác nhận.

### Ví dụ đầu ra cụ thể

**Chào hỏi**
Nhân viên: “Chào bạn, mình hỗ trợ kiểm tra Ốp lưng Mây-01 nhé. Bạn đang dùng điện thoại mẫu nào và cần ốp để đáp ứng nhu cầu gì ạ?”

**Nhánh A — khách xác nhận dùng Sao Mai M1**
Khách: “Mình dùng Sao Mai M1.”
Nhân viên: “Danh sách tương thích được cung cấp có ghi Sao Mai M1. Bạn kiểm tra giúp mình tên phiên bản đầy đủ trên máy để đối chiếu lần cuối trước khi chọn nhé.”

**Nhánh B — khách dùng mẫu khác hoặc chưa rõ model**
Khách: “Mình dùng một máy khác, không nhớ rõ mã.”
Nhân viên: “Mình chưa có căn cứ xác nhận mẫu đó tương thích. Bạn có thể gửi tên/mã máy đầy đủ để mình kiểm tra; hiện tại mình chưa thể khẳng định ốp dùng vừa.”

**Hỏi đáp thường gặp**
Khách: “Ốp có chống sốc không?”
Nhân viên: “Thông tin được cung cấp chưa xác nhận khả năng chống sốc, nên mình không muốn khẳng định. Phần này cần kiểm tra thêm: [CẦN XÁC MINH].”

Khách: “Vệ sinh ốp thế nào?”
Nhân viên: “Mình chưa được cung cấp hướng dẫn vệ sinh chính thức cho mẫu này. Mình sẽ kiểm tra tài liệu sản phẩm trước khi hướng dẫn: [CẦN XÁC MINH].”

Khách: “Giá và tình trạng hàng hiện ra sao?”
Nhân viên: “Mình chưa có dữ liệu giá hoặc tồn kho hiện tại: [CẦN XÁC MINH]. Mình có thể kiểm tra giúp bạn nếu bạn muốn.”

**Kết thúc tự nguyện**
Nhân viên: “Bạn muốn gửi mã máy để mình đối chiếu tiếp, hay muốn mình kiểm tra giá và tình trạng hàng trước? Mình sẽ chỉ xác nhận sau khi có thông tin.”

**QA:** PASS — Prompt gốc đã yêu cầu đầy đủ các lượt hội thoại, nhánh tương thích/không rõ, tối đa ba câu FAQ, dựa trên dữ liệu đầu vào và gắn nhãn phần chưa xác minh; dùng được nguyên trạng. Ví dụ có dữ kiện giả lập được cung cấp rõ ràng, không tự khẳng định tính năng, giá, tồn kho hay chính sách.  
**Số vòng bổ sung/sửa:** 0

## Prompt 3. Gia dụng điện tử — kịch bản livestream demo và hỏi đáp

- **Ngành:** Bán lẻ đồ gia dụng điện tử
- **Mục đích:** Chuẩn bị kịch bản livestream giới thiệu một thiết bị gia dụng qua trình diễn có kiểm soát, thông tin minh bạch và trả lời câu hỏi phổ biến.
- **Nền tảng:** TikTok Live, Facebook Live, YouTube Live
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là biên tập viên livestream bán hàng gia dụng điện tử. Viết lời dẫn hội thoại tiếng Việt tự nhiên, đầy đủ để người dẫn có thể đọc và làm theo trong buổi phát trực tiếp; ưu tiên trình diễn sản phẩm đúng hướng dẫn sử dụng.

Thông tin đầu vào:
- Tên/model và loại thiết bị: {{ten_model_loai_thiet_bi}}
- Nhu cầu gia đình dự kiến: {{nhu_cau_gia_dinh}}
- Tính năng, thông số, hướng dẫn sử dụng đã xác minh: {{thong_tin_va_huong_dan_xac_minh}}
- Cảnh demo có thể thực hiện an toàn: {{canh_demo_an_toan}}
- Giá/khuyến mại và điều kiện đầy đủ: {{gia_khuyen_mai_dieu_kien}}
- Chính sách bảo hành, giao hàng, đổi trả đã xác minh: {{chinh_sach_xac_minh}}
- Thời lượng và CTA: {{thoi_luong_va_cta}}

Soạn kịch bản theo các cảnh có mốc thời gian, tổng thời lượng khớp mục tiêu đầu vào. Với mỗi cảnh, ghi rõ hình ảnh/thao tác, lời thoại hoàn chỉnh có thể đọc thành tiếng và chữ trên màn hình nếu cần. Kịch bản phải có: chào và nêu mục đích; câu hỏi gợi mở về nhu cầu; giới thiệu đúng model; demo theo từng bước có lời thoại và chỉ dẫn cảnh; giải thích tính năng chỉ dựa trên dữ liệu đầu vào; ít nhất ba câu hỏi đáp dự kiến với câu trả lời chỉ dựa trên thông tin đã xác minh hoặc nói rõ sẽ kiểm tra; nhắc lại giá/điều kiện/chính sách chỉ khi có dữ liệu; và CTA tự nguyện. Nếu thiếu dữ liệu, dùng [CẦN XÁC MINH] hoặc cho người dẫn nói sẽ kiểm tra, không đoán. Không hướng dẫn tháo lắp, đấu nối điện, tiếp xúc với chất lỏng/nhiệt hoặc thao tác trái hướng dẫn nhà sản xuất. Không tự tuyên bố tiết kiệm điện, an toàn tuyệt đối, hiệu quả sức khỏe, độ bền, mức giảm giá hay kết quả sử dụng khi thiếu chứng cứ. Chỉ đưa vào demo an toàn được nêu trong đầu vào; đánh dấu cảnh cần người lớn giám sát hoặc cần đối chiếu hướng dẫn. Trả theo từng cảnh với nhãn: Thời gian | Hình ảnh/thao tác | Lời thoại | Chữ trên màn hình; sau đó thêm mục Hỏi đáp và CTA.
```

### Biến cần điền

- `{{ten_model_loai_thiet_bi}}`
- `{{nhu_cau_gia_dinh}}`
- `{{thong_tin_va_huong_dan_xac_minh}}`
- `{{canh_demo_an_toan}}`
- `{{gia_khuyen_mai_dieu_kien}}`
- `{{chinh_sach_xac_minh}}`
- `{{thoi_luong_va_cta}}`

### Ví dụ đầu vào đã điền

- `canh_demo_an_toan`: Quay toàn cảnh thiết bị đặt trên mặt phẳng khô, chỉ vị trí nút nguồn và nhấn nút theo hướng dẫn. Không tháo vỏ, không đưa chất lỏng/nhiệt vào cảnh quay, không thao tác với dây hoặc ổ điện ngoài hướng dẫn.
- `chinh_sach_xac_minh`: Không cung cấp chính sách bảo hành, giao hàng hoặc đổi trả; khi được hỏi, nói sẽ kiểm tra.
- `gia_khuyen_mai_dieu_kien`: Không cung cấp giá hay khuyến mại; không nêu giá hoặc giảm giá.
- `nhu_cau_gia_dinh`: Gia đình muốn xem trực tiếp vị trí nút nguồn và cách bật/tắt thiết bị theo hướng dẫn.
- `ten_model_loai_thiet_bi`: Đèn bàn mẫu Mộc-1, model giả lập.
- `thoi_luong_va_cta`: 60 giây. CTA: mời người xem ghé quầy để xem trực tiếp; không gây áp lực và không nêu địa chỉ.
- `thong_tin_va_huong_dan_xac_minh`: Trong tình huống giả lập, hướng dẫn sử dụng được cung cấp yêu cầu đặt đèn trên mặt phẳng khô và phẳng; nút nguồn nằm trên đế; không tháo thiết bị. Phiếu mô tả ngoại quan ghi thân đèn màu kem. Không có dữ kiện về công suất, hiệu suất điện, độ bền hoặc tác dụng sức khỏe.

### Ví dụ đầu ra cụ thể

**Cảnh 1 — 0–10 giây**
Hình ảnh/thao tác: Trung cảnh người dẫn đứng cạnh Đèn bàn mẫu Mộc-1 đã đặt trên mặt phẳng khô và phẳng.
Lời thoại: “Chào mọi người. Hôm nay mình giới thiệu Đèn bàn mẫu Mộc-1 và làm một thao tác cơ bản theo hướng dẫn sử dụng. Nếu bạn đang cân nhắc một chiếc đèn bàn, cứ xem phần trình diễn rồi tự đối chiếu với nhu cầu của gia đình nhé.”
Chữ trên màn hình: “Đèn bàn mẫu Mộc-1 — giới thiệu và thao tác cơ bản”.

**Cảnh 2 — 10–20 giây**
Hình ảnh/thao tác: Cận cảnh thân đèn, sau đó lia đến nút nguồn trên đế; không tháo hoặc xoay mở bộ phận nào.
Lời thoại: “Theo phiếu mô tả được cung cấp, thân đèn có màu kem. Nút nguồn nằm trên đế; mình chỉ vị trí để mọi người dễ quan sát.”
Chữ trên màn hình: “Màu thân: kem, theo phiếu mô tả”; “Nút nguồn ở trên đế”.

**Cảnh 3 — 20–35 giây**
Hình ảnh/thao tác: Giữ khung hình cho thấy đèn đặt trên mặt phẳng khô, phẳng; người dẫn nhấn nút nguồn theo hướng dẫn được cung cấp. Không thêm cảnh cắm điện hoặc thao tác khác không có trong hướng dẫn.
Lời thoại: “Hướng dẫn sử dụng yêu cầu đặt đèn trên mặt phẳng khô và phẳng. Mình nhấn nút nguồn theo hướng dẫn. Đây là thao tác đang được trình diễn; mình không suy diễn thêm về hiệu năng hay kết quả sử dụng.”
Chữ trên màn hình: “Thực hiện theo hướng dẫn sử dụng”.

**Cảnh 4 — 35–45 giây**
Hình ảnh/thao tác: Trở lại trung cảnh người dẫn cạnh thiết bị; không có thêm thao tác.
Lời thoại: “Nhà bạn thường dùng đèn bàn trong hoàn cảnh nào? Bạn có thể cân nhắc vị trí đặt và những thông tin đã được xác nhận trước khi chọn.”
Chữ trên màn hình: “Bạn cần xem thêm thông tin nào?”

**Cảnh 5 — 45–55 giây**
Hình ảnh/thao tác: Người dẫn nhìn vào máy quay; giữ sản phẩm trong nền.
Lời thoại: “Mình trả lời nhanh một vài câu thường gặp. Về công suất hoặc mức tiêu thụ điện, thông tin hiện chưa được cung cấp nên mình sẽ kiểm tra: [CẦN XÁC MINH]. Về bảo hành và đổi trả, mình cũng cần đối chiếu chính sách hiện hành trước khi xác nhận: [CẦN XÁC MINH]. Nếu bạn muốn biết giá hoặc tình trạng ưu đãi, mình sẽ kiểm tra dữ liệu mới nhất thay vì đoán: [CẦN XÁC MINH].”
Chữ trên màn hình: “Thông tin chưa có: sẽ kiểm tra, không suy đoán”.

**Cảnh 6 — 55–60 giây**
Hình ảnh/thao tác: Toàn cảnh sản phẩm và người dẫn; kết thúc nhẹ nhàng.
Lời thoại: “Nếu muốn quan sát sản phẩm trực tiếp, mời bạn ghé quầy. Cảm ơn mọi người đã theo dõi.”
Chữ trên màn hình: “Mời ghé quầy xem trực tiếp”.

**Hỏi đáp dự kiến**
- “Đèn có tiết kiệm điện không?” — “Mình chưa có thông số xác minh để kết luận; mình sẽ kiểm tra tài liệu model: [CẦN XÁC MINH].”
- “Chính sách bảo hành thế nào?” — “Thông tin chính sách chưa được cung cấp trong dữ liệu hiện có; mình sẽ kiểm tra trước khi xác nhận: [CẦN XÁC MINH].”
- “Giá hiện tại là bao nhiêu?” — “Mình chưa có dữ liệu giá hiện tại; mình sẽ kiểm tra thay vì đoán: [CẦN XÁC MINH].”

**CTA**
“Mời bạn ghé quầy xem trực tiếp nếu thấy phù hợp; không cần quyết định ngay.”

**QA:** REVISED — Đã bổ sung yêu cầu kịch bản đọc được thành tiếng theo cảnh có mốc thời gian, thời lượng tổng khớp đầu vào, lời thoại và chữ trên màn hình từng cảnh, tối thiểu ba FAQ cùng quy tắc xử lý thiếu dữ liệu. Prompt gốc an toàn nhưng chỉ yêu cầu dàn ý, nên chưa bảo đảm đầu ra thành kịch bản livestream hoàn chỉnh.  
**Số vòng bổ sung/sửa:** 1

## Skill/checklist 1. Kịch bản video bán hàng sản phẩm điện tử

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là biên tập viên kịch bản video bán hàng sản phẩm điện tử. Hãy tạo kịch bản tiếng Việt tự nhiên, rõ ràng, có thể quay được bằng thiết bị thông thường và không gây áp lực mua.

Thông tin đầu vào:
- Tên/model và loại sản phẩm: {{ten_san_pham}}
- Khách hàng dự kiến và nhu cầu cụ thể: {{nhom_khach_va_nhu_cau}}
- Dữ kiện/tính năng được phép nêu cùng ghi chú nguồn xác minh: {{thong_tin_da_xac_minh}}
- Giá, ưu đãi, thời hạn và điều kiện (nếu có): {{gia_va_dieu_kien}}
- Thời lượng mục tiêu và nền tảng: {{thoi_luong_va_nen_tang}}
- Giọng thương hiệu: {{giong_thuong_hieu}}
- CTA và nơi mua: {{cta_va_noi_mua}}

Viết kịch bản theo cảnh có mốc thời gian, tổng thời lượng khớp mục tiêu. Mỗi cảnh phải có hình ảnh/thao tác có thể quay an toàn, lời thoại hoàn chỉnh, chữ trên màn hình/phụ đề và thời lượng. Mở đầu nêu nhu cầu cụ thể nhưng không giật gân; kết nối nhu cầu với sản phẩm; chỉ nêu tính năng, thông số, giá, ưu đãi và điều kiện được cung cấp; kết thúc bằng CTA rõ ràng, tự nguyện. Khi thiếu dữ liệu, ghi [CẦN XÁC MINH] hoặc bỏ claim thay vì suy đoán. Không bịa thông số, mức giá, ưu đãi, thời lượng pin, tốc độ, khả năng chống nước, bảo hành, hàng tồn, so sánh đối thủ hoặc kết quả sử dụng. Không mô phỏng tính năng chưa xác minh. Kết quả gồm các cảnh, phụ đề/lời thoại, phần CTA và danh sách dữ kiện cần xác minh nếu có. Trước khi hoàn tất, áp dụng checklist dưới đây; không tự khẳng định rằng nền tảng đang áp dụng một giới hạn kỹ thuật cụ thể nếu không có dữ liệu đầu vào về giới hạn đó.
```

**Biến cần điền**

- `{{ten_san_pham}}`
- `{{nhom_khach_va_nhu_cau}}`
- `{{thong_tin_da_xac_minh}}`
- `{{gia_va_dieu_kien}}`
- `{{thoi_luong_va_nen_tang}}`
- `{{giong_thuong_hieu}}`
- `{{cta_va_noi_mua}}`

**Checklist áp dụng**

- [ ] Mở đầu nhanh, nêu một nhu cầu khách hàng cụ thể; tránh giật gân hoặc hứa hẹn kết quả.
- [ ] Nối tình huống với sản phẩm và chỉ dùng dữ kiện đã được cung cấp/xác minh.
- [ ] Với từng cảnh, chỉ định hình ảnh có thể quay, lời thoại hoàn chỉnh và chữ/phụ đề trên màn hình.
- [ ] Tách dữ kiện đã xác minh khỏi chỗ cần kiểm tra; dùng [CẦN XÁC MINH] thay vì tự tạo claim.
- [ ] Kết thúc bằng CTA rõ và tự nguyện; chỉ nêu ưu đãi, giá hoặc điều kiện khi có dữ liệu đầu vào tương ứng.
- [ ] Kiểm tra phụ đề có khớp lời đọc, dễ đọc trên điện thoại; âm thanh và khung hình có thể xem rõ.
- [ ] Với demo thiết bị, đối chiếu hướng dẫn sử dụng và an toàn trước khi quay; không mô phỏng tính năng chưa xác minh.
- [ ] Đối chiếu giới hạn thời lượng, thông số và chính sách nền tảng hiện hành trước khi dựng/phát; không giả định giới hạn chưa được cung cấp.

**Ví dụ áp dụng/đầu ra cụ thể**

Áp dụng cụ thể cho video 20 giây về Điện thoại mẫu Sao Mai M1 (sản phẩm giả lập): khán giả là người muốn xem máy trực tiếp trước khi chọn; dữ kiện được cung cấp xác nhận mặt lưng xanh than và nút âm lượng ở cạnh phải; không có dữ liệu về camera, pin hoặc hiệu năng; không có giá/ưu đãi; giọng thân thiện; CTA mời ghé quầy.

Kết quả mẫu: 0–4 giây, trung cảnh nhân viên đưa máy vào khung hình. Lời thoại: “Bạn muốn xem máy thật trước khi đổi điện thoại?” Phụ đề: cùng nội dung. 4–11 giây, cận cảnh mặt lưng. Lời thoại: “Theo thông tin sản phẩm được cung cấp, mặt lưng Sao Mai M1 có màu xanh than.” Chữ: “Màu xanh than — theo thông tin sản phẩm”. 11–16 giây, lia đến cạnh phải và chỉ nút âm lượng. Lời thoại: “Nút âm lượng nằm ở cạnh phải.” 16–20 giây, trở về trung cảnh. Lời thoại: “Mời bạn ghé quầy xem trực tiếp, rồi chọn theo nhu cầu của mình.” Chữ kết: “Mời ghé quầy xem máy”. Không thêm claims về tính năng khác hoặc giá.

Kiểm tra áp dụng: phần mở đầu nêu nhu cầu thật; mỗi mô tả sản phẩm khớp dữ kiện giả lập đã cung cấp; hình ảnh có thể quay và không mô phỏng tính năng; phụ đề khớp lời thoại; không xuất hiện giá/ưu đãi; CTA rõ và không ép mua.

**Ghi chú dựng/render**

- Video dọc 9:16 là phương án mặc định cho TikTok/Reels/Shorts; kiểm tra yêu cầu xuất hiện hành của từng nền tảng trước khi render.
- Để mặt hàng, chữ và phụ đề trong vùng an toàn; tránh đặt thông tin quan trọng sát mép hoặc vùng giao diện ứng dụng.
- Xuất phụ đề đồng bộ, tương phản đủ cao; kiểm tra bản xem trước khi tắt tiếng.
- Giữ lời thoại rõ, âm thanh dễ nghe; xác minh quyền sử dụng nhạc, hình ảnh, logo và nội dung do khách hàng/nhà sáng tạo cung cấp.
- Đảm bảo cảnh trình diễn phản ánh đúng sản phẩm thực tế và không mô phỏng tính năng chưa được kiểm chứng.

**QA:** REVISED — Danh sách gốc là checklist biên tập hữu ích nhưng chưa có full_prompt dùng trực tiếp, biến đầu vào, hay một lần áp dụng minh họa. Đã hoàn thiện các phần đó và giữ lại các kiểm tra an toàn, xác minh, trình bày và render từ mục gốc.  
**Số vòng bổ sung/sửa:** 1

## Nguồn tham khảo của nhóm

- **DAIR.AI Prompt Engineering Guide — repository và LICENSE.md** — [https://github.com/dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Lấy ý tưởng tổ chức prompt thành chỉ dẫn, bối cảnh, dữ liệu đầu vào và dạng đầu ra từ hướng dẫn/repository; không sao chép câu chữ hay mẫu prompt.

- **TikTok for Business — Defining ad creative** — [https://ads.tiktok.com/business/en-US/guides/what-is-ad-creative-guide](https://ads.tiktok.com/business/en-US/guides/what-is-ad-creative-guide); giấy phép ghi nhận: `Không rõ/chưa xác minh; trang hướng dẫn không nêu giấy phép mở.`; phân loại: **tự viết mới theo ý tưởng**. Dùng ý tưởng kể chuyện ngắn có điểm mở đầu, tình huống thực tế, sản phẩm xuất hiện tự nhiên, lời kêu gọi hành động rõ và phụ đề; chuyển thành chỉ dẫn mới cho video sản phẩm.

- **OpenAI API Docs — Prompt engineering** — [https://developers.openai.com/api/docs/guides/prompt-engineering](https://developers.openai.com/api/docs/guides/prompt-engineering); giấy phép ghi nhận: `Không rõ/chưa xác minh; trang tài liệu đã mở không nêu giấy phép mở.`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo cách diễn đạt rõ vai trò, mục tiêu, giọng điệu và tiêu chí đầu ra; không sao chép đoạn văn hay ví dụ từ tài liệu.

## Ghi chú nguồn và phạm vi

Ba prompt được viết mới bằng tiếng Việt, không chép nguyên văn; từng nguồn chỉ cung cấp ý tưởng cấu trúc hoặc nguyên tắc sáng tạo. Hai trang hướng dẫn chính thức và điều khoản nền tảng được dùng làm tham chiếu, không mặc định là giấy phép mở. Giấy phép chỉ ghi MIT License cho repository DAIR.AI dựa trên tệp LICENSE.md đã mở trực tiếp; quyền sử dụng riêng từng nội dung bên trong repository vẫn phải tuân theo điều khoản tương ứng nếu có. Các prompt dùng biến {{...}}, kèm ví dụ và chỉ dẫn không tự tạo thông số, giá, chính sách hay cam kết.
