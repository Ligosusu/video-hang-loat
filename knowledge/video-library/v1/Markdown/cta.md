# CTA theo mục tiêu

CTA video theo mục tiêu chuyển đổi

**ID nhóm:** `cta`  
**Số prompt đạt:** 10  
**Số skill/checklist đạt:** 1  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. CTA mua hàng — sản phẩm bán lẻ

- **Ngành:** Thương mại điện tử / bán lẻ
- **Mục đích:** Khuyến khích người xem xem thông tin và mua sản phẩm đã nêu, không tự tạo ưu đãi hay cam kết.
- **Nền tảng:** TikTok, Instagram Reels, Facebook Reels, YouTube Shorts
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết đoạn kết CTA cho video dọc {{thoi_luong_giay}} giây giới thiệu {{ten_san_pham}} của {{ten_thuong_hieu}}. Khách hàng mục tiêu: {{doi_tuong}}. Nêu đúng lợi ích đã được xác nhận: {{loi_ich_da_xac_minh}}. Kêu gọi một hành động duy nhất là xem sản phẩm/mua tại {{noi_mua}}. Trả về: lời thoại tiếng Việt tối đa 2 câu; chữ trên màn hình tối đa 6 từ; gợi ý khung hình cuối. Giọng {{giong_dieu}}. Không tự thêm giá, giảm giá, số lượng còn lại, bảo đảm hay tính năng ngoài dữ liệu. Nếu thiếu thông tin, viết CTA trung tính và đánh dấu phần cần bổ sung bằng {{bien_can_bo_sung}}.
```

### Biến cần điền

- `{{thoi_luong_giay}}`
- `{{ten_san_pham}}`
- `{{ten_thuong_hieu}}`
- `{{doi_tuong}}`
- `{{loi_ich_da_xac_minh}}`
- `{{noi_mua}}`
- `{{giong_dieu}}`
- `{{bien_can_bo_sung}}`

### Ví dụ đầu vào đã điền

- `{{bien_can_bo_sung}}`: Lợi ích đã xác minh (nếu muốn bổ sung vào nội dung sau này)
- `{{doi_tuong}}`: người muốn mang nước cá nhân khi đi làm
- `{{giong_dieu}}`: thân thiện, rõ ràng
- `{{loi_ich_da_xac_minh}}`: Chưa có lợi ích nào được xác minh để nêu; bỏ qua tuyên bố lợi ích.
- `{{noi_mua}}`: trang sản phẩm của Nhà Mây
- `{{ten_san_pham}}`: bình đựng nước Mây
- `{{ten_thuong_hieu}}`: Nhà Mây
- `{{thoi_luong_giay}}`: 8

### Ví dụ đầu ra cụ thể

Lời thoại: “Bạn có thể xem thông tin bình đựng nước Mây tại trang sản phẩm của Nhà Mây.” Chữ màn hình: “Xem sản phẩm”. Khung cuối: bình đựng nước Mây đặt cạnh tên Nhà Mây; hiện chỉ dẫn “Trang sản phẩm của Nhà Mây” rõ ràng, không hiển thị giá hay ưu đãi. Ghi chú cần bổ sung: lợi ích đã xác minh nếu muốn nêu lợi ích trong phiên bản sau.

**QA:** PASS — Content nguyên trạng dùng được; biến trong content khớp danh sách. Ví dụ đã điền đủ biến và tránh nêu lợi ích chưa được xác minh.  
**Số vòng bổ sung/sửa:** 0

## Prompt 2. CTA theo dõi — nhà sáng tạo nội dung

- **Ngành:** Creator / nội dung giáo dục hoặc giải trí
- **Mục đích:** Mời người xem theo dõi kênh để xem nội dung cùng chủ đề.
- **Nền tảng:** TikTok, Instagram Reels, Facebook Reels, YouTube Shorts
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo phần kết CTA cho clip về {{chu_de_video}} trên kênh {{ten_kenh}}. Người xem quan tâm: {{doi_tuong}}. Hãy mời họ theo dõi {{ten_kenh}} để xem nội dung sắp tới thuộc {{chu_de_tiep_theo}}; không hứa lịch đăng nếu chưa có dữ liệu. Trả về một lời thoại tự nhiên tối đa 2 câu, chữ màn hình tối đa 5 từ và chỉ dẫn hình ảnh kết. Chỉ có một CTA. Không phóng đại lợi ích, không khẳng định chắc chắn về nội dung tương lai chưa xác nhận.
```

