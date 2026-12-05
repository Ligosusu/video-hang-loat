# Khớp khẩu hình thoại

Thư viện riêng: KHỚP KHẨU HÌNH THOẠI (Lip-sync) cho video AI/người dẫn

**ID nhóm:** `lipsync`  
**Số prompt đạt:** 4  
**Số skill/checklist đạt:** 3  
**Tình trạng nghiệm thu:** Đạt; mọi mục trong nhóm có ví dụ đã điền và đầu ra cụ thể.

> Tất cả prompt và hướng dẫn trong gói này được viết mới bằng tiếng Việt theo ý tưởng/cấu trúc tham khảo. Không có nội dung nguồn nào được chép nguyên văn.

## Prompt 1. Biên tập thoại tiếng Việt dễ khớp khẩu hình

- **Ngành:** Video giáo dục, thương hiệu, thương mại điện tử, truyền thông
- **Mục đích:** Soạn lời dẫn tiếng Việt ngắn, dễ đọc thành tiếng và thuận tiện căn vào cảnh; ưu tiên nhịp nói tự nhiên thay vì nhồi chữ.
- **Nền tảng:** ChatGPT, Claude, Gemini, trợ lý viết kịch bản bất kỳ
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Bạn là biên tập viên lời dẫn tiếng Việt cho video có người nói trước máy quay hoặc người dẫn AI. Soạn lời thoại mới theo đầu vào, giữ nguyên ý chính và từ bắt buộc; mỗi câu tập trung một ý, dùng từ quen thuộc, cú pháp dễ nói, phát âm rõ và giọng thân thiện. Hạn chế tên riêng, chuỗi số, viết tắt, ngoại ngữ khó đọc và câu nhiều mệnh đề; nếu phải dùng, nêu cách đọc nhất quán để người dùng xác nhận. Không hy sinh ý nghĩa để ép vần hoặc làm câu cụt. Chia lời theo nhịp thở/ngữ nghĩa và phân bổ đều cho từng cảnh. Đếm tiếng theo đơn vị tách bằng khoảng trắng; ghi số tiếng, tốc độ ước lượng (tiếng/giây), giây nói, giây nghỉ/biểu cảm cho từng cảnh; tổng thời lượng nói cộng nghỉ phải bằng thời lượng cảnh. Nêu rõ mọi con số là ước lượng biên tập, không phải chuẩn phổ quát. Trả về: (1) thoại hoàn chỉnh theo cảnh; (2) số tiếng và ước lượng giây nói/nghỉ từng cảnh; (3) từ/cụm có nguy cơ khó phát âm và cách đọc đề xuất; (4) một phương án viết lại nếu quá dài nhưng vẫn giữ ý. Nếu thông tin thiếu, nêu giả định thay vì bịa; không cam kết khớp khẩu hình tuyệt đối, audio cuối và preview là căn cứ duyệt. Đầu vào: chủ đề=[CHỦ ĐỀ]; người xem=[ĐỐI TƯỢNG]; giọng/miền=[GIỌNG/MIỀN]; tổng thời lượng giây=[GIÂY]; số cảnh=[SỐ CẢNH]; tốc độ=[TỐC ĐỘ: THOẢI MÁI hoặc NHANH VỪA]; CTA=[LỜI KÊU GỌI]; từ bắt buộc=[TỪ BẮT BUỘC]; từ cần tránh=[TỪ CẦN TRÁNH].
```

### Biến cần điền

- `CHỦ ĐỀ`
- `ĐỐI TƯỢNG`
- `GIỌNG/MIỀN`
- `GIÂY`
- `SỐ CẢNH`
- `TỐC ĐỘ`
- `LỜI KÊU GỌI`
- `DANH SÁCH TỪ BẮT BUỘC/CẦN TRÁNH`

### Ví dụ đầu vào đã điền

- `CHỦ ĐỀ`: Mẹo kể chuyện tự nhiên trước máy quay
- `GIÂY`: 10
- `GIỌNG/MIỀN`: Thân thiện, giọng miền Nam nhẹ
- `LỜI KÊU GỌI`: Thử kể một câu chuyện ngắn hôm nay.
- `SỐ CẢNH`: 2 cảnh, mỗi cảnh 5 giây
- `TỐC ĐỘ`: THOẢI MÁI, dự toán 4 tiếng/giây
- `TỪ BẮT BUỘC`: kể chuyện; một câu chuyện ngắn
- `TỪ CẦN TRÁNH`: viral; bảo đảm thành công
- `ĐỐI TƯỢNG`: Người mới làm video giáo dục

### Ví dụ đầu ra cụ thể

Ví dụ hoàn chỉnh, 2 cảnh tổng 10 giây; ước lượng ở 4 tiếng/giây, dành thời gian còn lại cho nghỉ và biểu cảm (không phải chuẩn phổ quát). Cảnh 1, 5 giây: “Chào bạn, hãy bắt đầu bằng một câu chuyện ngắn.” Đếm theo khoảng trắng: Chào(1) bạn(2) hãy(3) bắt(4) đầu(5) bằng(6) một(7) câu(8) chuyện(9) ngắn(10). Ước tính nói 2,50 giây + nghỉ/biểu cảm 2,50 giây = 5,00 giây. Cảnh 2, 5 giây: “Kể chuyện tự nhiên, rồi thử kể hôm nay.” Đếm: Kể(1) chuyện(2) tự(3) nhiên(4) rồi(5) thử(6) kể(7) hôm(8) nay(9). Ước tính nói 2,25 giây + nghỉ/biểu cảm 2,75 giây = 5,00 giây. CTA được giữ theo ý: “Thử kể một câu chuyện ngắn hôm nay.” Từ cần xác nhận cách đọc: không có tên riêng/viết tắt; đọc rõ cụm “câu chuyện ngắn”. Phương án rút gọn cảnh 1 nếu vấp: “Hãy bắt đầu bằng một chuyện ngắn.” Duyệt bằng audio thực và preview.

**QA:** REVISED — Đã phân biệt hai placeholder danh sách từ trước đây dùng chung [DANH SÁCH], và làm rõ đầu ra tính thời lượng theo từng cảnh.  
**Số vòng bổ sung/sửa:** 1

## Prompt 2. Prompt tạo video/image-to-video tập trung khuôn mặt người dẫn

- **Ngành:** Sản xuất video AI, quảng cáo, đào tạo, nội dung mạng xã hội
- **Mục đích:** Tạo một cảnh có khuôn mặt và biểu cảm dễ quan sát để thuận lợi xem trước đồng bộ lời nói; không giả định công cụ tạo hình nào có tính năng cụ thể.
- **Nền tảng:** trình tạo video AI dạng text-to-video, trình tạo image-to-video, công cụ dựng video có prompt
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Tạo một cảnh người dẫn nói trước máy quay theo đầu vào. Giữ nhân vật nhất quán với mô tả/ảnh tham chiếu nếu có. Bố cục cận vừa hoặc cận cảnh; khuôn mặt hướng thẳng hoặc gần thẳng về máy quay, mắt nhìn ống kính; môi và phần dưới mặt không bị tóc, tay, micro hay vật thể che. Ánh sáng mềm, đều, không nhấp nháy; máy quay ổn định; nền đơn giản; chỉ một người nói trong khung. Biểu cảm thân thiện, tự nhiên, thay đổi nhẹ theo ý nghĩa câu; tránh nhai, cười lớn hoặc gật/lắc đầu liên tục khi thoại. Miệng nghỉ tự nhiên trước và sau câu; tránh chuyển cảnh giữa một từ/cụm đang nói. Không cố mô tả chính xác viseme/phoneme nếu hệ thống không hỗ trợ. Nếu có audio riêng, dùng audio đó làm chuẩn dựng và không tự đổi lời. Không hứa lip-sync hoàn hảo; phải xem preview và sửa thủ công khi cần. Đầu vào: nhân vật/ảnh tham chiếu=[MÔ TẢ/ẢNH NHÂN VẬT]; ngôn ngữ và giọng=[NGÔN NGỮ, GIỌNG]; thoại nguyên văn=[THOẠI]; thời lượng giây=[GIÂY]; tỷ lệ khung hình=[TỶ LỆ KHUNG HÌNH]; bối cảnh=[BỐI CẢNH]; sắc thái=[BIỂU CẢM]; cảnh nối trước/sau=[MÔ TẢ CẢNH NỐI].
```

