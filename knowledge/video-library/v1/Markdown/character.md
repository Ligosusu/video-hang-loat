# Đồng nhất nhân vật

ĐỒNG NHẤT NHÂN VẬT (Character Consistency) cho tool video hàng loạt — thư viện chuyên sâu tiếng Việt

**ID nhóm:** `character`  
**Số prompt đạt:** 9  
**Số skill/checklist đạt:** 3  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Tạo/cập nhật character sheet

- **Ngành:** Video, quảng cáo, du lịch
- **Mục đích:** Tạo hồ sơ có thể lưu và dùng qua nhiều tập.
- **Nền tảng:** LLM đa phương thức, ChatGPT, Claude, Gemini
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo hồ sơ nhân vật tiếng Việt có thể lưu và tái sử dụng xuyên series, dựa CHỈ trên {{brief}}, {{name}}, {{handle}}, {{references}}, {{series}}. Không suy diễn dữ kiện còn thiếu: ghi [CẦN CHỐT] và đặt câu hỏi ngắn; chỉ nêu tuổi khi hồ sơ xác nhận nhân vật là người trưởng thành. Tách rõ (1) dữ kiện do brief cung cấp, (2) quan sát trực tiếp từ reference, (3) dữ kiện chưa xác nhận. Không nhận diện người thật từ ảnh.

Trả đúng các mục: A. Nhận dạng và version; B. Nguồn dữ kiện/độ chắc chắn; C. Khuôn mặt, tóc, da, vóc dáng/chiều cao; D. Dấu hiệu nhận diện và bên trái/phải theo phía nhân vật; E. Trang phục/phụ kiện; F. Bảng màu; G. Phong cách hình ảnh/ánh sáng; H. Continuity; I. Bất biến; J. Biến được phép; K. Negative constraints; L. Prompt lock độc lập, tự đủ, dùng trực tiếp; M. Nghiệm thu PASS/FAIL và các điểm cần duyệt; N. Nhật ký thay đổi chỉ ghi thay đổi đã được duyệt. Nếu dữ liệu trong brief và ảnh khác nhau, nêu mâu thuẫn, không tự chọn. Gợi ý dùng cùng reference/version khi công cụ hỗ trợ; không hứa giữ danh tính tuyệt đối. Không tạo claims, số liệu, giá hoặc thông tin thương mại không có trong đầu vào.
```

### Biến cần điền

- `{{brief}}`
- `{{name}}`
- `{{handle}}`
- `{{references}}`
- `{{series}}`

### Ví dụ đầu vào đã điền

- `brief`: Nhân vật dẫn chuyện cho series video du lịch hư cấu ở Hội An. Các chi tiết nhận diện đã được người tạo nhân vật chốt: nữ Việt Nam trưởng thành, 29 tuổi; mặt trái xoan hơi dài, mắt nâu hạt dẻ, nốt ruồi dưới đuôi mắt trái; tóc đen nâu sóng lơi giữa lưng; da vàng ấm; dáng thanh mảnh khỏe, cao tương đối 1,65 m. Trang phục cố định: sơ mi linen kem ngà xắn tay, quần teal đậm, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ nâu cổ tay trái, ba lô canvas xanh rêu, khuyên bạc. Phong cách tài liệu du lịch hiện thực, màu ấm tự nhiên. Chỉ đổi tư thế, biểu cảm, địa điểm, thời tiết, máy quay.
- `handle`: @LinhAn
- `name`: Linh An
- `references`: references/linh-an-character-reference.png; bản master v1.0 được duyệt, ảnh toàn thân chính diện và chân dung 3/4. Các mô tả nhận diện trong brief khớp ảnh; quyền sử dụng ảnh do chủ dự án tự xác nhận, không suy luận quyền từ repo.
- `series`: Một chuyến đi chậm — chuỗi video du lịch hư cấu

### Ví dụ đầu ra cụ thể

A. Nhận dạng/version: Linh An — @LinhAn — v1.0; người dẫn chuyện cho series ‘Một chuyến đi chậm’.
B. Căn cứ: chi tiết nhận diện, tuổi trưởng thành, trang phục và phong cách do brief chốt; ảnh master references/linh-an-character-reference.png được nêu là đã duyệt và khớp mô tả. Không thêm dữ kiện ngoài hai đầu vào này.
C. Nhận diện: nữ Việt Nam trưởng thành, 29 tuổi; mặt trái xoan hơi dài, mắt nâu hạt dẻ; tóc đen nâu sóng lơi dài giữa lưng; da vàng ấm; vóc dáng thanh mảnh khỏe, chiều cao tương đối 1,65 m.
D. Dấu hiệu: nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật.
E. Trang phục: sơ mi linen kem ngà xắn tay, quần teal đậm, thắt lưng nâu, sneaker trắng ngà; bandana vàng ở cổ tay phải, đồng hồ dây nâu ở cổ tay trái, ba lô canvas xanh rêu, khuyên bạc.
F–G. Palette kem/ngà, teal, nâu, vàng, xanh rêu; phong cách phim tài liệu du lịch hiện thực, màu ấm tự nhiên.
H–J. Giữ nguyên mặt, tuổi, tóc, dáng, nốt ruồi, trang phục và vị trí phụ kiện; được đổi tư thế, biểu cảm, địa điểm, thời tiết và máy quay.
K. Negative: không đảo trái/phải, thêm/bỏ phụ kiện, đổi trang phục/palette, làm méo mặt/tỷ lệ, tạo chữ/logo/watermark hoặc tuyên bố reference bảo đảm giống tuyệt đối.
L. Prompt lock độc lập: ‘Linh An, phụ nữ Việt Nam trưởng thành 29 tuổi, người dẫn chuyện du lịch; mặt trái xoan hơi dài, mắt nâu hạt dẻ, nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật; tóc đen nâu sóng lơi dài giữa lưng, da vàng ấm, dáng thanh mảnh khỏe, cao tương đối 1,65 m. Mặc sơ mi linen kem ngà xắn tay, quần teal đậm, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ dây nâu cổ tay trái, ba lô canvas xanh rêu, khuyên bạc. Phim tài liệu du lịch hiện thực, màu ấm tự nhiên. Không đổi các đặc điểm và vị trí phụ kiện; chỉ đổi tư thế, biểu cảm, địa điểm, thời tiết, máy quay. Dùng cùng reference/version nếu được hỗ trợ; không đảm bảo giống tuyệt đối.’
M–N. Nghiệm thu PASS theo đầu vào; chưa có thay đổi được duyệt, nhật ký trống. Không còn dữ kiện trọng yếu chưa chốt.

**QA:** REVISED — Bổ sung phân biệt dữ kiện/quan sát/chưa xác nhận, quy tắc xử lý mâu thuẫn và khuôn đầu ra đầy đủ; toàn bộ biến được điền cụ thể.  
**Số vòng bổ sung/sửa:** 1

## Prompt 2. Character lock cho nhiều cảnh

- **Ngành:** Sản xuất video hàng loạt
- **Mục đích:** Tạo prompt cảnh với khóa canonical được lặp nguyên văn.
- **Nền tảng:** LLM, Pipeline JSON/CSV, Tool video có nhận ảnh nếu hỗ trợ
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo {{scene_count}} cảnh cho {{episode}} từ {{character_sheet}}, dùng reference {{reference_image}}, nền tảng/mode {{platform_mode}}, tỷ lệ và thời lượng {{format}}. Nếu đầu vào thiếu dữ kiện cần thiết, liệt kê [CẦN CHỐT] thay vì tự bịa.

Đầu ra gồm: (1) canonical_lock duy nhất, đầy đủ, tự đủ, dựa trên character_sheet; (2) danh sách cảnh đúng số lượng yêu cầu, mỗi cảnh có scene_id, mục đích/địa điểm/thời điểm, shot/camera/action/expression/background/light, lời thoại chỉ khi được cung cấp hoặc yêu cầu, negative constraints và full_scene_prompt; (3) kiểm tra continuity PASS/FAIL cho mặt, tuổi, tóc, da, dáng/tỷ lệ, dấu hiệu và bên trái/phải, trang phục, phụ kiện, palette, style, reference/version; (4) các điểm cần duyệt.

Mỗi full_scene_prompt phải bắt đầu bằng đúng nguyên văn canonical_lock, không thêm tiền tố, không đổi dấu câu/khoảng trắng/nội dung; chỉ sau lock mới ghi chỉ dẫn riêng của cảnh. Không rút gọn thành ‘như trên’, không mâu thuẫn hoặc âm thầm sửa identity. Dùng reference đã duyệt nếu tool hỗ trợ; không hứa bảo đảm danh tính. Thay đổi identity cần duyệt và version mới. Nếu không thể bảo đảm bản sao lock byte-for-byte trong đầu ra, đánh dấu FAIL thay vì tuyên bố PASS.
```

