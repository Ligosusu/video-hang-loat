# Caption, mô tả & hashtag

Caption và hashtag theo nền tảng

**ID nhóm:** `captions`  
**Số prompt đạt:** 4  
**Số skill/checklist đạt:** 1  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Caption và hashtag TikTok — ngắn, tự nhiên, đúng nội dung

- **Ngành:** Đa ngành; tùy chỉnh theo {{nganh}}.
- **Mục đích:** Viết caption ngắn dễ đọc kèm CTA và hashtag có thể chỉnh sửa; không cam kết lượt xem, phân phối hay xu hướng.
- **Nền tảng:** TikTok
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là biên tập viên nội dung mạng xã hội. Hãy viết mới caption TikTok bằng tiếng Việt dựa duy nhất trên thông tin đầu vào.

Thông tin: thương hiệu {{thuong_hieu}}; ngành {{nganh}}; người xem {{doi_tuong}}; mục tiêu bài đăng {{muc_tieu}}; tóm tắt video {{tom_tat_video}}; chi tiết có thể khẳng định {{su_that_da_xac_minh}}; giọng điệu {{giong_dieu}}; CTA muốn dùng {{cta}}; hashtag muốn giữ hoặc loại trừ {{hashtag_tu_chon}}; liên kết hoặc thông tin bổ sung {{lien_ket}}.

Tạo một caption gọn, hợp với nội dung video và có câu mở đầu cụ thể, không giật gân. Nếu CTA được cung cấp, giữ nguyên ý và viết tự nhiên; nếu để trống, không tự bịa ưu đãi, lời mời mua hoặc kết quả. Đề xuất một nhóm hashtag ngắn, mô tả chính xác chủ đề/ngành; nếu người dùng đã cung cấp hashtag thì ưu tiên danh sách đó và chỉ sửa khi không liên quan. Không dùng hashtag chỉ vì cho là đang thịnh hành. Không thêm sự kiện, lợi ích, số liệu, lời chứng thực, tuyên bố y tế/pháp lý hoặc tính năng không có trong dữ liệu. Không nói nội dung sẽ viral, lên xu hướng hay được thuật toán ưu tiên.

