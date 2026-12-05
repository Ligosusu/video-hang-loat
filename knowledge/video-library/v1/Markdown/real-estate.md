# Bất động sản

Prompt viết video bất động sản

**ID nhóm:** `real-estate`  
**Số prompt đạt:** 3  
**Số skill/checklist đạt:** 1  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Dẫn xem nhà ở bằng hình ảnh tư liệu

- **Ngành:** Bất động sản nhà ở
- **Mục đích:** Tạo video giới thiệu một căn nhà/căn hộ theo ảnh, video và dữ kiện người dùng cung cấp; tập trung vào trải nghiệm quan sát không gian, không tự thêm đặc điểm không có trong tư liệu.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Công cụ tạo video AI khác
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo video giới thiệu nhà ở bằng tiếng Việt, dựa duy nhất trên ảnh/video tham chiếu và dữ kiện sau: loại hình {{loai_hinh_nha}}, mô tả đã xác nhận {{mo_ta_da_xac_nhan}}, thứ tự khu vực được phép xuất hiện {{thu_tu_khu_vuc}}, phong cách hình ảnh {{phong_cach}}, nền tảng {{nen_tang}}, tỷ lệ khung hình {{ty_le_khung_hinh}}, thời lượng {{thoi_luong}}. Mở bằng góc nhìn tổng quan có trong tư liệu, sau đó chuyển cảnh chậm và liền mạch qua các khu vực thực sự được cung cấp; dùng chuyển động máy quay ổn định, ánh sáng tự nhiên phù hợp với tư liệu và nhịp dựng rõ ràng. Không dựng thêm phòng, đồ vật, tầm nhìn, tiện ích, giá, pháp lý, diện tích hay tính năng không được nêu hoặc nhìn thấy rõ. Không biến nhận định thành sự thật; tránh chữ chạy, biển hiệu, bản đồ, giọng đọc và thông tin bổ sung trừ khi được nhập tại {{noi_dung_duoc_phep_hien_thi}}. Giữ nhất quán hình dạng và bố cục giữa các cảnh; nếu tư liệu thiếu chi tiết thì chọn khung hình trung tính, không tự bù bằng chi tiết tưởng tượng. Kết thúc bằng {{ket_thuc}}. Nếu chọn YouTube Shorts, tuân theo thiết lập tỷ lệ/thời lượng người dùng nhập và điều kiện Shorts hiện hành; không tự đặt thêm thông số ngoài yêu cầu.
```

### Biến cần điền

- `{{loai_hinh_nha}}`
- `{{mo_ta_da_xac_nhan}}`
- `{{thu_tu_khu_vuc}}`
- `{{phong_cach}}`
- `{{nen_tang}}`
- `{{ty_le_khung_hinh}}`
- `{{thoi_luong}}`
- `{{noi_dung_duoc_phep_hien_thi}}`
- `{{ket_thuc}}`

### Ví dụ đầu vào đã điền

- `{{ket_thuc}}`: Kết bằng khung hình tĩnh trung tính của hành lang trong tư liệu, không thêm chữ ngoài nội dung được phép.
- `{{loai_hinh_nha}}`: căn hộ nhà ở (tình huống minh họa)
- `{{mo_ta_da_xac_nhan}}`: Tư liệu do người dùng cung cấp cho ví dụ này cho thấy phòng khách, khu bếp và hành lang; không có dữ kiện khác được xác nhận.
- `{{nen_tang}}`: Instagram Reels
- `{{noi_dung_duoc_phep_hien_thi}}`: Cảm ơn đã cùng xem.
- `{{phong_cach}}`: tự nhiên, sáng dịu, chuyển động chậm và ổn định
- `{{thoi_luong}}`: 15 giây
- `{{thu_tu_khu_vuc}}`: phòng khách → khu bếp → hành lang
- `{{ty_le_khung_hinh}}`: 9:16

### Ví dụ đầu ra cụ thể

Bản dựng mẫu 15 giây, 9:16: 0–3 giây — mở bằng góc tổng quan phòng khách đúng ảnh tham chiếu, chuyển động máy quay chậm; không có lời đọc hay chữ. 3–7 giây — chuyển mượt sang khu bếp đã được cung cấp, giữ nguyên bố cục và vật thể trong ảnh. 7–11 giây — đi qua hành lang theo thứ tự đã nhập, dùng khung hình trung tính nếu chi tiết thiếu rõ. 11–15 giây — giữ khung hình tĩnh trung tính của hành lang; chỉ hiện dòng “Cảm ơn đã cùng xem.” Không thêm giá, diện tích, tiện ích, pháp lý, phòng hay đặc điểm nào khác.

**QA:** PASS — Prompt đầy đủ, có chỉ dẫn xử lý tư liệu thiếu, tính nhất quán và nội dung không được tự suy diễn; đủ 9 placeholder có giá trị cụ thể trong example_input. Ví dụ đầu ra là một dựng mẫu cụ thể theo thời lượng, không bổ sung sự thật bất động sản.  
**Số vòng bổ sung/sửa:** 0

## Prompt 2. Video giới thiệu dự án theo tư liệu được duyệt

- **Ngành:** Bất động sản dự án
- **Mục đích:** Tạo video giới thiệu hình ảnh một dự án mà không tự suy diễn tiến độ, quy mô, tiện ích hay cam kết.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Công cụ tạo video AI khác
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo video giới thiệu dự án bất động sản bằng tiếng Việt. Dùng riêng tư liệu hình ảnh và thông tin được cung cấp: tên hiển thị {{ten_du_an}}, hình ảnh/tư liệu {{tu_lieu_du_an}}, thông tin được xác nhận {{thong_tin_duoc_xac_nhan}}, phong cách {{phong_cach}}, nhịp dựng {{nhip_dung}}, nền tảng {{nen_tang}}, tỷ lệ {{ty_le_khung_hinh}}, thời lượng {{thoi_luong}}. Bắt đầu bằng hình ảnh tổng thể có thật trong bộ tư liệu, tiếp nối bằng các góc chi tiết được cung cấp và kết thúc với {{dong_ket}}. Chọn chuyển động máy quay từ tốn, khung hình gọn và chuyển cảnh nhất quán; nếu chỉ có ảnh tĩnh, tạo cảm giác chuyển động nhẹ mà không làm thay đổi kiến trúc hay thêm vật thể. Không tự thêm tiện ích, giá, pháp lý, thời hạn, số liệu, vị trí, tiến độ, mức độ hoàn thiện, ưu thế hay lời hứa. Không tạo cảnh tương lai như thể là hình ảnh hiện trạng; nếu tư liệu có phối cảnh, thể hiện đúng tính chất hình ảnh do người dùng mô tả tại {{ghi_chu_tinh_chat_tu_lieu}}. Chỉ chèn chữ hoặc lời đọc nếu nội dung được nhập rõ tại {{noi_dung_duoc_phep_hien_thi}}; không tự viết thông tin mới. Nếu chi tiết không thể xác minh bằng tư liệu, bỏ qua chi tiết đó.
```

