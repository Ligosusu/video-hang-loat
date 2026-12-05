# Cảnh quay & thumbnail AI

Prompt mô tả cảnh quay và ảnh bìa AI

**ID nhóm:** `thumbnail`  
**Số prompt đạt:** 8  
**Số skill/checklist đạt:** 0  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Cảnh quảng cáo sản phẩm — ánh sáng cửa sổ

- **Ngành:** Thương mại điện tử / đồ uống
- **Mục đích:** Tạo khung hình cảnh quay giới thiệu một sản phẩm đồ uống, nhấn vào chất liệu và không khí tự nhiên.
- **Nền tảng:** YouTube video, Website sản phẩm, Video quảng cáo ngang 16:9
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo một khung hình điện ảnh dùng cho cảnh quảng cáo {{san_pham}} trong bối cảnh {{khong_gian}}. Chủ thể chính là {{san_pham}}, đặt ở một phần ba bên phải, nét rõ và không bị vật thể khác che; chừa khoảng nền thoáng ở bên trái. Cỡ cảnh trung gần, góc máy ngang tầm sản phẩm, hậu cảnh mờ nhẹ. Ánh sáng cửa sổ buổi sáng từ bên trái, vùng sáng mềm và bóng đổ tự nhiên; bảng màu {{bang_mau}}, bề mặt vật liệu chân thực, phong cách ảnh quảng cáo tối giản. Khung ngang 16:9. Không tạo chữ, ký tự, nhãn hiệu, logo, watermark, bao bì có chữ hoặc ký hiệu giả; không tự thêm thành phần hay thay đổi hình dáng sản phẩm.
```

### Biến cần điền

- `{{san_pham}}`
- `{{khong_gian}}`
- `{{bang_mau}}`

### Ví dụ đầu vào đã điền

- `{{bang_mau}}`: Hổ phách dịu, kem và gỗ sáng
- `{{khong_gian}}`: Bàn gỗ sáng cạnh cửa sổ trong căn bếp yên tĩnh
- `{{san_pham}}`: Một bình thủy tinh trong chứa trà đào màu hổ phách, không nhãn

### Ví dụ đầu ra cụ thể

Khung hình quảng cáo ngang 16:9: bình thủy tinh trong đựng trà màu hổ phách đặt nét rõ ở một phần ba bên phải trên bàn gỗ sáng cạnh cửa sổ; ánh nắng buổi sáng mềm từ trái tạo bóng tự nhiên và làm nổi màu trà. Hậu cảnh căn bếp mờ nhẹ, bảng màu hổ phách dịu, kem và gỗ sáng; phần trái thoáng, không có vật thể che bình. Không chữ, nhãn, logo hay watermark; hình dáng bình giữ nguyên như mô tả.

**QA:** PASS — Prompt hoàn chỉnh, có chủ thể, bối cảnh, bố cục, ánh sáng, phong cách, tỷ lệ và ràng buộc; ba biến trong content trùng variables.  
**Số vòng bổ sung/sửa:** 0

## Prompt 2. Cảnh du lịch — toàn cảnh bình minh

- **Ngành:** Du lịch / lưu trú
- **Mục đích:** Tạo khung hình mở đầu hoặc ảnh bìa giới thiệu một điểm đến mà không đưa ra tuyên bố quảng bá chưa kiểm chứng.
- **Nền tảng:** YouTube video, Website du lịch, Video ngang 16:9
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo khung hình toàn cảnh điện ảnh về {{diem_den}} vào {{thoi_diem}}, thể hiện rõ địa hình hoặc kiến trúc đặc trưng {{dac_trung_thi_giac}}. Góc máy cao rộng nhưng vẫn giữ đường chân trời cân đối; chủ thể chính nằm ở một phần ba khung hình, tiền cảnh có chi tiết tự nhiên dẫn mắt vào hậu cảnh. Ánh sáng {{loai_anh_sang}} tạo lớp sương hoặc chiều sâu nhẹ, màu sắc trung thực, phong cách phim tài liệu du lịch. Tỉ lệ 16:9. Không thêm chữ, bản đồ, nhãn địa danh, logo, watermark, biểu tượng giả hoặc chi tiết khẳng định dịch vụ/tiện ích không được cung cấp.
```

### Biến cần điền