### Biến cần điền

- `{{scene_count}}`
- `{{episode}}`
- `{{character_sheet}}`
- `{{reference_image}}`
- `{{platform_mode}}`
- `{{format}}`

### Ví dụ đầu vào đã điền

- `character_sheet`: Linh An v1.0: người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành); mặt trái xoan hơi dài, mắt nâu hạt dẻ, nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật; da vàng ấm; tóc đen nâu sóng lơi giữa lưng; dáng thanh mảnh khỏe, cao tương đối 1,65 m. Sơ mi linen kem ngà xắn dưới khuỷu, quần teal đậm, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Style tài liệu du lịch hiện thực, màu ấm tự nhiên. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay.
- `episode`: Tập thử — buổi sáng ở bến sông Hội An
- `format`: 16:9, 8 giây
- `platform_mode`: image-to-video có reference image; khả năng truyền reference xác nhận ở giao diện trước khi tạo
- `reference_image`: references/linh-an-character-reference.png (master đã duyệt, v1.0)
- `scene_count`: 1

### Ví dụ đầu ra cụ thể

canonical_lock: KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.
Cảnh 1 — bến sông bình minh, 16:9, 8 giây; reference: references/linh-an-character-reference.png, v1.0. full_scene_prompt bắt đầu bằng canonical_lock nguyên văn phía trên, không sửa ký tự; sau lock: ‘Khung trung rộng bên sông Hội An lúc bình minh. Linh An đứng nhìn máy quay, mỉm cười; sương mỏng và thuyền gỗ ở xa, ánh vàng dịu. Máy tiến chậm, giữ mặt và toàn bộ phụ kiện nhìn rõ. Không chữ/phụ đề/logo.’
Continuity: PASS — một cảnh; identity/outfit/phụ kiện đúng sheet; chưa có xung đột. Chỉ tạo sau khi xác nhận công cụ hỗ trợ ảnh tham chiếu; không cam kết khóa tuyệt đối.

**QA:** REVISED — Làm rõ cấu trúc đầu ra, điều kiện đúng số cảnh, kiểm tra literal lock và báo FAIL nếu không thể xác minh; ví dụ có lock và cảnh dùng được.  
**Số vòng bổ sung/sửa:** 1

## Prompt 3. Continuity pack series

- **Ngành:** Series video, agency, nội dung du lịch
- **Mục đích:** Kiểm soát tài sản và thay đổi có duyệt xuyên tập.
- **Nền tảng:** LLM, Notion/Docs, Pipeline batch prompt
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Lập continuity pack dùng được cho {{series}}, {{episodes}} tập, thể loại {{genre}}, tool/mode {{tool}}, character sheets {{sheets}}, tài sản lặp {{assets}}, manifest đầu vào {{manifest}}, brief tập {{episode_brief}}. Chỉ dùng dữ kiện đầu vào; thông tin thiếu ghi [CẦN CHỐT], khả năng công cụ chưa xác minh ghi ‘cần kiểm tra’. Không tạo claims, giá hay số liệu thương mại.