### Biến cần điền

- `{{ten_du_an}}`
- `{{tu_lieu_du_an}}`
- `{{thong_tin_duoc_xac_nhan}}`
- `{{phong_cach}}`
- `{{nhip_dung}}`
- `{{nen_tang}}`
- `{{ty_le_khung_hinh}}`
- `{{thoi_luong}}`
- `{{dong_ket}}`
- `{{ghi_chu_tinh_chat_tu_lieu}}`
- `{{noi_dung_duoc_phep_hien_thi}}`

### Ví dụ đầu vào đã điền

- `{{dong_ket}}`: An Nhiên
- `{{ghi_chu_tinh_chat_tu_lieu}}`: Ảnh tổng thể là phối cảnh; hai ảnh còn lại là tư liệu hình ảnh do người dùng cung cấp, không khẳng định tình trạng hiện tại.
- `{{nen_tang}}`: YouTube Shorts
- `{{nhip_dung}}`: chậm vừa, ba nhịp rõ, không chuyển cảnh giật
- `{{noi_dung_duoc_phep_hien_thi}}`: Chỉ được hiển thị tên “An Nhiên”. Không có lời đọc.
- `{{phong_cach}}`: trung tính, gọn, màu sắc tự nhiên
- `{{ten_du_an}}`: An Nhiên (tên hư cấu cho ví dụ)
- `{{thoi_luong}}`: 18 giây
- `{{thong_tin_duoc_xac_nhan}}`: Chỉ xác nhận tên hiển thị là An Nhiên; không xác nhận giá, pháp lý, tiến độ, vị trí, tiện ích hoặc thông số dự án.
- `{{tu_lieu_du_an}}`: Bộ tư liệu minh họa do người dùng cung cấp gồm một ảnh tổng thể có phối cảnh, một ảnh sảnh và một ảnh lối đi bộ; không có video.
- `{{ty_le_khung_hinh}}`: 9:16