- `{{diem_den}}`
- `{{thoi_diem}}`
- `{{dac_trung_thi_giac}}`
- `{{loai_anh_sang}}`

### Ví dụ đầu vào đã điền

- `{{dac_trung_thi_giac}}`: Các đảo đá vôi nhô trên mặt nước phẳng lặng
- `{{diem_den}}`: Vịnh Hạ Long
- `{{loai_anh_sang}}`: Ánh bình minh hồng nhạt, dịu và tản đều
- `{{thoi_diem}}`: Bình minh mùa thu

### Ví dụ đầu ra cụ thể

Khung hình toàn cảnh du lịch 16:9 về vịnh Hạ Long lúc bình minh mùa thu, thấy rõ những đảo đá vôi nhô trên mặt nước phẳng lặng. Góc máy cao rộng, đường chân trời cân đối; một cụm đảo nằm ở một phần ba khung hình, tiền cảnh có vài ngọn cỏ ven bờ dẫn mắt vào mặt vịnh. Ánh bình minh hồng nhạt tạo chiều sâu nhẹ, màu sắc tự nhiên và phong cách phim tài liệu du lịch. Không chữ, bản đồ, nhãn địa danh, logo, watermark hay chi tiết về dịch vụ.

**QA:** PASS — Prompt hoàn chỉnh, các biến cụ thể và thống nhất; yêu cầu không đưa tuyên bố về dịch vụ được giữ nguyên.  
**Số vòng bổ sung/sửa:** 0

## Prompt 3. Cảnh chăm sóc da — cận chất liệu

- **Ngành:** Làm đẹp / mỹ phẩm
- **Mục đích:** Tạo cảnh hình ảnh sản phẩm mang cảm giác sạch và tinh giản, không đưa ra tuyên bố hiệu quả chăm sóc da.
- **Nền tảng:** Instagram Reels, TikTok, YouTube Shorts, Video dọc 9:16
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo khung hình cận cảnh {{san_pham_lam_dep}} trên bề mặt {{be_mat}}, đặt lệch trung tâm để giữ khoảng trống thở quanh chủ thể. Dùng góc máy hơi cao, tiêu cự nhìn gần vào chất liệu bao bì và giọt nước/chi tiết trang trí {{chi_tiet}}; không che hoặc bịa nhãn sản phẩm. Ánh sáng khuếch tán dịu từ phía trên, phản sáng nhỏ có kiểm soát, nền sạch màu {{mau_nen}}, phong cách ảnh biên tập hiện đại. Bố cục dọc 9:16, chủ thể nằm trong vùng trung tâm an toàn để có thể cắt khung. Không chữ, ký tự giả, logo, watermark, nhãn không đọc được hoặc biểu tượng y tế; không gợi ý kết quả điều trị hay công dụng chưa được xác nhận.
```

### Biến cần điền

- `{{san_pham_lam_dep}}`
- `{{be_mat}}`
- `{{chi_tiet}}`
- `{{mau_nen}}`

### Ví dụ đầu vào đã điền

- `{{be_mat}}`: Phiến đá vôi sáng mịn
- `{{chi_tiet}}`: Hai giọt nước nhỏ cạnh đáy lọ
- `{{mau_nen}}`: Trắng ngà pha xám nhạt
- `{{san_pham_lam_dep}}`: Một lọ serum thủy tinh trong, nắp trắng trơn, không nhãn

### Ví dụ đầu ra cụ thể

Khung hình cận dọc 9:16: lọ serum thủy tinh trong với nắp trắng trơn đặt lệch trung tâm trên phiến đá vôi sáng mịn. Hai giọt nước nhỏ cạnh đáy lọ bắt sáng nhẹ; ánh sáng khuếch tán dịu từ phía trên tạo một phản sáng nhỏ có kiểm soát. Nền trắng ngà pha xám nhạt sạch, phong cách ảnh biên tập hiện đại, chừa khoảng thở quanh lọ và giữ chủ thể trong vùng trung tâm an toàn để cắt khung. Không chữ, nhãn, logo, watermark, biểu tượng y tế hay hàm ý hiệu quả điều trị.

**QA:** PASS — Prompt chỉ rõ bố cục, ánh sáng, tỷ lệ và giới hạn về nhãn/công dụng; bốn biến khớp variables.  
**Số vòng bổ sung/sửa:** 0

## Prompt 4. Cảnh món ăn — góc chụp từ trên

- **Ngành:** Ẩm thực / nhà hàng
- **Mục đích:** Tạo ảnh bìa hoặc cảnh cận món ăn với bố cục rõ ràng, dùng được cho nội dung video dọc.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Video dọc 9:16
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo cảnh ẩm thực về {{mon_an}} đặt trên {{boi_canh_ban_an}}, góc máy từ trên xuống hơi nghiêng để thấy rõ hình dáng món. Sắp xếp một điểm nhấn chính ở giữa lệch nhẹ, đạo cụ {{dao_cu}} chỉ làm nền và không lấn át món ăn; để chừa vùng nền trống ở phần trên. Ánh sáng bên hông mềm, làm nổi kết cấu tự nhiên của món, tông màu {{tong_mau}}, phong cách ảnh biên tập ẩm thực chân thực, không quá bóng hoặc bão hòa. Tỉ lệ dọc 9:16. Không tạo chữ, menu, giá tiền, logo, watermark, nhãn giả hay thành phần không có trong mô tả.
```