### Biến cần điền

- `{{chu_de_video}}`
- `{{ten_kenh}}`
- `{{doi_tuong}}`
- `{{chu_de_tiep_theo}}`

### Ví dụ đầu vào đã điền

- `{{chu_de_tiep_theo}}`: cách sắp xếp ghi chú theo chủ đề
- `{{chu_de_video}}`: cách ghi chú khi đọc sách
- `{{doi_tuong}}`: người thích đọc và ghi lại ý chính
- `{{ten_kenh}}`: Góc Giấy

### Ví dụ đầu ra cụ thể

Lời thoại: “Nếu bạn muốn xem thêm nội dung về cách sắp xếp ghi chú theo chủ đề, hãy theo dõi Góc Giấy nhé.” Chữ màn hình: “Theo dõi Góc Giấy”. Hình kết: người dẫn khép cuốn sổ, tên kênh hiện rõ ở giữa khung hình; không hiện lịch đăng hoặc lời hứa về nội dung chưa xác nhận.

**QA:** PASS — Content nguyên trạng có một CTA rõ, giới hạn lời thoại/chữ và chỉ dẫn hình kết. Ví dụ không hứa lịch đăng.  
**Số vòng bổ sung/sửa:** 0

## Prompt 3. CTA inbox — tư vấn dịch vụ

- **Ngành:** Dịch vụ địa phương / tư vấn
- **Mục đích:** Mời người xem nhắn tin để hỏi thông tin phù hợp, không hứa kết quả.
- **Nền tảng:** Instagram Reels, Facebook Reels, TikTok
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết CTA cuối video ngắn giới thiệu dịch vụ {{ten_dich_vu}} của {{ten_don_vi}}. Người cần hỗ trợ: {{doi_tuong}}. Mời người xem inbox qua {{kenh_nhan_tin}} để hỏi về {{thong_tin_co_the_tu_van}}. Cho một câu thoại thân thiện, một dòng chữ màn hình ngắn và gợi ý hình ảnh hiển thị biểu tượng nhắn tin. Không yêu cầu gửi dữ liệu nhạy cảm công khai, không cam kết kết quả, giá hoặc thời gian phản hồi nếu chưa được cung cấp.
```

### Biến cần điền

- `{{ten_dich_vu}}`
- `{{ten_don_vi}}`
- `{{doi_tuong}}`
- `{{kenh_nhan_tin}}`
- `{{thong_tin_co_the_tu_van}}`

### Ví dụ đầu vào đã điền

- `{{doi_tuong}}`: người cần hỏi về khóa xe đạp
- `{{kenh_nhan_tin}}`: hộp thư của Tiệm Xe Bờ Kênh trên trang chính thức
- `{{ten_dich_vu}}`: sửa khóa xe đạp
- `{{ten_don_vi}}`: Tiệm Xe Bờ Kênh
- `{{thong_tin_co_the_tu_van}}`: loại khóa và cách tiếp nhận xe để kiểm tra

### Ví dụ đầu ra cụ thể

Lời thoại: “Muốn hỏi về dịch vụ sửa khóa xe đạp? Nhắn cho Tiệm Xe Bờ Kênh qua hộp thư trên trang chính thức để hỏi về loại khóa và cách tiếp nhận xe nhé.” Chữ màn hình: “Gửi tin nhắn”. Hình kết: biểu tượng tin nhắn cạnh tên Tiệm Xe Bờ Kênh và chỉ dẫn hộp thư trên trang chính thức; không yêu cầu gửi thông tin nhạy cảm công khai, không hứa kết quả hay thời gian phản hồi.

**QA:** PASS — Content nguyên trạng nêu rõ đầu ra và giới hạn an toàn. Tất cả biến được điền; ví dụ không đưa ra cam kết thương mại.  
**Số vòng bổ sung/sửa:** 0

## Prompt 4. CTA đặt bàn — nhà hàng/quán ăn

- **Ngành:** Nhà hàng / quán cà phê
- **Mục đích:** Khuyến khích đặt bàn cho ngày hoặc khung giờ cụ thể.
- **Nền tảng:** Instagram Reels, Facebook Reels, TikTok, YouTube Shorts
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Soạn đoạn CTA kết video giới thiệu {{ten_nha_hang}} tại {{dia_diem}}. Video nói về {{mon_an_hoac_khong_gian}}. Mời người xem đặt bàn cho {{ngay_hoac_dip}} bằng cách {{cach_dat_ban}}. Đưa ra một lời thoại tối đa 2 câu, chữ trên màn hình ngắn và một khung hình kết dễ đọc. Chỉ nêu giờ mở cửa, chỗ trống, ưu đãi hoặc thông tin khác nếu có trong {{thong_tin_da_xac_nhan}}. Tránh khan hiếm giả và không tự tạo giá/menu.
```

