# Voiceover

Mẫu thoại lồng tiếng theo giọng điệu

**ID nhóm:** `voiceover`  
**Số prompt đạt:** 13  
**Số skill/checklist đạt:** 0  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Hài hước — cú chốt nhẹ

- **Ngành:** Mẫu đa ngành
- **Mục đích:** Viết lời voiceover vui, duyên, không hạ thấp người nghe; dùng cho video giới thiệu hoặc tình huống đời thường.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook video
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Hãy viết lời lồng tiếng tiếng Việt cho {{ngành}} về {{sản_phẩm_hoặc_dịch_vụ}}. Khán giả: {{khán_giả}}. Mục tiêu: {{mục_tiêu}}. Giọng hài hước nhẹ, tự nhiên, có một quan sát bất ngờ và một cú chốt duyên nhưng không mỉa mai khách hàng, không chế giễu ngoại hình/nhóm người, không bịa công dụng. Chỉ dùng dữ kiện trong {{thông_tin_đã_xác_minh}}; dữ kiện thiếu thì bỏ qua hoặc hỏi lại. Thời lượng {{thời_lượng}}; nền tảng {{nền_tảng}}. Trả một bản đọc được thành tiếng, câu ngắn, thêm chỉ dẫn ngắt nhịp trong ngoặc vuông nếu hữu ích, kết bằng {{CTA}} nếu có. Không khẳng định hiệu quả hay số liệu không được cung cấp.
```

### Biến cần điền

- `{{ngành}}`
- `{{sản_phẩm_hoặc_dịch_vụ}}`
- `{{khán_giả}}`
- `{{mục_tiêu}}`
- `{{thông_tin_đã_xác_minh}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`
- `{{CTA}}`

### Ví dụ đầu vào đã điền

- `CTA`: xem thông tin sản phẩm tại kênh chính thức
- `khán_giả`: người thường làm việc tại bàn
- `mục_tiêu`: giới thiệu khay một cách vui vẻ
- `ngành`: đồ dùng bàn làm việc
- `nền_tảng`: TikTok
- `sản_phẩm_hoặc_dịch_vụ`: khay đựng bút bằng gỗ
- `thông_tin_đã_xác_minh`: khay gỗ có hai ngăn; dùng để đặt bút và giấy ghi chú
- `thời_lượng`: 20 giây

### Ví dụ đầu ra cụ thể

Bàn làm việc có một khả năng kỳ lạ: cây bút vừa đặt xuống đã bắt đầu cuộc sống riêng. Đây là khay gỗ hai ngăn, để bút và giấy ghi chú cùng một chỗ. Không hứa sẽ dọn hộ cả căn phòng, nhưng ít nhất cây bút có địa chỉ rõ ràng. Xem thông tin sản phẩm tại kênh chính thức.

**QA:** PASS — Prompt nguyên trạng đã nêu đủ bối cảnh, ràng buộc dữ kiện và hình thức lời đọc; ví dụ đã điền cụ thể các biến và là lời đọc hoàn chỉnh.  
**Số vòng bổ sung/sửa:** 0

## Prompt 2. Chuyên gia — giải thích dễ hiểu

- **Ngành:** Mẫu đa ngành
- **Mục đích:** Tạo voiceover cung cấp thông tin theo giọng am hiểu, bình tĩnh; không giả nhận bằng cấp hay tư cách chuyên môn.
- **Nền tảng:** YouTube Shorts, TikTok, Instagram Reels, video website
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Soạn lời voiceover tiếng Việt về {{chủ_đề}} trong ngành {{ngành}}, hướng đến {{khán_giả}}. Giọng điềm tĩnh, rõ ràng, giải thích thuật ngữ bằng ngôn ngữ phổ thông; không tự nhận chứng chỉ, chức danh hay trải nghiệm. Chỉ dùng dữ liệu trong {{nguồn_thông_tin_đã_duyệt}} và {{chi_tiết_sản_phẩm_đã_xác_minh}}. Không tự bổ sung số liệu, kết quả, claim y tế/pháp lý, cam kết hay so sánh hơn nhất. Bố cục: câu dẫn nêu vấn đề, 2–3 ý giải thích, kết bằng {{CTA}} hoặc lời nhắc kiểm tra thông tin. Thời lượng {{thời_lượng}}; nền tảng {{nền_tảng}}. Viết câu dễ đọc, có nhịp nghỉ; ghi [nhấn nhẹ] khi cần.
```

### Biến cần điền

- `{{chủ_đề}}`
- `{{ngành}}`
- `{{khán_giả}}`
- `{{nguồn_thông_tin_đã_duyệt}}`
- `{{chi_tiết_sản_phẩm_đã_xác_minh}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: đọc nhãn và hướng dẫn của mẫu bạn đang xem
- `chi_tiết_sản_phẩm_đã_xác_minh`: mẫu minh họa có nắp vặn; nhãn hướng dẫn rửa thân bình bằng tay
- `chủ_đề`: cách chọn bình giữ nhiệt
- `khán_giả`: người đang cân nhắc mua bình cá nhân
- `nguồn_thông_tin_đã_duyệt`: tài liệu hướng dẫn của nhà sản xuất nói người dùng cần đọc thông tin dung tích và cách vệ sinh trên nhãn của từng mẫu
- `ngành`: đồ gia dụng
- `nền_tảng`: YouTube Shorts
- `thời_lượng`: 25 giây

### Ví dụ đầu ra cụ thể

Khi chọn bình giữ nhiệt, đừng chỉ nhìn vào kiểu dáng. Trước hết, hãy xem dung tích ghi trên nhãn để biết mẫu đó có phù hợp với nhu cầu mang theo của bạn không. Tiếp theo, kiểm tra cách vệ sinh; hướng dẫn của mẫu minh họa này ghi rửa thân bình bằng tay. Cuối cùng, xem cách đóng nắp và thông tin sử dụng đi kèm. Mỗi mẫu có hướng dẫn riêng, vì vậy hãy đọc nhãn của mẫu bạn đang cân nhắc.

**QA:** PASS — Cấu trúc câu dẫn, giải thích và nhắc CTA/thông tin được prompt quy định rõ; ví dụ dùng dữ kiện minh họa cụ thể, không đưa claim hay số liệu ngoài đầu vào.  
**Số vòng bổ sung/sửa:** 0

## Prompt 3. Kể chuyện — một khoảnh khắc, một ý

- **Ngành:** Mẫu đa ngành
- **Mục đích:** Dựng voiceover theo lối kể chuyện ngắn, tạo mạch cảm xúc nhưng tránh bịa trải nghiệm thực tế.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, video thương hiệu
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Viết lời voiceover tiếng Việt theo phong cách kể chuyện cho {{ngành}} và {{sản_phẩm_hoặc_dịch_vụ}}. Bối cảnh được phép dùng: {{bối_cảnh_được_cung_cấp}}. Nhân vật/trải nghiệm có thật chỉ được kể nếu xuất hiện trong {{trải_nghiệm_được_chấp_thuận}}; nếu trống, kể ở ngôi quan sát hoặc dùng tình huống minh họa rõ là giả định. Tạo mở đầu gợi tò mò, một khoảnh khắc cụ thể, chuyển ý tự nhiên tới thông tin đã xác minh {{thông_tin_đã_xác_minh}}, rồi kết nhẹ bằng {{CTA}}. Giọng {{sắc_thái}}; thời lượng {{thời_lượng}}; nền tảng {{nền_tảng}}. Không thêm kết quả, lời chứng thực hoặc dữ kiện không được cung cấp.
```

### Biến cần điền

- `{{ngành}}`
- `{{sản_phẩm_hoặc_dịch_vụ}}`
- `{{bối_cảnh_được_cung_cấp}}`
- `{{trải_nghiệm_được_chấp_thuận}}`
- `{{thông_tin_đã_xác_minh}}`
- `{{sắc_thái}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`
- `{{CTA}}`

### Ví dụ đầu vào đã điền

- `CTA`: xem thông tin sản phẩm tại kênh chính thức
- `bối_cảnh_được_cung_cấp`: một góc bàn học có sổ và bút; tình huống giả định, không phải lời kể khách hàng
- `ngành`: đồ dùng học tập
- `nền_tảng`: Instagram Reels
- `sản_phẩm_hoặc_dịch_vụ`: sổ ghi chú bìa vải
- `sắc_thái`: ấm áp, tĩnh lặng
- `thông_tin_đã_xác_minh`: sổ có bìa vải màu xanh rêu và giấy kẻ ngang
- `thời_lượng`: 25 giây
- `trải_nghiệm_được_chấp_thuận`: không có trải nghiệm thực tế được chấp thuận; dùng ngôi quan sát và nêu rõ tình huống minh họa

### Ví dụ đầu ra cụ thể

Một góc bàn yên tĩnh, một trang giấy còn trống. Trong tình huống minh họa này, ai đó đặt chiếc sổ bìa vải xanh rêu cạnh cây bút, rồi bắt đầu ghi lại điều cần nhớ. Sổ có giấy kẻ ngang — một chi tiết nhìn thấy rõ trên trang mở ra. Đôi khi, câu chuyện chỉ bắt đầu bằng một dòng đầu tiên. Xem thông tin sản phẩm tại kênh chính thức.

**QA:** PASS — Prompt đã phân định rõ trải nghiệm thật với tình huống giả định; ví dụ cụ thể, không tự nhận chứng thực hoặc bịa kết quả.  
**Số vòng bổ sung/sửa:** 0

## Prompt 4. Khuyến mãi — ưu đãi nói rõ điều kiện

- **Ngành:** Mẫu đa ngành
- **Mục đích:** Viết lời quảng bá ưu đãi ngắn, nêu đúng nội dung, hạn dùng và điều kiện do người dùng cung cấp.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook video, quảng cáo video
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Tạo voiceover tiếng Việt cho ưu đãi của {{thương_hiệu}} về {{sản_phẩm_hoặc_dịch_vụ}}. Dữ kiện duy nhất được dùng: {{mức_ưu_đãi_đã_duyệt}}, {{thời_hạn}}, {{điều_kiện_áp_dụng}}, {{nơi_áp_dụng}}. Nếu trường nào trống, không tự đoán và không nhắc đến. Mở bằng câu thu hút không gây hiểu lầm, nói rõ ưu đãi và điều kiện bằng lời dễ nghe, chốt {{CTA}}. Giọng {{giọng_điệu}}; thời lượng {{thời_lượng}}; nền tảng {{nền_tảng}}. Không dùng khan hiếm giả, cam kết kết quả, giá gốc không được xác minh hoặc câu như “tốt nhất” nếu không có căn cứ.
```

### Biến cần điền

- `{{thương_hiệu}}`
- `{{sản_phẩm_hoặc_dịch_vụ}}`
- `{{mức_ưu_đãi_đã_duyệt}}`
- `{{thời_hạn}}`
- `{{điều_kiện_áp_dụng}}`
- `{{nơi_áp_dụng}}`
- `{{CTA}}`
- `{{giọng_điệu}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: kiểm tra thông tin hiện hành trên kênh chính thức của thương hiệu
- `giọng_điệu`: thân thiện, rõ ràng
- `mức_ưu_đãi_đã_duyệt`: chưa có ưu đãi được xác minh
- `nơi_áp_dụng`: chưa cung cấp
- `nền_tảng`: Facebook video
- `sản_phẩm_hoặc_dịch_vụ`: sổ bìa vải
- `thương_hiệu`: Tiệm Mây (thương hiệu hư cấu dùng minh họa)
- `thời_hạn`: chưa cung cấp
- `thời_lượng`: 20 giây
- `điều_kiện_áp_dụng`: chưa cung cấp

### Ví dụ đầu ra cụ thể

Bạn đang xem sổ bìa vải của Tiệm Mây. Hiện chưa có thông tin ưu đãi, thời hạn hay điều kiện áp dụng được xác minh trong nội dung này, nên mình không đưa ra mức giảm hoặc lời hứa khuyến mãi. Hãy kiểm tra thông tin hiện hành trên kênh chính thức của thương hiệu trước khi quyết định.

**QA:** PASS — Prompt đã quy định cách xử lý trường trống và cấm khan hiếm giả; ví dụ minh họa không tự dựng mức giảm, giá, thời hạn hay điều kiện thương mại.  
**Số vòng bổ sung/sửa:** 0

## Prompt 5. UGC/chân thật — không giả làm khách hàng

- **Ngành:** Mẫu đa ngành
- **Mục đích:** Viết voiceover gần gũi như nội dung do người dùng tạo, nhưng không bịa trải nghiệm hay lời chứng thực.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, video social
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Hãy viết voiceover tiếng Việt kiểu UGC tự nhiên về {{sản_phẩm_hoặc_dịch_vụ}} cho {{khán_giả}}. Dùng đúng trải nghiệm thật trong {{ghi_chép_trải_nghiệm_được_chấp_thuận}}; chỉ dùng ngôi thứ nhất nếu đây là lời kể của người thực sự có trải nghiệm và đã duyệt. Nếu không có ghi chép, chuyển sang lời giới thiệu trung tính kiểu “mình đang xem/thử tìm hiểu”, không dựng lời chứng thực. Chi tiết sản phẩm chỉ lấy từ {{dữ_kiện_đã_xác_minh}}. Câu văn đời thường, có một nhận xét cụ thể và kết bằng {{CTA}}; không hứa hẹn, không khẳng định kết quả phổ quát. Thời lượng {{thời_lượng}}, nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{sản_phẩm_hoặc_dịch_vụ}}`
- `{{khán_giả}}`
- `{{ghi_chép_trải_nghiệm_được_chấp_thuận}}`
- `{{dữ_kiện_đã_xác_minh}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: xem thông tin mẫu tại kênh chính thức
- `dữ_kiện_đã_xác_minh`: mẫu minh họa có thân kẹp bàn, đầu đèn điều chỉnh được và công tắc trên dây
- `ghi_chép_trải_nghiệm_được_chấp_thuận`: không có ghi chép trải nghiệm hoặc người kể thật được duyệt
- `khán_giả`: người cần thêm ánh sáng tại góc học tập
- `nền_tảng`: TikTok
- `sản_phẩm_hoặc_dịch_vụ`: đèn bàn kẹp cạnh bàn
- `thời_lượng`: 20 giây

### Ví dụ đầu ra cụ thể

Mình đang tìm hiểu một chiếc đèn bàn kẹp cạnh bàn cho góc học tập. Theo thông tin của mẫu này, đèn có thân kẹp, đầu đèn điều chỉnh được và công tắc nằm trên dây. Mình chưa dùng thử nên không thể kể trải nghiệm cá nhân; đây chỉ là phần giới thiệu theo thông tin được cung cấp. Nếu bạn cũng đang tham khảo, xem thông tin mẫu tại kênh chính thức.

**QA:** PASS — Prompt nêu rõ điều kiện dùng ngôi thứ nhất và phương án trung tính khi thiếu trải nghiệm; lời mẫu không giả làm khách hàng.  
**Số vòng bổ sung/sửa:** 0

## Prompt 6. F&B — mô tả món và dịp thưởng thức

- **Ngành:** F&B / nhà hàng / đồ uống
- **Mục đích:** Giới thiệu món, nguyên liệu hoặc trải nghiệm tại quán bằng voiceover hấp dẫn nhưng không thổi phồng thành phần hay công dụng.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook video
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Viết lời voiceover tiếng Việt cho {{tên_món_hoặc_sản_phẩm}} của {{thương_hiệu_quán}}. Giọng {{giọng_điệu}}; hướng tới {{khán_giả}}. Chỉ mô tả nguyên liệu, khẩu phần, giá, lựa chọn ăn kiêng và giờ phục vụ nếu có trong {{thông_tin_quán_đã_xác_minh}}. Không suy diễn thành phần, dị ứng, dinh dưỡng, lợi ích sức khỏe hoặc mức độ ngon nhất. Bắt đầu bằng chi tiết hình ảnh/âm thanh có thể quay được từ {{cảnh_quay}}, nối tới điểm nổi bật đã xác nhận và kết bằng {{CTA}}. Thời lượng {{thời_lượng}}; nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{tên_món_hoặc_sản_phẩm}}`
- `{{thương_hiệu_quán}}`
- `{{giọng_điệu}}`
- `{{khán_giả}}`
- `{{thông_tin_quán_đã_xác_minh}}`
- `{{cảnh_quay}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: xem thực đơn tại kênh chính thức của quán
- `cảnh_quay`: đá được cho vào ly, sau đó rót trà màu hổ phách và đặt lát cam lên miệng ly
- `giọng_điệu`: tươi sáng, gần gũi
- `khán_giả`: người xem video giới thiệu thực đơn
- `nền_tảng`: Instagram Reels
- `thông_tin_quán_đã_xác_minh`: mô tả trên thực đơn ghi trà, đào và cam; không có thông tin dị ứng hoặc dinh dưỡng
- `thương_hiệu_quán`: Quán Lá (tên hư cấu dùng minh họa)
- `thời_lượng`: 20 giây
- `tên_món_hoặc_sản_phẩm`: trà đào cam

### Ví dụ đầu ra cụ thể

Đá chạm thành ly, rồi sắc trà màu hổ phách dần hiện lên trong khung hình. Đây là trà đào cam của Quán Lá; thực đơn mô tả món có trà, đào và cam. Một lát cam được đặt lên miệng ly, hoàn thiện cảnh quay. Xem thực đơn tại kênh chính thức của quán.

**QA:** PASS — Prompt đủ yêu cầu gắn lời đọc với cảnh quay và chỉ dùng dữ liệu quán đã xác minh; mẫu tránh suy diễn khẩu vị, dinh dưỡng và dị ứng.  
**Số vòng bổ sung/sửa:** 0

## Prompt 7. Thời trang — phối đồ theo dịp

- **Ngành:** Thời trang
- **Mục đích:** Tạo lời đọc giới thiệu trang phục, chất liệu và cách phối theo thông tin sản phẩm được duyệt.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, video cửa hàng trực tuyến
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Soạn voiceover tiếng Việt giới thiệu {{tên_sản_phẩm}} của {{thương_hiệu}} cho dịp {{dịp_sử_dụng}}. Giọng {{giọng_điệu}}. Chỉ đưa chất liệu, màu, kích cỡ, hướng dẫn bảo quản và tình trạng hàng nếu có trong {{thông_số_đã_xác_minh}}. Không phán xét vóc dáng, không hứa rằng món đồ phù hợp với mọi người, không tự bịa tính năng hoặc độ bền. Mô tả những gì người xem thấy trong {{cảnh_quay}}, thêm gợi ý phối đồ như lựa chọn cá nhân, kết bằng {{CTA}}. Thời lượng {{thời_lượng}}, nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{tên_sản_phẩm}}`
- `{{thương_hiệu}}`
- `{{dịp_sử_dụng}}`
- `{{giọng_điệu}}`
- `{{thông_số_đã_xác_minh}}`
- `{{cảnh_quay}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: xem bảng thông tin sản phẩm tại kênh chính thức
- `cảnh_quay`: áo được treo trên móc, máy quay lướt qua hàng cúc và phần tay áo
- `dịp_sử_dụng`: một buổi gặp bạn cuối tuần
- `giọng_điệu`: thư thái, tinh tế
- `nền_tảng`: video cửa hàng trực tuyến
- `thông_số_đã_xác_minh`: thân áo bằng cotton; màu xanh nhạt; có hàng cúc phía trước
- `thương_hiệu`: Nếp (thương hiệu hư cấu dùng minh họa)
- `thời_lượng`: 20 giây
- `tên_sản_phẩm`: áo sơ mi tay dài

### Ví dụ đầu ra cụ thể

Cho buổi gặp bạn cuối tuần, đây là chiếc sơ mi tay dài màu xanh nhạt của Nếp. Khung hình lướt qua hàng cúc phía trước và phần tay áo; thông tin sản phẩm ghi thân áo bằng cotton. Nếu thích cách phối giản dị, bạn có thể kết hợp cùng quần tối màu — một gợi ý phong cách, không phải quy tắc. Xem bảng thông tin sản phẩm tại kênh chính thức.

**QA:** PASS — Prompt hoàn chỉnh về thông số, cảnh quay, giới hạn claim và CTA; gợi ý phối được trình bày như lựa chọn cá nhân, không đánh giá vóc dáng.  
**Số vòng bổ sung/sửa:** 0

## Prompt 8. Mỹ phẩm — giới thiệu theo thông tin nhãn

- **Ngành:** Mỹ phẩm / chăm sóc cá nhân
- **Mục đích:** Viết voiceover giới thiệu sản phẩm và cách dùng theo nhãn, tránh claim điều trị hoặc đảm bảo kết quả.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, video thương mại điện tử
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Viết voiceover tiếng Việt cho {{tên_sản_phẩm}} của {{thương_hiệu}}. Đối tượng và bối cảnh dùng: {{bối_cảnh_sử_dụng}}. Chỉ nêu thành phần, hướng dẫn, cảnh báo và đặc tính nếu được ghi trong {{nhãn_và_tài_liệu_đã_duyệt}}. Không chẩn đoán, không claim y tế, không hứa hiệu quả hoặc kết quả giống nhau cho mọi người; không khẳng định sản phẩm an toàn cho trường hợp cụ thể nếu không có dữ liệu. Giọng {{giọng_điệu}}, nói rõ đây là giới thiệu thông tin. Kết bằng {{CTA}}; độ dài {{thời_lượng}}; nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{tên_sản_phẩm}}`
- `{{thương_hiệu}}`
- `{{bối_cảnh_sử_dụng}}`
- `{{nhãn_và_tài_liệu_đã_duyệt}}`
- `{{giọng_điệu}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: đọc đầy đủ nhãn và hướng dẫn sử dụng trước khi dùng
- `bối_cảnh_sử_dụng`: video đặt sản phẩm cạnh bồn rửa trong phòng tắm
- `giọng_điệu`: bình tĩnh, rõ ràng
- `nhãn_và_tài_liệu_đã_duyệt`: nhãn ghi sản phẩm dùng để làm sạch da mặt; hướng dẫn tạo bọt với nước rồi rửa lại; không cung cấp thông tin điều trị hay kết quả
- `nền_tảng`: video thương mại điện tử
- `thương_hiệu`: Lá Non (thương hiệu hư cấu dùng minh họa)
- `thời_lượng`: 20 giây
- `tên_sản_phẩm`: sữa rửa mặt dịu nhẹ

### Ví dụ đầu ra cụ thể

Trong khung hình là sữa rửa mặt dịu nhẹ của Lá Non. Theo nhãn được cung cấp, sản phẩm dùng để làm sạch da mặt; hướng dẫn ghi tạo bọt với nước rồi rửa lại. Đây là phần giới thiệu thông tin nhãn, không phải tư vấn hay cam kết về kết quả trên da. Hãy đọc đầy đủ nhãn và hướng dẫn sử dụng trước khi dùng.

**QA:** PASS — Prompt có giới hạn rõ cho claim mỹ phẩm và yêu cầu bám nhãn; mẫu không thêm lời hứa hiệu quả, chẩn đoán hoặc tuyên bố điều trị.  
**Số vòng bổ sung/sửa:** 0

## Prompt 9. Mẹ-bé — thông tin sản phẩm rõ ràng

- **Ngành:** Mẹ và bé
- **Mục đích:** Giới thiệu đồ dùng hoặc dịch vụ cho gia đình bằng ngôn ngữ ấm áp, thận trọng và không thay thế tư vấn chuyên môn.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook video, video cửa hàng trực tuyến
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Tạo voiceover tiếng Việt về {{tên_sản_phẩm_hoặc_dịch_vụ}} cho {{nhóm_người_chăm_sóc}}. Giọng {{giọng_điệu}} ấm áp, tôn trọng, không gây cảm giác tội lỗi hay tạo áp lực lên cha mẹ. Chỉ nêu độ tuổi/đối tượng sử dụng, vật liệu, cách dùng, cảnh báo và chứng nhận nếu đã xác minh trong {{tài_liệu_sản_phẩm}}. Không đưa lời khuyên y tế, phát triển trẻ, an toàn hay pháp lý vượt ngoài nguồn đã duyệt; không tuyên bố phù hợp cho mọi trẻ. Gắn lời đọc với {{cảnh_quay}}, nêu {{điểm_thông_tin_chính}} và kết bằng {{CTA}}. Thời lượng {{thời_lượng}}, nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{tên_sản_phẩm_hoặc_dịch_vụ}}`
- `{{nhóm_người_chăm_sóc}}`
- `{{giọng_điệu}}`
- `{{tài_liệu_sản_phẩm}}`
- `{{cảnh_quay}}`
- `{{điểm_thông_tin_chính}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: đọc thông tin sản phẩm và hướng dẫn của nhà sản xuất
- `cảnh_quay`: tay người lớn mở nắp hộp và lấy một chiếc khăn sạch
- `giọng_điệu`: ấm áp, tôn trọng
- `nhóm_người_chăm_sóc`: người chăm sóc trẻ nhỏ
- `nền_tảng`: video cửa hàng trực tuyến
- `thời_lượng`: 20 giây
- `tài_liệu_sản_phẩm`: tài liệu minh họa ghi hộp có vỏ vải màu kem, nắp mở phía trên; không có thông tin chứng nhận hoặc hướng dẫn an toàn cho trẻ
- `tên_sản_phẩm_hoặc_dịch_vụ`: hộp đựng khăn vải
- `điểm_thông_tin_chính`: vỏ vải màu kem và nắp mở phía trên

### Ví dụ đầu ra cụ thể

Trong khung hình, người lớn mở chiếc hộp đựng khăn vải và lấy ra một chiếc khăn sạch. Tài liệu sản phẩm mô tả vỏ hộp màu kem, với nắp mở phía trên. Đây là thông tin giới thiệu sản phẩm; tài liệu hiện không nêu chứng nhận hay hướng dẫn an toàn cho trẻ, nên mình không suy diễn thêm. Hãy đọc thông tin sản phẩm và hướng dẫn của nhà sản xuất.

**QA:** PASS — Prompt bao quát đối tượng, tài liệu, cảnh quay và giới hạn lời khuyên nhạy cảm; ví dụ giữ giọng tôn trọng, không đưa khuyến cáo ngoài nguồn.  
**Số vòng bổ sung/sửa:** 0

## Prompt 10. Điện tử — tính năng, thao tác, lựa chọn

- **Ngành:** Điện tử / công nghệ
- **Mục đích:** Giải thích sản phẩm công nghệ bằng voiceover mạch lạc, chỉ nêu tính năng và thông số đã kiểm chứng.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, video đánh giá sản phẩm, video thương mại điện tử
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Soạn voiceover tiếng Việt về {{tên_thiết_bị}} cho {{nhóm_người_dùng}}. Giọng {{giọng_điệu}} rõ ràng, giải thích thuật ngữ ngắn gọn. Chỉ dùng thông số, phụ kiện đi kèm, khả năng tương thích, giá và bảo hành từ {{tài_liệu_chính_thức_đã_kiểm_tra}}. Không tự suy ra hiệu năng, độ bền, bảo mật hoặc tương thích; không dùng so sánh “nhanh nhất/tốt nhất” nếu thiếu căn cứ. Cấu trúc: cảnh mở {{cảnh_mở}}, thao tác minh họa {{thao_tác}}, thông tin có thể kiểm tra {{điểm_thông_tin}}, lời mời tìm hiểu {{CTA}}. Thời lượng {{thời_lượng}}, nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{tên_thiết_bị}}`
- `{{nhóm_người_dùng}}`
- `{{giọng_điệu}}`
- `{{tài_liệu_chính_thức_đã_kiểm_tra}}`
- `{{cảnh_mở}}`
- `{{thao_tác}}`
- `{{điểm_thông_tin}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: đọc tài liệu chính thức của đúng mẫu thiết bị
- `cảnh_mở`: cận cảnh mặt sau thiết bị trên bàn
- `giọng_điệu`: rõ ràng, dễ hiểu
- `nhóm_người_dùng`: người muốn tìm hiểu cách bố trí loa trên bàn
- `nền_tảng`: YouTube Shorts
- `thao_tác`: cắm cáp USB-C vào cổng ở mặt sau
- `thời_lượng`: 25 giây
- `tài_liệu_chính_thức_đã_kiểm_tra`: tài liệu minh họa của mẫu ghi có nút nguồn ở mặt sau, cổng USB-C và một cáp USB-C đi kèm; không nêu khả năng chống nước hay thời lượng pin
- `tên_thiết_bị`: loa để bàn Mộc (mẫu hư cấu dùng minh họa)
- `điểm_thông_tin`: nút nguồn ở mặt sau, cổng USB-C và cáp USB-C đi kèm

### Ví dụ đầu ra cụ thể

Đây là mặt sau của loa để bàn Mộc. Trong khung hình, thao tác bắt đầu bằng việc cắm cáp USB-C vào cổng tương ứng. Tài liệu của mẫu minh họa cũng ghi nút nguồn nằm ở mặt sau và một cáp USB-C đi kèm. Tài liệu không nêu khả năng chống nước hay thời lượng pin, nên mình không suy ra những đặc tính đó. Đọc tài liệu chính thức của đúng mẫu thiết bị để kiểm tra đầy đủ thông tin.

**QA:** PASS — Prompt yêu cầu phân biệt thao tác nhìn thấy với thông số được công bố và ngăn suy diễn hiệu năng; ví dụ tuân thủ các giới hạn đó.  
**Số vòng bổ sung/sửa:** 0

## Prompt 11. Du lịch-khách sạn — dẫn qua trải nghiệm

- **Ngành:** Du lịch / khách sạn
- **Mục đích:** Tạo lời đọc gợi hình cho điểm đến hoặc nơi lưu trú, không bịa tiện ích, lịch trình hay tình trạng dịch vụ.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, video website đặt phòng, video điểm đến
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Viết voiceover tiếng Việt cho {{điểm_đến_hoặc_khách_sạn}} hướng tới {{khán_giả}}. Sắc thái {{giọng_điệu}}. Dựa trên cảnh quay {{cảnh_quay}} và chỉ dùng vị trí, tiện ích, giờ nhận/trả phòng, dịch vụ, giá hoặc tình trạng còn chỗ nếu có trong {{thông_tin_đã_xác_minh}}. Không hứa thời tiết, trải nghiệm, khoảng cách hay dịch vụ chưa xác nhận; không dùng tuyên bố pháp lý hoặc an toàn thiếu nguồn. Mở bằng một chi tiết quan sát được, dẫn qua 1–2 điểm cụ thể, kết bằng {{CTA}}. Thời lượng {{thời_lượng}}, nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{điểm_đến_hoặc_khách_sạn}}`
- `{{khán_giả}}`
- `{{giọng_điệu}}`
- `{{cảnh_quay}}`
- `{{thông_tin_đã_xác_minh}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: kiểm tra ngày lưu trú và điều kiện trực tiếp với cơ sở
- `cảnh_quay`: khung cửa sổ nhìn ra một hàng cây trong sân; cảnh quay không xác định thời tiết hoặc khoảng cách
- `giọng_điệu`: chậm rãi, gợi hình
- `khán_giả`: người đang xem thông tin lưu trú
- `nền_tảng`: video điểm đến
- `thông_tin_đã_xác_minh`: thông tin minh họa của cơ sở ghi có khu vực tiếp khách chung và giờ nhận phòng bắt đầu lúc 14:00; không có thông tin giá hoặc tình trạng còn chỗ
- `thời_lượng`: 25 giây
- `điểm_đến_hoặc_khách_sạn`: Nhà Gỗ Ven Đồi (địa điểm hư cấu dùng minh họa)

### Ví dụ đầu ra cụ thể

Từ khung cửa sổ, hàng cây trong sân hiện ra yên tĩnh. Đây là Nhà Gỗ Ven Đồi; thông tin cơ sở ghi có khu vực tiếp khách chung. Giờ nhận phòng được cung cấp là từ 14:00. Video này không cho biết tình trạng còn phòng hay giá, nên hãy kiểm tra ngày lưu trú và điều kiện trực tiếp với cơ sở trước khi lên kế hoạch.

**QA:** PASS — Prompt đủ quy định về cảnh quan, tiện ích, giờ giấc và dữ kiện phải xác minh; lời đọc không hứa trải nghiệm, thời tiết hoặc chỗ trống.  
**Số vòng bổ sung/sửa:** 0

## Prompt 12. Giáo dục — giải thích một khái niệm

- **Ngành:** Giáo dục / khóa học
- **Mục đích:** Tạo voiceover giải thích một ý hoặc giới thiệu khóa học, tránh cam kết điểm số, việc làm hay kết quả học tập.
- **Nền tảng:** YouTube Shorts, TikTok, Instagram Reels, video bài giảng, video khóa học
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Viết voiceover tiếng Việt cho {{chủ_đề_hoặc_khóa_học}} dành cho {{trình_độ_người_học}}. Chọn một ý chính: {{ý_chính}}. Giọng {{giọng_điệu}}, giải thích thuật ngữ bằng một ví dụ giản dị {{ví_dụ_được_duyệt}}. Nếu giới thiệu khóa học, chỉ dùng nội dung, thời lượng, yêu cầu đầu vào và thông tin giảng viên từ {{thông_tin_khóa_học_đã_xác_minh}}. Không cam kết điểm số, chứng chỉ, việc làm hay tốc độ tiến bộ. Kết bằng câu hỏi gợi suy nghĩ hoặc {{CTA}}. Thời lượng {{thời_lượng}}, nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{chủ_đề_hoặc_khóa_học}}`
- `{{trình_độ_người_học}}`
- `{{ý_chính}}`
- `{{giọng_điệu}}`
- `{{ví_dụ_được_duyệt}}`
- `{{thông_tin_khóa_học_đã_xác_minh}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: hãy thử tìm một ví dụ trong bài đọc tiếp theo của bạn
- `chủ_đề_hoặc_khóa_học`: phân biệt dữ kiện và ý kiến
- `giọng_điệu`: thân thiện, sáng rõ
- `nền_tảng`: YouTube Shorts
- `thông_tin_khóa_học_đã_xác_minh`: không giới thiệu khóa học; chỉ giải thích khái niệm
- `thời_lượng`: 25 giây
- `trình_độ_người_học`: người mới học kỹ năng đọc thông tin
- `ví_dụ_được_duyệt`: câu 'trên bàn có ba quyển sách' có thể được kiểm tra bằng cách nhìn; câu 'đó là những quyển sách hay nhất' là nhận định
- `ý_chính`: dữ kiện có thể kiểm tra bằng chứng cứ, còn ý kiến thể hiện nhận định

### Ví dụ đầu ra cụ thể

Làm sao phân biệt dữ kiện với ý kiến? Hãy xét câu: “Trên bàn có ba quyển sách.” Ta có thể nhìn lên bàn để kiểm tra câu này. Còn câu “đó là những quyển sách hay nhất” thể hiện một nhận định; mỗi người có thể đánh giá khác nhau. Nói ngắn gọn, dữ kiện có thể đối chiếu bằng chứng cứ, còn ý kiến cho biết người nói nghĩ gì. Hãy thử tìm một ví dụ trong bài đọc tiếp theo của bạn.

**QA:** PASS — Prompt nêu cấu trúc giải thích một ý, ví dụ được duyệt và giới hạn cam kết học tập; ví dụ là lời đọc trọn vẹn, không quảng bá kết quả.  
**Số vòng bổ sung/sửa:** 0

## Prompt 13. Bất động sản — mô tả căn và khu vực

- **Ngành:** Bất động sản
- **Mục đích:** Viết voiceover giới thiệu dự án hoặc bất động sản bằng thông tin kiểm chứng, không khẳng định pháp lý, lợi nhuận hay giá trị tương lai.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, video website dự án, video giới thiệu bất động sản
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
use_class: tự viết mới theo ý tưởng. Soạn voiceover tiếng Việt giới thiệu {{tên_bất_động_sản_hoặc_dự_án}} cho {{nhóm_khán_giả}}. Giọng {{giọng_điệu}} khách quan, dễ theo dõi. Chỉ nêu diện tích, bố trí, tiện ích, vị trí, giá, tiến độ và tình trạng hồ sơ nếu có trong {{tài_liệu_được_xác_minh}}; nêu rõ thông tin nào do bên bán cung cấp khi cần. Không khẳng định quyền sở hữu, tình trạng pháp lý, khả năng sinh lời, tăng giá, thời gian di chuyển hay tính sẵn có nếu tài liệu không xác nhận. Dẫn lời theo cảnh quay {{cảnh_quay}}, kết bằng lời mời xem hồ sơ/đặt lịch {{CTA}}. Thời lượng {{thời_lượng}}, nền tảng {{nền_tảng}}.
```

### Biến cần điền

- `{{tên_bất_động_sản_hoặc_dự_án}}`
- `{{nhóm_khán_giả}}`
- `{{giọng_điệu}}`
- `{{tài_liệu_được_xác_minh}}`
- `{{cảnh_quay}}`
- `{{CTA}}`
- `{{thời_lượng}}`
- `{{nền_tảng}}`

### Ví dụ đầu vào đã điền

- `CTA`: đề nghị xem hồ sơ hiện hành và xác nhận thông tin trực tiếp với bên phụ trách
- `cảnh_quay`: máy quay đi từ cửa vào khu vực bếp liền phòng khách rồi hướng về cửa phòng ngủ
- `giọng_điệu`: khách quan, dễ theo dõi
- `nhóm_khán_giả`: người đang tìm hiểu cách bố trí căn hộ
- `nền_tảng`: video giới thiệu bất động sản
- `thời_lượng`: 25 giây
- `tài_liệu_được_xác_minh`: tờ thông tin giả định do bên bán cung cấp ghi căn có một phòng ngủ và khu vực bếp liền phòng khách; chưa cung cấp tài liệu xác minh quyền sở hữu, giá hoặc tình trạng hồ sơ
- `tên_bất_động_sản_hoặc_dự_án`: Căn hộ Minh Họa A (tên giả định)

### Ví dụ đầu ra cụ thể

Máy quay đi từ cửa vào khu vực bếp liền phòng khách, rồi hướng về cửa phòng ngủ. Đây là Căn hộ Minh Họa A. Theo tờ thông tin giả định do bên bán cung cấp, căn hộ có một phòng ngủ và khu vực bếp liền phòng khách. Nội dung này không xác nhận quyền sở hữu, giá hay tình trạng hồ sơ. Hãy xem hồ sơ hiện hành và xác nhận thông tin trực tiếp với bên phụ trách.

**QA:** PASS — Prompt nguyên trạng đã nêu giới hạn pháp lý, tài chính và tính sẵn có; ví dụ chỉ mô tả bố trí theo tài liệu giả định và chủ động yêu cầu kiểm tra hồ sơ.  
**Số vòng bổ sung/sửa:** 0

## Nguồn tham khảo của nhóm

- **scosman/videowright — kho mã nguồn Videowright** — [https://github.com/scosman/videowright](https://github.com/scosman/videowright); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Ý tưởng quy trình: chia lời đọc theo phân đoạn/nhịp hình, chỉnh lời đọc độc lập với nhịp dựng và khớp thời lượng hình với audio. Tự diễn đạt lại, không chép script, prompt hay câu chữ của repo.

- **DAIR.AI Prompt Engineering Guide — repository** — [https://github.com/dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Ý tưởng cấu trúc prompt có hướng dẫn rõ, ngữ cảnh/đầu vào, giới hạn và định dạng đầu ra; làm yêu cầu cụ thể, tránh mơ hồ. Tự viết các mẫu tiếng Việt mới, không sao chép ví dụ hay câu văn trong nguồn.

- **TikTok for Business — Creative Codes** — [https://ads.tiktok.com/business/en-US/creative-codes](https://ads.tiktok.com/business/en-US/creative-codes); giấy phép ghi nhận: `Không rõ/chưa xác minh; trang hướng dẫn chính thức không hiển thị thông báo giấy phép mở trong nội dung đã đọc.`; phân loại: **tự viết mới theo ý tưởng**. Ý tưởng tạo nhịp mở–triển khai–kết/CTA, tính đến voiceover và âm thanh khi dựng, cùng lưu ý vùng giao diện nền tảng. Không tái sử dụng câu chữ của trang, không khẳng định các nguyên tắc bảo đảm hiệu quả.

## Ghi chú nguồn và phạm vi

Các prompt và ví dụ đầu ra đều được viết mới bằng tiếng Việt, không chép nguyên văn từ nguồn. Mỗi prompt được gắn use_class = “tự viết mới theo ý tưởng”. Cấu trúc chỉ tham khảo ý tưởng công khai: chia voiceover theo nhịp từ Videowright (repo có MIT; không sao chép nội dung mã nguồn), làm yêu cầu/ngữ cảnh/đầu ra cụ thể từ DAIR.AI Prompt Engineering Guide (MIT), và nhịp mở–triển khai–kết cùng lưu ý âm thanh/khung hình từ hướng dẫn TikTok (giấy phép tái sử dụng không rõ/chưa xác minh, nên chỉ tham khảo ý tưởng chứ không coi là tài liệu mở). Không mẫu nào hứa hiệu quả; các mẫu yêu cầu chỉ dùng dữ kiện đã xác minh và tránh bịa claim, chứng thực hoặc kết quả.