### Biến cần điền

- `{{mon_an}}`
- `{{boi_canh_ban_an}}`
- `{{dao_cu}}`
- `{{tong_mau}}`

### Ví dụ đầu vào đã điền

- `{{boi_canh_ban_an}}`: Bàn gỗ sáng trong góc ăn uống gia đình
- `{{dao_cu}}`: Một đôi đũa gỗ đặt song song bên phải bát
- `{{mon_an}}`: Bát mì nước với mì, rau cải xanh và nấm
- `{{tong_mau}}`: Nâu gỗ ấm, xanh rau và màu nước dùng vàng nhạt

### Ví dụ đầu ra cụ thể

Khung hình ẩm thực dọc 9:16: bát mì nước với mì, rau cải xanh và nấm là điểm nhấn ở giữa lệch nhẹ trên bàn gỗ sáng trong góc ăn uống gia đình. Góc máy từ trên xuống hơi nghiêng, thể hiện rõ mặt bát và các thành phần đã mô tả; đôi đũa gỗ đặt gọn bên phải, không lấn át món. Ánh sáng bên hông mềm làm rõ kết cấu tự nhiên, tông nâu gỗ ấm, xanh rau và vàng nhạt; chừa nền trống phía trên. Không chữ, menu, giá, logo, watermark hay thành phần ngoài mô tả.

**QA:** PASS — Content đã đủ hướng dẫn về món, góc chụp, đạo cụ, màu, ánh sáng, tỷ lệ và loại trừ; biến khớp danh sách.  
**Số vòng bổ sung/sửa:** 0

## Prompt 5. Thumbnail video hướng dẫn — chân dung và khoảng trống tiêu đề