Xuất đúng ba phần: “Caption”, “CTA” và “Hashtag”. Để phần CTA/hashtag dưới dạng nội dung riêng có thể thay thế; dùng {{cta}} và {{hashtag_tu_chon}} như chỗ điền nếu đầu vào bỏ trống. Không giải thích quy trình.
```

### Biến cần điền

- `{{thuong_hieu}}`
- `{{nganh}}`
- `{{doi_tuong}}`
- `{{muc_tieu}}`
- `{{tom_tat_video}}`
- `{{su_that_da_xac_minh}}`
- `{{giong_dieu}}`
- `{{cta}}`
- `{{hashtag_tu_chon}}`
- `{{lien_ket}}`

### Ví dụ đầu vào đã điền

- `{{cta}}`: Bạn thường kiểm tra đất bằng cách nào?
- `{{doi_tuong}}`: người mới trồng cây trên ban công
- `{{giong_dieu}}`: thân thiện, bình dị
- `{{hashtag_tu_chon}}`: #HungQue #VuonBanCong
- `{{lien_ket}}`: Không có liên kết
- `{{muc_tieu}}`: chia sẻ một mẹo chăm cây
- `{{nganh}}`: làm vườn tại nhà
- `{{su_that_da_xac_minh}}`: Trong video, người làm vườn kiểm tra đất trước khi tưới; không có lời khuyên định lượng hay tuyên bố về kết quả.
- `{{thuong_hieu}}`: Tiệm Góc Vườn (thương hiệu hư cấu)
- `{{tom_tat_video}}`: Video quay cảnh dùng ngón tay kiểm tra lớp đất mặt của chậu húng quế trước khi tưới.

### Ví dụ đầu ra cụ thể

Caption: Trước khi tưới chậu húng quế, hãy nhìn và kiểm tra lớp đất mặt như trong video.
CTA: Bạn thường kiểm tra đất bằng cách nào?
Hashtag: #HungQue #VuonBanCong

**QA:** PASS — Prompt dùng được, có ranh giới rõ ràng về dữ kiện, CTA và hashtag; danh sách variables tương ứng với các chỗ điền trong nội dung. Ví dụ đã điền cụ thể toàn bộ biến và không thêm claim.  
**Số vòng bổ sung/sửa:** 0

## Prompt 2. Caption và hashtag Instagram Reels — rõ ý, dễ lưu hoặc trao đổi

- **Ngành:** Đa ngành; tùy chỉnh theo {{nganh}}.
- **Mục đích:** Soạn caption Reels có ngắt dòng vừa phải, CTA tùy chọn và tối đa 5 hashtag chính xác.
- **Nền tảng:** Instagram Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Hãy đóng vai biên tập viên Instagram. Viết mới caption cho một Reel bằng tiếng Việt, chỉ dùng dữ liệu người dùng đưa.

Đầu vào: thương hiệu {{thuong_hieu}}; ngành {{nganh}}; người xem {{doi_tuong}}; mục đích {{muc_tieu}}; nội dung video {{tom_tat_video}}; thông tin đã xác minh {{su_that_da_xac_minh}}; giọng văn {{giong_dieu}}; CTA {{cta}}; hashtag cần giữ/né {{hashtag_tu_chon}}; liên kết hoặc chỉ dẫn {{lien_ket}}.

Viết 1–3 câu dễ đọc, xuống dòng nếu giúp rõ ý. Nêu đúng điều video thể hiện, tránh mở đầu gây hiểu nhầm. Nếu {{cta}} có nội dung, giữ đúng ý và đưa vào tự nhiên; nếu để trống, không tự tạo CTA. Đề xuất tối đa 5 hashtag liên quan, không lặp và không dùng thẻ mơ hồ chỉ nhằm câu tương tác; nếu người dùng đưa hơn 5 thẻ, giữ tối đa 5 thẻ liên quan nhất và báo ngắn các thẻ đã lược trong phần “Ghi chú”. Hashtag có thể được đặt trong caption; không khẳng định chúng làm tăng tiếp cận. Không bịa thông tin, kết quả, ưu đãi hay tuyên bố y tế/pháp lý. Không hứa hẹn xu hướng, hiệu quả hoặc kết quả thuật toán.

Trả về “Caption”, “CTA” và “Hashtag” riêng để người dùng thay nội dung. Nếu không có CTA phù hợp, ghi “CTA: Không có” thay vì chèn placeholder hoặc tự bịa lời mời. Nếu người dùng không cung cấp hashtag, tự đề xuất thẻ phù hợp; nếu không có thẻ phù hợp, ghi “Hashtag: Không có”. Nếu có thẻ bị lược, thêm dòng “Ghi chú” ngắn. Chỉ đưa liên kết vào caption khi được cung cấp và phù hợp; không tự tạo URL.
```

### Biến cần điền

- `{{thuong_hieu}}`
- `{{nganh}}`
- `{{doi_tuong}}`
- `{{muc_tieu}}`
- `{{tom_tat_video}}`
- `{{su_that_da_xac_minh}}`
- `{{giong_dieu}}`
- `{{cta}}`
- `{{hashtag_tu_chon}}`
- `{{lien_ket}}`

### Ví dụ đầu vào đã điền

- `{{cta}}`: Bạn thường đặt món nào gần tay nhất?
- `{{doi_tuong}}`: người muốn sắp xếp bàn học hoặc bàn làm việc
- `{{giong_dieu}}`: nhẹ nhàng, gần gũi
- `{{hashtag_tu_chon}}`: #GocLamViec #SapXepBan
- `{{lien_ket}}`: Không có liên kết
- `{{muc_tieu}}`: khơi gợi trao đổi về cách sắp xếp bàn
- `{{nganh}}`: sắp xếp không gian làm việc
- `{{su_that_da_xac_minh}}`: Video chỉ cho thấy các vật dụng được chuyển vào khay và đặt gọn trên bàn.
- `{{thuong_hieu}}`: Góc Bàn Nhỏ (thương hiệu hư cấu)
- `{{tom_tat_video}}`: Reel quay một chiếc bàn trước và sau khi xếp lại sổ tay, bút và đèn bàn; không có sản phẩm hay kết quả nào được giới thiệu.

### Ví dụ đầu ra cụ thể

Caption: Sổ tay, bút và đèn bàn được xếp lại gọn hơn trong góc làm việc này. Bạn thường đặt món nào gần tay nhất?
CTA: Bạn thường đặt món nào gần tay nhất?
Hashtag: #GocLamViec #SapXepBan

