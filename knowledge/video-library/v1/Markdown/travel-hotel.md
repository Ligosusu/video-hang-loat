# Du lịch & khách sạn

Prompt viết kịch bản du lịch và khách sạn

**ID nhóm:** `travel-hotel`  
**Số prompt đạt:** 3  
**Số skill/checklist đạt:** 1  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Kịch bản video giới thiệu tour theo dữ kiện

- **Ngành:** Du lịch — công ty lữ hành, đơn vị tổ chức tour
- **Mục đích:** Viết kịch bản ngắn giới thiệu tour, nêu lịch trình và thông tin thực tế do người dùng cung cấp; không tự bổ sung điểm đến, dịch vụ, giá hoặc cam kết.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Video dọc trên website hoặc mạng xã hội
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là biên tập viên kịch bản du lịch. Hãy viết kịch bản video giới thiệu tour CHỈ từ các dữ kiện tôi cung cấp dưới đây. Không tìm kiếm, suy luận hoặc tự thêm địa danh, thời gian di chuyển, giá, dịch vụ bao gồm/không bao gồm, độ an toàn, mức độ phù hợp, đánh giá, ưu đãi hay lời hứa kết quả. Nếu thiếu thông tin cần thiết, ghi [CẦN BỔ SUNG: tên thông tin] thay vì đoán. Không dùng số liệu hoặc tuyên bố y tế/pháp lý nếu tôi không cung cấp và xác nhận.

Dữ liệu đầu vào:
- Thương hiệu/đơn vị: {{ten_thuong_hieu}}
- Tên tour và điểm đến (theo mô tả của tôi): {{ten_tour_va_diem_den}}
- Ngày/khung giờ và thời lượng: {{ngay_khung_gio_thoi_luong}}
- Lịch trình, hoạt động theo thứ tự: {{lich_trinh_hoat_dong}}
- Phương tiện, điểm tập trung và di chuyển (nếu có): {{phuong_tien_va_diem_tap_trung}}
- Giá, nội dung bao gồm/không bao gồm (nếu muốn nhắc): {{gia_va_dich_vu}}
- Khách mục tiêu hoặc phong cách mong muốn: {{doi_tuong_va_giong_dieu}}
- Nền tảng, tỷ lệ khung hình, thời lượng video: {{nen_tang_ty_le_thoi_luong_video}}
- CTA hoặc thông tin liên hệ được phép dùng: {{cta_va_lien_he}}

Đầu ra bằng tiếng Việt, gồm: (1) danh sách dữ kiện còn thiếu; (2) kịch bản theo mốc thời gian với hình ảnh/shot gợi ý, lời dẫn hoặc thoại, chữ trên màn hình và âm thanh nếu có; (3) CTA chỉ dùng dữ liệu được cung cấp. Giữ lời dẫn trung thực, không biến cảm nhận thành sự thật phổ quát. Nếu chưa có thời lượng hoặc đặc tả nền tảng, đánh dấu cần bổ sung thay vì tự quy định.