- **Ngành:** Giáo dục / sáng tạo nội dung
- **Mục đích:** Tạo ảnh bìa video có chủ thể nhận diện nhanh và chừa khu vực để thêm tiêu đề chính xác ở bước thiết kế sau.
- **Nền tảng:** YouTube video thumbnail 16:9
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo ảnh bìa cho video hướng dẫn về {{chu_de}}. Nhân vật {{nhan_vat}} ở nửa phải, biểu cảm {{bieu_cam}} tự nhiên, nhìn về vật thể minh họa {{vat_the}} ở trung tâm. Bố cục cận trung, nền đơn giản có chiều sâu, tương phản rõ giữa nhân vật và hậu cảnh; dùng ánh sáng mềm phía trước và viền sáng nhẹ phía sau. Chừa khoảng trống sạch ở nửa trái để người thiết kế có thể đặt tiêu đề sau, nhưng tuyệt đối không kết xuất chữ trong ảnh. Tỉ lệ 16:9, ưu tiên chủ thể lớn và dễ nhận ra ở kích thước thumbnail. Không chữ, ký tự, số, logo, watermark, biểu tượng giao diện hoặc nét chữ giả.
```

### Biến cần điền

- `{{chu_de}}`
- `{{nhan_vat}}`
- `{{bieu_cam}}`
- `{{vat_the}}`

### Ví dụ đầu vào đã điền

- `{{bieu_cam}}`: Tò mò và tập trung, tự nhiên
- `{{chu_de}}`: Cách chụp ảnh tĩnh vật bằng ánh sáng cửa sổ
- `{{nhan_vat}}`: Người hướng dẫn trưởng thành mặc áo sơ mi màu xanh trơn
- `{{vat_the}}`: Một chiếc máy ảnh nhỏ màu đen đặt trên bàn

### Ví dụ đầu ra cụ thể

Ảnh thumbnail 16:9 cho video hướng dẫn chụp ảnh tĩnh vật bằng ánh sáng cửa sổ. Người hướng dẫn trưởng thành mặc áo xanh trơn ở nửa phải, biểu cảm tò mò tự nhiên, nhìn về chiếc máy ảnh nhỏ màu đen ở trung tâm. Cỡ cảnh cận trung, nền phòng sáng đơn giản có chiều sâu; ánh sáng mềm phía trước và viền sáng nhẹ phía sau tách nhân vật khỏi nền. Chủ thể lớn, dễ nhận ra ở kích thước nhỏ; nửa trái sạch để thêm tiêu đề thủ công. Không kết xuất chữ, số, logo, watermark hay giao diện.

**QA:** PASS — Thumbnail mô tả rõ chủ đề, nhân vật, biểu cảm, vật thể và bố cục, kèm vùng đặt chữ thủ công nhưng cấm sinh chữ; biến khớp.  
**Số vòng bổ sung/sửa:** 0

## Prompt 6. Ảnh bìa podcast — biểu tượng thị giác vuông

- **Ngành:** Podcast / truyền thông
- **Mục đích:** Tạo ảnh bìa vuông làm nền thị giác cho một chương trình mà không phụ thuộc vào chữ do mô hình sinh ra.
- **Nền tảng:** YouTube podcast playlist thumbnail 1:1, Nền tảng podcast, Ảnh đại diện vuông
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo ảnh bìa vuông 1:1 cho podcast về {{chu_de_podcast}}, dùng một biểu tượng thị giác duy nhất là {{bieu_tuong}}. Bố cục trung tâm rõ ràng, hình chính chiếm khoảng một nửa diện tích, có viền khoảng trống để vẫn dễ nhận diện khi hiển thị nhỏ. Dùng phong cách minh họa {{phong_cach}}, bảng màu {{bang_mau}}, ánh sáng hoặc độ tương phản {{chat_anh_sang}} nhất quán và nền ít chi tiết. Không tạo tiêu đề, chữ cái, số, chữ giả, logo nền tảng, watermark hay vật thể trang trí thừa.
```

### Biến cần điền

- `{{chu_de_podcast}}`
- `{{bieu_tuong}}`
- `{{phong_cach}}`
- `{{bang_mau}}`
- `{{chat_anh_sang}}`

### Ví dụ đầu vào đã điền

- `{{bang_mau}}`: Xanh đêm, kem và một điểm nhấn đồng nhạt
- `{{bieu_tuong}}`: Một chiếc micro cổ điển đơn giản bên trong vòng tròn sóng âm
- `{{chat_anh_sang}}`: Tương phản vừa, ánh sáng viền mềm quanh biểu tượng
- `{{chu_de_podcast}}`: Những câu chuyện về âm thanh và ký ức
- `{{phong_cach}}`: Minh họa hình học phẳng, đường nét gọn

### Ví dụ đầu ra cụ thể

Ảnh bìa podcast vuông 1:1 với một biểu tượng thị giác duy nhất: chiếc micro cổ điển đơn giản nằm trong vòng tròn sóng âm. Minh họa hình học phẳng, đường nét gọn; hình chính chiếm khoảng một nửa diện tích và được đặt chính giữa, bao quanh bởi viền khoảng trống rộng để vẫn dễ nhận ra khi thu nhỏ. Nền ít chi tiết, bảng màu xanh đêm và kem với điểm nhấn đồng nhạt; tương phản vừa, viền sáng mềm nhất quán. Không tiêu đề, chữ cái, số, chữ giả, logo nền tảng hay watermark.

**QA:** PASS — Prompt có mục đích, biểu tượng duy nhất, bố cục, phong cách, bảng màu, chất ánh sáng, tỷ lệ và loại trừ; cả năm biến khớp.  
**Số vòng bổ sung/sửa:** 0