Trả theo các phần: 1) phạm vi và giả định; 2) manifest dạng bảng handle/file/version/loại tài sản/trạng thái duyệt/quyền đã xác nhận hoặc chưa xác nhận; 3) bất biến nhân vật và biến linh hoạt; 4) ledger theo tập về outfit/đạo cụ/trạng thái/địa lý, có trạng thái trước-sau và lý do thay đổi; 5) shot list có tập, shot, timecode, action/camera/setting; 6) full prompt cho từng shot, tự đủ và bắt đầu bằng canonical lock nguyên văn lấy từ sheet, sau đó mới có chỉ dẫn riêng; 7) audit drift PASS/FAIL theo thuộc tính; 8) mâu thuẫn/câu hỏi cần duyệt; 9) quyền. Tách quyền của repository, ảnh, nhân vật và model/dịch vụ; không suy rộng license. Không tuyên bố ảnh/reference bảo đảm giống tuyệt đối. Nếu chưa thể chép lock nguyên văn hoặc quyền/tài sản chưa rõ, gắn HOLD, không tự sửa hoặc xuất bản.
```

### Biến cần điền

- `{{series}}`
- `{{episodes}}`
- `{{genre}}`
- `{{tool}}`
- `{{sheets}}`
- `{{assets}}`
- `{{manifest}}`
- `{{episode_brief}}`

### Ví dụ đầu vào đã điền

- `assets`: references/linh-an-character-reference.png v1.0; sổ ghi cảnh; không có asset khác đã xác nhận
- `episode_brief`: Tập 1: bình minh bên sông, sau đó quan sát mái ngói phố cổ; outfit giữ nguyên. Tập 2: lắng nghe người bán ở chợ, sau đó đi dạo bờ biển chiều; outfit giữ nguyên. Không nêu thông tin thương mại.
- `episodes`: 2 tập: Tập 1 bến sông và phố cổ; Tập 2 chợ địa phương và bờ biển
- `genre`: Series video du lịch tài liệu hư cấu
- `manifest`: @LinhAn / v1.0 / references/linh-an-character-reference.png / ảnh master / duyệt nội bộ theo brief / quyền ảnh cần chủ dự án xác nhận riêng
- `series`: Một chuyến đi chậm
- `sheets`: Linh An v1.0, sheet đã duyệt; sơ mi linen kem ngà, quần teal, bandana phải, đồng hồ trái, ba lô xanh rêu
- `tool`: Pipeline image-to-video; khả năng gắn reference cần xác minh ở giao diện

### Ví dụ đầu ra cụ thể

1) Phạm vi: 2 tập hư cấu; tool image-to-video, reference attachment cần kiểm tra.
2) Manifest: @LinhAn, sheet v1.0; ảnh master references/linh-an-character-reference.png v1.0, trạng thái ảnh đã duyệt theo brief, quyền ảnh cần chủ dự án xác nhận; không có license được suy ra cho ảnh từ license repo.
3) Bất biến: mặt/tuổi/tóc/dáng/nốt ruồi trái, sơ mi kem, quần teal, bandana cổ tay phải, đồng hồ trái, ba lô xanh rêu, khuyên bạc, palette/style. Linh hoạt: hành động, biểu cảm, địa điểm, thời tiết, máy quay.
4) Ledger: Tập 1 — outfit v1.0, ba lô nguyên vẹn; sông lúc bình minh → phố cổ buổi sáng, không đổi đạo cụ. Tập 2 — outfit v1.0, phụ kiện giữ nguyên; chợ → bờ biển chiều, không có thay đổi trạng thái được cung cấp. Không tự thêm áo/đạo cụ.
5) Shot list: E1-S1 00:00–00:08 bến sông, khung trung rộng, Linh An nhìn máy quay; E1-S2 00:08–00:16 phố cổ, tracking trung, dừng nhìn mái ngói; E2-S1 00:00–00:08 quầy trái cây, trung-cận, lắng nghe và gật đầu; E2-S2 00:08–00:16 bờ biển, toàn thân 3/4, bước vài bước rồi nhìn chân trời.
6) Full prompt từng shot: sử dụng nguyên văn canonical lock trong sheet Linh An v1.0 làm tiền tố không sửa; sau lock ghi chỉ dẫn riêng tương ứng ở shot list. Nếu bản xuất không mở đầu bằng lock chính xác thì FAIL/HOLD, không gửi tạo.
7) Audit: PASS về continuity dựa trên brief—các cảnh giữ nguyên identity, outfit và phụ kiện.
8) Cần duyệt: xác nhận quyền ảnh; kiểm tra UI có nhận đúng ảnh tham chiếu và phiên bản.
9) Quyền: không có kết luận về quyền ảnh/model/dịch vụ từ thông tin license repository; chờ xác nhận của chủ dự án. Reference không bảo đảm giống tuyệt đối.

**QA:** REVISED — Đã biến yêu cầu đầu ra thành pack có cấu trúc, ledger và điều kiện HOLD; ví dụ dùng dữ kiện hư cấu cụ thể, không bịa claims/số liệu.  
**Số vòng bổ sung/sửa:** 1

## Prompt 4. Tạo ảnh tham chiếu chuẩn cho nhân vật Linh An

- **Ngành:** Video series / nhân vật nhất quán
- **Mục đích:** Sinh ảnh neo gốc toàn thân và chân dung để đính kèm khi tạo từng cảnh; minh họa cách lưu reference.
- **Nền tảng:** Công cụ sinh ảnh có nhận ảnh tham chiếu, Pipeline image/video AI
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo contact sheet ngang hai góc, nền xám ấm trung tính, ánh sáng mềm, không chữ/nhãn/logo/watermark. Trái: Linh An toàn thân chính diện thấy rõ giày/đồ; phải: chân dung bán thân 3/4. Cùng phụ nữ Việt Nam trưởng thành 29 tuổi, mặt trái xoan, mắt nâu, nốt ruồi dưới đuôi mắt trái, da vàng ấm, tóc đen nâu sóng lơi giữa lưng, dáng thanh mảnh 1,65 m. Sơ mi linen kem xắn tay, quần teal, thắt lưng nâu, sneaker ngà; bandana vàng phải, đồng hồ nâu trái, ba lô xanh rêu, khuyên bạc. Hiện thực tài liệu du lịch, màu ấm tự nhiên; hai góc cùng người/outfit, không che mặt, không đổi bên, không méo/chữ. Nếu contact sheet lỗi, tạo hai ảnh riêng rồi duyệt. Lưu tại `references/linh-an-character-reference.png`, quản lý version, không ghi đè. Prompt không bảo đảm chính xác.
```

### Biến cần điền

_Không có biến bắt buộc._

### Ví dụ đầu vào đã điền



### Ví dụ đầu ra cụ thể

