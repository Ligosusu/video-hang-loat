# Hook 3 giây

Hook mở đầu video 3 giây đầu

**ID nhóm:** `hooks`  
**Số prompt đạt:** 12  
**Số skill/checklist đạt:** 1  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Câu hỏi khơi gợi

- **Ngành:** Mọi ngành
- **Mục đích:** Tạo hook bằng một câu hỏi liên quan trực tiếp đến nhu cầu hoặc trải nghiệm khán giả.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Hãy viết 3 câu hook tiếng Việt cho 3 giây đầu video về {{chu_de}}, dành cho {{doi_tuong}}. Dùng dạng câu hỏi ngắn, cụ thể, tự nhiên như lời nói. Câu hỏi phải dẫn đúng vào nội dung {{noi_dung_video}}; không giả định vấn đề hay kết quả chưa được cung cấp. Mỗi lựa chọn tối đa 1 câu, không thêm mở bài dài. Mục tiêu video: {{muc_dich}}. Không hứa hẹn kết quả chắc chắn. Chỉ dùng dữ kiện đã điền cho các biến được liệt kê, không để sót placeholder hoặc tự dùng biến ngoài danh sách.
```

### Biến cần điền

- `{{chu_de}}`
- `{{doi_tuong}}`
- `{{noi_dung_video}}`
- `{{muc_dich}}`

### Ví dụ đầu vào đã điền

- `chu_de`: sắp xếp góc học tập
- `doi_tuong`: người học tại nhà
- `muc_dich`: giới thiệu mẹo bố trí góc học tập
- `noi_dung_video`: một cách đặt đèn bàn và vở để dễ nhìn

### Ví dụ đầu ra cụ thể

1. Bạn đặt đèn bàn ở đâu để nhìn trang vở rõ hơn?
2. Góc học tập của bạn có đủ sáng ở chỗ này không?
3. Thử đổi vị trí đèn trước khi bắt đầu học nhé?

**QA:** REVISED — Bổ sung quy tắc không để lại placeholder và không dùng biến ngoài danh sách, xử lý biến {{san_pham}} không được khai báo trong ví dụ gốc; đủ 4 biến, đầu ra cụ thể, không cam kết kết quả.  
**Số vòng bổ sung/sửa:** 1

## Prompt 2. Đối lập hai lựa chọn

- **Ngành:** Mọi ngành
- **Mục đích:** Mở đầu bằng sự đối lập giữa hai cách làm hoặc hai trạng thái có thật trong nội dung.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết 3 hook mở video 3 giây đầu về {{chu_de}}. Mỗi hook tạo đối lập rõ giữa {{lua_chon_A}} và {{lua_chon_B}}, nhưng không quy kết một bên tốt hơn nếu dữ liệu không chứng minh. Câu ngắn, nghe tự nhiên, và video phải giải thích được sự đối lập đó bằng {{bang_chung_hoac_demo}}. Tránh phóng đại hoặc công kích. Mục đích: {{muc_dich}}.
```

### Biến cần điền

- `{{chu_de}}`
- `{{lua_chon_A}}`
- `{{lua_chon_B}}`
- `{{bang_chung_hoac_demo}}`
- `{{muc_dich}}`

### Ví dụ đầu vào đã điền

- `bang_chung_hoac_demo`: quay cùng một căn phòng từ hai góc bố trí
- `chu_de`: bố trí bàn làm việc
- `lua_chon_A`: kê bàn sát tường
- `lua_chon_B`: đặt bàn cạnh cửa sổ
- `muc_dich`: minh họa hai phương án sắp xếp

### Ví dụ đầu ra cụ thể

1. Cùng căn phòng: kê bàn sát tường hay cạnh cửa sổ?
2. Hai vị trí cho một chiếc bàn—bạn muốn xem cách nào trước?
3. Bàn sát tường hay cạnh cửa sổ: khác nhau ra sao trên khung hình?

**QA:** PASS — Prompt đã nêu rõ hai phương án, bằng chứng/demo cần có và giới hạn không kết luận hơn kém; ví dụ điền đủ 5 biến, không đưa ra đánh giá thiếu căn cứ.  
**Số vòng bổ sung/sửa:** 0