## Prompt 7. Thumbnail video dọc — khoảnh khắc hành động

- **Ngành:** Thể thao / giải trí
- **Mục đích:** Tạo ảnh bìa dọc nhấn vào chuyển động và gương mặt, dùng cho video ngắn.
- **Nền tảng:** YouTube Shorts thumbnail 9:16, TikTok, Instagram Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo ảnh bìa dọc 9:16 ghi lại khoảnh khắc {{hanh_dong}} của {{chu_the}} tại {{boi_canh}}. Chọn góc máy hơi thấp và cỡ cảnh trung để nhìn được cả hành động lẫn gương mặt; đặt điểm hành động ở trung tâm an toàn, hướng chuyển động có khoảng trống phía trước. Ánh sáng {{anh_sang}} làm rõ chủ thể, hậu cảnh đơn giản có độ sâu và không gây nhiễu, cảm giác năng động nhưng vẫn chân thực. Không thêm hiệu ứng gây hiểu nhầm về hành động, chữ, số, logo, watermark, biểu tượng giả hoặc vật thể thừa; không cắt mất đầu, tay hoặc vật dụng thiết yếu.
```

### Biến cần điền

- `{{hanh_dong}}`
- `{{chu_the}}`
- `{{boi_canh}}`
- `{{anh_sang}}`

### Ví dụ đầu vào đã điền

- `{{anh_sang}}`: Ánh sáng ban ngày dịu từ phía trước bên trái
- `{{boi_canh}}`: Công viên trượt ván ngoài trời, nền đơn giản
- `{{chu_the}}`: Một vận động viên trượt ván trưởng thành đội mũ bảo hộ
- `{{hanh_dong}}`: Đang thực hiện cú nhảy qua một đoạn dốc thấp

### Ví dụ đầu ra cụ thể

Ảnh thumbnail dọc 9:16 ghi lại một vận động viên trượt ván trưởng thành đội mũ bảo hộ đang thực hiện cú nhảy qua đoạn dốc thấp ở công viên ngoài trời. Góc máy hơi thấp, cỡ cảnh trung cho thấy rõ gương mặt, toàn bộ hành động và ván trượt; điểm hành động ở trung tâm an toàn, chừa khoảng trống phía trước theo hướng chuyển động. Ánh sáng ban ngày dịu từ trước bên trái làm rõ chủ thể, hậu cảnh đơn giản có chiều sâu. Cảm giác năng động nhưng chân thực; không cắt đầu, tay hoặc ván trượt; không thêm hiệu ứng gây hiểu nhầm, chữ, logo, watermark hay vật thể thừa.

**QA:** PASS — Content chỉ dẫn cụ thể hành động, chủ thể, bối cảnh và ánh sáng cùng bố cục dọc/an toàn; bốn biến khớp.  
**Số vòng bổ sung/sửa:** 0

## Prompt 8. Thumbnail giải thích công nghệ — vật thể trung tâm

- **Ngành:** Công nghệ / giáo dục
- **Mục đích:** Tạo ảnh bìa minh họa một chủ đề công nghệ bằng hình ảnh, không nhúng số liệu hoặc khẳng định chưa có nguồn.
- **Nền tảng:** YouTube video thumbnail 16:9, Website bài viết, Mạng xã hội ngang
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo ảnh bìa cho nội dung giải thích về {{chu_de_cong_nghe}}. Đặt vật thể chính {{vat_the_chinh}} ở trung tâm lệch phải, hiển thị rõ hình khối và vật liệu; xung quanh chỉ có các yếu tố minh họa trừu tượng {{yeu_to_phu}} để gợi chủ đề mà không mô tả dữ kiện như sự thật. Bố cục ngang 16:9, góc nhìn ba phần tư, hậu cảnh tối giản, ánh sáng viền và điểm sáng mềm giúp tách chủ thể khỏi nền. Chừa vùng trống bên trái nếu cần dàn chữ thủ công sau này, nhưng không sinh chữ trong hình. Không có số liệu, nhãn, biểu đồ, logo, watermark, ký tự giả hoặc giao diện có chữ.
```

### Biến cần điền

- `{{chu_de_cong_nghe}}`
- `{{vat_the_chinh}}`
- `{{yeu_to_phu}}`