Contact sheet ngang trên nền xám ấm trung tính, ánh sáng mềm đồng nhất, không chữ/nhãn/logo/watermark. Khung trái là Linh An toàn thân chính diện, nhìn rõ sneaker trắng ngà, sơ mi linen kem ngà xắn tay, quần teal đậm, thắt lưng nâu, bandana vàng ở cổ tay phải, đồng hồ dây nâu ở cổ tay trái, ba lô canvas xanh rêu đeo đủ hai quai và khuyên bạc. Khung phải là cùng Linh An ở chân dung bán thân góc 3/4, nhận ra mặt trái xoan, mắt nâu, nốt ruồi dưới đuôi mắt trái của nhân vật, tóc đen nâu sóng lơi. Ánh sáng và palette ấm tự nhiên khớp giữa hai khung; không che mặt, không đảo phụ kiện, không thêm người hoặc đổi outfit. Lưu bản duyệt mới tại references/linh-an-character-reference.png, quản lý version và không ghi đè master. Nếu contact sheet khiến công cụ tạo hai người/không giữ continuity, tạo hai ảnh riêng rồi duyệt ghép. Kết quả ảnh tham chiếu không bảo đảm giống tuyệt đối.

**QA:** PASS — Prompt tự đủ, quy định bố cục hai góc, nhân vật, outfit, negative constraints, đường dẫn/version và phương án khi contact sheet lỗi; không có biến.  
**Số vòng bổ sung/sửa:** 0

## Prompt 5. Cảnh mẫu: Mở tập — bến sông bình minh

- **Ngành:** Video series du lịch — Đồng nhất nhân vật
- **Mục đích:** Tạo một cảnh trong cùng tập với nhân vật đã khóa và ảnh tham chiếu duy nhất.
- **Nền tảng:** Image-to-video / text-to-video có reference image
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung rộng bên sông Hội An lúc bình minh. Linh An nhìn máy quay, mỉm cười mở lời; sương mỏng, thuyền gỗ xa, ánh vàng dịu. Máy tiến chậm. Không chữ/phụ đề/logo.
```

### Biến cần điền

_Không có biến bắt buộc._

### Ví dụ đầu vào đã điền



### Ví dụ đầu ra cụ thể

Khung trung rộng mở ra bên sông Hội An lúc bình minh; Linh An đứng rõ ở tiền cảnh, nhìn máy quay và bắt đầu lời dẫn bằng nụ cười nhẹ. Sương mỏng, thuyền gỗ ở xa, ánh vàng dịu; máy tiến chậm nhưng không che mặt hay làm méo tỷ lệ. Giữ mặt trái xoan, tóc đen nâu dài giữa lưng, nốt ruồi dưới đuôi mắt trái, sơ mi kem, quần teal, bandana vàng cổ tay phải, đồng hồ cổ tay trái, ba lô xanh rêu hai quai và khuyên bạc đúng master. Không thêm chữ/logo/phụ đề. Reference sử dụng: references/linh-an-character-reference.png; hình ảnh giữ continuity với cảnh sau và không tuyên bố nhận diện tuyệt đối.

**QA:** PASS — Nội dung cảnh tự đủ và reference đúng; ví dụ đầu ra đã cụ thể hóa hành động, framing, môi trường, các dấu hiệu/outfit và continuity.  
**Số vòng bổ sung/sửa:** 0

## Prompt 6. Cảnh mẫu: Phố cổ — quan sát kiến trúc

- **Ngành:** Video series du lịch — Đồng nhất nhân vật
- **Mục đích:** Tạo một cảnh trong cùng tập với nhân vật đã khóa và ảnh tham chiếu duy nhất.
- **Nền tảng:** Image-to-video / text-to-video có reference image
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung tracking ngang phố cổ. Linh An đi chậm, dừng bên tường vàng ngước nhìn mái ngói; người xa mờ không che cô. Nắng sớm dịu, máy êm, cảm xúc tò mò. Không chữ/logo.
```

### Biến cần điền

_Không có biến bắt buộc._

### Ví dụ đầu vào đã điền



### Ví dụ đầu ra cụ thể

Cùng Linh An v1.0 từ cảnh bến sông, dùng references/linh-an-character-reference.png. Khung trung tracking ngang phố cổ buổi sáng: cô bước chậm, dừng cạnh tường vàng và ngước nhìn mái ngói với vẻ tò mò. Gương mặt, tóc đen nâu, nốt ruồi dưới đuôi mắt trái, sơ mi linen kem, quần teal, bandana vàng bên phải, đồng hồ bên trái, ba lô xanh rêu hai quai và khuyên bạc không đổi; người đi xa chỉ mờ, không che cô. Nắng sớm dịu, chuyển động máy êm, màu tài liệu ấm tự nhiên; không chữ/logo. Continuity rõ với cảnh mở tập: chỉ thay địa điểm, hành động và góc máy.

**QA:** PASS — Đầu ra mẫu nêu rõ continuity với cảnh mở tập và đúng reference asset; prompt nguồn đầy đủ.  
**Số vòng bổ sung/sửa:** 0

## Prompt 7. Cảnh mẫu: Chợ địa phương — trò chuyện