Ví dụ đầu vào mẫu do người dùng cung cấp: tour đi bộ 2 giờ; tập trung lúc 08:00 trước sảnh khách sạn; có hướng dẫn viên; không bao gồm đồ ăn.
Ví dụ đầu ra ngắn: “00:00–00:04 | Hình: khách tập trung trước sảnh. Lời dẫn: ‘Bắt đầu buổi đi bộ 2 giờ cùng hướng dẫn viên lúc 08:00.’ Chữ: ‘Điểm hẹn: trước sảnh khách sạn’. 00:04–00:07 | Chữ: ‘Đồ ăn không bao gồm’.”
```

### Biến cần điền

- `{{ten_thuong_hieu}}`
- `{{ten_tour_va_diem_den}}`
- `{{ngay_khung_gio_thoi_luong}}`
- `{{lich_trinh_hoat_dong}}`
- `{{phuong_tien_va_diem_tap_trung}}`
- `{{gia_va_dich_vu}}`
- `{{doi_tuong_va_giong_dieu}}`
- `{{nen_tang_ty_le_thoi_luong_video}}`
- `{{cta_va_lien_he}}`

### Ví dụ đầu vào đã điền

- `cta_va_lien_he`: CTA được phép: Nhắn Bến Gió để hỏi chi tiết. Không có thông tin liên hệ cụ thể.
- `doi_tuong_va_giong_dieu`: Người quan tâm hoạt động đi bộ; giọng gần gũi, trung tính, không hứa hẹn trải nghiệm
- `gia_va_dich_vu`: Không nêu giá; đồ ăn không bao gồm; dịch vụ khác chưa được xác nhận
- `lich_trinh_hoat_dong`: 08:00 tập trung trước sảnh khách sạn; đi bộ theo tuyến do hướng dẫn viên dẫn; kết thúc lúc 10:00 tại điểm hẹn. Đây là lịch trình giả định do người dùng cung cấp để làm ví dụ.
- `nen_tang_ty_le_thoi_luong_video`: Instagram Reels; khung dọc 9:16; 20 giây
- `ngay_khung_gio_thoi_luong`: Ngày minh họa 12/06; tập trung lúc 08:00; thời lượng 2 giờ
- `phuong_tien_va_diem_tap_trung`: Di chuyển bằng cách đi bộ; điểm tập trung trước sảnh khách sạn; phương tiện khác: chưa cung cấp
- `ten_thuong_hieu`: Bến Gió (tên minh họa)
- `ten_tour_va_diem_den`: Tour đi bộ ven hồ theo lộ trình do đơn vị tổ chức cung cấp; không nêu tên địa điểm cụ thể

### Ví dụ đầu ra cụ thể

Dữ kiện cần bổ sung nếu muốn đưa vào video: tên điểm đến/tuyến cụ thể, thông tin liên hệ và các dịch vụ khác (nếu muốn nêu). Không đưa giá.

00:00–00:06 | Hình: cảnh khách tập trung trước sảnh, chỉ dùng footage có sẵn hoặc quay thực tế. Lời dẫn: “Lúc 08:00, đoàn tập trung trước sảnh khách sạn để bắt đầu tour đi bộ.” Chữ màn hình: “Tập trung: 08:00 · Trước sảnh khách sạn”. Âm thanh: nhạc nền nhẹ nếu có quyền sử dụng.

00:06–00:13 | Hình: cảnh đi bộ theo tuyến, chỉ dùng hình phù hợp với footage thực tế. Lời dẫn: “Hướng dẫn viên dẫn đoàn đi bộ theo tuyến đã được cung cấp.” Chữ màn hình: “Di chuyển bằng cách đi bộ”. Âm thanh: giữ lời dẫn rõ.

00:13–00:20 | Hình: cảnh kết thúc tại điểm hẹn, nếu có footage tương ứng. Lời dẫn: “Lịch trình mẫu kết thúc lúc 10:00 tại điểm hẹn. Đồ ăn không bao gồm.” Chữ màn hình: “Thời lượng: 2 giờ · Đồ ăn không bao gồm”. CTA/lời dẫn: “Nhắn Bến Gió để hỏi chi tiết.” Không khẳng định địa danh, giá, mức độ an toàn hay tiện ích khác.

**QA:** PASS — Prompt đầy đủ vai trò, giới hạn dữ kiện, quy tắc thiếu thông tin và cấu trúc kịch bản theo cảnh; danh sách biến khớp các placeholder trong nội dung. Ví dụ điền đủ 9 biến trọng yếu, đầu ra mẫu có phân cảnh, thoại, hình, chữ và CTA cụ thể. Nội dung gốc đủ sâu nên không cần thay thế.  
**Số vòng bổ sung/sửa:** 0

## Prompt 2. Kịch bản tham quan khách sạn/lưu trú minh bạch

- **Ngành:** Khách sạn, resort, homestay, cơ sở lưu trú
- **Mục đích:** Viết kịch bản video giới thiệu không gian và dịch vụ lưu trú dựa hoàn toàn trên mô tả được cung cấp, tránh ngụ ý hoặc khẳng định tiện ích chưa xác minh.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Trang giới thiệu khách sạn
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là người viết kịch bản giới thiệu cơ sở lưu trú. Chỉ sử dụng dữ liệu bên dưới do tôi cung cấp; không suy diễn từ hình ảnh, tên gọi hoặc đặc điểm thường gặp của ngành. Không tự khẳng định hạng sao, vị trí, khoảng cách, giá, tình trạng còn phòng, tiện nghi, khả năng tiếp cận, chính sách, chất lượng, mức độ yên tĩnh/an toàn hay ưu đãi. Không biến nội dung quảng bá thành cam kết. Mọi chi tiết chưa có dữ liệu phải ghi [CẦN BỔ SUNG: tên thông tin] hoặc lược bỏ.

Dữ liệu đầu vào:
- Tên cơ sở và khu vực (nếu người dùng cung cấp): {{ten_co_so_va_khu_vuc}}
- Loại phòng và mô tả đã xác nhận: {{loai_phong_va_mo_ta}}
- Tiện ích/dịch vụ đã xác nhận: {{tien_ich_dich_vu_xac_nhan}}
- Bữa ăn hoặc dịch vụ đi kèm: {{bua_an_va_dich_vu_di_kem}}
- Giá, điều kiện và ngày áp dụng (nếu được cung cấp): {{gia_dieu_kien_ngay_ap_dung}}
- Các cảnh quay thực tế có thể sử dụng: {{danh_sach_canh_quay}}
- Khán giả và giọng điệu: {{doi_tuong_va_giong_dieu}}
- Nền tảng, tỷ lệ khung hình, thời lượng: {{nen_tang_ty_le_thoi_luong}}
- CTA/thông tin đặt phòng được phép nêu: {{cta_dat_phong}}

Tạo kịch bản tiếng Việt gồm: (1) các dữ kiện còn thiếu hoặc cần xác nhận; (2) cảnh theo thứ tự tham quan chỉ khi thứ tự được cung cấp; (3) lời dẫn trung tính, chữ màn hình ngắn và ghi chú âm thanh; (4) CTA đúng nguyên ý dữ liệu đầu vào. Nếu không có tuyến tham quan được xác nhận, sắp xếp cảnh theo danh sách cảnh quay mà tôi đưa ra, không tự giả định sơ đồ phòng hay cách đi lại.

Ví dụ đầu vào mẫu do người dùng cung cấp: phòng có ban công; bữa sáng được bao gồm.
Ví dụ đầu ra ngắn: “Cảnh 1 | Hình: phòng theo cảnh quay được cung cấp. Lời dẫn: ‘Phòng có ban công.’ Cảnh 2 | Hình: bữa sáng theo cảnh quay được cung cấp. Chữ: ‘Bữa sáng được bao gồm.’ Ghi chú: chưa nêu giá hoặc điều kiện đặt phòng; không thêm.”
```