### Biến cần điền

- `{{ten_nha_hang}}`
- `{{dia_diem}}`
- `{{mon_an_hoac_khong_gian}}`
- `{{ngay_hoac_dip}}`
- `{{cach_dat_ban}}`
- `{{thong_tin_da_xac_nhan}}`

### Ví dụ đầu vào đã điền

- `{{cach_dat_ban}}`: gọi số điện thoại hiển thị trên trang chính thức của Bếp Lá
- `{{dia_diem}}`: khu phố ven sông ở An Bình
- `{{mon_an_hoac_khong_gian}}`: món rau theo mùa và không gian bàn gỗ
- `{{ngay_hoac_dip}}`: bữa tối thứ Bảy
- `{{ten_nha_hang}}`: Bếp Lá
- `{{thong_tin_da_xac_nhan}}`: Tên, khu vực và số điện thoại trên trang chính thức; chưa có dữ liệu xác nhận về giờ mở cửa, chỗ trống hoặc ưu đãi

### Ví dụ đầu ra cụ thể

Lời thoại: “Bạn muốn ghé Bếp Lá vào bữa tối thứ Bảy? Hãy gọi số điện thoại trên trang chính thức của Bếp Lá để hỏi và đặt bàn nhé.” Chữ màn hình: “Hỏi và đặt bàn”. Khung kết: tên Bếp Lá, cảnh bàn gỗ và chỉ dẫn “Gọi số trên trang chính thức”; không hiển thị giờ mở cửa, tình trạng chỗ, giá hay ưu đãi chưa xác nhận.

**QA:** PASS — Content nguyên trạng đã quy định thông tin cần xác nhận và cấm khan hiếm giả. Ví dụ không tạo giá, menu, giờ hoặc chỗ trống.  
**Số vòng bổ sung/sửa:** 0

## Prompt 5. CTA đặt lịch — dịch vụ làm đẹp

- **Ngành:** Salon / spa / chăm sóc cá nhân
- **Mục đích:** Mời người xem chọn thời gian tư vấn hoặc đặt lịch dịch vụ.
- **Nền tảng:** Instagram Reels, Facebook Reels, TikTok
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo CTA cho video giới thiệu dịch vụ {{ten_dich_vu}} tại {{ten_co_so}}. Phạm vi dịch vụ đã xác nhận: {{mo_ta_dich_vu}}. Mời người xem đặt lịch vào {{cach_dat_lich}} hoặc hỏi về khung giờ phù hợp. Xuất lời thoại ngắn, chữ màn hình tối đa 5 từ và gợi ý cảnh kết có đường dẫn/kênh đặt lịch. Không đưa tuyên bố về tác dụng lên sức khỏe hay kết quả thẩm mỹ, không khẳng định còn lịch hoặc giá nếu dữ liệu không có.
```

### Biến cần điền

- `{{ten_dich_vu}}`
- `{{ten_co_so}}`
- `{{mo_ta_dich_vu}}`
- `{{cach_dat_lich}}`

### Ví dụ đầu vào đã điền

- `{{cach_dat_lich}}`: nhắn tin cho Studio Mộc qua hộp thư trên trang chính thức
- `{{mo_ta_dich_vu}}`: tạo kiểu tóc theo lựa chọn khách cung cấp khi tư vấn
- `{{ten_co_so}}`: Studio Mộc
- `{{ten_dich_vu}}`: tạo kiểu tóc

### Ví dụ đầu ra cụ thể

Lời thoại: “Muốn hỏi về dịch vụ tạo kiểu tóc tại Studio Mộc? Nhắn tin qua hộp thư trên trang chính thức để trao đổi lựa chọn và hỏi khung giờ phù hợp.” Chữ màn hình: “Hỏi và đặt lịch”. Cảnh kết: góc quay gọn tại studio, tên Studio Mộc và chỉ dẫn hộp thư trên trang chính thức; không nêu tác dụng sức khỏe, kết quả thẩm mỹ, giá hoặc lịch còn trống.

**QA:** PASS — Content nguyên trạng có đủ lời thoại, chữ màn hình, cảnh kết và các giới hạn claim. Ví dụ không hứa kết quả dịch vụ.  
**Số vòng bổ sung/sửa:** 0

## Prompt 6. CTA tải tài liệu — tài liệu hướng dẫn

- **Ngành:** Giáo dục / nội dung chuyên môn / B2B
- **Mục đích:** Mời tải tài liệu có thật để tìm hiểu sâu hơn.
- **Nền tảng:** LinkedIn, YouTube, Instagram Reels, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết CTA kết video nói về {{chu_de}} để giới thiệu tài liệu {{ten_tai_lieu}}. Nêu tài liệu gồm {{noi_dung_tai_lieu_da_xac_nhan}} và có thể tải từ {{duong_dan_tai}}. Mời người xem tải hoặc xem trang tài liệu. Trả về lời thoại tối đa 2 câu, dòng chữ màn hình và đề xuất vị trí đặt đường dẫn trong mô tả/nút nền tảng nếu phù hợp. Không gọi tài liệu miễn phí nếu chưa xác nhận, không tự thêm nội dung hay kết quả hứa hẹn.
```