- **Ngành:** Video series du lịch — Đồng nhất nhân vật
- **Mục đích:** Tạo một cảnh trong cùng tập với nhân vật đã khóa và ảnh tham chiếu duy nhất.
- **Nền tảng:** Image-to-video / text-to-video có reference image
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung-cận quầy trái cây. Linh An lắng nghe người bán ngoài khung, gật đầu rồi cười; không ai che mặt. Ánh sáng mái chợ khuếch tán, máy ổn định; không chữ đọc được/phụ đề/logo.
```

### Biến cần điền

_Không có biến bắt buộc._

### Ví dụ đầu vào đã điền



### Ví dụ đầu ra cụ thể

Cùng Linh An v1.0, dùng references/linh-an-character-reference.png. Khung trung-cận tại quầy trái cây trong chợ; Linh An lắng nghe người bán ngoài khung, gật đầu rồi mỉm cười. Mặt và nốt ruồi dưới đuôi mắt trái nhìn rõ, không ai chắn tiền cảnh; tóc, sơ mi kem, quần teal và toàn bộ phụ kiện giữ nguyên vị trí—bandana vàng ở cổ tay phải, đồng hồ nâu ở cổ tay trái, ba lô xanh rêu đủ hai quai, khuyên bạc. Ánh sáng mái chợ khuếch tán, máy ổn định, không chữ đọc được/phụ đề/logo. Continuity outfit/nhận diện theo master references/linh-an-character-reference.png.

**QA:** PASS — Prompt nêu action, framing, điều kiện không che nhân vật và negative; ví dụ cụ thể, giữ đúng reference và phụ kiện hai bên.  
**Số vòng bổ sung/sửa:** 0

## Prompt 8. Cảnh mẫu: Bờ biển — gió chiều

- **Ngành:** Video series du lịch — Đồng nhất nhân vật
- **Mục đích:** Tạo một cảnh trong cùng tập với nhân vật đã khóa và ảnh tham chiếu duy nhất.
- **Nền tảng:** Image-to-video / text-to-video có reference image
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung toàn thân 3/4 ở bờ biển chiều. Linh An bước vài bước nhìn chân trời; gió nhẹ lay tóc, ba lô đủ hai quai. Dolly lùi, giữ màu tự nhiên. Không chữ/phụ đề/logo.
```

### Biến cần điền

_Không có biến bắt buộc._

### Ví dụ đầu vào đã điền



### Ví dụ đầu ra cụ thể

Cùng Linh An v1.0, reference references/linh-an-character-reference.png. Khung toàn thân 3/4 ở bờ biển chiều; cô bước vài bước trên bờ rồi nhìn chân trời, gió nhẹ lay tóc nhưng không che mặt. Giữ sơ mi linen kem xắn tay, quần teal, thắt lưng nâu, sneaker ngà, bandana vàng cổ tay phải, đồng hồ dây nâu cổ tay trái, ba lô xanh rêu đủ hai quai và khuyên bạc. Dolly lùi chậm, ánh chiều vẫn giữ màu da và palette tự nhiên; không đổi phục trang vì cảnh ngoài trời, không chữ/phụ đề/logo. Nối continuity từ cảnh chợ bằng cùng tóc, gương mặt, nốt ruồi và outfit master.

**QA:** PASS — Đầu ra mẫu cụ thể và liên kết continuity qua cảnh chợ; nguồn prompt đã đủ chỉ dẫn cảnh và khóa.  
**Số vòng bổ sung/sửa:** 0

## Prompt 9. Cảnh mẫu: Kết tập — nhìn lại hành trình

