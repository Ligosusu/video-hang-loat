# Mở Video Hàng Loạt qua Cloudflare Tunnel

Hướng dẫn này chỉ cấu hình Tunnel tới ứng dụng tự host; nó không triển khai ứng dụng lên máy chủ thật. Khi chạy trên VPS của bạn, ứng dụng tiếp tục lắng nghe tại `127.0.0.1:8000`; `cloudflared` tạo kết nối đi ra Cloudflare và ánh xạ hostname công khai tới dịch vụ local. Cloudflare yêu cầu tài khoản, tên miền đã đưa vào Cloudflare và máy có kết nối Internet để xuất bản hostname. [Hướng dẫn bắt đầu chính thức](https://developers.cloudflare.com/tunnel/get-started/)

## 1. Bảo vệ ứng dụng trước khi mở Internet

Trong thư mục cài đặt, tạo mật khẩu riêng và mở tệp cấu hình cục bộ:

```bash
cd ~/video-hang-loat
openssl rand -hex 24
nano .env
```

Đặt `VIDEO_APP_PASSWORD` thành mật khẩu mạnh vừa tạo. Tệp `.env` bị Git bỏ qua và installer đặt quyền riêng tư `0600`; không đưa mật khẩu vào issue, commit, ảnh chụp hoặc tin nhắn công khai. Chạy ứng dụng trên loopback:

```bash
VIDEO_APP_HOST=127.0.0.1 VIDEO_APP_PORT=8000 scripts/background-app.sh start
curl -fsS http://127.0.0.1:8000/healthz
```

Dù origin chỉ bind loopback, Tunnel làm ứng dụng truy cập được từ Internet; vì vậy không để trống mật khẩu. Có thể đặt thêm Cloudflare Access policy để chỉ người dùng/nhóm được phép mới mở ứng dụng. Không chuyển origin sang `0.0.0.0` nếu không cần thiết.

## 2. Cài `cloudflared`

Cài gói hoặc binary `cloudflared` từ kho tải chính thức của Cloudflare cho đúng kiến trúc Ubuntu, sau đó xác nhận bằng `cloudflared --version`. Cloudflare cho phép cài từ package repository của họ hoặc tải bản phát hành chính thức; không tải binary từ mirror không rõ nguồn. [Downloads chính thức](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/downloads/)

## 3. Tạo Tunnel và route hostname

Trong Cloudflare Dashboard, vào **Networking → Tunnels**, chọn **Create Tunnel**, đặt tên và làm theo bước chọn hệ điều hành/kiến trúc. Dùng token do Dashboard cấp để kết nối `cloudflared`. Trong phần **Routes**, thêm **Published application** và chọn hostname, ví dụ `video.example.com`. Đặt **Service URL** là:

```text
http://localhost:8000
```

Đây là địa chỉ origin local cho ứng dụng chạy cùng máy với `cloudflared`. Cloudflare mô tả published application route là ánh xạ từ public hostname tới URL dịch vụ local. [Tunnel quick start](https://developers.cloudflare.com/tunnel/get-started/)

Chạy Tunnel ở foreground bằng lệnh `cloudflared tunnel run` cùng token do Dashboard cung cấp (không dùng lệnh cài Tunnel thành system service). Ví dụ dạng lệnh:

```bash
cloudflared tunnel run --token '<TOKEN_DO_CLOUDFLARE_CAP>'
```

Giữ token riêng tư: không ghi vào repository hoặc log chia sẻ. Nếu dùng `supervise.sh` làm process keeper, cấu hình nó quản lý tiến trình `cloudflared tunnel run ...` ở foreground; với ứng dụng, dùng `scripts/background-app.sh run` (hoặc `scripts/run-app.sh`) làm lệnh foreground. Có thể mở hai phiên quản lý tiến trình riêng. Không cần systemd hay cron.

## 4. Kiểm tra và xử lý sự cố

Mở `https://video.example.com`. Ứng dụng hiển thị trang đăng nhập riêng; sau khi nhập đúng mật khẩu, phiên được giữ bằng cookie ký HMAC `HttpOnly` và `SameSite=Strict` (tối đa 12 giờ). Bật TLS ở phía ngoài để cookie được gắn thuộc tính `Secure` khi proxy chuyển tiếp `X-Forwarded-Proto: https`. Kiểm tra lần lượt ứng dụng local (`curl -fsS http://127.0.0.1:8000/healthz`), trạng thái Tunnel là Healthy trong Dashboard, hostname route trỏ đúng `http://localhost:8000`, và máy chủ cho phép kết nối đi tới Cloudflare. Nếu firewall đầu ra bị giới hạn, Cloudflare nêu cổng 7844 cho lưu lượng Tunnel. [Tài liệu tạo Tunnel quản lý cục bộ](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/local-management/create-local-tunnel/)

Quick Tunnel phù hợp thử nghiệm tạm thời, không thay thế hostname ổn định cho vận hành. Cấu hình Access, tên miền và token do chủ tài khoản Cloudflare quản lý; hướng dẫn này không đăng nhập hoặc thay đổi tài khoản thay bạn.

## Nguồn chính thức

- [Cloudflare Tunnel — Get started](https://developers.cloudflare.com/tunnel/get-started/)
- [Cloudflare Tunnel — Downloads](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/downloads/)
- [Create a locally-managed tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/local-management/create-local-tunnel/)
