# Báo cáo knowledge-pack

Tạo từ các kết quả JSON do người dùng cung cấp; không tra cứu hay bổ sung nguồn khác. Chỉ nhận kết quả có `license_verified=true` và nội dung distilled hợp lệ.

## Danh mục
### Công thức pipeline bộ lọc FFmpeg
- Link: https://github.com/kkroening/ffmpeg-python
- Giấy phép: Apache License 2.0 (Apache-2.0) ([LICENSE](https://github.com/kkroening/ffmpeg-python/blob/master/LICENSE))
- Phần hữu ích: README.md; examples/README.md; tài liệu API ffmpeg-python. Chỉ dùng ý tưởng về đồ thị xử lý, bộ lọc, nhánh âm thanh/video, nhập/xuất và kiểm thử.

### Quy trình sản xuất video ngắn bằng FFmpeg
- Link: https://github.com/kajisho5/ffmpeg-skill
- Giấy phép: MIT License ([LICENSE](https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE))
- Phần hữu ích: README.md; docs/use-cases/vertical-short.md; docs/use-cases/platforms.md; LICENSE (đã đọc nội dung thực tế). Ý tưởng khảo sát, tái định khung, phụ đề/âm thanh, xuất theo đích và rà soát.

### Công thức composition video ngắn cấu hình hóa
- Link: https://github.com/RenderComp/free-remotion-templates
- Giấy phép: MIT License (Copyright (c) 2026 Trimora Inc.) ([LICENSE](https://github.com/RenderComp/free-remotion-templates/blob/main/LICENSE))
- Phần hữu ích: README.md (composition, props, preview/render, Social & UI); src/components/social-reel/ (chỉ ý tưởng cấu trúc beat/timeline và nhóm tham số); ASSETS.md (chỉ xác nhận phạm vi, không lấy tài nguyên).

### Quy trình caption tô sáng theo từng từ
- Link: https://github.com/muneebkhan08/Capite
- Giấy phép: MIT License ([LICENSE](https://github.com/muneebkhan08/Capite/blob/main/LICENSE))
- Phần hữu ích: README.md: hướng dẫn sử dụng/transcript/kết xuất; docs/API.md: tác vụ, render lại, xuất phụ đề; ARCHITECTURE.md: các giai đoạn pipeline. Chỉ chắt lọc cấu trúc và ý tưởng.

### Preset chuyển cảnh xfade cho chuỗi video
- Link: https://github.com/Rickkorsten/ffmpeg-transitions
- Giấy phép: MIT ([LICENSE](https://github.com/Rickkorsten/ffmpeg-transitions/blob/main/LICENSE))
- Phần hữu ích: README.md (mục tiêu xfade/cấu hình chuyển tiếp); src/index.ts chỉ đọc để xác nhận quy trình; LICENSE và metadata repo main để xác minh MIT.

### Phiên âm cục bộ thành phụ đề
- Link: https://github.com/ggml-org/whisper.cpp
- Giấy phép: MIT License ([LICENSE](https://github.com/ggml-org/whisper.cpp/blob/master/LICENSE))
- Phần hữu ích: README.md; examples/cli/README.md; models/README.md; LICENSE chỉ để xác minh giấy phép.

### Khung móc mở đầu sản phẩm trong 3 giây
- Link: https://github.com/krishna-build/marketing-prompts
- Giấy phép: MIT License (đã xác minh từ LICENSE thực tế) ([LICENSE](https://github.com/krishna-build/marketing-prompts/blob/main/LICENSE))
- Phần hữu ích: README.md, cây hooks, hooks/linkedin-hooks.md và hooks/twitter-hooks.md để học cách phân loại hook theo chức năng/kênh. Video script hooks được nhắc trong README nhưng không có trong cây repo; destination ba giây không tồn tại ở repo và không được dùng làm tài liệu nguồn.

### Thẻ công thức video-look: sắc ấm dịu, giữ chi tiết
- Link: https://github.com/moshspro-dev/video-effect-reel
- Giấy phép: MIT License ([LICENSE](https://github.com/moshspro-dev/video-effect-reel/blob/main/LICENSE))
- Phần hữu ích: README.md; library/EFFECTS.md; CONTRIBUTING.md; integrations/editing-skill-snippet.md. Chỉ ý tưởng phân loại, cấu trúc thẻ, quy trình áp dụng/kiểm tra/tích hợp.

## Số lượng file nội dung
| Nhóm | .md | .json |
|---|---:|---:|
| templates | 4 | 4 |
| presets | 3 | 3 |
| hooks | 1 | 1 |

Tổng: 8 file Markdown và 8 file JSON nội dung (không tính tài liệu gốc ở thư mục pack).

## Nguồn bị loại vì giấy phép không rõ/không đạt
Không nguồn nào bị loại ở lần khảo sát này. Danh sách tác vụ lỗi rỗng; không có kết quả license không rõ/không đạt được cung cấp.