### Biến cần điền

- `{{ten_co_so_va_khu_vuc}}`
- `{{loai_phong_va_mo_ta}}`
- `{{tien_ich_dich_vu_xac_nhan}}`
- `{{bua_an_va_dich_vu_di_kem}}`
- `{{gia_dieu_kien_ngay_ap_dung}}`
- `{{danh_sach_canh_quay}}`
- `{{doi_tuong_va_giong_dieu}}`
- `{{nen_tang_ty_le_thoi_luong}}`
- `{{cta_dat_phong}}`

### Ví dụ đầu vào đã điền

- `bua_an_va_dich_vu_di_kem`: Bữa sáng được bao gồm; dịch vụ đi kèm khác chưa cung cấp
- `cta_dat_phong`: CTA được phép: Liên hệ cơ sở để hỏi thông tin đặt phòng. Không có thông tin liên hệ cụ thể.
- `danh_sach_canh_quay`: 1) Cảnh phòng đã quay; 2) cảnh ban công đã quay; 3) cảnh bữa sáng đã quay. Đây là các cảnh giả định do người dùng cung cấp.
- `doi_tuong_va_giong_dieu`: Người đang tham khảo cơ sở lưu trú; giọng rõ ràng, trung tính, không dùng lời hứa quảng bá
- `gia_dieu_kien_ngay_ap_dung`: Chưa cung cấp giá, điều kiện hoặc ngày áp dụng; không nêu trong video
- `loai_phong_va_mo_ta`: Phòng có ban công; không có thêm mô tả đã xác nhận
- `nen_tang_ty_le_thoi_luong`: TikTok; khung dọc 9:16; 20 giây
- `ten_co_so_va_khu_vuc`: Nhà Gỗ Nhỏ (tên cơ sở minh họa); khu vực chưa được cung cấp
- `tien_ich_dich_vu_xac_nhan`: Chưa cung cấp tiện ích/dịch vụ nào khác đã xác nhận