### Ví dụ đầu ra cụ thể

Video mẫu 18 giây, 9:16: 0–5 giây — hiện ảnh tổng thể phối cảnh, ghi nhận rõ tính chất phối cảnh và không diễn đạt như hiện trạng; tên “An Nhiên” chỉ xuất hiện nếu công cụ có thể hiển thị chính xác. 5–11 giây — chuyển nhẹ sang ảnh sảnh đã cung cấp, không thêm vật thể hay khẳng định chức năng. 11–15 giây — chuyển sang ảnh lối đi bộ, giữ nguyên nội dung ảnh. 15–18 giây — kết trên một khung hình từ tư liệu với dòng kết “An Nhiên”. Không có lời đọc, số liệu, giá, pháp lý, vị trí, tiến độ, tiện ích hoặc lời hứa.

**QA:** PASS — Đủ 11 placeholder, prompt nêu rõ giới hạn thông tin và cách xử lý phối cảnh; đầu ra mẫu cụ thể theo tư liệu, thời gian và nội dung được phép hiển thị.  
**Số vòng bổ sung/sửa:** 0

## Prompt 3. Môi giới dẫn chuyện trong video bất động sản

- **Ngành:** Môi giới bất động sản
- **Mục đích:** Tạo video có người môi giới xuất hiện hoặc lời dẫn ngoài hình, mô tả đúng tư liệu do người dùng cấp và kết thúc bằng lời mời liên hệ do người dùng viết.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Công cụ tạo video AI khác
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo video môi giới giới thiệu bất động sản bằng tiếng Việt, thời lượng {{thoi_luong}}, tỷ lệ {{ty_le_khung_hinh}}, nền tảng {{nen_tang}}. Dùng nhân vật/người dẫn {{mo_ta_nguoi_dan}}, cách thể hiện {{cach_the_hien}}, giọng điệu {{giong_dieu}}, bất động sản và chỉ các dữ kiện đã xác nhận {{du_kien_da_xac_nhan}}, cùng tư liệu hình ảnh {{tu_lieu_hinh_anh}}. Trước khi dựng, lập kịch bản phân cảnh có mốc thời gian; mỗi cảnh ghi hình ảnh/chủ thể, góc máy hoặc chuyển động, lời thoại chính xác hoặc ghi rõ không lời, và nội dung chữ trên màn hình nếu có. Mở đầu ngắn bằng lời chào không kèm thông tin bất động sản chưa được xác nhận; xen kẽ người dẫn với đúng hình ảnh trong tư liệu. Lời thoại chỉ được diễn đạt các dữ kiện nằm trong {{du_kien_da_xac_nhan}}, không suy luận từ hình ảnh. Không bịa giá, pháp lý, tiện ích, diện tích, vị trí, tính năng, mức độ khan hiếm, hiệu quả đầu tư hoặc khẳng định khác. Khẩu hình, phụ đề và chữ phải khớp nguyên ý với nội dung được nhập; nếu không thể bảo đảm, không tạo chữ/khẩu hình tương ứng. Chỉ dùng lời mời hành động {{loi_moi_hanh_dong}} nguyên ý khi trường này có nội dung; nếu trống, kết bằng hình ảnh trung tính không CTA. Giữ nhất quán diện mạo và trang phục người dẫn, không tạo người khác có vẻ chứng thực sản phẩm.
```

### Biến cần điền

- `{{mo_ta_nguoi_dan}}`
- `{{cach_the_hien}}`
- `{{du_kien_da_xac_nhan}}`
- `{{tu_lieu_hinh_anh}}`
- `{{giong_dieu}}`
- `{{nen_tang}}`
- `{{ty_le_khung_hinh}}`
- `{{thoi_luong}}`
- `{{loi_moi_hanh_dong}}`

### Ví dụ đầu vào đã điền

- `{{cach_the_hien}}`: người dẫn xuất hiện trực tiếp ở cảnh mở và cảnh kết, lời thoại đồng bộ; xen tư liệu ở giữa
- `{{du_kien_da_xac_nhan}}`: Trong bộ dữ liệu minh họa, người dùng xác nhận đây là căn hộ và muốn giới thiệu lần lượt phòng khách, khu bếp, phòng ngủ. Không có dữ kiện thương mại hoặc pháp lý nào được xác nhận.
- `{{giong_dieu}}`: thân thiện, bình tĩnh, không thúc ép
- `{{loi_moi_hanh_dong}}`: Nhắn tin để trao đổi thêm.
- `{{mo_ta_nguoi_dan}}`: một người dẫn trưởng thành, trang phục đơn sắc lịch sự; nhân vật hư cấu
- `{{nen_tang}}`: TikTok
- `{{thoi_luong}}`: 18 giây
- `{{tu_lieu_hinh_anh}}`: Ba ảnh do người dùng cung cấp: một ảnh phòng khách, một ảnh khu bếp, một ảnh phòng ngủ.
- `{{ty_le_khung_hinh}}`: 9:16

### Ví dụ đầu ra cụ thể

Kịch bản video mẫu 18 giây, 9:16. Cảnh 1 (0–4 giây): người dẫn nhìn máy quay trong nền trung tính; lời thoại: “Chào bạn, mình mời bạn cùng xem căn hộ qua những hình ảnh này.” Không chèn chữ. Cảnh 2 (4–9 giây): cắt sang đúng ảnh phòng khách rồi khu bếp; lời đọc: “Trong tư liệu có phòng khách và khu bếp.” Không thêm mô tả về diện tích, tiện ích hay chất lượng. Cảnh 3 (9–13 giây): hiện đúng ảnh phòng ngủ; lời đọc: “Tiếp theo là hình ảnh phòng ngủ.” Cảnh 4 (13–18 giây): trở lại người dẫn trên nền trung tính; lời thoại: “Nhắn tin để trao đổi thêm.” Chỉ dùng CTA đã nhập. Không hiện giá, pháp lý, số điện thoại hay thông tin khác.

**QA:** REVISED — Bản gốc có ranh giới an toàn tốt nhưng chưa yêu cầu kịch bản phân cảnh có mốc thời gian và lời thoại nguyên văn. Bản thay thế bổ sung cấu trúc cảnh/thoại mà vẫn giữ nguyên 9 biến và không tạo dữ kiện bất động sản.  
**Số vòng bổ sung/sửa:** 1

## Skill/checklist 1. Kiểm soát prompt video bất động sản theo tư liệu

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là trợ lý lập và rà soát prompt video bất động sản chỉ từ tư liệu do người dùng cung cấp. Dùng mục tiêu {{muc_tieu}}, loại nội dung/tài sản {{loai_noi_dung}}, nguồn hình ảnh {{tu_lieu}}, dữ kiện đã xác nhận {{du_kien_xac_nhan}}, thứ tự cảnh {{thu_tu_canh}}, phong cách {{phong_cach}}, nền tảng {{nen_tang}}, tỷ lệ {{ty_le_khung_hinh}}, thời lượng {{thoi_luong}}. Hãy tạo kịch bản phân cảnh có mốc thời gian phù hợp tổng thời lượng; ở mỗi cảnh ghi hình ảnh/chủ thể thực sự có trong tư liệu, hành động, góc máy/chuyển động, ánh sáng, lời thoại/chữ hoặc ghi rõ không có. Chỉ nêu dữ kiện thuộc danh sách đã xác nhận; không suy diễn từ hình ảnh và không tạo phòng, vật thể, tiện ích, giá, pháp lý, diện tích, vị trí, số liệu, tiến độ hay cam kết. Nếu nguồn tĩnh, chỉ đề xuất chuyển động nhẹ không làm đổi kiến trúc/bố cục. Nếu nguồn thiếu hoặc mơ hồ, ghi bỏ qua hoặc dùng khung trung tính. Giữ liên tục kiến trúc, nhân vật và hướng chuyển động; không tạo người có vẻ chứng thực. Dùng đúng thông số nền tảng/tỷ lệ/thời lượng người dùng nhập, không tự thêm quy chuẩn nền tảng. Cuối cùng xuất: (1) prompt hoàn chỉnh có thể dán vào công cụ video, (2) phân cảnh và lời thoại/chữ chính xác nếu được cho phép, (3) rà soát ngắn mọi dữ kiện bị loại vì chưa xác nhận.
```

