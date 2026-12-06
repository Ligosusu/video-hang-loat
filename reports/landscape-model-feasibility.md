# Khả năng model image-to-video trên CPU 6 GB

## Kết luận có thể bảo vệ bằng chứng

Chưa có ứng viên nào trong LTX-Video, Stable Video Diffusion XT hoặc Wan2.1 mà tài liệu chính thức và lần chạy trong task này chứng minh có thể render image-to-video thật trong VPS chỉ có CPU 2 vCPU chia sẻ và RAM 6 GB. Không nên quảng cáo các model đó là chạy được ở cấu hình này. Đây không phải chứng minh toán học rằng mọi checkpoint quantized do cộng đồng tạo đều không thể chạy; không có quyền truy cập VPS thật trong task hiện tại, và sandbox đo đạc không có cùng giới hạn phần cứng, nên không được phép ghi số liệu render model giả lập như benchmark VPS.

## Bằng chứng đã kiểm tra

- Stable Video Diffusion XT official model card: model sinh 25 frame ở 576×1024; card ghi SVD-XT mất khoảng 180 giây trên A100 80 GB [1]. Official Hugging Face model metadata cho biết checkpoint U-Net FP16 là 3,049,435,868 bytes (2.84 GiB), image encoder FP16 1,264,217,240 bytes (1.18 GiB), VAE FP16 195,531,910 bytes (0.18 GiB). Tổng ba tệp này khoảng 4.20 GiB, chưa kể Python/PyTorch, working memory, decoded activations và buffers. File U-Net F32 riêng là 6,098,682,464 bytes (5.68 GiB), gần bằng toàn bộ RAM VPS đã cho [2].
- LTX-Video official repository: model variants gồm 2B và 13B, gồm distilled và FP8; quy trình inference được repository mô tả đã thử với Python 3.10.5 và CUDA 12.2. Tài liệu nêu các kernel FP8 tối ưu cho card NVIDIA Ada trở lên và tốc độ dưới một phút cho video 720×480×121 trên RTX 4060 8 GB (một repo/đường dẫn community LTX-VideoQ8 được README liên kết), không nêu benchmark CPU 2 vCPU/6 GB. README mới nhất nói LTX-2.5 nằm ở repo khác; số liệu legacy không được xem như benchmark model mới [3].
- Wan2.1 official repository: T2V-1.3B được giới thiệu cần 8.19 GB VRAM, cho 5 giây 480p trong khoảng 4 phút trên RTX 4090, chưa optimization/quantization. I2V examples dùng Wan2.1-I2V-14B; Diffusers code đưa pipeline lên CUDA, còn bảng chính thức đo thời gian/peak GPU memory trên GPU. Không có benchmark CPU-only với 6 GB RAM [4].

## Nguồn chính thức

[1]: https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt "Stable Video Diffusion XT model card"
[2]: https://huggingface.co/api/models/stabilityai/stable-video-diffusion-img2vid-xt?blobs=true "Stable Video Diffusion XT checkpoint metadata"
[3]: https://github.com/Lightricks/LTX-Video "LTX-Video official repository"
[4]: https://github.com/Wan-Video/Wan2.1 "Wan2.1 official repository"

## Phạm vi số liệu

Không tải weight hoặc giả vờ chạy các diffusion model trong task này. Số đo thực của engine `phong_canh` sẽ được ghi riêng và được gắn nhãn môi trường sandbox. Sandbox thấy 8,222,344 kB host memory, 6 CPU logic, ffmpeg/Pillow/NumPy, không có GPU; đây không phải hệ thống VPS nêu trong brief. Khi benchmark code engine, process tree sẽ được giới hạn affinity xuống hai CPU logic nếu OS cho phép; RAM peak đo từ RSS process tree. Cấu hình này vẫn không tái tạo shared-CPU contention, 6 GB cgroup quota hoặc overlay/no-mmap của VPS.