- **Ngành:** Video series du lịch — Đồng nhất nhân vật
- **Mục đích:** Tạo một cảnh trong cùng tập với nhân vật đã khóa và ảnh tham chiếu duy nhất.
- **Nền tảng:** Image-to-video / text-to-video có reference image
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung tĩnh sân thượng chạng vạng. Linh An quay từ 3/4 về máy quay, kết lời chân thành, cười nhẹ; ánh xanh pha đèn vàng vẫn giữ màu da, push-in nhỏ rồi dừng. Không chữ/logo.
```

### Biến cần điền

_Không có biến bắt buộc._

### Ví dụ đầu vào đã điền



### Ví dụ đầu ra cụ thể

Cùng Linh An v1.0, dùng references/linh-an-character-reference.png. Khung trung tĩnh trên sân thượng lúc chạng vạng; cô quay từ góc 3/4 về máy quay, kết lời chân thành bằng nụ cười nhẹ. Push-in nhỏ rồi dừng. Ánh xanh trời pha đèn vàng nhưng giữ đúng tông da vàng ấm và màu áo kem; mặt, tóc, nốt ruồi dưới đuôi mắt trái, quần teal, bandana cổ tay phải, đồng hồ cổ tay trái, ba lô xanh rêu và khuyên bạc không đổi. Không chữ/logo/phụ đề. Kết cảnh giữ continuity nhận diện/outfit của cả hành trình; chỉ địa điểm, ánh sáng, biểu cảm và máy quay đổi.

**QA:** PASS — Prompt hoàn chỉnh; ví dụ đầu ra cụ thể, mô tả continuity xuyên hành trình và trỏ đúng reference asset.  
**Số vòng bổ sung/sửa:** 0

## Skill/checklist 1. Quản lý reference

**Prompt mẫu đầy đủ dùng ngay**

```text
Với {{sheet}}, {{candidate_files}}, {{rights}}, lập manifest handle/version/file/góc/nền/ánh sáng/quyền/ngày duyệt; chấm ACCEPT/REJECT, nêu lỗi và cách khắc phục. Ưu tiên toàn thân chính diện + mặt 3/4, nền trung tính, ánh sáng đều, dấu hiệu/trang phục rõ, không chữ. Không nhận diện người thật. Tách license ảnh/repo/model. Ghi cách gắn đúng reference từng shot nếu tool hỗ trợ; không cam kết giống tuyệt đối.
```

**Biến cần điền**

- `{{sheet}}`
- `{{candidate_files}}`
- `{{rights}}`

**Checklist áp dụng**

- [ ] Handle/version ổn định, không ghi đè âm thầm.
- [ ] Có toàn thân trước và góc 3/4; đọc rõ dáng/đồ.
- [ ] Mặt/dấu hiệu không bị che; ánh sáng không sai màu.
- [ ] Không chữ, watermark, duplicate.
- [ ] Ghi trái/phải theo nhân vật và quyền ảnh riêng.
- [ ] Gắn đúng file/version vào từng shot nếu hỗ trợ.

**Ví dụ áp dụng/đầu ra cụ thể**

Input cụ thể: sheet Linh An v1.0; candidate_files gồm references/linh-an-character-reference.png (contact sheet hai góc, đề xuất master), ref-test-side.png (mặt bị tóc che), ref-v0.9.png (bản cũ); rights: chủ dự án xác nhận nội bộ ảnh master, quyền hai file còn lại chưa rõ.
Manifest kết quả: @LinhAn / v1.0 / references/linh-an-character-reference.png / toàn thân chính diện + chân dung 3/4 / nền xám ấm / ánh sáng mềm / ACCEPT có điều kiện sau khi lưu ngày và người duyệt / quyền ảnh theo xác nhận chủ dự án, không suy rộng. ref-test-side.png REJECT: tóc che dấu hiệu và không thấy rõ phụ kiện; khắc phục bằng ảnh 3/4 không che mặt. ref-v0.9.png HOLD: version cũ, không dùng nhầm. Gắn master đã duyệt vào từng shot nếu UI hỗ trợ; kiểm tra đúng file/version trước khi tạo. Không nhận diện người ngoài ảnh và không cam kết giống tuyệt đối.

**Ghi chú dựng/render**

- Manifest nên hiển thị ngày duyệt, người duyệt và trạng thái quyền riêng với license repo/model.
- Giữ master bất biến; lưu bản mới bằng version mới thay vì ghi đè.
- Nếu giao diện không xác nhận file/version được đính kèm, đánh dấu HOLD.
- Ảnh tham chiếu không phải bảo đảm danh tính.

**QA:** REVISED — Làm rõ ACCEPT có điều kiện/HOLD và áp dụng checklist cho ba file cụ thể; full_prompt, biến và quyền được tách bạch.  
**Số vòng bổ sung/sửa:** 1

## Skill/checklist 2. Audit continuity nhiều shot

**Prompt mẫu đầy đủ dùng ngay**

```text
Đối chiếu {{scene_prompts}} với {{lock}}, {{manifest}}, {{state_ledger}} theo từng shot: mặt/tuổi/tóc/dáng/dấu hiệu/phụ kiện và trái-phải/trang phục/palette/style/trạng thái/địa lý. Tìm mô tả thiếu, ‘như trước’, lock sai ký tự, phụ kiện nhảy bên, đạo cụ mất, trạng thái không nối (ví dụ đồ khô sau cảnh ướt), màu đổi do ánh sáng, tỷ lệ méo hoặc reference/version sai.
Trả bảng shot_id, PASS/FAIL, bằng chứng cụ thể, thuộc tính kiểm tra, sửa tối thiểu, GENERATE/HOLD và câu hỏi cần duyệt. Mỗi prompt phải tự đủ và bắt đầu bằng lock nguyên văn; không tự sửa lock. Không suy diễn chuyển trạng thái/địa lý không có trong ledger; thiếu dữ kiện ghi [CẦN CHỐT]. Chỉ GENERATE khi không có drift/mâu thuẫn trọng yếu và reference đã xác minh nếu tool yêu cầu. Không hứa reference bảo đảm giống tuyệt đối.
```

**Biến cần điền**

- `{{scene_prompts}}`
- `{{lock}}`
- `{{manifest}}`
- `{{state_ledger}}`

**Checklist áp dụng**

- [ ] Mỗi shot tự đủ, không dựa vào trí nhớ.
- [ ] Lock đầu prompt đúng từng ký tự.
- [ ] Trái/phải theo nhân vật, màu/style ổn định.
- [ ] Trang phục, đạo cụ, địa lý nối logic.
- [ ] Góc máy không làm đổi nhận diện/tỷ lệ.
- [ ] Đúng reference/version.
- [ ] Mâu thuẫn chưa duyệt hoặc drift rõ thì HOLD.

**Ví dụ áp dụng/đầu ra cụ thể**

Input: lock Linh An v1.0 xác định sơ mi kem, bandana vàng cổ tay phải; manifest gắn references/linh-an-character-reference.png v1.0; ledger ghi outfit giữ nguyên cả tập. E1-S1 đúng lock ở bến sông; E1-S2 yêu cầu áo đỏ; E1-S3 mô tả bandana ở cổ tay trái.
Audit: E1-S1 PASS — prompt bắt đầu đúng lock, identity/outfit khớp, reference master đã khai báo. E1-S2 FAIL — áo đỏ mâu thuẫn sơ mi kem và ledger không có thay đổi được duyệt; HOLD, bỏ yêu cầu áo đỏ hoặc xin duyệt version phục trang mới rồi cập nhật ledger. E1-S3 FAIL — bandana bị đảo sang trái; HOLD, sửa tối thiểu thành cổ tay phải nhưng không chỉnh lock. Batch HOLD cho tới khi S2 được giải quyết và cả ba prompt đều bắt đầu bằng lock nguyên văn.

**Ghi chú dựng/render**

- Hiển thị từng sai lệch cùng trích dẫn ngắn từ shot và lock/ledger.
- Không tự phê duyệt thay đổi; ghi HOLD và câu hỏi cần chủ sở hữu duyệt.
- Nếu so ảnh, ưu tiên góc/crop tương tự; xem ánh sáng và che khuất trước khi kết luận drift.
- Đánh dấu PASS không đồng nghĩa công cụ bảo đảm identity.

**QA:** REVISED — Thêm đầu ra dạng bảng, quy tắc thiếu dữ kiện và điều kiện GENERATE/HOLD; worked example thực sự áp checklist lên ba shot.  
**Số vòng bổ sung/sửa:** 1

## Skill/checklist 3. Troubleshooting drift

**Prompt mẫu đầy đủ dùng ngay**

```text
So {{outputs}} với {{reference}}, {{prompts}}, {{tool}}, {{lock}}. Với từng output ghi scene, thuộc tính lệch, severity, bằng chứng nhìn thấy, và phân biệt drift thực với phối cảnh, biểu cảm, ánh sáng, che khuất, motion blur hoặc khác crop. Nêu giả thuyết nguyên nhân dưới dạng giả thuyết, không khẳng định nếu thiếu chứng cứ.
Đề xuất một thay đổi nhỏ mỗi lần: xác minh file/slot/version reference; gỡ chỉ dẫn xung đột; nhấn đúng thuộc tính lệch; đơn giản hóa cảnh/action/camera; retest góc gần reference. Không đổi lock, không chỉnh master để khớp output sai và không đổi nhiều biến cùng lúc. Ghi người cần duyệt, kết quả retest và quyết định GENERATE/HOLD. Seed/prompt/model không loại bỏ drift chắc chắn; nếu drift lớn còn lại thì HOLD.
```

**Biến cần điền**

- `{{outputs}}`
- `{{reference}}`
- `{{prompts}}`
- `{{tool}}`
- `{{lock}}`

**Checklist áp dụng**

- [ ] Phân biệt drift với phối cảnh, biểu cảm, ánh sáng, blur, tóc che.
- [ ] Xác minh ảnh/version/slot.
- [ ] Chỉ chỉnh biến lệch, giữ lock.
- [ ] Gỡ chỉ dẫn xung đột.
- [ ] So ở góc gần reference.
- [ ] Ghi duyệt của người phụ trách.
- [ ] Drift lớn còn lại: HOLD.

**Ví dụ áp dụng/đầu ra cụ thể**

Input cụ thể: output cảnh chợ của Linh An; reference references/linh-an-character-reference.png v1.0; prompt yêu cầu trung-cận, cô quay nhẹ về quầy; tool image-to-video; lock nêu mặt trái xoan, nốt ruồi dưới đuôi mắt trái và outfit v1.0.
Quan sát: ở khung gần, đường hàm có vẻ rộng hơn master; nốt ruồi còn nhìn thấy, bandana và đồng hồ đúng bên. Vì đầu hơi xoay, phối cảnh là khả năng cần kiểm tra, chưa đủ căn cứ kết luận thay đổi identity. Severity trung bình, trạng thái HOLD retest. Bước 1: xác minh đúng ảnh/version/slot; Bước 2: tạo lại shot đơn giản, head angle gần chính diện và camera ổn định, chỉ nhấn mô tả hàm/nốt ruồi, giữ nguyên lock và outfit; Bước 3: so cạnh master ở crop tương tự. Nếu hàm tiếp tục lệch rõ, HOLD và chuyển người phụ trách duyệt; không sửa ảnh master để khớp output lỗi.

**Ghi chú dựng/render**

- Ghi bằng chứng quan sát tách khỏi giả thuyết nguyên nhân.
- Thay một yếu tố mỗi lượt và lưu prompt/retest version.
- Không dùng seed như cam kết loại drift.
- Không chấp nhận output drift lớn chỉ vì cảnh tổng thể đẹp.

**QA:** REVISED — Làm rõ quy trình một thay đổi/lần, retest và giữ nguyên master/lock; ví dụ phân biệt góc nhìn với drift bằng bằng chứng cụ thể.  
**Số vòng bổ sung/sửa:** 1

## Hồ sơ nhân vật mẫu hoàn chỉnh

```text
@LinhAn v1.0, người dẫn chuyện du lịch, 29 tuổi. Mặt trái xoan, mắt nâu, nốt ruồi dưới đuôi mắt trái; tóc đen nâu giữa lưng; da vàng ấm; dáng thanh mảnh, 1,65 m. Sơ mi kem, quần teal, sneaker ngà; bandana vàng cổ tay phải, đồng hồ trái, ba lô xanh rêu, khuyên bạc. Phong cách tài liệu hiện thực ấm nhẹ. Không đổi mặt/tóc/dáng/đồ/phụ kiện; đổi được tư thế, biểu cảm, địa điểm, ánh sáng. Dùng reference cùng version, kiểm drift.
```

## Khóa nhân vật canonical — dán nguyên văn

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.
```