### Biến cần điền

- `{{chu_de}}`
- `{{ten_tai_lieu}}`
- `{{noi_dung_tai_lieu_da_xac_nhan}}`
- `{{duong_dan_tai}}`

### Ví dụ đầu vào đã điền

- `{{chu_de}}`: ghi chép cuộc họp
- `{{duong_dan_tai}}`: trang tài liệu tại example.invalid/ghi-chu
- `{{noi_dung_tai_lieu_da_xac_nhan}}`: các mục ghi chú và ô trống để tự điền
- `{{ten_tai_lieu}}`: Mẫu ghi chú cuộc họp

### Ví dụ đầu ra cụ thể

Lời thoại: “Tải Mẫu ghi chú cuộc họp để xem các mục ghi chú và ô trống tự điền tại trang tài liệu ở example.invalid/ghi-chu.” Chữ màn hình: “Mở tài liệu”. Vị trí đường dẫn: đặt liên kết example.invalid/ghi-chu trong mô tả video; nếu nền tảng có nút phù hợp đã được xác nhận thì có thể dùng nút đó thay cho chỉ dẫn trong mô tả. Không gọi tài liệu là miễn phí và không thêm nội dung hay kết quả hứa hẹn.

**QA:** PASS — Content nguyên trạng xác định nội dung tài liệu, điểm tải và đầu ra. Ví dụ dùng địa chỉ hư cấu .invalid và không gắn nhãn miễn phí.  
**Số vòng bổ sung/sửa:** 0

## Prompt 7. CTA đăng ký — sự kiện trực tuyến

