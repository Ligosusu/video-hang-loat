# LICENSES

Các mục dưới đây được đưa vào pack chỉ khi kết quả cung cấp distilled_md/distilled_json và license_verified=true. Pack chưng cất ý tưởng; không phân phối mã hay tài nguyên nguồn.

## Công thức pipeline bộ lọc FFmpeg
- Nguồn: https://github.com/kkroening/ffmpeg-python
- Repo: https://github.com/kkroening/ffmpeg-python
- LICENSE: https://github.com/kkroening/ffmpeg-python/blob/master/LICENSE
- Giấy phép: Apache License 2.0 (Apache-2.0)
- Phần đã dùng: README.md; examples/README.md; tài liệu API ffmpeg-python. Chỉ dùng ý tưởng về đồ thị xử lý, bộ lọc, nhánh âm thanh/video, nhập/xuất và kiểm thử.
- File tạo: `templates/ffmpeg-filter-pipeline.md`, `templates/ffmpeg-filter-pipeline.json`

## Quy trình sản xuất video ngắn bằng FFmpeg
- Nguồn: https://github.com/kajisho5/ffmpeg-skill
- Repo: https://github.com/kajisho5/ffmpeg-skill
- LICENSE: https://github.com/kajisho5/ffmpeg-skill/blob/main/LICENSE
- Giấy phép: MIT License
- Phần đã dùng: README.md; docs/use-cases/vertical-short.md; docs/use-cases/platforms.md; LICENSE (đã đọc nội dung thực tế). Ý tưởng khảo sát, tái định khung, phụ đề/âm thanh, xuất theo đích và rà soát.
- File tạo: `presets/ffmpeg-shortform-production.md`, `presets/ffmpeg-shortform-production.json`

## Công thức composition video ngắn cấu hình hóa
- Nguồn: https://github.com/RenderComp/free-remotion-templates
- Repo: https://github.com/RenderComp/free-remotion-templates
- LICENSE: https://github.com/RenderComp/free-remotion-templates/blob/main/LICENSE
- Giấy phép: MIT License (Copyright (c) 2026 Trimora Inc.)
- Phần đã dùng: README.md (composition, props, preview/render, Social & UI); src/components/social-reel/ (chỉ ý tưởng cấu trúc beat/timeline và nhóm tham số); ASSETS.md (chỉ xác nhận phạm vi, không lấy tài nguyên).
- File tạo: `templates/remotion-short-video-composition.md`, `templates/remotion-short-video-composition.json`

## Quy trình caption tô sáng theo từng từ
- Nguồn: https://github.com/muneebkhan08/Capite
- Repo: https://github.com/muneebkhan08/Capite
- LICENSE: https://github.com/muneebkhan08/Capite/blob/main/LICENSE
- Giấy phép: MIT License
- Phần đã dùng: README.md: hướng dẫn sử dụng/transcript/kết xuất; docs/API.md: tác vụ, render lại, xuất phụ đề; ARCHITECTURE.md: các giai đoạn pipeline. Chỉ chắt lọc cấu trúc và ý tưởng.
- File tạo: `templates/word-highlight-caption-pipeline.md`, `templates/word-highlight-caption-pipeline.json`

## Preset chuyển cảnh xfade cho chuỗi video
- Nguồn: https://github.com/Rickkorsten/ffmpeg-transitions
- Repo: https://github.com/Rickkorsten/ffmpeg-transitions
- LICENSE: https://github.com/Rickkorsten/ffmpeg-transitions/blob/main/LICENSE
- Giấy phép: MIT
- Phần đã dùng: README.md (mục tiêu xfade/cấu hình chuyển tiếp); src/index.ts chỉ đọc để xác nhận quy trình; LICENSE và metadata repo main để xác minh MIT.
- File tạo: `presets/ffmpeg-xfade-transition-presets.md`, `presets/ffmpeg-xfade-transition-presets.json`

## Phiên âm cục bộ thành phụ đề
- Nguồn: https://github.com/ggml-org/whisper.cpp
- Repo: https://github.com/ggml-org/whisper.cpp
- LICENSE: https://github.com/ggml-org/whisper.cpp/blob/master/LICENSE
- Giấy phép: MIT License
- Phần đã dùng: README.md; examples/cli/README.md; models/README.md; LICENSE chỉ để xác minh giấy phép.
- File tạo: `templates/local-transcription-to-caption.md`, `templates/local-transcription-to-caption.json`

## Khung móc mở đầu sản phẩm trong 3 giây
- Nguồn: https://github.com/krishna-build/marketing-prompts
- Repo: https://github.com/krishna-build/marketing-prompts
- LICENSE: https://github.com/krishna-build/marketing-prompts/blob/main/LICENSE
- Giấy phép: MIT License (đã xác minh từ LICENSE thực tế)
- Phần đã dùng: README.md, cây hooks, hooks/linkedin-hooks.md và hooks/twitter-hooks.md để học cách phân loại hook theo chức năng/kênh. Video script hooks được nhắc trong README nhưng không có trong cây repo; destination ba giây không tồn tại ở repo và không được dùng làm tài liệu nguồn.
- File tạo: `hooks/three-second-product-hook-framework.md`, `hooks/three-second-product-hook-framework.json`

## Thẻ công thức video-look: sắc ấm dịu, giữ chi tiết
- Nguồn: https://github.com/moshspro-dev/video-effect-reel
- Repo: https://github.com/moshspro-dev/video-effect-reel
- LICENSE: https://github.com/moshspro-dev/video-effect-reel/blob/main/LICENSE
- Giấy phép: MIT License
- Phần đã dùng: README.md; library/EFFECTS.md; CONTRIBUTING.md; integrations/editing-skill-snippet.md. Chỉ ý tưởng phân loại, cấu trúc thẻ, quy trình áp dụng/kiểm tra/tích hợp.
- File tạo: `presets/video-look-and-effect-recipe-cards.md`, `presets/video-look-and-effect-recipe-cards.json`

## Nguồn bị loại
Không nguồn nào bị loại ở lần khảo sát này. Danh sách tác vụ lỗi được cung cấp rỗng; mọi kết quả được đưa vào đều có `license_verified=true`.