## Prompt tạo ảnh tham chiếu

```text
Tạo contact sheet ngang hai góc, nền xám ấm trung tính, ánh sáng mềm, không chữ/nhãn/logo/watermark. Trái: Linh An toàn thân chính diện thấy rõ giày/đồ; phải: chân dung bán thân 3/4. Cùng phụ nữ Việt Nam trưởng thành 29 tuổi, mặt trái xoan, mắt nâu, nốt ruồi dưới đuôi mắt trái, da vàng ấm, tóc đen nâu sóng lơi giữa lưng, dáng thanh mảnh 1,65 m. Sơ mi linen kem xắn tay, quần teal, thắt lưng nâu, sneaker ngà; bandana vàng phải, đồng hồ nâu trái, ba lô xanh rêu, khuyên bạc. Hiện thực tài liệu du lịch, màu ấm tự nhiên; hai góc cùng người/outfit, không che mặt, không đổi bên, không méo/chữ. Nếu contact sheet lỗi, tạo hai ảnh riêng rồi duyệt. Lưu tại `references/linh-an-character-reference.png`, quản lý version, không ghi đè. Prompt không bảo đảm chính xác.
```

## Ảnh tham chiếu đã đóng gói

![Ảnh tham chiếu nhân vật Linh An](../references/linh-an-character-reference.png)

Ảnh: `references/linh-an-character-reference.png` (5084326 byte). Gắn cùng ảnh/version với từng cảnh nếu engine hỗ trợ; ảnh tham chiếu và prompt không bảo đảm khóa tuyệt đối.

## Cảnh mẫu trong cùng tập

### 00:00–00:08 — Mở tập — bến sông bình minh

Ảnh tham chiếu: `references/linh-an-character-reference.png`

**Prompt cảnh đầy đủ (bắt đầu bằng khóa nguyên văn):**

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung rộng bên sông Hội An lúc bình minh. Linh An nhìn máy quay, mỉm cười mở lời; sương mỏng, thuyền gỗ xa, ánh vàng dịu. Máy tiến chậm. Không chữ/phụ đề/logo.
```

**Đầu ra kỳ vọng:** Linh An mở lời bên sông bình minh; khung ổn định, nhận diện và trang phục rõ.

### 00:08–00:16 — Phố cổ — quan sát kiến trúc

Ảnh tham chiếu: `references/linh-an-character-reference.png`

**Prompt cảnh đầy đủ (bắt đầu bằng khóa nguyên văn):**

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung tracking ngang phố cổ. Linh An đi chậm, dừng bên tường vàng ngước nhìn mái ngói; người xa mờ không che cô. Nắng sớm dịu, máy êm, cảm xúc tò mò. Không chữ/logo.
```

**Đầu ra kỳ vọng:** Linh An dừng ngắm mái ngói; tracking êm, ánh sáng sớm.

### 00:16–00:24 — Chợ địa phương — trò chuyện

Ảnh tham chiếu: `references/linh-an-character-reference.png`