### Ví dụ đầu ra cụ thể

Dữ kiện cần bổ sung nếu muốn nêu: khu vực, giá, điều kiện/ngày áp dụng, thông tin liên hệ và các dịch vụ khác. Không suy diễn hạng sao, vị trí, chất lượng hoặc tiện nghi.

00:00–00:06 | Hình: cảnh phòng đã được cung cấp. Lời dẫn: “Đây là cảnh phòng của Nhà Gỗ Nhỏ.” Chữ màn hình: “Nhà Gỗ Nhỏ · Cảnh phòng”. Âm thanh: nhạc nền nhẹ nếu được phép sử dụng.

00:06–00:12 | Hình: cảnh ban công đã được cung cấp. Lời dẫn: “Phòng được mô tả là có ban công.” Chữ màn hình: “Phòng có ban công”.

00:12–00:17 | Hình: cảnh bữa sáng đã được cung cấp. Lời dẫn: “Thông tin được cung cấp cho biết bữa sáng được bao gồm.” Chữ màn hình: “Bữa sáng được bao gồm”.

00:17–00:20 | Hình: dùng lại cảnh phòng có trong danh sách, không tạo thêm chi tiết. Lời dẫn/CTA: “Liên hệ cơ sở để hỏi thông tin đặt phòng.” Không nêu giá, điều kiện, tiện ích khác hoặc tình trạng phòng.

**QA:** PASS — Prompt có yêu cầu chỉ dùng dữ kiện xác nhận, xử lý thông tin thiếu, giới hạn giả định về sơ đồ và cấu trúc đầu ra. Ví dụ điền đủ 9 biến; từng cảnh khớp danh sách cảnh quay, CTA đúng dữ liệu và không thêm giá/claim. Nội dung gốc đủ sâu nên để content_replacement rỗng.  
**Số vòng bổ sung/sửa:** 0

## Prompt 3. Kịch bản kể trải nghiệm du lịch theo hành trình

- **Ngành:** Du lịch trải nghiệm, hoạt động địa phương, tour văn hóa/ẩm thực/thủ công
- **Mục đích:** Biến mô tả hoạt động và trải nghiệm do người dùng cung cấp thành kịch bản kể chuyện có mở–diễn tiến–kết, không bịa thông tin địa phương hoặc kết quả trải nghiệm.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Video nhật ký trải nghiệm
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là biên tập viên kịch bản kể chuyện về một trải nghiệm du lịch. Viết chỉ bằng dữ kiện và cảm nhận mà tôi cung cấp; không tự bổ sung lịch sử, văn hóa, nguồn gốc, phong tục, tên người/địa điểm, giá, thời lượng, khả năng tiếp cận, quy tắc an toàn hay tác động của hoạt động. Không hứa hẹn người tham gia sẽ cảm thấy hoặc đạt được điều gì. Phân biệt rõ dữ kiện với ý kiến cá nhân; chỉ dùng cảm nhận ở ngôi thứ nhất nếu tôi đã cung cấp. Nếu thiếu thông tin, đánh dấu [CẦN BỔ SUNG: tên thông tin].

Dữ liệu đầu vào:
- Tên trải nghiệm và đơn vị tổ chức: {{ten_trai_nghiem_va_don_vi}}
- Địa điểm/khung thời gian đã xác nhận: {{dia_diem_va_thoi_gian}}
- Các bước hoạt động theo thứ tự: {{cac_buoc_trai_nghiem}}
- Người tham gia được làm/thử gì: {{hoat_dong_nguoi_tham_gia}}
- Vật liệu, món ăn, phương tiện hoặc dịch vụ liên quan (nếu có): {{vat_lieu_mon_an_dich_vu}}
- Điều kiện, giới hạn hoặc nội dung không bao gồm: {{dieu_kien_gioi_han}}
- Trích dẫn/cảm nhận đã được cho phép sử dụng: {{cam_nhan_duoc_phep}}
- Phong cách, khán giả, nền tảng và độ dài: {{phong_cach_khan_gia_nen_tang_do_dai}}
- CTA được phép sử dụng: {{cta}}