### Biến cần điền

- `MÔ TẢ/ẢNH NHÂN VẬT`
- `NGÔN NGỮ, GIỌNG`
- `THOẠI`
- `GIÂY`
- `TỶ LỆ KHUNG HÌNH`
- `BỐI CẢNH`
- `BIỂU CẢM`
- `MÔ TẢ CẢNH NỐI`

### Ví dụ đầu vào đã điền

- `BIỂU CẢM`: Thân thiện, bình tĩnh; mỉm cười nhẹ sau câu
- `BỐI CẢNH`: Phông studio sáng, tối giản
- `GIÂY`: 5 giây
- `MÔ TẢ CẢNH NỐI`: Cảnh trước kết thúc bằng khung trung; cảnh sau tiếp tục cùng góc máy và ánh sáng
- `MÔ TẢ/ẢNH NHÂN VẬT`: Người dẫn nữ trưởng thành, áo xanh nhạt; ảnh tham chiếu không cung cấp
- `NGÔN NGỮ, GIỌNG`: Tiếng Việt, giọng miền Nam nhẹ
- `THOẠI`: Chào bạn, hôm nay mình cùng khám phá cách kể chuyện thật tự nhiên.
- `TỶ LỆ KHUNG HÌNH`: 16:9

### Ví dụ đầu ra cụ thể

Prompt đã điền: Tạo cảnh 5 giây, tỷ lệ 16:9, người dẫn nữ trưởng thành mặc áo xanh nhạt trong studio sáng tối giản. Không có ảnh tham chiếu nên dùng mô tả chữ, không tự thêm đặc điểm nhận dạng khác. Người dẫn nói nguyên văn bằng tiếng Việt, giọng miền Nam nhẹ: “Chào bạn, hôm nay mình cùng khám phá cách kể chuyện thật tự nhiên.” Bố cục cận vừa, gần chính diện, nhìn ống kính; môi và phần dưới mặt nhìn rõ, không bị che. Ánh sáng mềm đều, máy quay cố định, chỉ một người nói. Nét mặt thân thiện, thay đổi nhẹ theo câu, miệng nghỉ tự nhiên trước/sau thoại; không có chuyển cảnh giữa câu. Kết bằng nụ cười nhẹ. Duy trì khung trung và ánh sáng tương thích với cảnh trước/sau. Audio cuối là chuẩn nội dung; xem preview để duyệt khẩu hình, không giả định đồng bộ hoàn hảo.

**QA:** REVISED — Đồng bộ tên placeholder trong prompt với danh sách variables, gồm mô tả cảnh nối và tỷ lệ khung hình.  
**Số vòng bổ sung/sửa:** 1

## Prompt 3. Chỉ dẫn kỹ thuật đồng bộ audio/video và xử lý lệch