**Prompt cảnh đầy đủ (bắt đầu bằng khóa nguyên văn):**

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung-cận quầy trái cây. Linh An lắng nghe người bán ngoài khung, gật đầu rồi cười; không ai che mặt. Ánh sáng mái chợ khuếch tán, máy ổn định; không chữ đọc được/phụ đề/logo.
```

**Đầu ra kỳ vọng:** Linh An lắng nghe và mỉm cười ở chợ; khung trung-cận ánh sáng dịu.

### 00:24–00:32 — Bờ biển — gió chiều

Ảnh tham chiếu: `references/linh-an-character-reference.png`

**Prompt cảnh đầy đủ (bắt đầu bằng khóa nguyên văn):**

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung toàn thân 3/4 ở bờ biển chiều. Linh An bước vài bước nhìn chân trời; gió nhẹ lay tóc, ba lô đủ hai quai. Dolly lùi, giữ màu tự nhiên. Không chữ/phụ đề/logo.
```

**Đầu ra kỳ vọng:** Linh An bước trên bờ biển rồi nhìn chân trời; gió nhẹ, dolly lùi.

### 00:32–00:40 — Kết tập — nhìn lại hành trình

Ảnh tham chiếu: `references/linh-an-character-reference.png`

**Prompt cảnh đầy đủ (bắt đầu bằng khóa nguyên văn):**

```text
KHÓA CANONICAL — LINH AN, người dẫn chuyện du lịch Việt Nam, 29 tuổi (người trưởng thành). Mặt trái xoan hơi dài, gò má mềm, hàm thon, cằm nhỏ; mắt nâu hạt dẻ, mày cong nhẹ, mũi thẳng nhỏ, môi hồng đất; nốt ruồi nhỏ dưới đuôi mắt trái của nhân vật. Da vàng ấm sáng-trung bình. Tóc đen nâu sóng lơi đến giữa lưng, ngôi lệch trái nhân vật, mái dài ôm mặt. Dáng thanh mảnh khỏe, vai vừa, tỷ lệ tự nhiên, cao tương đối 1,65 m. Giữ nguyên mặt/tuổi/tóc/dáng/dấu hiệu.
ĐỒ KHÓA: sơ mi linen kem ngà tay dài xắn dưới khuỷu, quần teal đậm ống đứng, thắt lưng nâu, sneaker trắng ngà; bandana vàng cổ tay phải, đồng hồ tròn dây nâu trái, ba lô canvas xanh rêu hai quai, khuyên bạc hai tai. Không đổi/đảo bên/thêm/bỏ.
STYLE: phim tài liệu du lịch điện ảnh hiện thực, màu tự nhiên hơi ấm, da/vải chân thực, tương phản vừa; ánh sáng mềm giữ màu trung thực. Chỉ đổi hành động, biểu cảm, tư thế, địa điểm, thời tiết, máy quay. Dùng cùng reference nếu hỗ trợ; prompt/reference không bảo đảm giống tuyệt đối. Mỗi cảnh mô tả đủ, không nói ‘như trên’.
NEGATIVE: không đổi mặt/tuổi/tóc/dáng/tỷ lệ/đồ/phụ kiện/màu/phong cách; không bản sao, trẻ hóa, méo, chi thừa, da nhựa, chữ/logo/phụ đề/watermark, không đảo dấu hiệu. Không tuyên bố công cụ bảo đảm khóa.

CHỈ DẪN CẢNH RIÊNG: Khung trung tĩnh sân thượng chạng vạng. Linh An quay từ 3/4 về máy quay, kết lời chân thành, cười nhẹ; ánh xanh pha đèn vàng vẫn giữ màu da, push-in nhỏ rồi dừng. Không chữ/logo.
```

**Đầu ra kỳ vọng:** Linh An kết lời ở sân thượng, quay về máy và mỉm cười; khung hình ổn định.

## Nguồn tham khảo của nhóm

- **Character & Face Consistency — ai-creator-academy** — [https://github.com/Anil-matcha/ai-creator-academy/blob/main/tracks/01-ai-video-ads-ugc/02-character-consistency.md](https://github.com/Anil-matcha/ai-creator-academy/blob/main/tracks/01-ai-video-ads-ugc/02-character-consistency.md); giấy phép ghi nhận: `MIT (repository)`; phân loại: **tự viết mới theo ý tưởng**. Dùng ảnh neo và rà drift; seed chỉ là hỗ trợ. Không dùng lại lời văn, ảnh hay ví dụ.

- **Google Flow and Veo Prompting Skill — agbelemi** — [https://github.com/agbelemi/google-flow-scripting-skill](https://github.com/agbelemi/google-flow-scripting-skill); giấy phép ghi nhận: `MIT cho repository`; phân loại: **tự viết mới theo ý tưởng**. Handle chuẩn, manifest tài sản, storyboard phân cảnh tự đủ và audit continuity; checklist tại đây tự viết.

- **ComfyUI Omnichar — README và workflow** — [https://github.com/omnichar/ComfyUI-Omnichar](https://github.com/omnichar/ComfyUI-Omnichar); giấy phép ghi nhận: `GPL-3.0-or-later cho repository, ngoại trừ packages/omnichar-sdk riêng Apache-2.0 theo README`; phân loại: **tự viết mới theo ý tưởng**. Lưu mô tả cùng ảnh nhiều góc, phân vai và thứ tự reference. Không sao chép định dạng, mã, workflow hoặc prompt.

- **Character Consistency AI — wonderstone843** — [https://github.com/wonderstone843/character-consistency-ai](https://github.com/wonderstone843/character-consistency-ai); giấy phép ghi nhận: `MIT cho repository`; phân loại: **tự viết mới theo ý tưởng**. Phân nhóm thuộc tính mặt, vóc dáng, quần áo, palette, dấu hiệu; so đầu ra với reference, không dùng mã hay số liệu nguồn.

## Ghi chú nguồn và phạm vi

Anil-matcha gợi ý ảnh neo và kiểm drift; agbelemi gợi ý handle, manifest, storyboard, audit; Omnichar gợi ý mô tả cùng reference nhiều góc; wonderstone gợi ý nhóm thuộc tính nhận diện để so sánh. Prompt, ví dụ và checklist được tự viết mới theo ý tưởng, không sao chép nguyên văn. License chỉ thuộc phạm vi repo/thành phần đã xác minh, không cấp quyền ảnh/model/dịch vụ ngoài. Không xem số liệu README là kiểm chứng; reference/prompt không bảo đảm giữ mặt.