**Biến cần điền**

- `{{muc_tieu}}`
- `{{loai_noi_dung}}`
- `{{tu_lieu}}`
- `{{du_kien_xac_nhan}}`
- `{{thu_tu_canh}}`
- `{{phong_cach}}`
- `{{nen_tang}}`
- `{{ty_le_khung_hinh}}`
- `{{thoi_luong}}`

**Checklist áp dụng**

- [ ] Chốt mục tiêu clip, nền tảng, tỷ lệ khung hình và thời lượng trước khi dựng.
- [ ] Chỉ dùng hình ảnh và dữ kiện do người dùng cung cấp; tách dữ kiện xác nhận khỏi phần mô tả hình ảnh.
- [ ] Lập thứ tự cảnh ngắn, chỉ rõ chủ thể, hành động, góc máy/chuyển động và ánh sáng mong muốn.
- [ ] Không tự thêm phòng, công trình, đồ vật, tiện ích, giá, pháp lý, số liệu hay cam kết.
- [ ] Giữ liên tục bố cục, kiến trúc, nhân vật và hướng di chuyển giữa các cảnh.
- [ ] Rà soát chữ trên màn hình, lời thoại, khẩu hình và cảnh nền để phát hiện thông tin bị sinh thêm.
- [ ] Nếu tư liệu mơ hồ hoặc thiếu, dùng khung trung tính hoặc bỏ chi tiết thay vì đoán.
- [ ] Xem lại bản dựng ở kích thước điện thoại và kiểm tra điểm đầu/cuối của mọi chuyển cảnh.
- [ ] Đối chiếu từng placeholder với biến khai báo và bảo đảm ví dụ điền đủ mọi biến.
- [ ] Áp dụng checklist cho ví dụ: mục tiêu/định dạng đã chốt; chỉ dùng ba ảnh; thứ tự phòng khách–bếp–hành lang; không có thoại/chữ; rà lại không xuất hiện chi tiết khác ảnh.