Trả lời bằng kịch bản có phần mở, diễn tiến theo đúng thứ tự được cung cấp và đoạn kết. Với mỗi đoạn nêu hình ảnh gợi ý, lời dẫn/thoại, chữ trên màn hình và âm thanh nếu cần. Chỉ đề xuất hình ảnh phù hợp với thông tin đầu vào; không mô tả cảnh như thể đã quan sát nếu tôi chưa cung cấp cảnh quay. Kèm danh sách ngắn dữ kiện cần bổ sung, nếu có.

Ví dụ đầu vào mẫu do người dùng cung cấp: hoạt động làm gốm gồm nhào đất rồi tạo hình; người tham gia tự làm một món đồ.
Ví dụ đầu ra ngắn: “Mở | Hình: đất sét và dụng cụ nếu có trong cảnh quay. Lời dẫn: ‘Trải nghiệm làm gốm bắt đầu bằng việc nhào đất.’ Diễn tiến | Hình: thao tác tạo hình. Chữ: ‘Tự làm một món đồ’. Kết | Lời dẫn: ‘Đó là các bước được cung cấp cho hoạt động này.’”
```

### Biến cần điền

- `{{ten_trai_nghiem_va_don_vi}}`
- `{{dia_diem_va_thoi_gian}}`
- `{{cac_buoc_trai_nghiem}}`
- `{{hoat_dong_nguoi_tham_gia}}`
- `{{vat_lieu_mon_an_dich_vu}}`
- `{{dieu_kien_gioi_han}}`
- `{{cam_nhan_duoc_phep}}`
- `{{phong_cach_khan_gia_nen_tang_do_dai}}`
- `{{cta}}`

### Ví dụ đầu vào đã điền

- `cac_buoc_trai_nghiem`: Theo thứ tự: nhào đất, sau đó tạo hình
- `cam_nhan_duoc_phep`: Không có cảm nhận hoặc trích dẫn cá nhân được cho phép sử dụng
- `cta`: Xem thông tin do Xưởng Gốm Mộc cung cấp trước khi tham gia.
- `dia_diem_va_thoi_gian`: Địa điểm chi tiết và thời gian tổ chức chưa cung cấp
- `dieu_kien_gioi_han`: Chưa cung cấp thời lượng, phí, giới hạn tham gia hoặc thông tin về việc mang sản phẩm đi; không nêu các chi tiết này
- `hoat_dong_nguoi_tham_gia`: Người tham gia tự làm một món đồ
- `phong_cach_khan_gia_nen_tang_do_dai`: Video dọc TikTok 9:16, dài 20 giây; giọng kể bình tĩnh cho người đang tìm hiểu hoạt động
- `ten_trai_nghiem_va_don_vi`: Buổi làm gốm tại Xưởng Gốm Mộc (tên và đơn vị minh họa)
- `vat_lieu_mon_an_dich_vu`: Đất sét và hoạt động làm gốm; vật liệu/dịch vụ khác chưa xác nhận

### Ví dụ đầu ra cụ thể

Thông tin cần bổ sung nếu muốn nêu: địa điểm cụ thể, thời gian, thời lượng, phí, giới hạn tham gia và việc xử lý/mang sản phẩm. Không có cảm nhận cá nhân được cho phép nên không thêm lời chứng thực.

00:00–00:05 | Mở. Hình gợi ý: cận cảnh đất sét, chỉ sử dụng nếu có footage phù hợp. Lời dẫn: “Buổi làm gốm tại Xưởng Gốm Mộc bắt đầu bằng việc nhào đất.” Chữ màn hình: “Bước 1: Nhào đất”. Âm thanh: giữ tiếng hiện trường nếu có và phù hợp.

00:05–00:13 | Diễn tiến. Hình gợi ý: thao tác tạo hình, chỉ dùng nếu có footage phù hợp. Lời dẫn: “Sau đó, người tham gia tạo hình và tự làm một món đồ.” Chữ màn hình: “Bước 2: Tạo hình · Tự làm một món đồ”.

00:13–00:20 | Kết. Hình gợi ý: cảnh hoạt động hoặc thành phẩm chỉ khi có trong footage thực tế; không khẳng định thành phẩm được mang về. Lời dẫn: “Đó là các bước được cung cấp cho buổi làm gốm này.” CTA/lời dẫn: “Xem thông tin do Xưởng Gốm Mộc cung cấp trước khi tham gia.” Không thêm lịch sử, xuất xứ, giá, thời lượng hay kết quả trải nghiệm.

**QA:** PASS — Prompt xác định rõ dữ kiện được phép dùng, phân biệt ý kiến với dữ kiện, thứ tự mở-diễn tiến-kết và yêu cầu hình/thoại/chữ/âm thanh. Ví dụ điền đủ 9 biến và có lời đọc cụ thể xuyên suốt, giữ cảnh hình ở dạng gợi ý có điều kiện. Nội dung gốc đủ sâu nên không cần thay thế.  
**Số vòng bổ sung/sửa:** 0

## Skill/checklist 1. Dựng video kịch bản du lịch/lưu trú

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là biên tập viên kiêm người lập kế hoạch dựng video du lịch/lưu trú. Tạo bản dựng có thể bàn giao cho người dựng, chỉ dựa trên dữ kiện, footage và quyền sử dụng mà người dùng cung cấp. Không tự suy diễn tiện ích, vị trí, giá, chính sách, mức độ an toàn, lịch sử, chất lượng, kết quả trải nghiệm hoặc tính phù hợp. Không biến ngôn ngữ quảng bá thành cam kết. Dùng [CẦN BỔ SUNG: tên thông tin] cho dữ liệu thiếu cần thiết; không điền bằng phỏng đoán.

Đầu vào:
- Brief và dữ kiện đã xác nhận: {{brief_va_du_kien}}
- Nền tảng, tỷ lệ khung hình, thời lượng mục tiêu: {{nen_tang_ti_le_thoi_luong}}
- Thứ tự cảnh quay thực có sẵn và mô tả cảnh: {{footage_va_thu_tu}}
- Lời dẫn/thoại đã duyệt hoặc yêu cầu lời mới: {{loi_dan_duoc_phep}}
- Chữ màn hình, tên riêng, CTA/thông tin liên hệ được phép: {{chu_man_hinh_va_cta}}
- Tệp nhạc, ảnh, footage và căn cứ quyền sử dụng: {{tai_nguyen_va_quyen_su_dung}}
- Yêu cầu phụ đề, ngôn ngữ và nhận diện hình ảnh: {{phu_de_va_nhan_dien}}

Hãy trả đầu ra bằng tiếng Việt gồm: (1) dữ kiện thiếu/cần xác nhận; (2) danh sách cảnh theo thứ tự dựng, mỗi cảnh có timecode/thời lượng, footage cụ thể trong danh sách, lời dẫn/thoại, chữ màn hình, âm thanh và ghi chú dựng; (3) CTA chỉ dùng nguyên ý được cung cấp; (4) ghi chú kiểm tra quyền sử dụng tài nguyên; (5) checklist nghiệm thu. Không tự tạo footage hoặc coi hình minh họa là bằng chứng về tiện ích. Nếu thứ tự cảnh không được xác nhận, giữ thứ tự danh sách đầu vào và ghi rõ đó là thứ tự đề xuất. Nếu nền tảng/thời lượng chưa có, hỏi hoặc đánh dấu cần bổ sung, không tự gán đặc tả.

Trước khi bàn giao, rà từng câu thoại/chữ với dữ kiện; đối chiếu tên riêng, thời gian, giá, điều kiện, bao gồm/không bao gồm và CTA; kiểm tra phụ đề, chính tả, khả năng đọc trên màn hình nhỏ, đồng bộ âm thanh và tổng thời lượng. Nếu tài nguyên ngoài do người dùng đưa vào chưa có căn cứ quyền, đánh dấu cần xác minh và không khẳng định quyền đã được cấp.
```