- **Ngành:** Sự kiện / webinar / khóa học
- **Mục đích:** Mời người xem đăng ký tham dự sự kiện đã xác nhận.
- **Nền tảng:** LinkedIn, YouTube, Instagram Reels, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Soạn CTA video ngắn mời đăng ký {{ten_su_kien}} về {{chu_de}}. Thông tin được xác nhận: {{ngay_gio_mui_gio}}, {{hinh_thuc}}, {{doi_tuong_phu_hop}}. Mời đăng ký tại {{duong_dan_dang_ky}}. Trả về lời thoại gọn, chữ trên màn hình gồm tên sự kiện và một hành động, cùng gợi ý frame kết. Không tự tạo diễn giả, số chỗ, thời hạn, chứng nhận hoặc kết quả học tập; nếu dữ liệu chưa có thì bỏ qua.
```

### Biến cần điền

- `{{ten_su_kien}}`
- `{{chu_de}}`
- `{{ngay_gio_mui_gio}}`
- `{{hinh_thuc}}`
- `{{doi_tuong_phu_hop}}`
- `{{duong_dan_dang_ky}}`

### Ví dụ đầu vào đã điền

- `{{chu_de}}`: cách đặt tên và nhóm ghi chú
- `{{doi_tuong_phu_hop}}`: người muốn sắp xếp ghi chú cá nhân
- `{{duong_dan_dang_ky}}`: example.invalid/dang-ky
- `{{hinh_thuc}}`: trực tuyến
- `{{ngay_gio_mui_gio}}`: ngày 18 tháng 9 năm 2027, 10:00 giờ Việt Nam (UTC+7)
- `{{ten_su_kien}}`: Buổi trao đổi Ghi chú dễ tra cứu

### Ví dụ đầu ra cụ thể

Lời thoại: “Buổi trao đổi Ghi chú dễ tra cứu về cách đặt tên và nhóm ghi chú diễn ra trực tuyến ngày 18 tháng 9 năm 2027 lúc 10:00 giờ Việt Nam (UTC+7). Xem thông tin và đăng ký tại example.invalid/dang-ky.” Chữ màn hình: “Ghi chú dễ tra cứu — Đăng ký”. Khung kết: tên sự kiện, hình thức trực tuyến, thời gian và địa chỉ example.invalid/dang-ky trên nền tĩnh dễ đọc; không thêm diễn giả, số chỗ, hạn đăng ký, chứng nhận hoặc kết quả học tập.

**QA:** PASS — Content nguyên trạng đầy đủ các trường sự kiện cần dùng và cấm bịa chi tiết. Ví dụ là tình huống hư cấu, không nêu tuyên bố thương mại.  
**Số vòng bổ sung/sửa:** 0

## Prompt 8. CTA bình luận — cộng đồng/chuyên môn

- **Ngành:** Cộng đồng / giáo dục / creator
- **Mục đích:** Khơi gợi bình luận có liên quan để tiếp tục hội thoại.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, LinkedIn
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo lời kết cho video chia sẻ về {{chu_de}} trên {{ten_kenh}}. Đặt một câu hỏi cụ thể, trung lập, dễ trả lời bằng bình luận về {{goc_hoi}}. Yêu cầu người xem bình luận nếu muốn chia sẻ; không yêu cầu tiết lộ thông tin cá nhân, sức khỏe, tài chính hoặc dữ liệu riêng tư. Xuất một câu thoại, chữ màn hình tối đa 6 từ và chỉ dẫn hình ảnh kết. Không gợi ý rằng mọi bình luận đều được phản hồi nếu chưa có cam kết.
```

### Biến cần điền

- `{{chu_de}}`
- `{{ten_kenh}}`
- `{{goc_hoi}}`

### Ví dụ đầu vào đã điền

- `{{chu_de}}`: thói quen ghi chú khi đọc
- `{{goc_hoi}}`: bạn thường đánh dấu một ý hay trong sách bằng cách nào
- `{{ten_kenh}}`: Góc Đọc Nhỏ

### Ví dụ đầu ra cụ thể

Lời thoại: “Bạn thường đánh dấu một ý hay trong sách bằng cách nào? Nếu muốn chia sẻ, hãy để lại ý kiến ở phần bình luận của Góc Đọc Nhỏ nhé.” Chữ màn hình: “Bạn đánh dấu thế nào?”. Hình kết: trang sách và bút chì, tên Góc Đọc Nhỏ ở góc an toàn; không yêu cầu người xem tiết lộ dữ liệu cá nhân.

**QA:** PASS — Content nguyên trạng có câu hỏi cụ thể, trung lập, một hành động và giới hạn quyền riêng tư. Ví dụ không hứa sẽ phản hồi bình luận.  
**Số vòng bổ sung/sửa:** 0

## Prompt 9. CTA chia sẻ — nội dung hữu ích