## Prompt 3. Con số có chỗ trống đã xác minh

- **Ngành:** Mọi ngành
- **Mục đích:** Dùng một con số do người dùng cung cấp để tạo hook cụ thể mà không tự bịa số liệu.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo 3 hook cho video về {{chu_de}}, sử dụng duy nhất con số {{so_lieu_da_xac_minh}} với ngữ cảnh và nguồn {{nguon_so_lieu}} do tôi cung cấp. Không tự tính, nội suy, đổi đơn vị hay thêm số khác. Nếu số liệu hoặc nguồn còn trống, hãy trả hook dạng không có số và báo cần điền dữ liệu trước khi dùng. Nối con số với nội dung thực tế {{noi_dung_video}}, không biến nó thành lời hứa về kết quả. Mục đích: {{muc_dich}}.
```

### Biến cần điền

- `{{chu_de}}`
- `{{so_lieu_da_xac_minh}}`
- `{{nguon_so_lieu}}`
- `{{noi_dung_video}}`
- `{{muc_dich}}`

### Ví dụ đầu vào đã điền

- `chu_de`: sắp xếp đạo cụ cho một buổi quay
- `muc_dich`: mở đầu phần demo cách bày đạo cụ
- `nguon_so_lieu`: phiếu kiểm đếm đạo cụ minh họa do người làm video cung cấp
- `noi_dung_video`: đặt hai món đạo cụ lên bàn và chỉ cách sắp xếp
- `so_lieu_da_xac_minh`: 2 món đạo cụ

### Ví dụ đầu ra cụ thể

1. Hai món đạo cụ, một cách bày—mình làm thử ngay đây.
2. Đây là cách mình sắp xếp hai món đạo cụ trong khung hình.
3. Cùng xem hai món đạo cụ này được đặt lên bàn thế nào.
(Giả định minh họa: con số và nguồn trong đầu vào là dữ kiện người dùng đã xác minh; không phải số liệu thực tế hay tuyên bố thương mại.)

**QA:** PASS — Có quy tắc dùng đúng một số liệu đã cung cấp và xử lý trường hợp thiếu dữ liệu; ví dụ gắn số với demo, dùng dữ kiện minh họa an toàn, không suy diễn hiệu quả.  
**Số vòng bổ sung/sửa:** 0

## Prompt 4. Mini-story đang diễn ra

- **Ngành:** Mọi ngành
- **Mục đích:** Bắt đầu ở một khoảnh khắc cụ thể để dẫn khán giả vào câu chuyện ngắn.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết 3 câu mở đầu dạng mini-story cho video về {{chu_de}}. Bắt đầu ngay ở khoảnh khắc {{khoanh_khac_mo_dau}}, nêu một chi tiết thật từ {{chi_tiet_co_that}}, rồi gợi mở điều sẽ được giải thích trong video. Không dựng sự kiện, nhân vật hay cảm xúc như thể có thật nếu chưa có trong dữ liệu. Hook nói được trong khoảng 3 giây; giọng điệu {{giong_dieu}}.
```

### Biến cần điền

- `{{chu_de}}`
- `{{khoanh_khac_mo_dau}}`
- `{{chi_tiet_co_that}}`
- `{{giong_dieu}}`

### Ví dụ đầu vào đã điền

- `chi_tiet_co_that`: phần tiêu đề được viết trước nội dung
- `chu_de`: ghi chép khi học
- `giong_dieu`: thân thiện, bình tĩnh
- `khoanh_khac_mo_dau`: mở cuốn sổ ở trang đang viết

### Ví dụ đầu ra cụ thể

1. Vừa mở sổ, mình thấy tiêu đề đã nằm sẵn trên trang.
2. Ngay lúc lật đến trang này, tiêu đề hiện ra trước tiên.
3. Mở cuốn sổ ra nhé—mình bắt đầu từ dòng tiêu đề.
(Các câu là lời dẫn minh họa; chỉ dùng nếu chi tiết này đúng với cảnh quay thực tế.)