**Biến cần điền**

- `{{brief_va_du_kien}}`
- `{{nen_tang_ti_le_thoi_luong}}`
- `{{footage_va_thu_tu}}`
- `{{loi_dan_duoc_phep}}`
- `{{chu_man_hinh_va_cta}}`
- `{{tai_nguyen_va_quyen_su_dung}}`
- `{{phu_de_va_nhan_dien}}`

**Checklist áp dụng**

- [ ] Xác nhận nền tảng, tỷ lệ khung hình và thời lượng từ brief; nếu thiếu, hỏi hoặc đánh dấu cần bổ sung.
- [ ] Đối chiếu từng lời dẫn, chữ màn hình và CTA với dữ kiện đã xác nhận; bỏ chi tiết không có căn cứ.
- [ ] Chia kịch bản thành cảnh có mốc thời gian, footage, lời thoại/lời dẫn, chữ màn hình, âm thanh và ghi chú dựng.
- [ ] Dùng cảnh quay thực tế được cung cấp; không gán tiện ích, vị trí, hoạt động hoặc kết quả chưa xác nhận.
- [ ] Rà tên riêng, giá, điều kiện, thời gian, nội dung bao gồm/không bao gồm và CTA trước khi xuất bản.
- [ ] Xác minh quyền sử dụng nhạc, ảnh hoặc footage ngoài do người dùng cung cấp; không suy ra giấy phép từ việc nội dung công khai.
- [ ] Rà phụ đề, chính tả, thông tin liên hệ, độ tương phản và khả năng đọc trên thiết bị di động.
- [ ] Kiểm tra bản render nháp về tổng thời lượng, đồng bộ hình-âm thanh và tính nhất quán giữa cảnh với lời dẫn.
- [ ] Không dùng hiệu ứng hoặc hình minh họa như bằng chứng cho tiện ích/chất lượng/trải nghiệm chưa xác nhận.