- **Ngành:** Giáo dục / cộng đồng / nội dung xã hội
- **Mục đích:** Mời gửi hoặc chia sẻ video cho người có thể quan tâm.
- **Nền tảng:** TikTok, Instagram Reels, Facebook Reels, YouTube Shorts, LinkedIn
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết CTA cuối video về {{chu_de}}. Nhóm người có thể quan tâm: {{doi_tuong_co_the_quan_tam}}. Mời người xem chia sẻ video với một người hoặc nhóm phù hợp qua {{tinh_huong_chia_se}}. Tạo lời thoại tự nhiên, chữ màn hình ngắn và gợi ý khung hình cuối. Không gây áp lực, không khẳng định video chắc chắn giúp ích cho tất cả mọi người và không biến CTA thành yêu cầu spam.
```

### Biến cần điền

- `{{chu_de}}`
- `{{doi_tuong_co_the_quan_tam}}`
- `{{tinh_huong_chia_se}}`

### Ví dụ đầu vào đã điền

- `{{chu_de}}`: cách ghi lại việc cần làm sau cuộc họp
- `{{doi_tuong_co_the_quan_tam}}`: người thường tham gia họp nhóm
- `{{tinh_huong_chia_se}}`: gửi riêng cho một đồng nghiệp đang tìm cách hệ thống hóa ghi chú cuộc họp

### Ví dụ đầu ra cụ thể

Lời thoại: “Nếu bạn biết một đồng nghiệp đang tìm cách hệ thống hóa ghi chú cuộc họp, hãy gửi riêng video này cho họ nếu thấy phù hợp.” Chữ màn hình: “Chia sẻ nếu phù hợp”. Khung cuối: giao diện trung tính với biểu tượng chia sẻ và hình sổ ghi chú; không yêu cầu gửi hàng loạt, không gây áp lực và không khẳng định video phù hợp với tất cả mọi người.

**QA:** PASS — Content nguyên trạng nêu một nhóm phù hợp và một tình huống chia sẻ, đồng thời tránh áp lực/spam. Ví dụ không khẳng định hiệu quả phổ quát.  
**Số vòng bổ sung/sửa:** 0

## Prompt 10. CTA xem thêm — nội dung/video tiếp theo

- **Ngành:** Kênh video / giáo dục / B2B
- **Mục đích:** Điều hướng người xem tới video, playlist hoặc trang nội dung liên quan.
- **Nền tảng:** YouTube, YouTube Shorts, LinkedIn, Instagram Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo CTA cho đoạn kết video về {{chu_de_hien_tai}}, hướng đến {{ten_noi_dung_tiep_theo}} liên quan tới {{chu_de_tiep_theo}} tại {{vi_tri_noi_dung}}. Viết lời thoại tối đa 2 câu, chữ màn hình dễ đọc và chỉ dẫn bố cục để dành khoảng trống cho liên kết/yếu tố giao diện nền tảng. Nếu là YouTube video dài, gợi ý đặt end screen ở đoạn kết phù hợp và không giả định mọi định dạng/video đều hỗ trợ hiển thị giống nhau; có thể dùng lời mời xem tiếp trong thoại/mô tả khi end screen không khả dụng. Không bịa nội dung hoặc link. Chỉ dùng một CTA chính.
```

### Biến cần điền

- `{{chu_de_hien_tai}}`
- `{{ten_noi_dung_tiep_theo}}`
- `{{chu_de_tiep_theo}}`
- `{{vi_tri_noi_dung}}`

### Ví dụ đầu vào đã điền

- `{{chu_de_hien_tai}}`: cách ghi mục lục cho sổ tay
- `{{chu_de_tiep_theo}}`: nhóm ghi chú theo chủ đề
- `{{ten_noi_dung_tiep_theo}}`: Video: Nhóm ghi chú theo chủ đề
- `{{vi_tri_noi_dung}}`: thẻ end screen nếu video dài và tính năng khả dụng; nếu không, lời mời xem tiếp trong mô tả

### Ví dụ đầu ra cụ thể

Lời thoại: “Muốn tìm hiểu tiếp về cách nhóm ghi chú theo chủ đề? Xem Video: Nhóm ghi chú theo chủ đề qua thẻ end screen nếu tính năng khả dụng; nếu không, tìm lời mời xem tiếp trong mô tả.” Chữ màn hình: “Xem tiếp”. Bố cục: dành vùng trống phù hợp cho yếu tố giao diện ở đoạn kết của video dài khi end screen khả dụng; với định dạng không hỗ trợ hoặc khi tính năng không hiển thị, giữ lời mời bằng thoại/mô tả và không giả lập thẻ hay liên kết. Không tự tạo URL.

**QA:** PASS — Content nguyên trạng xử lý khác biệt định dạng, yêu cầu một CTA chính và cấm bịa link/nội dung. Ví dụ không giả định end screen luôn khả dụng.  
**Số vòng bổ sung/sửa:** 0