- **Ngành:** Hậu kỳ, studio nội dung, video hướng dẫn, quảng cáo
- **Mục đích:** Yêu cầu trợ lý lập kế hoạch đồng bộ, chẩn đoán lệch tiếng/hình theo timecode và đề xuất phương án sửa có kiểm soát.
- **Nền tảng:** trợ lý AI dùng trong hậu kỳ, quy trình biên tập thủ công, bất kỳ trình dựng video có timeline
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Hãy đóng vai kỹ thuật viên hậu kỳ. Dựa trên thông tin cảnh, audio cuối và kết quả timestamp/alignment được cung cấp, lập bảng gồm timecode vào/ra cảnh; mốc bắt đầu/kết thúc lời; độ lệch quan sát; dấu hiệu (audio sớm/muộn, drift tăng dần, cắt cụt, nhầm người nói, miệng không tự nhiên); mức tin cậy; cách kiểm tra; phương án sửa ít phá hủy nhất. Không tự tạo số đo/timestamp khi chưa có dữ liệu; ghi “chưa đo” và tách rõ giá trị quan sát khỏi ước lượng. Trước khi sửa, xác nhận audio là chuẩn, kiểm tra sample rate, frame rate/timebase, điểm bắt đầu, độ dài hai track, khoảng lặng/cắt và thay đổi tốc độ. Lệch đều: thử căn điểm vào/ra theo mốc nghe/nhìn đã xác nhận. Drift tăng dần: kiểm tra timebase, tốc độ phát và resampling; chỉ thử time-stretch nhỏ trong giới hạn được yêu cầu, rồi nghe lại để phát hiện méo. Sai giữa câu: khoanh cụm liên quan, xác minh transcript/alignment; căn lại cả cụm hoặc đề nghị viết/thu lại, không chỉ cắt âm tiết cuối. Nếu thiếu aligner phù hợp ngôn ngữ, đánh dấu cần rà thủ công. Kết thúc bằng checklist preview ở tốc độ thực, gồm đồng bộ, cảm xúc, nhịp nghỉ, biến dạng mặt và phần cuối cảnh. Không bịa tính năng phần mềm và không cam kết chính xác tuyệt đối. Đầu vào: frame rate=[FPS]; sample rate Hz=[HZ]; thời lượng cảnh giây=[GIÂY]; transcript=[VĂN BẢN]; mốc dự kiến=[TIMESTAMP]; độ lệch quan sát=[MÔ TẢ ĐỘ LỆCH]; giới hạn time-stretch=[GIỚI HẠN TIME-STRETCH]; nền tảng=[PHẦN MỀM/QUY TRÌNH].
```

### Biến cần điền

- `FPS`
- `HZ`
- `GIÂY`
- `VĂN BẢN`
- `TIMESTAMP`
- `MÔ TẢ ĐỘ LỆCH`
- `GIỚI HẠN TIME-STRETCH`
- `PHẦN MỀM/QUY TRÌNH`

### Ví dụ đầu vào đã điền

- `FPS`: 25 fps, timebase cần xác minh trong project
- `GIÂY`: 5
- `GIỚI HẠN TIME-STRETCH`: Không vượt quá ±1% nếu thử; nghe lại và dừng nếu méo
- `HZ`: 48000 Hz theo metadata tệp thử nghiệm
- `MÔ TẢ ĐỘ LỆCH`: Trong preview thử, audio nghe bắt đầu khoảng 0,18 giây sau cử động môi đầu tiên; quan sát sơ bộ, cần đo lại
- `PHẦN MỀM/QUY TRÌNH`: Timeline dựng thủ công; chưa xác nhận tên/phần mềm cụ thể
- `TIMESTAMP`: Chưa có alignment; mốc cảnh dự kiến 00:00:05.000–00:00:10.000
- `VĂN BẢN`: Chào bạn, hôm nay mình cùng khám phá cách kể chuyện thật tự nhiên.

### Ví dụ đầu ra cụ thể

Bảng chẩn đoán ví dụ (các mốc lệch là quan sát sơ bộ, chưa phải phép đo chính thức): cảnh dự kiến 00:00:05.000–00:00:10.000; transcript đúng theo audio chưa được xác nhận; ASR/alignment: chưa có; thời điểm audio bắt đầu quan sát khoảng 00:00:05.180 so với cử động môi 00:00:05.000, lệch sơ bộ +0,18 giây (độ tin cậy thấp-trung bình). Dấu hiệu hiện tại phù hợp lệch cố định, nhưng chưa thể loại trừ drift vì chưa có mốc giữa/cuối. Kiểm tra audio cuối, điểm vào track, khoảng lặng đầu, sample rate/timebase và độ dài clip; ghi mốc đầu-giữa-cuối từ preview thực. Nếu lệch gần như bằng nhau ở các mốc, thử dịch audio khoảng 0,18 giây rồi phát lại. Nếu độ lệch tăng dần, kiểm tra resampling/timebase trước; time-stretch chỉ trong giới hạn ±1%, nghe lại chất giọng. Nếu lệch cục bộ, khoanh cụm và căn/thu lại cả cụm, không cắt âm tiết cuối. QA: xem toàn cảnh ở tốc độ thực, nghe nhịp nghỉ, kiểm tra biểu cảm/biến dạng mặt và phần cuối; không khẳng định đã khớp cho đến khi duyệt render.

**QA:** REVISED — Sửa placeholder [MÔ TẢ] không khớp biến thành [MÔ TẢ ĐỘ LỆCH]; ví dụ ghi rõ giả lập/quan sát sơ bộ, không khẳng định đo thật.  
**Số vòng bổ sung/sửa:** 1

## Prompt 4. Batch căn lời dẫn vào nhiều cảnh

- **Ngành:** Sản xuất hàng loạt video, khóa học, thương mại điện tử, nội dung nhiều ngôn ngữ
- **Mục đích:** Chia thoại theo cảnh, tạo bảng tác vụ nhất quán cho nhiều clip và đánh dấu trường hợp cần alignment/QA thủ công.
- **Nền tảng:** trợ lý AI xử lý bảng/CSV, pipeline hậu kỳ, quy trình biên tập nhiều cảnh
- **Nguồn gốc sử dụng:** tự viết mới theo ý tưởng

### Prompt đầy đủ

```text
Xử lý danh sách cảnh đầu vào và tạo bảng tác vụ riêng cho từng cảnh; không gộp lời của hai người nói. Mỗi hàng gồm scene_id; độ dài; thoại nguyên văn; số tiếng đếm theo đơn vị cách nhau bởi khoảng trắng (không gom từ ghép theo nghĩa); ngôn ngữ/giọng; audio file hoặc trạng thái chưa có audio; timestamp ASR; timestamp forced alignment; timecode vào-ra dự kiến; thời gian nói ước lượng; ngân sách nghỉ; cảm xúc; điểm cắt an toàn; mức tin cậy; việc cần người duyệt. Không tạo timestamp giả khi chưa có audio/kết quả alignment, hãy ghi “chưa đo”. Phân biệt timestamp ASR theo đoạn với căn chỉnh từ/phoneme; mọi mốc alignment cần nghe/xem lại. Nếu câu vượt ngân sách, đưa phương án rút gọn giữ ý hoặc tăng thời lượng cảnh, không thúc nói quá nhanh. Xác nhận mốc nằm trong cảnh, thứ tự lời được bảo toàn, không cắt giữa tiếng/từ/cụm phát âm; dành chỗ thở/biểu cảm. Nêu các cảnh rủi ro: tên riêng/số/viết tắt, nói chồng, mặt khuất/góc nghiêng, audio/video lệch độ dài. Đầu vào: danh sách cảnh=[BẢNG CẢNH]; tốc độ dự kiến=[TIẾNG/GIÂY]; chuẩn timecode=[FPS]; ngân sách nghỉ=[TỶ LỆ/GIÂY NGHỈ]; giới hạn sửa=[QUY TẮC SỬA].
```

### Biến cần điền

- `BẢNG CẢNH`
- `TIẾNG/GIÂY`
- `FPS`
- `TỶ LỆ/GIÂY NGHỈ`
- `QUY TẮC SỬA`

### Ví dụ đầu vào đã điền

- `BẢNG CẢNH`: S03; 5 giây; thoại: ‘Chào bạn, hôm nay mình cùng khám phá cách kể chuyện thật tự nhiên.’; tiếng Việt, giọng miền Nam nhẹ; audio chưa có
- `FPS`: 25
- `QUY TẮC SỬA`: Giữ nguyên ý; không cắt giữa cụm; timestamp chưa đo phải ghi chưa đo; không tăng tốc quá mức
- `TIẾNG/GIÂY`: 4
- `TỶ LỆ/GIÂY NGHỈ`: 1,50 giây nghỉ/biểu cảm trong cảnh 5 giây

### Ví dụ đầu ra cụ thể

Ví dụ bảng tác vụ: S03 | 5,00 giây | thoại nguyên văn “Chào bạn, hôm nay mình cùng khám phá cách kể chuyện thật tự nhiên.” | 14 tiếng (đếm theo khoảng trắng) | tiếng Việt, miền Nam nhẹ | audio: chưa có | ASR: chưa đo | forced alignment: chưa đo | timecode dự kiến: cảnh 00:00:00.00–00:00:05.00 (khung dựng mẫu 25 fps; cần xác nhận timebase) | nói dự kiến 3,50 giây ở 4 tiếng/giây + nghỉ/biểu cảm 1,50 giây = 5,00 giây | cảm xúc thân thiện | điểm cắt an toàn: sau câu, không cắt âm tiết | tin cậy timing: thấp cho đến khi có audio | người duyệt: nghe audio cuối, kiểm tra đầu/cụm cuối và preview. Rủ ro: xác minh cách đọc cụm “khám phá”; không phát sinh timestamp ASR/alignment trước khi chạy công cụ trên audio thật. Phương án nếu quá dài: rút gọn câu mà vẫn giữ ý hoặc tăng độ dài cảnh.

**QA:** REVISED — Đồng bộ placeholder [BẢNG CẢNH] với variables, nêu rõ không giả timestamp và tách số liệu dự toán khỏi số đo thực.  
**Số vòng bổ sung/sửa:** 1

## Skill/checklist 1. Biên tập thoại tiếng Việt thân thiện với khẩu hình

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là biên tập viên lời thoại cho người dẫn video tiếng Việt. Dùng đầu vào: chủ đề=[CHỦ ĐỀ]; đối tượng=[ĐỐI TƯỢNG]; mục đích=[MỤC ĐÍCH]; giọng/miền=[GIỌNG/MIỀN]; thời lượng từng cảnh=[THỜI LƯỢNG CẢNH]; từ bắt buộc=[TỪ BẮT BUỘC]; từ cần tránh=[TỪ CẦN TRÁNH]; tốc độ dự kiến=[TỐC ĐỘ TIẾNG/GIÂY]. Giữ nguyên thông điệp và thuật ngữ bắt buộc; viết câu ngắn, gần gũi, dễ đọc thành tiếng, chia theo nhịp thở/nghĩa. Đếm tiếng theo đơn vị cách nhau bởi khoảng trắng, không gom từ ghép theo nghĩa. Với từng cảnh, trả thoại hoàn chỉnh, số tiếng, tốc độ giả định, giây nói, giây nghỉ/biểu cảm sao cho tổng bằng thời lượng cảnh; nêu rõ là ước lượng biên tập không phải chuẩn phổ quát. Đánh dấu tên riêng, số, viết tắt, ngoại ngữ/cụm dễ vấp và đề xuất cách đọc để xác nhận. Nếu quá thời lượng, đưa phương án rút gọn giữ ý hoặc đề nghị tăng thời lượng, không ép tốc độ. Kết thúc bằng lý do biên tập và nhắc khóa transcript/audio rồi duyệt preview; không hứa khớp khẩu hình tuyệt đối.
```