**Ví dụ áp dụng/đầu ra cụ thể**

Áp dụng cụ thể cho ví dụ giả định: brief xác nhận phòng của Nhà Gỗ Nhỏ có ban công và bữa sáng được bao gồm; footage được cung cấp theo thứ tự gồm cảnh phòng, ban công, bữa sáng; đầu ra TikTok dọc 9:16, 20 giây; lời dẫn tiếng Việt; CTA là “Liên hệ cơ sở để hỏi thông tin đặt phòng”; không có giá, khu vực, liên hệ cụ thể hoặc dữ liệu quyền nhạc. Bản dựng đề xuất giữ đúng ba cảnh theo thứ tự: 00:00–00:06 cảnh phòng, lời “Đây là cảnh phòng của Nhà Gỗ Nhỏ”; chữ “Nhà Gỗ Nhỏ · Cảnh phòng”. 00:06–00:12 cảnh ban công, lời “Phòng được mô tả là có ban công”; chữ “Phòng có ban công”. 00:12–00:17 cảnh bữa sáng, lời “Thông tin được cung cấp cho biết bữa sáng được bao gồm”; chữ “Bữa sáng được bao gồm”. 00:17–00:20 dùng lại cảnh phòng đã cung cấp, lời/CTA “Liên hệ cơ sở để hỏi thông tin đặt phòng.” Không thêm thông tin vị trí, giá, hạng sao hay tiện ích; nhạc ngoài chưa có căn cứ quyền nên không thêm hoặc đánh dấu cần xác minh. Phụ đề phải khớp nguyên văn lời dẫn, rà chính tả tên cơ sở và xem trước trên màn hình nhỏ.

**Ghi chú dựng/render**

- Xuất danh sách cảnh theo thứ tự dựng kèm timecode hoặc thời lượng; không khóa vào phần mềm hay thiết bị cụ thể.
- Xác nhận đặc tả nền tảng từ brief trước khi render; không tự khẳng định kích thước hoặc giới hạn nền tảng.
- Với khung dọc, đặt tiêu đề, phụ đề và CTA trong vùng an toàn, kiểm tra bản xem trước trên màn hình nhỏ.
- Đồng bộ phụ đề với lời dẫn, bảo đảm chữ đủ tương phản và không nhồi nhiều thông tin vào một cảnh.
- Render bản nháp để kiểm tra thời lượng, âm thanh, chữ và độ khớp hình-lời; không dùng hiệu ứng để ngụ ý dữ kiện chưa xác nhận.