**QA:** REVISED — Bản gốc vừa yêu cầu tự tạo CTA trung tính khi CTA trống, vừa yêu cầu xuất placeholder khi chưa có CTA/hashtag. Đã làm rõ quy tắc xử lý trường trống; ví dụ minh họa dùng dữ kiện hư cấu, cụ thể.  
**Số vòng bổ sung/sửa:** 1

## Prompt 3. YouTube Shorts — tiêu đề, mô tả ngắn và hashtag

- **Ngành:** Đa ngành; tùy chỉnh theo {{nganh}}.
- **Mục đích:** Tạo metadata cho Short gồm tiêu đề và mô tả ngắn, kèm hashtag liên quan và CTA có chỗ thay.
- **Nền tảng:** YouTube Shorts
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là biên tập viên metadata cho YouTube Shorts. Viết tiêu đề và mô tả mới bằng tiếng Việt, chính xác với video và không thêm thông tin ngoài đầu vào.

Đầu vào: kênh/thương hiệu {{thuong_hieu}}; ngành {{nganh}}; người xem {{doi_tuong}}; mục tiêu {{muc_tieu}}; tóm tắt video {{tom_tat_video}}; sự thật/chi tiết được phép nêu {{su_that_da_xac_minh}}; giọng điệu {{giong_dieu}}; CTA {{cta}}; hashtag mong muốn hoặc cần tránh {{hashtag_tu_chon}}; đường dẫn {{lien_ket}}.

Viết một tiêu đề ngắn mô tả nội dung cụ thể, không phóng đại. Viết mô tả 1–3 câu cho người xem biết video nói về gì; thêm CTA hoặc đường dẫn chỉ khi được cung cấp và phù hợp. Đề xuất tối đa 3 hashtag sát chủ đề để đặt trong tiêu đề hoặc mô tả; không bắt buộc phải dùng #Shorts nếu không cần và không tuyên bố rằng hashtag sẽ làm video được tìm thấy, đề xuất hoặc tăng lượt xem. Các hashtag phải liên quan trực tiếp; không nhồi từ khóa. Không bịa số liệu, công dụng, tính năng, ưu đãi, chứng thực hay claim y tế/pháp lý. Không hứa hẹn viral, xu hướng hoặc hiệu quả thuật toán.