**QA:** PASS — Cấu trúc yêu cầu khoảnh khắc, chi tiết có thật, lời gợi mở và giọng điệu; ví dụ không dựng sự kiện ngoài dữ kiện đầu vào.  
**Số vòng bổ sung/sửa:** 0

## Prompt 5. Trước và sau

- **Ngành:** Mọi ngành
- **Mục đích:** Mở bằng hình ảnh hoặc mô tả hai trạng thái trước–sau có thể trình bày trong video.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Soạn 3 hook trước–sau cho video về {{chu_de}}. Trạng thái trước là {{truoc}}, trạng thái sau là {{sau}}. Chỉ mô tả thay đổi có thật, không gán nguyên nhân hoặc hiệu quả vượt quá {{quy_trinh_thuc_te}}. Gợi ý một hành động hình ảnh để cho thấy hai trạng thái ngay từ đầu. Nếu chưa có tư liệu sau thay đổi, chuyển thành câu hỏi thay vì khẳng định. Mục đích video: {{muc_dich}}.
```

### Biến cần điền

- `{{chu_de}}`
- `{{truoc}}`
- `{{sau}}`
- `{{quy_trinh_thuc_te}}`
- `{{muc_dich}}`

### Ví dụ đầu vào đã điền

- `chu_de`: sắp xếp mặt bàn
- `muc_dich`: cho thấy cách sắp xếp trước và sau thao tác
- `quy_trinh_thuc_te`: chỉ gom sổ thành chồng và đặt bút cạnh hộp
- `sau`: sổ đặt thành chồng, bút nằm cạnh hộp bút
- `truoc`: sổ và bút để rời trên mặt bàn

### Ví dụ đầu ra cụ thể

1. Trước: sổ và bút để rời. Sau: sổ thành chồng, bút cạnh hộp.
2. Mặt bàn trước và sau khi mình gom sổ, đặt bút vào cạnh hộp.
3. Đây là thay đổi trong cách bày bàn—mình chỉ chuyển vị trí các món đồ.
(Hình ảnh: quay cùng mặt bàn trước thao tác, thực hiện đúng quy trình đã nêu, rồi quay trạng thái sau; không ngụ ý lợi ích rộng hơn.)

**QA:** PASS — Prompt có phương án câu hỏi nếu không có tư liệu sau thay đổi và giới hạn nhân quả; ví dụ chỉ mô tả thay đổi quan sát được.  
**Số vòng bổ sung/sửa:** 0

## Prompt 6. Mở bằng điều ít ai để ý

- **Ngành:** Mọi ngành
- **Mục đích:** Gợi tò mò về một chi tiết cụ thể sẽ được giải thích ngay trong video.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết 3 hook gợi mở về chi tiết {{chi_tiet}} trong chủ đề {{chu_de}}. Có thể dùng cách nói như phát hiện một điểm dễ bỏ qua, nhưng không gọi đó là bí mật độc quyền hoặc thông tin bị che giấu nếu không có căn cứ. Mỗi hook phải có phần giải đáp thực sự xuất hiện trong video qua {{phan_giai_thich}}. Dùng câu ngắn, không clickbait, phù hợp với {{doi_tuong}}.
```

### Biến cần điền

- `{{chi_tiet}}`
- `{{chu_de}}`
- `{{phan_giai_thich}}`
- `{{doi_tuong}}`

### Ví dụ đầu vào đã điền

- `chi_tiet`: nhãn ngày trên hộp trà
- `chu_de`: cách đọc nhãn hộp trà
- `doi_tuong`: người đang tìm hiểu cách đọc nhãn sản phẩm
- `phan_giai_thich`: chỉ vị trí ghi ngày trên nhãn trong cảnh quay

### Ví dụ đầu ra cụ thể

1. Trên hộp trà này, bạn thấy dòng ghi ngày ở đâu?
2. Mình sẽ chỉ vị trí ghi ngày trên nhãn hộp trà nhé.
3. Nhìn vào nhãn hộp trà—dòng ngày nằm ngay chỗ này.
(Chỉ dùng câu thứ ba khi dòng nhãn thực sự nhìn thấy trong cảnh quay.)