**Biến cần điền**

- `CHỦ ĐỀ`
- `ĐỐI TƯỢNG`
- `MỤC ĐÍCH`
- `GIỌNG/MIỀN`
- `THỜI LƯỢNG CẢNH`
- `TỪ BẮT BUỘC`
- `TỪ CẦN TRÁNH`
- `TỐC ĐỘ TIẾNG/GIÂY`

**Checklist áp dụng**

- [ ] Xác nhận chủ đề, đối tượng, mục đích, giọng/miền và từ bắt buộc/cần tránh.
- [ ] Chia ý thành câu dễ nói; tránh chuỗi mệnh đề, chữ viết tắt và số khó đọc nếu không cần.
- [ ] Đếm từng tiếng theo khoảng trắng, không gộp từ ghép theo nghĩa.
- [ ] Ước tính giây nói theo tốc độ khai báo; cộng thời gian nghỉ/biểu cảm để khớp thời lượng cảnh.
- [ ] Đọc thành tiếng với người nói/giọng mục tiêu; xác nhận cách đọc tên, số và từ ngoại ngữ.
- [ ] Xuất thoại cuối có phiên bản; khóa transcript trước audio, căn chỉnh lại nếu sửa lời sau thu.

**Ví dụ áp dụng/đầu ra cụ thể**

Áp dụng cụ thể: CHỦ ĐỀ=kể chuyện tự nhiên trước máy quay; ĐỐI TƯỢNG=người mới làm video giáo dục; MỤC ĐÍCH=giới thiệu một mẹo kể chuyện; GIỌNG/MIỀN=thân thiện, miền Nam nhẹ; THỜI LƯỢNG CẢNH=5 giây; TỪ BẮT BUỘC=‘kể chuyện’; TỪ CẦN TRÁNH=‘viral’, ‘bảo đảm thành công’; TỐC ĐỘ=4 tiếng/giây. Thoại mẫu: “Chào bạn, hãy kể chuyện bằng một ý thật rõ.” Đếm: Chào(1) bạn(2) hãy(3) kể(4) chuyện(5) bằng(6) một(7) ý(8) thật(9) rõ(10), tổng 10 tiếng. Dự toán 10/4=2,50 giây nói; dành 2,50 giây nghỉ/nhìn máy quay, tổng đúng 5,00 giây. Cụm cần đọc rõ: “kể chuyện”; không có tên riêng/số. Nếu cần câu ngắn hơn: “Hãy kể một ý thật rõ.” Đây là dự toán, cần đọc thử bằng giọng mục tiêu và đối chiếu audio/preview thực.

