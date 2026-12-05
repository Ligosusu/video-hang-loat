# Công thức composition video ngắn cấu hình hóa

## Quy trình

Chốt tỉ lệ, độ phân giải, FPS và thời lượng; tổng frame = giây × FPS. Chia thông điệp thành beat mở đầu → giải thích → bằng chứng/chi tiết → CTA → kết, phân bổ theo timeline. Tách văn bản, nhãn và giao diện thành đầu vào có kiểu cùng mặc định trung tính. Dùng các lớp nền/nội dung/thông tin phụ/tiến độ trên timeline chung, với chuyển động xác định theo frame. Thử nội dung dài, trường rỗng, Unicode, màu tương phản và biên thời gian. Preview đầu–giữa–cuối mỗi beat rồi render và kiểm tra tệp, âm thanh/tài nguyên dự án.

## Cấu hình và lưu ý

Gợi ý ban đầu: 1080×1920, 30 fps, 15 giây; các biến gồm `beats`, `headline`, `supportingText`, `cta`, màu, `safeArea`, `fontScale`, `motionIntensity`, `transitionFrames` và `progressIndicator`. Ánh xạ beat bằng start/end ratio × tổng frame. Bảo đảm chữ dễ đọc trên màn hình nhỏ, hỗ trợ Unicode, xử lý giá trị biên và chỉ dùng tài nguyên có quyền.

## Nguồn và giấy phép

- Source URL: https://github.com/RenderComp/free-remotion-templates
- License URL: https://github.com/RenderComp/free-remotion-templates/blob/main/LICENSE
- Tên giấy phép: MIT License (Copyright (c) 2026 Trimora Inc.)
- Phần đã dùng: README.md (composition, props, preview/render, Social & UI); src/components/social-reel/ (chỉ ý tưởng cấu trúc beat/timeline và nhóm tham số); ASSETS.md (chỉ xác nhận phạm vi, không lấy tài nguyên).
- Chỉ chưng cất ý tưởng; không sao chép code, câu chữ, hình, font, nhạc, clip, ảnh preview hoặc asset.