**QA:** PASS — Mỗi hook đều gắn với chi tiết và phần giải thích cụ thể; tránh khẳng định rằng đó là bí mật hoặc điều ít người biết theo nghĩa thống kê.  
**Số vòng bổ sung/sửa:** 0

## Prompt 7. Sai lầm thường gặp

- **Ngành:** Mọi ngành
- **Mục đích:** Nêu một lỗi cụ thể, có căn cứ trong ngữ cảnh, rồi báo trước video sẽ chỉ cách nhận biết hoặc sửa.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo 3 hook về lỗi {{loi_cu_the}} khi {{tinh_huong}}. Chỉ gọi là lỗi nếu có căn cứ trong thông tin {{can_cu}}; nếu không, diễn đạt thành một khả năng cần kiểm tra. Hook không đổ lỗi, không làm người xem lo sợ. Gắn với bước video sẽ trình bày: {{buoc_huong_dan}}. Mục đích: {{muc_dich}}.
```

### Biến cần điền

- `{{loi_cu_the}}`
- `{{tinh_huong}}`
- `{{can_cu}}`
- `{{buoc_huong_dan}}`
- `{{muc_dich}}`

### Ví dụ đầu vào đã điền

- `buoc_huong_dan`: căn mép nắp với rãnh rồi đóng lại nhẹ nhàng
- `can_cu`: trong cảnh demo, nắp đang đặt lệch khỏi rãnh nhìn thấy được
- `loi_cu_the`: đặt nắp hộp không khớp rãnh
- `muc_dich`: hướng dẫn kiểm tra vị trí nắp hộp
- `tinh_huong`: đóng chiếc hộp đựng bút này

### Ví dụ đầu ra cụ thể

1. Nắp hộp đang lệch rãnh? Thử căn mép trước nhé.
2. Khi đóng hộp này, bạn kiểm tra nắp có khớp rãnh không.
3. Nắp chưa vào rãnh—mình sẽ chỉ bước căn lại.
(Chỉ gọi đây là lỗi khi cảnh quay hoặc dữ kiện thực sự xác nhận.)

**QA:** PASS — Có phân biệt lỗi đã có căn cứ với khả năng cần kiểm tra; hook hướng tới bước hướng dẫn và không gieo sợ hãi.  
**Số vòng bổ sung/sửa:** 0

## Prompt 8. Phản biện một quan niệm

- **Ngành:** Mọi ngành
- **Mục đích:** Mở bằng một ý kiến trái chiều vừa phải và giải thích có điều kiện thay vì khẳng định tuyệt đối.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết 3 hook phản biện về quan niệm {{quan_niem}} trong lĩnh vực {{linh_vuc}}. Không bóp méo ý kiến đối lập. Dùng một góc nhìn có điều kiện dựa trên {{ly_do_hoac_bang_chung}}, sau đó nêu phần video sẽ làm rõ là {{phan_lam_ro}}. Tránh các từ tuyệt đối như luôn luôn, chắc chắn, ai cũng. Giữ câu gọn, không tạo tranh cãi giả. Chỉ dùng các dữ kiện đã điền; không để lại placeholder hoặc dùng biến ngoài danh sách.
```

### Biến cần điền

- `{{quan_niem}}`
- `{{linh_vuc}}`
- `{{ly_do_hoac_bang_chung}}`
- `{{phan_lam_ro}}`

### Ví dụ đầu vào đã điền

- `linh_vuc`: bố trí góc học tập
- `ly_do_hoac_bang_chung`: căn phòng trong video có cửa sổ bên cạnh bàn
- `phan_lam_ro`: so sánh hai vị trí bàn trong căn phòng đó
- `quan_niem`: mọi chiếc bàn học nên kê sát tường

### Ví dụ đầu ra cụ thể