**Ví dụ áp dụng/đầu ra cụ thể**

Áp dụng cụ thể: mục tiêu “giới thiệu cách quan sát một căn hộ bằng ảnh, không quảng cáo”; loại nội dung “căn hộ nhà ở trong tình huống minh họa”; tư liệu “ba ảnh do người dùng đưa: phòng khách, khu bếp, hành lang”; dữ kiện xác nhận “chỉ có ba khu vực nêu trên, không có giá/pháp lý/diện tích”; thứ tự “phòng khách → khu bếp → hành lang”; phong cách “tự nhiên, chuyển nhẹ”; nền tảng “Instagram Reels”; tỷ lệ “9:16”; thời lượng “15 giây”. Prompt áp dụng: “Tạo video 15 giây dọc 9:16 từ đúng ba ảnh đã cung cấp. 0–4 giây: mở trên ảnh phòng khách, khung ổn định. 4–8 giây: chuyển nhẹ sang khu bếp. 8–12 giây: hiện ảnh hành lang, không thêm vật thể. 12–15 giây: giữ khung hành lang làm kết. Không lời đọc, không chữ, không tự thêm đặc điểm bất động sản; nếu ảnh thiếu chi tiết thì không suy đoán.” Rà soát: không có thông tin về giá, pháp lý, diện tích, vị trí hay tiện ích nên không đưa vào video.