**Ghi chú dựng/render**

- Giữ nguyên chính tả và phiên bản transcript khớp audio cuối.
- Tốc độ thay đổi theo người nói, phương ngữ và cảm xúc; bảng thời lượng chỉ là preset ước lượng.
- Một đơn vị cách khoảng trắng là tiếng/âm tiết để đếm ở đây, không nhất thiết là một từ từ vựng.
- Khoảng nghỉ có thể gồm lấy hơi và giữ biểu cảm, không nhất thiết im lặng hoàn toàn.

**QA:** REVISED — Bổ sung biến đầu vào tường minh và worked example với toàn bộ biến được điền, phép đếm và phép cộng thời lượng.  
**Số vòng bổ sung/sửa:** 1

## Skill/checklist 2. Đồng bộ hình/âm và QA cảm xúc người dẫn

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là người kiểm tra hậu kỳ video có lời thoại. Đầu vào: cảnh/timecode=[CẢNH VÀ TIMECODE]; audio cuối=[TRẠNG THÁI/FILE AUDIO]; transcript=[TRANSCRIPT]; timestamp/alignment=[TIMESTAMP HOẶC CHƯA ĐO]; frame rate/timebase=[FPS/TIMEBASE]; sample rate=[SAMPLE RATE]; ghi chú preview=[QUAN SÁT]. Dùng audio hoàn chỉnh làm nguồn chuẩn; đối chiếu video, transcript và timestamp được cung cấp. Xác nhận audio/video bắt đầu tại mốc đúng, thời lượng và điểm vào-ra hợp lý, câu không bị cắt cụt, chuyển động miệng gần với cụm nghe được, biểu cảm phù hợp nghĩa/nhịp, mặt không bị che/méo rõ và không có chuyển cảnh giữa tiếng/cụm. Phân biệt ASR với căn chỉnh từ/phoneme; ghi mức chắc chắn và vùng cần xem lại. Nếu waveform/timestamp thực không có, ghi ‘chưa đo’ thay vì đoán. Báo lỗi theo timecode quan sát được và đề xuất sửa cụ thể, không bịa tính năng phần mềm. Trả bảng kết quả (mốc, phát hiện, độ tin cậy, hành động), checklist QA và kết luận. Không tuyên bố lip-sync tuyệt đối; duyệt preview ở tốc độ thực và cần người duyệt chấp nhận.
```

**Biến cần điền**

- `CẢNH VÀ TIMECODE`
- `TRẠNG THÁI/FILE AUDIO`
- `TRANSCRIPT`
- `TIMESTAMP HOẶC CHƯA ĐO`
- `FPS/TIMEBASE`
- `SAMPLE RATE`
- `QUAN SÁT`

**Checklist áp dụng**

- [ ] Khóa audio cuối và transcript khớp với bản thu.
- [ ] Kiểm tra frame rate/timebase, sample rate, độ dài và vị trí bắt đầu track.
- [ ] Nghe audio và xem video cùng lúc ở tốc độ thực; ghi mốc đầu/cuối cụm khi đo được.
- [ ] Duyệt nhịp thở, khoảng nghỉ, biểu cảm mắt/mặt và tự nhiên, không chỉ chuyển động môi.
- [ ] Kiểm tra đúng người nói, mặt/miệng không bị che đáng kể, ánh sáng và chuyển động ổn định.
- [ ] Kiểm tra đầu/cuối cảnh, điểm cắt và đoạn sau cùng để câu không bị cắt.
- [ ] Ghi lỗi theo mức ưu tiên, sửa rồi xem lại toàn cảnh; dữ liệu thiếu phải ghi ‘chưa đo’.

**Ví dụ áp dụng/đầu ra cụ thể**

Áp dụng cho cảnh thử 00:00:00–00:00:05: audio cuối là bản thử đã xuất, nhưng chưa cung cấp waveform; transcript “Chào bạn, hôm nay mình cùng khám phá cách kể chuyện thật tự nhiên.”; timestamp/alignment=chưa đo; FPS/timebase=25 fps, timebase cần xác nhận; sample rate=48 kHz theo metadata giả lập; quan sát=preview sơ bộ cho thấy audio có vẻ bắt đầu sau cử động môi đầu tiên, chưa xác nhận. Kết quả: audio/transcript cuối cần đối chiếu; ASR/alignment chưa đo; không ghi mốc lệch định lượng. Người duyệt cần kiểm tra đầu câu “Chào”, cụm cuối “tự nhiên”, thời điểm kết thúc câu, nhịp nghỉ, mắt/mặt và điểm cắt. Nếu xác nhận lệch cùng độ lớn ở đầu/giữa/cuối thì đo rồi căn điểm vào; nếu lệch tăng dần thì kiểm tra timebase/resampling; nếu chỉ cụm cuối sai thì khoanh cụm để căn lại. Phát lại toàn cảnh ở tốc độ thực sau sửa; mức kết luận hiện tại: chưa đủ dữ liệu để xác nhận đồng bộ.

**Ghi chú dựng/render**

- Duyệt ở tốc độ phát chuẩn; xem chậm hỗ trợ chẩn đoán nhưng không thay thế đánh giá tự nhiên.
- Timestamp là dấu vị trí âm thanh, không tự xác nhận chất lượng biểu cảm hay khẩu hình.
- Giữ khung hình đủ rõ để xem môi, tránh crop quá sát gây mất tự nhiên.
- Sau time-stretch, thay audio hoặc cắt cảnh phải xem lại toàn phân đoạn.

**QA:** REVISED — Full prompt khai báo dữ liệu cần nhận; worked example cụ thể và không giả làm kết quả đo thật.  
**Số vòng bổ sung/sửa:** 1

## Skill/checklist 3. Sửa lỗi góc mặt, che khuất, độ trễ và phoneme drift

**Prompt mẫu đầy đủ dùng ngay**

```text
Bạn là người xử lý sự cố lip-sync. Đầu vào: cảnh/timecode=[CẢNH]; audio/transcript=[AUDIO VÀ TRANSCRIPT]; mốc đầu/giữa/cuối=[MỐC QUAN SÁT]; thiết lập kỹ thuật=[FPS, TIMEBASE, SAMPLE RATE, TỐC ĐỘ]; mô tả mặt/ánh sáng/che khuất=[ĐIỀU KIỆN HÌNH]; mức sửa được phép=[GIỚI HẠN SỬA]. Chẩn đoán theo nhóm: (A) góc mặt/che khuất/ánh sáng/chuyển động khó quan sát miệng; (B) lệch cố định do điểm vào; (C) drift tăng dần do timebase, tốc độ, resampling hoặc lệch thời lượng; (D) lỗi cục bộ giữa câu do transcript/alignment/phát âm/ngôn ngữ/tạo hình; (E) mặt/biểu cảm biến dạng. Mỗi nhóm gồm dấu hiệu, cách xác minh bằng audio-video và mốc cụ thể, độ tin cậy, phương án an toàn theo thứ tự: cải thiện đầu vào/bố cục nếu có thể; căn lại cụm/câu; chỉnh điểm vào-ra; thử time-stretch nhỏ trong giới hạn được nêu và nghe lại; viết/thu lại câu hoặc chia lại cảnh. Không chỉ cắt âm tiết cuối để che drift; không áp dụng ngưỡng/tốc độ cố định cho mọi trường hợp. Không giả định chức năng phần mềm chưa được cung cấp. Nêu điều chưa chắc chắn và yêu cầu preview. Nếu thiếu số đo, ghi ‘chưa đo’. Mục tiêu là cải thiện, không hứa khớp hoàn hảo.
```

**Biến cần điền**

- `CẢNH`
- `AUDIO VÀ TRANSCRIPT`
- `MỐC QUAN SÁT`
- `FPS, TIMEBASE, SAMPLE RATE, TỐC ĐỘ`
- `ĐIỀU KIỆN HÌNH`
- `GIỚI HẠN SỬA`

**Checklist áp dụng**

- [ ] Kiểm tra mặt có quá nghiêng, ra khung, bị tay/tóc/micro che hay thiếu sáng không.
- [ ] So mốc đầu, giữa, cuối; phân biệt lệch cố định với drift tăng dần hoặc lỗi cục bộ.
- [ ] Xác minh độ dài, timebase/FPS, sample rate, điểm đầu track và khoảng im lặng.
- [ ] So transcript với audio thực; rà tên riêng, số, viết tắt, overlap, ngôn ngữ/giọng.
- [ ] Nếu lệch cố định, thử căn điểm bắt đầu/điểm cắt và nghe lại đầu/cuối.
- [ ] Nếu drift, kiểm tra tốc độ/timebase/resampling trước; thử time-stretch thận trọng và nghe méo tiếng.
- [ ] Nếu lỗi cục bộ, căn lại cụm bằng alignment được kiểm chứng hoặc duyệt thủ công; cân nhắc thu/viết lại cụm.
- [ ] Không cắt riêng âm tiết cuối để xử lý lệch tích lũy; duyệt cả cảnh sau sửa.

**Ví dụ áp dụng/đầu ra cụ thể**

Ca giả lập: CẢNH=5 giây, timecode 00:00:00–00:00:05; AUDIO VÀ TRANSCRIPT=audio câu tiếng Việt “Hôm nay mình cùng kể một câu chuyện.”, transcript chưa đối chiếu bản cuối; MỐC QUAN SÁT=preview chủ quan có vẻ khớp lúc đầu nhưng cụm cuối chậm hơn, chưa đo; THIẾT LẬP=25 fps, timebase/sample rate chưa xác nhận, không biết có thay đổi tốc độ; ĐIỀU KIỆN HÌNH=mặt gần chính diện, ánh sáng đều, miệng không thấy bị che trong preview; GIỚI HẠN SỬA=không stretch quá ±1% khi chưa nghe thử. Chẩn đoán ban đầu: có thể drift toàn cảnh hoặc cảm nhận lệch cục bộ, độ tin cậy thấp vì chưa có mốc đo. Thao tác: lấy mốc đầu/giữa/cuối từ audio-video render; kiểm tra transcript và khoảng lặng; xác minh FPS/timebase, sample rate/resampling, độ dài và tốc độ. Nếu độ lệch tăng đều, sửa nguyên nhân timebase trước; chỉ thử stretch nhẹ trong giới hạn và nghe méo. Nếu chỉ cụm cuối sai, căn lại cả cụm hoặc thu lại, không cắt âm tiết cuối. Nếu mặt/miệng thực ra bị khuất khi kiểm tra khung hình, ghi đó là hạn chế hình ảnh. Xem lại toàn cảnh ở tốc độ thực; hiện chưa kết luận có lỗi drift cho tới khi đo được.

**Ghi chú dựng/render**

- So mốc theo audio thực; timestamp transcript không phải nhãn viseme/phoneme được bảo đảm.
- Thay tốc độ có thể làm giọng méo và chuyển động thiếu tự nhiên; nghe/xem lại toàn cảnh.
- Tách quan sát định lượng khỏi ước lượng mắt/nghe và ghi độ tin cậy.
- Nếu không quan sát được mặt/miệng trong nguồn, timestamp âm thanh không đủ để xác nhận khớp.

**QA:** REVISED — Thêm input biến tường minh và ví dụ áp dụng cụ thể, phân loại nguyên nhân, hành động và giới hạn dữ liệu.  
**Số vòng bổ sung/sửa:** 1

## Bảng thời lượng thoại ước lượng

| Cảnh (giây) | Nhịp thoải mái | Nói nhanh vừa | Ghi chú |
|---:|---|---|---|
| 3 | Khoảng 10–12 tiếng | Khoảng 14–15 tiếng | Preset biên tập ước lượng: thoải mái 4–4,5 tiếng/giây và dành khoảng 0,4 giây cho nhịp; nhanh vừa 5–5,5 tiếng/giây và dành khoảng 0,25 giây. Cảnh ngắn vẫn cần khoảng nghỉ/biểu cảm tối thiểu. |
| 5 | Khoảng 17–19 tiếng | Khoảng 23–25 tiếng | Ước tính dùng 4–4,5 tiếng/giây với khoảng 0,7 giây nghỉ; nhanh vừa 5–5,5 tiếng/giây với khoảng 0,4 giây nghỉ. Nên giảm mật độ nếu có từ khó hoặc cảm xúc cần nhấn. |
| 10 | Khoảng 35–39 tiếng | Khoảng 46–51 tiếng | Ước tính dùng 4–4,5 tiếng/giây với khoảng 1,3 giây nghỉ; nhanh vừa 5–5,5 tiếng/giây với khoảng 0,8 giây nghỉ. Nên chia câu theo ý và kiểm tra nhịp thở. |
| 15 | Khoảng 52–59 tiếng | Khoảng 69–76 tiếng | Ước tính dùng 4–4,5 tiếng/giây với khoảng 2 giây nghỉ; nhanh vừa 5–5,5 tiếng/giây với khoảng 1,2 giây nghỉ. Câu dài cần có chỗ ngắt nghĩa và lấy hơi. |
| 20 | Khoảng 70–78 tiếng | Khoảng 92–101 tiếng | Ước tính dùng 4–4,5 tiếng/giây với khoảng 2,6 giây nghỉ; nhanh vừa 5–5,5 tiếng/giây với khoảng 1,6 giây nghỉ. Không dùng mật độ cao nếu người nói cần diễn cảm hoặc có cụm phát âm khó. Đây là preset biên tập ước lượng, không phải chuẩn cho mọi giọng. |

> Đếm tiếng bằng đơn vị cách nhau bởi khoảng trắng. Tất cả tốc độ là ước lượng biên tập, không phải chuẩn áp dụng cho mọi giọng. Transcript/ASR không chứng minh viseme khớp; luôn nghe/xem preview ở tốc độ thực.

## Ví dụ căn thoại theo mốc thời gian

### Cảnh 5 giây

- **Thoại:** Chào bạn, hôm nay mình cùng khám phá cách kể chuyện thật tự nhiên.
- **Số tiếng:** 14
- **Thời gian nói ước lượng:** 3.5 giây
- **Nghỉ/giữ biểu cảm:** 1.5 giây

- 00:00.00–00:00.20: mở cảnh/biểu cảm nghỉ, chưa nói (0,20 giây).
- 00:00.20–00:01.45: ‘Chào bạn, hôm nay mình’ — 5 tiếng, dự tính 1,25 giây nói ở 4 tiếng/giây.
- 00:01.45–00:01.60: nhịp lấy hơi/ngắt ý (0,15 giây); điểm cắt an toàn nếu cần chia shot là sau cụm, không cắt âm tiết.
- 00:01.60–00:03.85: ‘cùng khám phá cách kể chuyện thật tự nhiên.’ — 9 tiếng, dự tính 2,25 giây nói.
- 00:03.85–00:05.00: kết câu, giữ nét thân thiện/nhìn máy quay, không thoại (1,15 giây); kết cảnh đúng 5,00 giây. Tổng thời gian nói 3,50 giây; tổng nghỉ/giữ nét 1,50 giây.

### Cảnh 10 giây

- **Thoại:** Xin chào, trong video này, tôi sẽ chỉ bạn ba bước đơn giản để tạo lời dẫn rõ ràng, gần gũi và dễ nhớ. Bạn có thể áp dụng ngay hôm nay.
- **Số tiếng:** 32
- **Thời gian nói ước lượng:** 7.11 giây
- **Nghỉ/giữ biểu cảm:** 2.89 giây

- 00:00.00–00:00.25: mở cảnh, biểu cảm sẵn sàng, chưa nói (0,25 giây).
- 00:00.25–00:01.36: ‘Xin chào, trong video này,’ — 5 tiếng, dự tính 1,11 giây ở 4,5 tiếng/giây.
- 00:01.36–00:01.55: nhịp nghỉ ngắn/lấy hơi (0,19 giây); điểm cắt an toàn 00:01.55 sau cụm.
- 00:01.55–00:05.77: ‘tôi sẽ chỉ bạn ba bước đơn giản để tạo lời dẫn rõ ràng, gần gũi và dễ nhớ.’ — 19 tiếng, dự tính 4,22 giây nói.
- 00:05.77–00:06.22: nghỉ giữa hai câu, chuyển biểu cảm nhẹ (0,45 giây); điểm cắt an toàn 00:06.22.
- 00:06.22–00:08.00: ‘Bạn có thể áp dụng ngay hôm nay.’ — 8 tiếng, dự tính 1,78 giây nói.
- 00:08.00–00:10.00: giữ nét/nhìn máy quay và kết cảnh, không thoại (2,00 giây). Tổng nói 7,11 giây; tổng nghỉ/giữ nét 2,89 giây; cảnh kết đúng 10,00 giây.

### Cảnh 15 giây

- **Thoại:** Xin chào bạn, hôm nay chúng ta sẽ tìm hiểu cách làm video giới thiệu sản phẩm cuốn hút. Trước tiên, hãy nêu rõ vấn đề khách hàng đang gặp. Sau đó, trình bày lợi ích bằng một ví dụ cụ thể, ngắn gọn, dễ hình dung. Cuối cùng, mời người xem thử bước tiếp theo thật tự nhiên.
- **Số tiếng:** 59
- **Thời gian nói ước lượng:** 12.83 giây
- **Nghỉ/giữ biểu cảm:** 2.17 giây

- 00:00.00–00:00.25: mở cảnh và chuẩn bị biểu cảm, chưa nói (0,25 giây).
- 00:00.25–00:04.38: ‘Xin chào bạn, hôm nay chúng ta sẽ tìm hiểu cách làm video giới thiệu sản phẩm cuốn hút.’ — 19 tiếng, dự tính 4,13 giây nói ở khoảng 4,6 tiếng/giây.
- 00:04.38–00:04.53: nhịp lấy hơi/ngắt câu (0,15 giây); điểm cắt an toàn 00:04.53.
- 00:04.53–00:06.92: ‘Trước tiên, hãy nêu rõ vấn đề khách hàng đang gặp.’ — 11 tiếng, dự tính 2,39 giây nói.
- 00:06.92–00:07.17: nghỉ chuyển ý (0,25 giây); điểm cắt an toàn 00:07.17.
- 00:07.17–00:10.87: ‘Sau đó, trình bày lợi ích bằng một ví dụ cụ thể, ngắn gọn, dễ hình dung.’ — 17 tiếng, dự tính 3,70 giây nói.
- 00:10.87–00:11.02: nghỉ ngắn/lấy hơi (0,15 giây); điểm cắt an toàn 00:11.02.
- 00:11.02–00:13.63: ‘Cuối cùng, mời người xem thử bước tiếp theo thật tự nhiên.’ — 12 tiếng, dự tính 2,61 giây nói.
- 00:13.63–00:15.00: giữ biểu cảm/nhìn máy quay rồi kết cảnh (1,37 giây). Tổng phát âm 12,83 giây; tổng nhịp nghỉ và giữ nét 2,17 giây; cảnh kết đúng 15,00 giây.

## Quy trình alignment và duyệt

1. Khóa audio cuối và transcript gần đúng; ghi rõ ngôn ngữ/giọng, sample rate, frame rate/timebase video, điểm đầu track và độ dài cảnh. Không đổi transcript sau alignment mà không chạy lại hoặc duyệt lại.
2. Chạy ASR để lấy transcript và timestamp. Whisper có thể cung cấp timestamp theo đoạn/segment; không mặc định kết quả là timestamp từng từ. Nếu cần word-level timing, cân nhắc WhisperX/forced alignment hoặc engine khác có hỗ trợ ngôn ngữ và định dạng audio phù hợp.
3. Kiểm tra tài liệu và đầu ra thực tế của engine trước tích hợp: ngôn ngữ/aligner được hỗ trợ, phiên bản, cấu trúc JSON/CSV, đơn vị thời gian (giây hay sample), mốc bắt đầu, từ không căn được và quy tắc ký tự/số. Không giả định mọi engine có cùng API/schema hay hỗ trợ tiếng Việt như nhau.
4. Với forced alignment, đưa transcript đã kiểm tra cùng đúng audio để lấy mốc từ/cụm (và phoneme nếu engine thực sự xuất). Forced alignment căn văn bản đã biết vào âm thanh; kết quả vẫn có thể sai nếu transcript, phát âm hoặc mô hình ngôn ngữ không khớp.
5. Chuẩn hóa/xuất mốc theo giây từ timebase đã xác minh; lưu cả thời điểm bắt đầu/kết thúc và nguồn mốc, không làm tròn quá sớm. Map mốc vào từng cảnh bằng timecode vào-ra rõ ràng.
6. Duyệt thủ công đoạn rủi ro: từ đầu/cuối, tên riêng, số, chữ viết tắt, từ ngoại ngữ, khoảng lặng, nói chồng, đổi giọng và cụm sai lệch nhìn/nghe thấy. Nghe audio kèm preview video ở tốc độ thực; đánh dấu confidence và sửa timestamp nếu cần.
7. Khi thấy lệch, xác định lệch đều hay drift tăng dần/cục bộ. Kiểm tra điểm vào, độ dài, FPS/timebase, sample rate/resampling, thay đổi tốc độ, chèn/cắt khoảng lặng và độ khớp transcript trước khi chỉnh.
8. Chọn biện pháp theo nguyên nhân: dịch điểm vào/ra nếu lệch cố định; xử lý timebase hoặc thử time-stretch nhẹ nếu drift toàn cảnh; căn lại cụm, chia/cắt ở chỗ nghỉ an toàn, viết lại hoặc thu lại câu nếu nội dung/tốc độ/góc mặt không phù hợp. Nghe lại để tránh méo giọng và không chỉ cắt âm tiết cuối.
9. Whisper transcript timestamps/word timestamps nếu có không đồng nghĩa với true phoneme/viseme alignment: chúng không cho biết hình miệng thực tế có khớp hay cảm xúc đúng hay không. Đối chiếu audio-video bằng preview và người duyệt.

## Nguồn tham khảo của nhóm

- **WhisperX — Automatic Speech Recognition with Word-level Timestamps (& Diarization)** — [https://github.com/m-bain/whisperX](https://github.com/m-bain/whisperX); giấy phép ghi nhận: `BSD-2-Clause`; phân loại: **tự viết mới theo ý tưởng**. Dùng khái niệm tách nhận dạng lời nói khỏi forced alignment, mốc từ và sự phụ thuộc vào mô hình căn chỉnh theo ngôn ngữ để thiết kế quy trình kiểm tra; nội dung hướng dẫn và checklist được viết mới.

- **OpenAI Whisper — Robust Speech Recognition via Large-Scale Weak Supervision** — [https://github.com/openai/whisper](https://github.com/openai/whisper); giấy phép ghi nhận: `MIT`; phân loại: **tự viết mới theo ý tưởng**. Dùng phân biệt ASR/transcription với căn chỉnh thời gian chi tiết và lưu ý Whisper có hỗ trợ đa ngôn ngữ nhưng độ chính xác thay đổi theo ngôn ngữ; không sao chép văn bản nguồn.

- **Improving Lip Sync Quality — sync. labs documentation** — [https://sync.so/docs/compatibility-and-tips/improving-lip-sync-quality](https://sync.so/docs/compatibility-and-tips/improving-lip-sync-quality); giấy phép ghi nhận: `Không rõ/chưa xác minh (trang tài liệu không nêu giấy phép nội dung)`; phân loại: **tự viết mới theo ý tưởng**. Dùng các chủ đề chất lượng đầu vào như mặt dễ thấy, ánh sáng ổn định, hạn chế che miệng, âm thanh sạch và so khớp thời lượng làm điểm kiểm tra; diễn đạt lại thành checklist độc lập. Đây là tài liệu của nhà cung cấp, không bảo đảm mọi công cụ có cùng tính năng.

## Ghi chú nguồn và phạm vi

Nguồn repo WhisperX được dùng để xác lập khác biệt giữa nhận dạng và forced alignment, giá trị/giới hạn của word-level timing và tính phụ thuộc ngôn ngữ của aligner; repo Whisper để nhấn mạnh vai trò ASR, đa ngôn ngữ và giới hạn không nên mặc định timestamp là mốc căn từng từ; hướng dẫn chính thức sync. labs gợi ý các điểm cần rà soát về âm thanh, độ thấy rõ khuôn mặt, che khuất, ánh sáng, độ dài track và hiện tượng lệch. Từ các ý tưởng đó, prompts, checklist, ví dụ và khuyến nghị trong thư viện này đều được viết mới, use_class = ‘tự viết mới theo ý tưởng’, không sao chép nguyên văn. Đếm tiếng trong bảng/ví dụ là đếm các đơn vị ngăn bằng khoảng trắng (âm tiết/tiếng), không phải phân loại từ ghép theo nghĩa. Khoảng tốc độ chỉ là preset biên tập ước lượng, không phải chuẩn áp dụng cho mọi giọng. Khẩu hình tiếng Việt không ánh xạ hoàn hảo một-một với từng tiếng/âm tiết; timestamp ASR hoặc forced alignment không chứng minh viseme khớp. Audio cuối là nguồn chuẩn cho nội dung và thời gian phát âm; cần xem preview, nghe ở tốc độ thực và có người duyệt. Không hứa công cụ đạt lip-sync tuyệt đối.