1. Căn phòng minh họa có cửa sổ ở bên trái, nên không nhất thiết kê bàn sát tường—cùng xem vị trí phù hợp hơn.
2. Bàn sát tường có thể hợp ở đây; mình cũng sẽ thử đặt cạnh cửa sổ.
3. Với căn phòng này, vị trí bàn phụ thuộc vào bố cục—cùng xem hai cách.

Ví dụ chỉ xét bố cục căn phòng đã mô tả; không suy rộng thành quy tắc cho mọi căn phòng.

**QA:** REVISED — Đã thêm ràng buộc khớp biến và không để placeholder; ví dụ gốc dùng {{dieu_kien}} chưa khai báo. Bốn biến còn lại được điền đầy đủ; lập luận được giới hạn vào bối cảnh demo.  
**Số vòng bổ sung/sửa:** 1

## Prompt 9. Demo ngay trên hình

- **Ngành:** Sản phẩm, dịch vụ, hướng dẫn
- **Mục đích:** Đưa hành động hoặc kết quả quan sát được lên khung hình cùng một câu dẫn ngắn.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Đề xuất 3 hook cho video demo {{doi_tuong_demo}}. Mỗi lựa chọn gồm một hành động quay được ngay ở khung hình đầu và một câu dẫn tối đa 12 từ, liên quan trực tiếp đến {{tinh_nang_hoac_buoc}}. Không tuyên bố hiệu quả ngoài những gì demo thực sự cho thấy. Nếu có điều kiện hoặc giới hạn cần nói rõ, ghi ngắn là {{gioi_han}}. Mục đích video: {{muc_dich}}.
```

### Biến cần điền

- `{{doi_tuong_demo}}`
- `{{tinh_nang_hoac_buoc}}`
- `{{gioi_han}}`
- `{{muc_dich}}`

### Ví dụ đầu vào đã điền

- `doi_tuong_demo`: một tờ giấy và một chiếc bút
- `gioi_han`: demo chỉ minh họa thao tác gấp giấy, không tuyên bố độ bền hay kết quả khác
- `muc_dich`: mở đầu hướng dẫn thao tác gấp giấy
- `tinh_nang_hoac_buoc`: gấp đôi tờ giấy theo đường giữa

### Ví dụ đầu ra cụ thể

1. [Đặt tờ giấy và bút vào khung hình, gấp giấy theo đường giữa] — Xem nếp gấp này.
2. [Đưa giấy gần máy quay, chỉ đường giữa] — Mình gấp theo đường này nhé.
3. [Gấp tờ giấy một lần trên bàn] — Đây là bước đầu tiên.
(Giới hạn cho cả ba lựa chọn: chỉ minh họa thao tác đã nêu.)

**QA:** PASS — Đầu ra gồm hành động quay được và lời dẫn ngắn; không tuyên bố công dụng hoặc hiệu quả ngoài demo.  
**Số vòng bổ sung/sửa:** 0

## Prompt 10. Tình huống quen thuộc

- **Ngành:** Mọi ngành
- **Mục đích:** Đặt người xem vào bối cảnh cụ thể, dễ nhận ra và liên quan đến nội dung video.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết 3 hook mở video từ tình huống {{tinh_huong}} dành cho {{doi_tuong}}. Dùng ngôi kể phù hợp và chi tiết cụ thể {{chi_tiet}}. Không giả định rằng mọi người đều có cùng trải nghiệm. Câu mở đầu phải dẫn tới nội dung hữu ích thực sự là {{noi_dung_video}}; không phóng đại mức độ phổ biến hoặc hậu quả. Giữ tự nhiên, nói được trong 3 giây.
```

### Biến cần điền

- `{{tinh_huong}}`
- `{{doi_tuong}}`
- `{{chi_tiet}}`
- `{{noi_dung_video}}`

### Ví dụ đầu vào đã điền

- `chi_tiet`: cuốn sổ đang đóng cạnh một cây bút
- `doi_tuong`: người thường ghi chép trên giấy
- `noi_dung_video`: mở sổ, đặt bút cạnh trang sẽ ghi và bắt đầu bằng tiêu đề
- `tinh_huong`: chuẩn bị ghi chú nhưng chưa mở trang sổ

### Ví dụ đầu ra cụ thể