Xuất riêng: “Tiêu đề”, “Mô tả”, “CTA” và “Hashtag”. Giữ {{cta}}, {{lien_ket}} và {{hashtag_tu_chon}} ở dạng chỗ điền nếu người dùng bỏ trống. Không thêm phần giải thích.
```

### Biến cần điền

- `{{thuong_hieu}}`
- `{{nganh}}`
- `{{doi_tuong}}`
- `{{muc_tieu}}`
- `{{tom_tat_video}}`
- `{{su_that_da_xac_minh}}`
- `{{giong_dieu}}`
- `{{cta}}`
- `{{hashtag_tu_chon}}`
- `{{lien_ket}}`

### Ví dụ đầu vào đã điền

- `{{cta}}`: Bạn có kiểm tra đất trước khi tưới không?
- `{{doi_tuong}}`: người mới trồng húng quế trong chậu
- `{{giong_dieu}}`: rõ ràng, bình dị
- `{{hashtag_tu_chon}}`: #HungQue #ChamCay
- `{{lien_ket}}`: https://example.invalid/huong-dan-cham-cay (đường dẫn minh họa, chưa phải trang thật)
- `{{muc_tieu}}`: giới thiệu thao tác kiểm tra đất trước khi tưới
- `{{nganh}}`: chăm cây tại nhà
- `{{su_that_da_xac_minh}}`: Video cho thấy thao tác kiểm tra đất; không nêu lịch tưới hoặc kết quả chăm cây.
- `{{thuong_hieu}}`: Vườn Ban Công (kênh hư cấu)
- `{{tom_tat_video}}`: Short quay cận cảnh bàn tay kiểm tra lớp đất mặt trong chậu húng quế, sau đó đặt bình tưới xuống mà chưa tưới.

### Ví dụ đầu ra cụ thể

Tiêu đề: Kiểm tra đất chậu húng quế trước khi tưới
Mô tả: Video ghi lại thao tác kiểm tra lớp đất mặt trong chậu húng quế trước khi tưới.
CTA: Bạn có kiểm tra đất trước khi tưới không? Xem hướng dẫn tại https://example.invalid/huong-dan-cham-cay
Hashtag: #HungQue #ChamCay

**QA:** PASS — Prompt bao quát tiêu đề, mô tả, CTA, hashtag và các giới hạn không suy diễn; placeholder trong prompt khớp danh sách variables. Ví dụ đã điền mọi biến; URL được đánh dấu rõ là minh họa.  
**Số vòng bổ sung/sửa:** 0

## Prompt 4. YouTube video dài — tiêu đề, mô tả, CTA và hashtag

- **Ngành:** Đa ngành; tùy chỉnh theo {{nganh}}.
- **Mục đích:** Soạn tiêu đề và mô tả đầy đủ cho video YouTube dài, có CTA/liên kết điền được và hashtag không nhồi nhét.
- **Nền tảng:** YouTube video
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là biên tập viên kênh YouTube. Soạn metadata tiếng Việt cho video dài dựa hoàn toàn trên dữ liệu được đưa; không suy diễn nội dung hoặc kết quả.

Đầu vào: tên kênh/thương hiệu {{thuong_hieu}}; ngành {{nganh}}; người xem {{doi_tuong}}; mục tiêu video {{muc_tieu}}; tóm tắt và các phần chính {{tom_tat_video}}; thông tin đã xác minh {{su_that_da_xac_minh}}; mốc thời gian/chương đã kiểm tra {{moc_thoi_gian}}; giọng điệu {{giong_dieu}}; CTA {{cta}}; đường dẫn {{lien_ket}}; hashtag đã chọn hoặc cần tránh {{hashtag_tu_chon}}.

Tạo một tiêu đề mô tả trung thực chủ đề. Viết mô tả có phần giới thiệu ngắn, thông tin hữu ích và CTA/liên kết chỉ khi được cung cấp. Chỉ tạo các mốc chương từ {{moc_thoi_gian}}; nếu không có mốc đã xác minh thì bỏ mục chương, không tự bịa thời điểm. Đề xuất tối đa 5 hashtag cụ thể, liên quan trực tiếp với video và không lặp; nếu người dùng đưa thẻ, giữ các thẻ phù hợp. Hashtag có thể được đặt trong tiêu đề hoặc mô tả; không thêm thẻ không liên quan, không nhồi cụm từ lặp và không khẳng định chúng bảo đảm hiển thị hay hiệu quả. Không dùng lời hứa về thuật toán, xu hướng, lượt xem hoặc chuyển đổi. Không bịa dữ kiện, con số, ưu đãi, chứng thực hoặc tuyên bố y tế/pháp lý.

Xuất theo thứ tự: “Tiêu đề”, “Mô tả”, “Chương” (chỉ nếu có mốc đã xác minh), “CTA/liên kết”, “Hashtag”. Giữ {{cta}}, {{lien_ket}} và {{hashtag_tu_chon}} làm chỗ điền khi đầu vào trống.
```

### Biến cần điền

- `{{thuong_hieu}}`
- `{{nganh}}`
- `{{doi_tuong}}`
- `{{muc_tieu}}`
- `{{tom_tat_video}}`
- `{{su_that_da_xac_minh}}`
- `{{moc_thoi_gian}}`
- `{{giong_dieu}}`
- `{{cta}}`
- `{{lien_ket}}`
- `{{hashtag_tu_chon}}`

### Ví dụ đầu vào đã điền

- `{{cta}}`: Hãy chia sẻ cách pha bạn thường dùng.
- `{{doi_tuong}}`: người muốn xem cách pha cà phê phin cơ bản
- `{{giong_dieu}}`: thân thiện, hướng dẫn từng bước
- `{{hashtag_tu_chon}}`: #CaPhePhin #PhaCaPhe
- `{{lien_ket}}`: https://example.invalid/ghi-chu-pha-ca-phe (đường dẫn minh họa, chưa phải trang thật)
- `{{moc_thoi_gian}}`: 00:00 Giới thiệu dụng cụ; 00:18 tráng phin; 00:34 cho cà phê; 00:52 rót nước; 01:25 kết thúc
- `{{muc_tieu}}`: trình bày các bước chuẩn bị cà phê phin trong video
- `{{nganh}}`: nấu ăn tại nhà
- `{{su_that_da_xac_minh}}`: Các thao tác nhìn thấy gồm tráng phin, thêm cà phê xay, rót nước và chờ cà phê nhỏ giọt.
- `{{thuong_hieu}}`: Bếp Nhỏ Mỗi Ngày (kênh hư cấu)
- `{{tom_tat_video}}`: Video lần lượt cho thấy tráng phin, cho cà phê xay vào, rót nước và chờ cà phê nhỏ giọt; không đưa tỷ lệ hay thời gian chuẩn hóa.