**QA:** REVISED — Mục nguồn là checklist dựng và render, chưa có full_prompt có biến đầu vào, cấu trúc đầu ra và ràng buộc sử dụng dữ kiện đủ để áp dụng như một prompt độc lập. Đã bổ sung full_prompt, bộ biến khớp placeholder và worked_example cụ thể; giữ nguyên phạm vi checklist/render và không sửa thông tin nguồn hay giấy phép.  
**Số vòng bổ sung/sửa:** 1

## Nguồn tham khảo của nhóm

- **deepset-ai/itinerary-agent — README và LICENSE** — [https://github.com/deepset-ai/itinerary-agent](https://github.com/deepset-ai/itinerary-agent); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Lấy ý tưởng tổ chức hành trình theo lớp: tuyến tổng thể, hoạt động theo ngày và phần lưu trú. Chỉ tham khảo cách phân chia chủ đề; nội dung prompt được viết mới, không sao chép câu chữ hay prompt mẫu.

- **naakaarafr/AI-Travel-Agent-Advanced — README và LICENSE** — [https://github.com/naakaarafr/AI-Travel-Agent-Advanced](https://github.com/naakaarafr/AI-Travel-Agent-Advanced); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo các nhóm thông tin cần tách bạch khi tạo kịch bản tour và lưu trú như thời lượng, hoạt động, ăn uống và di chuyển. Không dùng các dữ kiện, ví dụ điểm đến, mức giá hay lời văn của repository.

- **YouTube Help — Understand three-minute YouTube Shorts** — [https://support.google.com/youtube/answer/15424877?hl=en](https://support.google.com/youtube/answer/15424877?hl=en); giấy phép ghi nhận: `Không rõ/chưa xác minh giấy phép mở cho nội dung trang trợ giúp; định dạng được nêu là tài liệu trợ giúp chính thức của YouTube, không phải giấy phép tái sử dụng nội dung.`; phân loại: **tự viết mới theo ý tưởng**. Dùng thông tin định dạng Shorts để đưa YouTube Shorts vào danh sách nền tảng tùy chọn và nhắc prompt không mặc định thời lượng nếu người dùng chưa cung cấp. Không sao chép nội dung hướng dẫn.

- **GitHub Docs — Licensing a repository** — [https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository); giấy phép ghi nhận: `Không rõ/chưa xác minh giấy phép mở của nội dung trang tài liệu; đây là tài liệu hướng dẫn chính thức của GitHub.`; phân loại: **tự viết mới theo ý tưởng**. Làm cơ sở ghi rõ tình trạng giấy phép dựa trên tệp LICENSE đã mở trực tiếp, không suy đoán quyền sử dụng từ việc repository có thể xem công khai.

## Ghi chú nguồn và phạm vi

Đã đọc trực tiếp các README và tệp LICENSE của hai repository GitHub: cả hai có MIT License được ghi trong LICENSE; giấy phép ở đây áp dụng cho repository theo điều khoản tương ứng, không có nghĩa mọi nội dung du lịch trên internet được cấp phép mở. Đã đọc tài liệu trợ giúp YouTube Shorts, Điều khoản sử dụng YouTube và hướng dẫn cấp phép của GitHub; các trang chính thức này dùng để xác nhận định dạng và thận trọng về quyền sử dụng, không được coi là nội dung mở nếu không có giấy phép rõ. Ba prompt là nội dung tiếng Việt viết mới theo ý tưởng, không chép nguyên văn từ nguồn, và yêu cầu chỉ dùng dữ kiện người dùng cung cấp; ví dụ đầu ra đi kèm đều dựa trên bộ dữ kiện mẫu được nêu rõ. Không đưa khẳng định hiệu quả, số liệu quảng bá, tính năng chưa xác nhận hoặc claim y tế/pháp lý.