1. Sắp ghi chú à? Mở sổ ở trang trống trước nhé.
2. Sổ còn đóng cạnh cây bút—mình bắt đầu từ đây.
3. Nếu bạn đang chuẩn bị ghi, mình sẽ chỉ cách bắt đầu trang này.
(Chỉ dùng như một tình huống gợi ý, không giả định ai cũng gặp tình huống đó.)

**QA:** PASS — Đủ 4 biến và dẫn thẳng tới nội dung video; cách diễn đạt không phóng đại mức độ phổ biến hay hậu quả.  
**Số vòng bổ sung/sửa:** 0

## Prompt 11. Thử thách có luật rõ

- **Ngành:** Mọi ngành
- **Mục đích:** Mời người xem theo dõi một thử thách nhỏ, an toàn và có tiêu chí kết thúc cụ thể.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo 3 hook mời khán giả theo dõi thử thách {{thu_thach}}. Nêu tiêu chí quan sát {{tieu_chi}} và khoảng thời gian hoặc số lượt chỉ khi tôi đã cung cấp trong {{gioi_han_thu_thach}}; không tự thêm con số. Không khuyến khích hành động nguy hiểm, gây hại hoặc xâm phạm riêng tư. Hook phải cho biết điều gì sẽ được thử trong video và không hứa kết quả.
```

### Biến cần điền

- `{{thu_thach}}`
- `{{tieu_chi}}`
- `{{gioi_han_thu_thach}}`

### Ví dụ đầu vào đã điền

- `gioi_han_thu_thach`: chỉ thực hiện một lần trên mặt bàn phẳng; không giới hạn thời gian
- `thu_thach`: xếp các tấm thẻ giấy thành một hàng thẳng
- `tieu_chi`: các mép thẻ nhìn thẳng hàng trên mặt bàn

### Ví dụ đầu ra cụ thể

1. Thử xếp các thẻ giấy thành hàng—cùng xem mép có thẳng không.
2. Mình sẽ thử xếp thẻ trên bàn; tiêu chí là các mép thẳng hàng.
3. Theo dõi lần thử này: các tấm thẻ có nằm thành một hàng không?
(Thử thách an toàn, không thêm thời gian hoặc số lượt ngoài giới hạn được cung cấp.)

**QA:** PASS — Nêu rõ thử thách và tiêu chí quan sát; không tự tạo con số, kết quả hoặc hành động rủi ro.  
**Số vòng bổ sung/sửa:** 0

## Prompt 12. Lợi ích cụ thể, không hứa quá

- **Ngành:** Mọi ngành
- **Mục đích:** Nêu điều người xem có thể tìm thấy trong video, dựa trên nội dung thực tế.
- **Nền tảng:** TikTok, Instagram Reels, YouTube Shorts, Facebook Reels
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Viết 3 hook mở đầu nêu lợi ích nội dung video về {{chu_de}} cho {{doi_tuong}}. Lợi ích được phép hứa là thông tin, góc nhìn hoặc bước hướng dẫn thực sự có trong video: {{gia_tri_thuc_te}}. Không khẳng định kết quả cá nhân, tiết kiệm, doanh thu, cải thiện sức khỏe hay hiệu quả nếu chưa có bằng chứng phù hợp. Dùng lời nói trực tiếp, tối đa 12 từ.
```

### Biến cần điền

- `{{chu_de}}`
- `{{doi_tuong}}`
- `{{gia_tri_thuc_te}}`

### Ví dụ đầu vào đã điền

- `chu_de`: ghi chú khi đọc sách
- `doi_tuong`: người muốn ghi lại ý chính khi đọc
- `gia_tri_thuc_te`: video minh họa cách ghi một tiêu đề và một ý chính vào sổ

### Ví dụ đầu ra cụ thể

1. Xem cách mình ghi tiêu đề và một ý chính khi đọc sách.
2. Trong video này, mình minh họa cách bắt đầu một trang ghi chú.
3. Cùng xem một cách ghi tiêu đề và ý chính vào sổ.
(Các câu giới thiệu nội dung có trong video; không bảo đảm cải thiện kết quả học tập hay lợi ích cá nhân.)