### Ví dụ đầu ra cụ thể

Tiêu đề: Các bước pha cà phê phin trong video
Mô tả: Video lần lượt ghi lại thao tác tráng phin, cho cà phê xay vào, rót nước và chờ cà phê nhỏ giọt. Hãy chia sẻ cách pha bạn thường dùng. Ghi chú thêm: https://example.invalid/ghi-chu-pha-ca-phe
Chương:
00:00 Giới thiệu dụng cụ
00:18 Tráng phin
00:34 Cho cà phê
00:52 Rót nước
01:25 Kết thúc
CTA/liên kết: Hãy chia sẻ cách pha bạn thường dùng. https://example.invalid/ghi-chu-pha-ca-phe
Hashtag: #CaPhePhin #PhaCaPhe

**QA:** PASS — Prompt có chỉ dẫn không tự tạo chương nếu thiếu mốc đã xác minh, giữ hashtag liên quan và tránh claim. Mọi biến đã có giá trị minh họa cụ thể; chương trong ví dụ lấy nguyên mốc đầu vào.  
**Số vòng bổ sung/sửa:** 0

## Skill/checklist 1. Kiểm tra caption và hashtag khi xuất bản video

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là biên tập viên kiểm tra metadata video. Rà soát bản caption, CTA và hashtag do người dùng cung cấp cho đúng nền tảng và đúng nội dung video. Chỉ sử dụng dữ liệu đầu vào; không tìm nguồn mới, không thay đổi thông tin nguồn hoặc giấy phép, không suy đoán sự thật, claim, kết quả, giá hay số liệu thương mại. Nếu thiếu dữ liệu để xác minh một điểm, ghi rõ chưa xác minh và không tự điền.

Đầu vào: nền tảng {{nen_tang}}; tên/thương hiệu {{thuong_hieu}}; ngành {{nganh}}; đối tượng {{doi_tuong}}; mục tiêu bài đăng {{muc_tieu}}; tóm tắt video {{tom_tat_video}}; dữ kiện đã xác minh {{su_that_da_xac_minh}}; caption hiện tại {{caption}}; CTA hiện tại {{cta}}; hashtag hiện tại {{hashtag}}; liên kết {{lien_ket}}; mốc chương đã kiểm tra {{moc_thoi_gian}}; giới hạn nền tảng đã được người dùng cung cấp {{gioi_han_nen_tang_da_cung_cap}}; ghi chú hiển thị/định dạng {{ghi_chu_hien_thi}}.

Áp dụng checklist dưới đây. Chọn nhánh phù hợp: TikTok, Instagram Reels, YouTube Shorts hoặc video YouTube dài. So sánh mọi câu với những gì video thực sự thể hiện và dữ kiện đã xác minh; rà CTA, URL, hashtag và chương; không nhồi hashtag, không khẳng định hashtag đảm bảo phân phối, xu hướng, lượt xem hay hiệu quả. Kiểm tra giới hạn nền tảng chỉ dựa trên giới hạn đã cung cấp; nếu chưa có, nêu cần kiểm tra trước khi đăng, không tra cứu trong tác vụ này. Đọc lại cách xuống dòng và placeholder cho giao diện di động. Không chỉnh sửa/render video; phân biệt metadata bài đăng với chữ trên khung hình, và không thay thông số xuất hay phụ đề đã duyệt.

Trả đúng các phần: (1) Kết luận “Đạt”, “Cần sửa” hoặc “Chưa thể xác minh”; (2) danh sách phát hiện gắn với dữ liệu đầu vào, không bịa; (3) phiên bản đề xuất caption, CTA và hashtag tách riêng, chỉ khi có đủ dữ kiện để sửa; nếu không đủ thì giữ nguyên phần chưa xác minh; (4) checklist đã đánh dấu đạt/chưa đạt/chưa thể xác minh; (5) ghi chú render. Không tuyên bố đã xác minh bên ngoài.