## Skill/checklist 1. Thiết kế và dựng đoạn CTA video ngắn

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là biên tập viên dựng đoạn CTA video. Hãy lập phương án CTA cho {{muc_tieu_cta}} trên {{kenh_va_dinh_dang}}, dựa duy nhất vào thông tin đã xác nhận sau: {{thong_tin_da_xac_nhan}}. Điểm đến/hành động đã xác nhận: {{diem_den_cta}}. Giọng điệu và hạn chế: {{giong_dieu_va_han_che}}. Tạo đúng một CTA chính; cung cấp lời thoại hoàn chỉnh, chữ trên màn hình, vị trí/thời điểm hiển thị, gợi ý hình/khung kết và cách đặt điểm đến (liên kết/nút/chỉ dẫn) chỉ khi phù hợp với placement đã nêu. Tối ưu để đọc được trên di động, có phụ đề đồng bộ, tương phản đủ và bố cục an toàn khỏi vùng giao diện. Không tự thêm giá, ưu đãi, tính năng, số liệu, khan hiếm, bảo đảm, lịch, kết quả hoặc lời hứa chưa có trong thông tin đầu vào. Nếu một dữ kiện cần thiết chưa được xác nhận, bỏ qua hoặc ghi rõ cần xác nhận; không biến chỗ trống thành khẳng định. Nếu đề xuất thử nghiệm biến thể, chỉ đổi một yếu tố CTA mỗi lượt và không tuyên bố trước phương án nào hiệu quả hơn. Kết quả gồm: (1) lời thoại, (2) chữ màn hình, (3) chỉ dẫn dựng/khung kết, (4) kiểm tra xác minh dữ kiện và placement, (5) ghi chú thời lượng đọc thực tế.
```

**Biến cần điền**

- `{{muc_tieu_cta}}`
- `{{kenh_va_dinh_dang}}`
- `{{thong_tin_da_xac_nhan}}`
- `{{diem_den_cta}}`
- `{{giong_dieu_va_han_che}}`

**Checklist áp dụng**

- [ ] Chốt một mục tiêu hành động chính và một CTA cho mỗi video.
- [ ] Xác minh tên sản phẩm/dịch vụ, điểm đến, giá, lịch, ưu đãi và mọi tuyên bố trước khi đưa vào lời thoại; bỏ qua dữ kiện chưa xác nhận.
- [ ] Viết thoại ngắn theo nhịp nói tự nhiên; giữ chữ trên màn hình ít từ, tương phản tốt và có phụ đề đồng bộ.
- [ ] Đặt CTA cùng liên kết/nút phù hợp ở nơi người xem có thể hành động; kiểm tra tính năng theo nền tảng và định dạng đã chọn.
- [ ] Giữ bố cục an toàn cho chữ và giao diện; kiểm tra phiên bản dọc/ngang nếu xuất nhiều tỷ lệ.
- [ ] Xem lại âm thanh, chính tả, phụ đề, thời lượng đọc và frame cuối trên thiết bị di động.
- [ ] Không thêm áp lực giả, số liệu, tính năng, khẳng định hiệu quả hoặc lời hứa không có căn cứ.
- [ ] Nếu thử nhiều phương án, chỉ thay đổi một yếu tố CTA mỗi lượt; không mặc định phương án nào hiệu quả hơn.
- [ ] Với YouTube end screen, xác nhận điều kiện video/tính năng hiện hành trước khi xuất bản; theo ghi chú nguồn trong input, tài liệu trợ giúp nêu thời lượng đặt end screen 5–20 giây cuối và video tối thiểu 25 giây, nhưng một số định dạng/ngữ cảnh không hiển thị.

**Ví dụ áp dụng/đầu ra cụ thể**

Áp dụng cụ thể: mời xem hướng dẫn ghi chú tiếp theo = mời xem hướng dẫn ghi chú tiếp theo; video dọc 9:16 trên Reels = video dọc 9:16 trên Reels; video hiện tại nói về cách ghi tiêu đề cho sổ tay; nội dung tiếp theo có tên “Nhóm ghi chú theo chủ đề”; chưa có dữ liệu về lịch đăng hoặc kết quả người xem = video hiện tại nói về cách ghi tiêu đề cho sổ tay; nội dung tiếp theo có tên “Nhóm ghi chú theo chủ đề”; chưa có dữ liệu về lịch đăng hoặc kết quả người xem; tìm video tiếp theo trên trang kênh = tìm video tiếp theo trên trang kênh; thân thiện, không hứa lịch đăng hay lợi ích chắc chắn = thân thiện, không hứa lịch đăng hay lợi ích chắc chắn. Kết quả áp dụng: Lời thoại: “Muốn tìm hiểu tiếp về cách nhóm ghi chú theo chủ đề? Hãy xem video cùng tên trên trang kênh.” Chữ màn hình: “Xem tiếp”. Dựng: lời mời hiện ở 2 giây cuối, chữ nằm trong vùng an toàn, phụ đề đồng bộ; khung kết giữ ổn định với tên nội dung và tên kênh, không tạo nút giả. Kiểm tra: chỉ có một hành động; tên nội dung và điểm đến lấy từ dữ kiện đã cho; không có lịch đăng, số liệu hay claim bổ sung. Thời lượng đọc: đọc thử trên bản dựng thực tế và rút gọn nếu vượt thời lượng; không ép chữ quá nhanh.

**Ghi chú dựng/render**

- Tạo bản dọc 9:16 nếu mục tiêu là Reels/Shorts/TikTok; giữ CTA trong vùng an toàn, tránh sát mép và vùng bị che bởi giao diện.
- Dành 1–3 giây cuối cho một CTA đơn giản ở video ngắn; điều chỉnh theo tốc độ đọc và thời lượng thực tế thay vì ép đủ câu chữ.
- Hiển thị lời mời hành động và điểm đến ngắn gọn; chỉ dùng URL, tên tài khoản hoặc chỉ dẫn nút đã xác nhận.
- Dùng phụ đề đồng bộ với thoại và nền đủ tương phản; không để chữ CTA chồng lên đối tượng hoặc thành phần tương tác.
- Kết thúc bằng frame/shot ổn định đủ lâu để người xem đọc và thao tác; cân nhắc bản không phụ thuộc âm thanh khi phù hợp.
- Không nhúng nút giả gây hiểu nhầm; xác nhận tính năng nền tảng có thật trên placement được chọn.

**QA:** REVISED — Checklist/render notes gốc hữu ích nhưng thiếu full_prompt, variables và worked_example; đã bổ sung các trường triển khai đầy đủ, không thêm hoặc sửa nguồn/giấy phép.  
**Số vòng bổ sung/sửa:** 1

## Nguồn tham khảo của nhóm

- **creatify-ai/video-ad-generator** — [https://github.com/creatify-ai/video-ad-generator](https://github.com/creatify-ai/video-ad-generator); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo ý tưởng tổ chức video ad thành creative brief, cấu trúc thông điệp và CTA được lựa chọn theo nhóm sản phẩm; bộ prompt ở đây tự viết tiếng Việt, không chép mẫu hay câu chữ trong repo.

- **IamRamgarhia/OpenAdKit-Open-Source-AI-Marketing-Tool** — [https://github.com/IamRamgarhia/OpenAdKit-Open-Source-AI-Marketing-Tool](https://github.com/IamRamgarhia/OpenAdKit-Open-Source-AI-Marketing-Tool); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo cấu trúc định dạng video gồm hook/giá trị/CTA và chỉ định lời thoại cùng chữ trên màn hình. Prompt tạo đầu ra mới; không tái sử dụng nguyên văn nội dung repo.

- **Add end screens to videos - YouTube Help** — [https://support.google.com/youtube/answer/6388789?hl=en](https://support.google.com/youtube/answer/6388789?hl=en); giấy phép ghi nhận: `Không rõ/chưa xác minh giấy phép tái sử dụng; trang trợ giúp không nêu giấy phép mở. Không coi nội dung công khai là nội dung được cấp phép mở.`; phân loại: **tự viết mới theo ý tưởng**. Chỉ dùng thông tin tính năng/timing của YouTube làm lưu ý nền tảng cho CTA xem video khác/theo dõi; không sao chép nội dung tài liệu. Các CTA nền tảng khác vẫn cần kiểm tra quy định hiện hành của từng nền tảng.

## Ghi chú nguồn và phạm vi

Đã đọc trực tiếp hai repository GitHub và văn bản LICENSE của từng repository: cả hai ghi MIT License (tệp LICENSE được dẫn trong license_evidence). Ý tưởng được tham khảo ở cấp cấu trúc, không chép nguyên văn; toàn bộ prompt tiếng Việt được viết mới và gắn use_class đúng yêu cầu. Tài liệu YouTube được đọc trực tiếp để kiểm tra khả năng end screen; tài liệu này là nguồn chính thức nhưng không thấy giấy phép mở được nêu, nên không coi tính công khai là cấp phép tái sử dụng. Nội dung prompt không cam kết hiệu quả chuyển đổi và yêu cầu không tự bịa claim/thông tin. Kiểm tra quy định nền tảng trước khi xuất bản.