### Ví dụ đầu vào đã điền

- `{{chu_de_cong_nghe}}`: Cấu tạo cơ bản của bộ vi xử lý
- `{{vat_the_chinh}}`: Một bộ vi xử lý hình vuông màu bạc, không nhãn và không chữ
- `{{yeu_to_phu}}`: Các đường sáng mảnh và vòng cung trừu tượng gợi luồng tín hiệu

### Ví dụ đầu ra cụ thể

Ảnh bìa giải thích công nghệ ngang 16:9 về cấu tạo cơ bản của bộ vi xử lý. Một bộ vi xử lý hình vuông màu bạc, không nhãn, đặt ở trung tâm lệch phải, góc nhìn ba phần tư để thấy rõ hình khối và bề mặt kim loại. Xung quanh chỉ có vài đường sáng mảnh và vòng cung trừu tượng gợi luồng tín hiệu, không mô tả dữ kiện như sự thật. Hậu cảnh tối giản, ánh sáng viền và điểm sáng mềm tách chủ thể khỏi nền; chừa khoảng trống bên trái cho dàn chữ thủ công. Không có số liệu, nhãn, biểu đồ, logo, watermark, chữ giả hoặc giao diện có chữ.

**QA:** PASS — Prompt hoàn chỉnh và hạn chế rõ yếu tố minh họa để tránh tạo dữ kiện; cả ba biến khớp variables.  
**Số vòng bổ sung/sửa:** 0

## Nguồn tham khảo của nhóm

- **Image Generation Skill — ahmedraza28/image-generation-skill** — [https://github.com/ahmedraza28/image-generation-skill](https://github.com/ahmedraza28/image-generation-skill); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Khung xác định chủ thể/hành động/bối cảnh/bố cục/ánh sáng/phong cách; chuyển hóa thành trường hướng dẫn mới trong prompt cảnh quay và thumbnail.

- **GPT Image Generation Models Prompting Guide — OpenAI Cookbook** — [https://github.com/openai/openai-cookbook/blob/main/examples/multimodal/image-gen-models-prompting-guide.ipynb](https://github.com/openai/openai-cookbook/blob/main/examples/multimodal/image-gen-models-prompting-guide.ipynb); giấy phép ghi nhận: `MIT License (giấy phép repository OpenAI Cookbook)`; phân loại: **tự viết mới theo ý tưởng**. Sắp xếp rõ mục đích sử dụng, chủ thể, góc máy, ánh sáng, vị trí trong khung và điều kiện loại trừ; biến các ý này thành mẫu tiếng Việt riêng.

- **Add custom thumbnails on YouTube — YouTube Help** — [https://support.google.com/youtube/answer/72431?hl=en](https://support.google.com/youtube/answer/72431?hl=en); giấy phép ghi nhận: `Không rõ/chưa xác minh; trang trợ giúp không nêu giấy phép mở hoặc quyền tái sử dụng nội dung.`; phân loại: **tự viết mới theo ý tưởng**. Chỉ dùng quy cách tỉ lệ khung hình trên YouTube để chọn tỉ lệ cho một số mẫu; không dùng lại văn bản hay hình ảnh của trang.

## Ghi chú nguồn và phạm vi

Đã tìm bằng web search và mở trực tiếp 3 nguồn ở trên. Các repository GitHub có tệp LICENSE rõ (MIT) nhưng giấy phép của repository không được hiểu là giấy phép mở cho mọi tư liệu công khai khác; trang YouTube Help được ghi Không rõ/chưa xác minh về quyền tái sử dụng. Nội dung prompt được soạn mới bằng tiếng Việt, không chép nguyên văn; các tham khảo chỉ là cấu trúc prompt và quy cách tỉ lệ. Tỉ lệ 16:9 cho thumbnail video YouTube, 9:16 cho Shorts và 1:1 cho ảnh playlist podcast dựa trên hướng dẫn YouTube đã mở; tỷ lệ trong prompt khác là lựa chọn sáng tạo/đầu ra phù hợp từng bố cục, không phải cam kết tính năng của một nền tảng hay mô hình cụ thể. Mỗi prompt có use_class='tự viết mới theo ý tưởng'; yêu cầu không chữ được nêu tường minh để tránh lỗi chính tả do mô hình tạo chữ.