**QA:** PASS — Ba biến đã được điền; lợi ích được diễn đạt là nội dung có thể xem trong video, không thành cam kết kết quả.  
**Số vòng bổ sung/sửa:** 0

## Skill/checklist 1. Hook mở đầu video 3 giây

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là biên tập viên nội dung video ngắn. Hãy tạo {{so_luong_lua_chon}} phương án hook tiếng Việt cho 3 giây đầu video về {{chu_de}}, dành cho {{doi_tuong}}, phù hợp mục tiêu {{muc_dich}}. Nội dung video thực sự là {{noi_dung_video}}. Mỗi phương án tập trung vào một ý, bắt đầu trực tiếp, tự nhiên khi đọc thành tiếng và có thể hiểu trong khoảng 3 giây; đa dạng cấu trúc (ví dụ câu hỏi, đối lập, mini-story hoặc demo) nhưng không ép dùng mọi loại. Chỉ dùng dữ kiện có trong đầu vào; không bịa số liệu, so sánh, trải nghiệm, kết quả, bằng chứng hay lời hứa. Không tạo nội dung nguy hiểm hoặc xâm phạm riêng tư. Với từng phương án, cung cấp lời thoại, hành động/hình ảnh mở đầu khớp lời thoại, và ghi chú kiểm chứng nếu có phát biểu thực tế. Sau đó áp dụng checklist bên dưới: kiểm tra sự ăn khớp giữa hook và phần video, độ ngắn khi đọc, dữ kiện, hình ảnh, phụ đề/khả năng đọc, vùng an toàn giao diện và quyền sử dụng hình/nhạc. Nếu thông tin thiết yếu còn thiếu, hỏi lại hoặc dùng cách diễn đạt trung tính thay vì tự điền. Biến đầu vào: {{so_luong_lua_chon}}, {{chu_de}}, {{doi_tuong}}, {{muc_dich}}, {{noi_dung_video}}.
```

**Biến cần điền**

- `{{so_luong_lua_chon}}`
- `{{chu_de}}`
- `{{doi_tuong}}`
- `{{muc_dich}}`
- `{{noi_dung_video}}`

**Checklist áp dụng**

- [ ] Mở bằng nội dung chính; bỏ lời chào, logo động hoặc ngữ cảnh dài nếu không cần cho câu chuyện.
- [ ] Chọn một ý duy nhất cho hook: câu hỏi, đối lập, mini-story, demo hoặc cấu trúc phù hợp khác.
- [ ] Kiểm tra mọi con số, so sánh và phát biểu thực tế với thông tin người dùng cung cấp; nếu thiếu thì để placeholder hoặc bỏ phát biểu.
- [ ] Đảm bảo phần tiếp theo của video trả lời hoặc chứng minh điều hook gợi mở.
- [ ] Đọc câu thành tiếng và rút gọn chỗ khó nghe trong khoảng mở đầu; không áp đặt tốc độ đọc hay bảo đảm giữ chân.
- [ ] Chọn hành động/hình ảnh đầu khớp với câu nói, thay vì chỉ đặt chữ lên màn hình.
- [ ] Rà soát phụ đề, khả năng đọc trên màn hình nhỏ, vùng an toàn giao diện và quyền sử dụng nhạc/hình ảnh theo nền tảng.
- [ ] Nếu so sánh trước–sau hoặc demo, trình bày đúng điều kiện quay và không gợi ý kết quả rộng hơn phần thể hiện.
- [ ] Tạo vài lựa chọn khác nhau về cấu trúc để người dùng chọn; không gọi lựa chọn nào là chắc chắn thành công.

**Ví dụ áp dụng/đầu ra cụ thể**

Áp dụng cụ thể: so_luong_lua_chon=3; chu_de=sắp xếp góc học tập; doi_tuong=người học tại nhà; muc_dich=giới thiệu một cách bố trí; noi_dung_video=đặt đèn bàn cạnh trang vở và quay rõ vị trí đèn. Phương án hook: “Đèn bàn của bạn đang chiếu vào trang vở chưa?” Hình mở đầu: thấy trang vở và đèn bàn trong cùng khung, tay điều chỉnh đèn về phía trang. Rà checklist: bắt đầu bằng cảnh chính, chỉ có một ý, không đưa số liệu hay lời hứa, video thể hiện đúng điều câu hỏi gợi ra, đọc thành tiếng trong khoảng 3 giây, chữ/phụ đề nằm ngoài vùng nút giao diện, hình và nhạc chỉ dùng khi có quyền phù hợp. Hai phương án bổ sung: “Thử đặt đèn cạnh trang vở nhé.”; “Đèn ở đâu trong khung học tập này?” Đây là ví dụ minh họa, không khẳng định tác dụng sức khỏe hay hiệu quả học tập.

**Ghi chú dựng/render**

- Khung dọc 9:16 là lựa chọn thường dùng cho video ngắn dạng feed; kiểm tra thông số hiện hành của nền tảng trước khi xuất bản.
- Trong 0–1 giây đầu, ưu tiên một chủ thể hoặc hành động dễ nhận biết; hiển thị câu hook cùng lúc nếu cần để video vẫn hiểu được khi tắt tiếng.
- Giữ chữ và phụ đề tránh các nút điều khiển giao diện; kiểm tra bản xem trước trên màn hình điện thoại.
- Dùng một lớp chữ ngắn, tương phản rõ; phụ đề phải khớp lời thoại và không che chi tiết demo.
- Canh cắt dựng theo ý nghĩa của câu, không cần chèn chuyển cảnh hoặc hiệu ứng nếu chúng làm khó hiểu hành động.
- Nếu có con số, chỉ render số đã được xác minh kèm ngữ cảnh cần thiết; nếu placeholder chưa điền thì không xuất bản bản nháp như lời khẳng định.

**QA:** REVISED — Checklist và render notes nguồn được giữ đủ; bổ sung full_prompt dùng được, danh sách biến và một lần áp dụng cụ thể để đáp ứng yêu cầu nghiệm thu skill.  
**Số vòng bổ sung/sửa:** 1

## Nguồn tham khảo của nhóm

- **vyralcontent/content-skills — Viral Short-Form Content** — [https://github.com/vyralcontent/content-skills](https://github.com/vyralcontent/content-skills); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo ý tưởng đa dạng hóa kiểu hook, mở thẳng vào nội dung, và giữ lời hứa của câu mở đầu khớp với phần video thực sự trình bày. Các prompt bên dưới được viết mới, không sao chép câu mẫu.

- **rediumvex/viral-hooks-skill** — [https://github.com/rediumvex/viral-hooks-skill](https://github.com/rediumvex/viral-hooks-skill); giấy phép ghi nhận: `MIT License`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo cách phân loại hook thành nhiều nhóm tu từ để tạo lựa chọn khác nhau, chẳng hạn câu hỏi, mini-story và phản biện. Câu chữ và khuôn prompt được sáng tác mới.

- **Creative best practices for performance ads — TikTok for Business** — [https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en](https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en); giấy phép ghi nhận: `Không rõ/chưa xác minh`; phân loại: **tự viết mới theo ý tưởng**. Tham khảo định hướng nền tảng về mở đầu nhanh, thể hiện proposition sớm và dùng hình ảnh/hành động làm ngữ cảnh cho thông điệp. Khuyến nghị nền tảng không được diễn giải thành bảo đảm hiệu quả.

## Ghi chú nguồn và phạm vi

Đã mở trực tiếp hai tệp LICENSE và nội dung skill GitHub, cùng hướng dẫn TikTok for Business. Hai repository nêu MIT License; tài liệu TikTok được dùng làm nguồn tham khảo thực hành nhưng giấy phép mở không được xác minh. Ý tưởng được diễn giải thành cấu trúc chung; không chép nguyên văn. Các ví dụ có placeholder để người dùng điền, đặc biệt với số liệu; các hook không cam kết hiệu quả và không nên điền tuyên bố thực tế nếu thiếu căn cứ.