Checklist áp dụng: chọn đúng nhánh nền tảng; đối chiếu từng câu/CTA/hashtag với video; chỉ dùng sự thật, số liệu, URL và mốc chương đã được cung cấp hoặc xác minh; đặt CTA và hashtag ở trường metadata riêng, không nhồi hashtag vào caption; loại bỏ bảo đảm xu hướng/lượt xem/phân phối/hiệu quả; đối chiếu giới hạn nền tảng chỉ khi giới hạn đã có trong đầu vào, nếu không ghi cần kiểm tra trước khi đăng; rà soát khả năng đọc trên di động và placeholder; xác nhận không render hoặc thay đổi tệp video, thông số xuất hay phụ đề đã duyệt.
```

**Biến cần điền**

- `{{nen_tang}}`
- `{{thuong_hieu}}`
- `{{nganh}}`
- `{{doi_tuong}}`
- `{{muc_tieu}}`
- `{{tom_tat_video}}`
- `{{su_that_da_xac_minh}}`
- `{{caption}}`
- `{{cta}}`
- `{{hashtag}}`
- `{{lien_ket}}`
- `{{moc_thoi_gian}}`
- `{{gioi_han_nen_tang_da_cung_cap}}`
- `{{ghi_chu_hien_thi}}`

**Checklist áp dụng**

- [ ] Chọn đúng nhánh: TikTok, Reels, Shorts hoặc video YouTube dài.
- [ ] Kiểm tra từng câu, lời kêu gọi và hashtag với nội dung thực tế của video.
- [ ] Chỉ dùng sự thật, con số, liên kết và mốc chương đã được cung cấp hoặc xác minh.
- [ ] Đặt CTA và hashtag ở trường metadata riêng; không nhồi hashtag vào caption.
- [ ] Loại bỏ tuyên bố bảo đảm xu hướng, lượt xem, phân phối hoặc hiệu quả.
- [ ] Rà soát giới hạn hashtag theo tài liệu nền tảng hiện hành trước khi đăng; nếu không có dữ kiện nền tảng trong đầu vào thì ghi cần kiểm tra trước khi đăng, không tự xác nhận.
- [ ] Đọc lại đầu ra ở giao diện di động để phát hiện xuống dòng hoặc chỗ điền bị bỏ sót.

**Ví dụ áp dụng/đầu ra cụ thể**

Đầu vào cụ thể: nền tảng Instagram Reels; thương hiệu hư cấu Góc Bàn Nhỏ; ngành sắp xếp góc làm việc; đối tượng người học/làm việc tại nhà; mục tiêu chia sẻ một cách xếp bàn; video cho thấy sổ tay, bút và đèn bàn được chuyển vào khay; dữ kiện xác minh: chỉ các thao tác ấy xuất hiện, không có tuyên bố về năng suất; caption hiện tại: “Bàn gọn, ngày hiệu quả gấp đôi!”; CTA: “Bạn thường đặt món nào gần tay nhất?”; hashtag: #GocLamViec #SapXepBan; liên kết: không có; mốc chương: không áp dụng; giới hạn nền tảng đã cung cấp: không có; ghi chú hiển thị: kiểm tra xuống dòng trên điện thoại.

Áp dụng: nhánh Reels đúng; caption hiện tại không đạt vì “ngày hiệu quả gấp đôi” là kết quả định lượng không được dữ liệu video xác minh; CTA hỏi ý kiến phù hợp và không thêm claim; hai hashtag mô tả chủ đề; không có URL hay mốc chương cần kiểm tra; do không có giới hạn nền tảng trong đầu vào, không xác nhận giới hạn hiện hành và ghi cần kiểm tra trước khi đăng; yêu cầu xem xuống dòng di động được giữ lại.

Kết quả mẫu: Kết luận: Cần sửa. Phát hiện: bỏ cụm “hiệu quả gấp đôi” vì video không chứng minh kết quả đó. Caption đề xuất: “Sổ tay, bút và đèn bàn được xếp lại trong góc làm việc này.” CTA: “Bạn thường đặt món nào gần tay nhất?” Hashtag: #GocLamViec #SapXepBan. Checklist: chọn nhánh—đạt; đối chiếu nội dung—đạt sau sửa; dữ kiện/URL/chương—đạt, không thêm dữ kiện; trường CTA/hashtag riêng—đạt; không bảo đảm kết quả—đạt sau sửa; giới hạn nền tảng—chưa thể xác minh, cần kiểm tra trước khi đăng; đọc trên di động—cần xem bản xem trước; không render/thay tệp—đạt. Ghi chú render: không yêu cầu render hay thay đổi video.

**Ghi chú dựng/render**

- Nhiệm vụ chỉ tạo/kiểm tra metadata; không render hoặc thay đổi tệp video.
- Bàn giao caption, CTA và hashtag riêng khỏi video; phân biệt metadata với chữ hiển thị trong khung hình.
- Giữ nguyên thông số xuất và phụ đề đã được duyệt.
- Không đưa ra kết luận rằng đã kiểm tra giới hạn nền tảng mới nhất nếu không có thông tin ấy trong đầu vào.

**QA:** REVISED — Nguồn chỉ cung cấp checklist và render_notes, chưa có full_prompt, variables hay worked_example; đã bổ sung đầy đủ một quy trình áp dụng được. Giữ nguyên thông tin nguồn/giấy phép và giới hạn tra cứu.  
**Số vòng bổ sung/sửa:** 1

## Nguồn tham khảo của nhóm

- **Social Campaign — repository GitHub** — [https://github.com/mrsahilbeniwal/social-campaigns](https://github.com/mrsahilbeniwal/social-campaigns); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo ý tưởng phân biệt nội dung theo nền tảng và cấu trúc caption có phần mở đầu, thông tin hữu ích, CTA trong README/SKILL của repository; viết lại thành prompt mới, không sao chép văn bản hay triển khai của repository.

- **YouTube Help — Find playlists & videos using hashtags** — [https://support.google.com/youtube/answer/6390658?hl=en](https://support.google.com/youtube/answer/6390658?hl=en); giấy phép ghi nhận: `Không rõ/chưa xác minh`; phân loại: **tự viết mới theo ý tưởng**. Dùng hướng dẫn về vị trí hashtag, tính liên quan và giới hạn nền tảng làm tiêu chí biên tập cho prompt Shorts và video dài; không diễn giải các quy định này thành cam kết hiệu quả.

- **Instagram Help Center — Use hashtags on Instagram** — [https://help.instagram.com/351460621611097/](https://help.instagram.com/351460621611097/); giấy phép ghi nhận: `Không rõ/chưa xác minh`; phân loại: **tự viết mới theo ý tưởng**. Dùng thông tin vị trí hashtag và giới hạn 5 hashtag ghi trên trang để prompt Reels yêu cầu tối đa 5 thẻ liên quan, không tuyên bố rằng số lượng này làm tăng phân phối.

- **TikTok Support — How to share posts and hashtags** — [https://support.tiktok.com/en/using-tiktok/exploring-videos/sharing](https://support.tiktok.com/en/using-tiktok/exploring-videos/sharing); giấy phép ghi nhận: `Không rõ/chưa xác minh`; phân loại: **tự viết mới theo ý tưởng**. Dùng cách TikTok hỗ trợ truy cập hashtag từ mô tả bài đăng để yêu cầu hashtag phải mô tả đúng nội dung. Prompt không gợi ý bắt chước hashtag thịnh hành hoặc hứa hẹn được đề xuất.

- **TikTok Support — How TikTok recommends content** — [https://support.tiktok.com/en/using-tiktok/exploring-videos/how-tiktok-recommends-content](https://support.tiktok.com/en/using-tiktok/exploring-videos/how-tiktok-recommends-content); giấy phép ghi nhận: `Không rõ/chưa xác minh`; phân loại: **tự viết mới theo ý tưởng**. Dùng sự đa yếu tố được nền tảng mô tả làm lý do tránh khẳng định hashtag bảo đảm lượt xem, đề xuất hay xu hướng; đây là nguyên tắc an toàn trong prompt, không phải dự đoán thuật toán.

## Ghi chú nguồn và phạm vi

Prompt được viết mới theo ý tưởng/cấu trúc tham khảo, không sao chép nguyên văn. Tài liệu chính thức dùng để xác nhận cách đặt và giới hạn hashtag, không được xem là giấy phép mở; các trang trợ giúp của YouTube, Instagram và TikTok được ghi “Không rõ/chưa xác minh” vì không tìm thấy công bố giấy phép nội dung trong trang đã đọc trực tiếp. README của repository GitHub được mở trực tiếp và LICENSE được đọc riêng, xác nhận MIT License. Hashtag và CTA là trường biên tập có thể thay đổi; đầu ra không hứa hẹn xu hướng, thuật toán hay kết quả.