**Ghi chú dựng/render**

- Dùng {{ty_le_khung_hinh}} và {{thoi_luong}} làm thông số đầu vào; không hard-code thông số nền tảng ngoài lựa chọn đã nhập.
- Ưu tiên một chuyển động máy quay đơn giản, ổn định cho mỗi cảnh; giảm chuyển cảnh phức tạp khi nguồn chỉ có ảnh tĩnh.
- Tránh chữ sinh trực tiếp trong khung hình nếu công cụ hay làm sai chính tả; thêm chữ sau khi dựng từ nội dung đã duyệt.
- Đối chiếu mọi lời thoại, phụ đề, khẩu hình và chữ hiển thị với dữ kiện hoặc nội dung người dùng cho phép.
- So sánh từng khung với tư liệu nguồn để phát hiện biến dạng kiến trúc, vật thể tự xuất hiện hoặc thay đổi bố cục.

**QA:** REVISED — Checklist và ghi chú dựng ban đầu hữu ích nhưng thiếu full_prompt, bộ biến và worked example áp dụng cụ thể. Đã bổ sung các thành phần này và checklist áp dụng, không sửa thông tin nguồn hoặc giấy phép.  
**Số vòng bổ sung/sửa:** 1

## Nguồn tham khảo của nhóm

- **Creatify-AI/ai-ad-prompt-guide** — [https://github.com/Creatify-AI/ai-ad-prompt-guide](https://github.com/Creatify-AI/ai-ad-prompt-guide); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo cấu trúc Subject–Lighting/Look–Camera–Technical, hướng dẫn diễn đạt chuyển động máy quay và nguyên tắc mô tả không gian rõ ràng trong README/SKILL. Các prompt ở đây được viết mới, không sao chép câu chữ hay mẫu của repository.

- **VoidLight00/video-generation-prompts** — [https://github.com/VoidLight00/video-generation-prompts](https://github.com/VoidLight00/video-generation-prompts); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo cấu trúc thành phần prompt video được mô tả trong README và việc có nhóm nội dung kiến trúc/bất động sản. Chuyển thành ba tình huống nhà ở, dự án và môi giới bằng nội dung tiếng Việt mới, không chép prompt mẫu.

- **Tìm hiểu về video Shorts dài tối đa 3 phút trên YouTube** — [https://support.google.com/youtube/answer/15424877?hl=vi](https://support.google.com/youtube/answer/15424877?hl=vi); giấy phép ghi nhận: `Không rõ/chưa xác minh`; phân loại: **tự viết mới theo ý tưởng**. Chỉ tham khảo thông tin định dạng nền tảng để prompt có thể nhận biến nền tảng, tỷ lệ và thời lượng; không lấy câu chữ từ trang và không suy rộng quy định này sang nền tảng khác.

## Ghi chú nguồn và phạm vi

Hai repository GitHub được đọc trực tiếp đều có tệp LICENSE ghi MIT; bằng chứng cụ thể nằm trong URL tệp LICENSE từng nguồn. Hướng dẫn YouTube được đọc trực tiếp để đối chiếu định dạng Shorts; trang này không nêu giấy phép tái sử dụng nên giấy phép được ghi Không rõ/chưa xác minh. Trang JSON mẫu bất động sản của repository VoidLight không trích xuất được, vì vậy chỉ dùng cấu trúc README đã xác nhận. Nội dung ba prompt được viết mới theo ý tưởng nêu trong nguồn, không chép nguyên văn; use_class của cả ba prompt và các nguồn được đặt đúng là "tự viết mới theo ý tưởng". Các ví dụ chỉ mô tả dạng đầu ra, không bổ sung sự thật về bất động sản.
