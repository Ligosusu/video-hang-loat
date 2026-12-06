# Video Hàng Loạt — công cụ tự host

Video Hàng Loạt là ứng dụng Python/FastAPI tự host để tạo video hàng loạt từ CSV, ảnh và âm thanh. Engine có hàng đợi nhiều worker, VieNeu TTS tiếng Việt, phụ đề karaoke căn theo timestamp Whisper, ducking nhạc, logo/intro/outro; Web UI có xem trước và duyệt, tiến độ theo đợt, tải từng video hoặc ZIP, Telegram tùy chọn, giới hạn tệp và tự dọn dữ liệu sau 24 giờ. Dự án chạy local hoặc trên Ubuntu/VPS do chủ máy quản lý.

### Redesign SaaS business — 06/12/2026

Giao diện được thiết kế lại theo cấu trúc workspace SaaS: điều hướng/phân cấp rõ, lưới desktop, thao tác mobile một tay, hệ thống kiểu chữ và trạng thái tương tác nhất quán. Trang đăng nhập riêng dùng cùng ngôn ngữ hình ảnh; `app.js`, API nghiệp vụ, engine render và dữ liệu được giữ nguyên; session đăng nhập và tùy chọn journal SQLite được cập nhật riêng theo yêu cầu. Ảnh chụp mới được ghi trực tiếp từ Chromium ở viewport **390×844** và **1440×1000**.

Giao diện hỗ trợ chế độ **Sáng/Tối** trên đăng nhập, studio, thư viện, tiến độ, giới thiệu, hướng dẫn và bản quyền. Lựa chọn được lưu trong trình duyệt; lần đầu dùng thiết lập giao diện hệ thống. Theme tối giữ chất liệu kính mờ, màu nhấn tím và chữ chính có tương phản WCAG AA trở lên.

**Đăng nhập**

<p align="center"><img src="reports/ui-redesign/evidence/login-390.png" width="28%" alt="Đăng nhập mobile 390px"><img src="reports/ui-redesign/evidence/login-1440.png" width="68%" alt="Đăng nhập desktop 1440px"></p>
<p align="center"><img src="reports/ui-redesign/evidence/login-390-dark.png" width="28%" alt="Đăng nhập tối mobile 390px"><img src="reports/ui-redesign/evidence/login-1440-dark.png" width="68%" alt="Đăng nhập tối desktop 1440px"></p>

**Tạo video — dữ liệu, thiết lập và preview**

<p align="center"><img src="reports/ui-redesign/evidence/studio-390.png" width="28%" alt="Studio mobile 390px"><img src="reports/ui-redesign/evidence/studio-1440.png" width="68%" alt="Studio desktop 1440px"></p>
<p align="center"><img src="reports/ui-redesign/evidence/studio-390-dark.png" width="28%" alt="Studio tối mobile 390px"><img src="reports/ui-redesign/evidence/studio-1440-dark.png" width="68%" alt="Studio tối desktop 1440px"></p>

**Thư viện prompt & skill**

<p align="center"><img src="reports/ui-redesign/evidence/library-390.png" width="28%" alt="Thư viện mobile 390px"><img src="reports/ui-redesign/evidence/library-1440.png" width="68%" alt="Thư viện desktop 1440px"></p>
<p align="center"><img src="reports/ui-redesign/evidence/library-390-dark.png" width="28%" alt="Thư viện tối mobile 390px"><img src="reports/ui-redesign/evidence/library-1440-dark.png" width="68%" alt="Thư viện tối desktop 1440px"></p>

**Tiến độ và kết quả mẻ**

<p align="center"><img src="reports/ui-redesign/evidence/progress-390.png" width="28%" alt="Tiến độ mobile 390px"><img src="reports/ui-redesign/evidence/progress-1440.png" width="68%" alt="Tiến độ desktop 1440px"></p>
<p align="center"><img src="reports/ui-redesign/evidence/progress-390-dark.png" width="28%" alt="Tiến độ tối mobile 390px"><img src="reports/ui-redesign/evidence/progress-1440-dark.png" width="68%" alt="Tiến độ tối desktop 1440px"></p>

Ảnh tiến độ minh họa chỉ trạng thái giao diện qua preview/job API mock của browser QA; **không** được coi là render regression. Render smoke thật (một video H.264/AAC 1080×1920, 30 fps, −15.01 LUFS-I; không bật TTS) có báo cáo tại [`reports/ui-redesign/evidence/render-smoke-report.json`](reports/ui-redesign/evidence/render-smoke-report.json); kết quả đăng nhập, thư viện và responsive nằm trong [`browser-observations.json`](reports/ui-redesign/evidence/browser-observations.json).

## Cài nhanh trên Ubuntu

Trên Ubuntu có quyền `sudo`, chạy một lệnh để tải mã nguồn, cài FFmpeg, tạo Python virtualenv, cài VieNeu-TTS, biên dịch whisper.cpp và tải model đã xác minh checksum:

```bash
curl -fsSL https://raw.githubusercontent.com/Ligosusu/video-hang-loat/main/scripts/install-ubuntu.sh | sudo bash
```

Installer có thể chạy lại; cấu hình `.env` hiện có được giữ nguyên. Sau khi cài, đặt `VIDEO_APP_PASSWORD` trong `~/video-hang-loat/.env` trước khi mở ứng dụng ra mạng hoặc qua Tunnel, rồi chạy:

```bash
cd ~/video-hang-loat
nano .env
scripts/background-app.sh start
scripts/background-app.sh status
```

Dừng ứng dụng bằng `scripts/background-app.sh stop`. Nếu `supervise.sh` hoặc process keeper khác quản lý vòng đời, dùng lệnh foreground `scripts/background-app.sh run`. Ứng dụng mặc định bind `127.0.0.1:8000`; không cần systemd hoặc cron. Xem hướng dẫn [Cloudflare Tunnel](docs/cloudflare-tunnel.md) để ánh xạ hostname công khai an toàn. Có thể chạy `scripts/install-ubuntu.sh` từ bản clone đã có; dùng `VIDEO_APP_DIR` để chọn thư mục cài khác.

## Bằng chứng kiểm chứng Stage 4

Installer được chạy lại trên bản clone sạch; app được khởi động trong sandbox và render một preview thực. Số đo `ffprobe`, FFmpeg `loudnorm` và đối chiếu phụ đề Whisper nằm trong [báo cáo Stage 4](reports/stage4-clean-install/verification.md) cùng [JSON đo máy đọc](reports/stage4-clean-install/verification.json). MP4, ASS và JSON timing sinh ra không được commit.

## TTS được chọn

Mặc định dùng **VieNeu-TTS v3 Turbo (ONNX/CPU)**, voice preset `Minh Quân`. Mô hình có thể tự lưu/cache ở lần đầu, sau đó tổng hợp tại máy, không cần gọi API cho mỗi video và không có phí theo lượt. Dự án pin SDK `vieneu==3.8.6` trong `requirements-tts.txt`. Trang model nêu license Apache-2.0 cho model, voice preset và audio sinh ra; model chạy CPU/ONNX, hỗ trợ tiếng Việt và 48 kHz. [Model card](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo) [SDK](https://github.com/pnnbao97/VieNeu-TTS)

Không chọn `edge-tts` làm mặc định: thư viện chỉ là client LGPL-3.0/MIT, còn giọng được tổng hợp qua dịch vụ online của Microsoft Edge; tài liệu upstream ghi nhận rate-limit/IP block và dịch vụ có thể ngắt kết nối khi chạy hàng loạt. Việc client có license miễn phí không tự cấp quyền cho endpoint hay đầu ra thương mại. [edge-tts README](https://github.com/rany2/edge-tts) [TROUBLESHOOTING](https://github.com/rany2/edge-tts/blob/master/TROUBLESHOOTING.md) [License](https://github.com/rany2/edge-tts/blob/master/LICENSE)

## Cài đặt

Yêu cầu Python 3.10+ và FFmpeg/ffprobe có `libx264`, AAC, `loudnorm`, `ass`/libass. Engine core dùng NumPy và Pillow ngoài Python standard library; mẫu `phong_canh` không cần SciPy. Cài phần lõi, rồi cài thêm TTS nếu cần lồng tiếng:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-core.txt
# Tùy chọn: chỉ cài thêm nếu cần lồng tiếng
pip install -r requirements-tts.txt
python -m engine.cli credits
python -m engine.cli qa20 --workers 4
```

Model được tải về cache của Hugging Face khi khởi chạy lần đầu. Sau đó phần tạo audio có thể chạy không mạng; không đóng gói model weights hoặc thư viện TTS vào repository.

## Chạy mẻ CSV

CSV UTF-8 hoặc UTF-8 BOM cần ba cột `tieu_de,mo_ta,gia`; cột `loi_thoai` là tùy chọn. Nếu có `loi_thoai`, TTS dùng đúng nội dung cột đó. Nếu không, cấu hình chọn ghép tiêu đề và mô tả, mặc định không đọc giá. Voice đọc văn bản được ghi ở `narration_text` trong `render-summary.json`.

```bash
.venv/bin/python -m engine.cli render \
  --template product_card \
  --csv ./input/products.csv \
  --images ./input/images \
  --music ./input/nhac-nen.wav \
  --output ./output \
  --preset 9:16 \
  --workers 4 \
  --voice "Minh Quân"
```

Có thể đặt `logo_file`, `intro_file`, `outro_file`, `workers`, các mức reserve RAM và tham số âm thanh trong JSON. Intro/outro nhận video phổ biến hoặc ảnh; ảnh dùng `intro_seconds` / `outro_seconds`. Logo là ảnh và có thể đặt ở bốn góc. Video giữ giọng đọc ở giữa phần nội dung, còn nhạc duck xuống khi giọng đọc hoạt động và hồi về sau giọng.

## Hàng đợi, worker và tiến độ

Lời thoại được tạo trước theo thứ tự, bằng một đối tượng VieNeu dùng chung để tránh nạp model riêng vào từng worker. Sau đó engine nộp từng video vào `ProcessPoolExecutor`; mỗi worker thực hiện render, ghép logo/subtitle, ducking và mux. Hoàn tất hoặc lỗi được báo riêng cho từng video. Worker mặc định theo CPU logic nhưng bị chặn bởi RAM khả dụng, `ram_reserve_gb` và `ram_per_worker_gb`; `--workers N` có thể yêu cầu số khác nhưng không vượt trần CPU/RAM. Thiết kế giữ nguyên cơ chế process-pool đã đo 3,55× ở Giai đoạn 1.

## Phụ đề karaoke — Giai đoạn 2 và 3

Giai đoạn 2 dùng `weighted_text_estimate` để ước lượng ranh giới từ từ transcript. Giai đoạn 3 bổ sung `engine/alignment.py`: lệnh `whisper-cli` nhận chính WAV TTS, trả từ cùng offsets thật của mô hình Whisper (JSON segment/token), giữ confidence; khi Web UI bật `timing_provider=whisper.cpp`, engine fail-closed nếu không nhận timestamp thay vì quay về ước lượng. Hỗ trợ cài bằng `scripts/setup-whisper.sh` (phiên bản/checksum bên dưới). Các báo cáo Stage2 là kết quả lịch sử và không bị viết lại.

## Âm thanh và xác minh

Mixer dùng FFmpeg `sidechaincompress`: narration là sidechain; nhạc được hạ theo tín hiệu giọng và trộn lại. Nhánh narration Stage3 dùng quy trình loudnorm hai lượt: đo AAC giao phẩm, áp dụng các thông số đo trong lượt encode AAC hiệu chỉnh, rồi đo lại đầu ra; chỉ lặp lượt encode hiệu chỉnh nếu kết quả vẫn ngoài dải −16…−14 LUFS. Mục tiêu mặc định −15 LUFS / −1.5 dBTP. Lệnh `verify` yêu cầu đúng hai stream MP4: H.264 video và AAC audio; loudness chính đo bằng FFmpeg `loudnorm` (`input_i` trên AAC thành phẩm), còn `ebur128` được giữ làm phép đối chiếu. `qa20` chạy mẻ 20 video có tiếng, subtitle, ducking, logo, intro và outro; báo cáo kiểm tra CSV-script, từ/cue subtitle, reduction của stem nhạc và từng kết quả `ffprobe`/LUFS:

```bash
.venv/bin/python -m engine.cli qa20 --workers 4
```

Báo cáo nghiệm thu Giai đoạn 2, kết quả từng video và LUFS nằm ở [`reports/stage2-report.md`](reports/stage2-report.md) và `reports/stage2-batch20/`. Thời gian mẻ trong báo cáo đo TTS + render/encode; bước xác minh ffprobe/LUFS được thực hiện sau và không tính vào số đó.

Benchmark Giai đoạn 1 là profile nhẹ 480×854, 24 fps, 2 giây, đo **3,55×** với 5 workers (17.965 giây tuần tự so với 5.059 giây song song). Benchmark đó không thay thế thời gian mẻ có TTS; Stage2 không tuyên bố đã đo lại mức tăng tốc tương đương.

## Bản quyền & Nguồn tài nguyên

Lệnh `python -m engine.cli credits` hiển thị manifest cho mục **Bản quyền & Nguồn tài nguyên**. Mã engine MIT, font Roboto Apache-2.0, FFmpeg là binary cài riêng (build thử nghiệm GPL v2-or-later), VieNeu được cài riêng và model weights tải từ upstream. `LICENSES.md` và `CREDITS.md` giữ giấy phép, attribution và nguồn thành phần. Roboto hiện tại được giữ vì có glyph tiếng Việt và có ghi nhận Apache-2.0; Be Vietnam Pro SIL OFL 1.1 cũng được người dùng chấp nhận nếu ghi nguồn, nhưng không cần thay font đang hoạt động.


## Giai đoạn 3 — Web UI tự host

### Cài đặt local/VPS

Yêu cầu Python 3.12 (3.10+ có thể tương thích), FFmpeg/ffprobe với libx264, AAC, loudnorm và libass; cài thêm `git`, `cmake`, `build-essential` để biên dịch Whisper. Trên Debian/Ubuntu: `sudo apt install ffmpeg git cmake build-essential`. Từ thư mục dự án:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-tts.txt -r requirements-web.txt
bash scripts/setup-whisper.sh
.venv/bin/python run_web.py
```

Mở `http://127.0.0.1:8000`. Installer lấy whisper.cpp v1.9.0 ở commit `86c40c3bd6fc86f1187fb751d111b49e0fc18e84`, biên dịch tại `.local/whisper.cpp/` và xác minh SHA-1 `55356645c2b361a969dfd0ef2c5a50d530afd8d5` cho multilingual `ggml-small.bin`. Binary/model không nằm trong ZIP phát hành; có thể chuyển đường dẫn qua `WHISPER_CPP_BIN` và `WHISPER_MODEL_PATH`.

### VPS và bảo vệ truy cập

Mặc định server bind `127.0.0.1` và luôn yêu cầu `VIDEO_APP_PASSWORD`, kể cả khi chạy local. Ứng dụng hiển thị trang đăng nhập riêng; mật khẩu hợp lệ tạo cookie phiên HMAC `HttpOnly`, `SameSite=Strict`, tự hết hạn sau 12 giờ. Mọi route trừ `/healthz` và `/login` đều cần phiên hợp lệ; trình duyệt không còn hiện hộp thoại Basic Auth. Khi mở ra mạng, vẫn phải dùng TLS/reverse proxy:

```bash
export VIDEO_APP_PASSWORD='thay-bang-chuoi-bi-mat-dai-ngau-nhien'
.venv/bin/python run_web.py --host 0.0.0.0 --port 8000
```

Không mở cổng public khi chưa có HTTPS/firewall phù hợp; mẫu biến môi trường là `.env.example` (không chứa credential). `VIDEO_DB_JOURNAL` nhận `WAL` hoặc `DELETE`, mặc định thử `WAL` và tự fallback sang `DELETE` nếu WAL không được filesystem hỗ trợ. Có thể đặt `VIDEO_DB_JOURNAL=DELETE` để ép chế độ tương thích hoặc đặt `VIDEO_APP_DATA_DIR` tới ổ đĩa bền vững riêng. Chạy một Uvicorn worker để tránh nhiều bản tiến trình cùng nhận job; app tuần tra xóa dữ liệu mỗi 15 phút. Dữ liệu upload, preview, video xuất và ZIP hết hạn sau 24 giờ; preview đang chạy không bị dọn giữa chừng.

### Luồng dùng và tính năng

1. Nạp CSV UTF-8 có cột `tieu_de,mo_ta,gia`; nạp tối thiểu một ảnh cùng nhạc/logo nếu muốn.
2. Chọn ngành hàng, mẫu, nền tảng TikTok/Reels/Shorts dọc 1080×1920, YouTube ngang 1920×1080 hoặc vuông; chọn hook và kiểu subtitle.
3. Render preview theo đúng thiết lập. Phải phát hết preview, sau đó đánh dấu duyệt; nếu chỉnh file/thiết lập, preview cũ bị vô hiệu và phải tạo lại.
4. Chọn preset Nhẹ/Chuẩn/Tối đa hoặc nhập số video/đợt và số luồng; xem ETA, sau đó chạy batch. Theo dõi tiến độ theo đợt và từng video. ZIP của đợt hoàn tất tải được ngay trong lúc đợt sau còn chờ/chạy; ZIP toàn mẻ xuất hiện khi job kết thúc.

### Chia đợt, preset và ETA

Engine chia CSV thành các chunk và chạy tuần tự: chỉ sau khi TTS, căn Whisper, render, ghi nhận kết quả và tạo ZIP đợt hiện tại xong thì mới phát sự kiện bắt đầu đợt kế tiếp. Bên trong mỗi đợt, render từng video vẫn song song bằng process pool; số luồng thực dùng luôn bị giới hạn theo CPU/RAM khả dụng.

- **Nhẹ:** 5 video/đợt, 1 luồng.
- **Chuẩn:** 10 video/đợt, 2 luồng.
- **Tối đa:** 20 video/đợt, tối đa 4 luồng gợi ý; số luồng bị hạ xuống trần CPU/RAM an toàn mà `/api/catalog` trả về, nên có thể thấp hơn 4 trên VPS/máy nhỏ.
- Có ô tùy chỉnh riêng cho video/đợt (1–500) và số luồng render; giao diện kiểm tra theo trần máy, backend/engine xác thực và áp dụng trần RAM/CPU lần nữa.
- Lựa chọn preset hoặc số tùy chỉnh được lưu trong `localStorage` của trình duyệt này và áp dụng khi mở lại. Token Telegram/Chat ID không được lưu cùng cấu hình.
- ETA dựa trên QA Stage3 đạt `335.062 giây / 20 video / 2 luồng` (preset Chuẩn, 10 video/đợt), scale theo số video và luồng yêu cầu/hiệu lực. Giao diện tính số đợt, ETA đợt đầu và toàn mẻ mỗi khi đổi CSV hoặc thiết lập. Đây là ước tính; tốc độ thực tế phụ thuộc TTS, CPU, ổ đĩa, encode và tải hệ thống.
- Khi một đợt xong, ứng dụng tạo `batch-NNN.zip` trong callback ranh giới của engine, cập nhật trạng thái rồi mới cho phép đợt sau bắt đầu. Endpoint `/api/jobs/{job_id}/batches/{batch_number}/zip` chỉ mở ZIP của đợt hoàn tất; ZIP tổng vẫn bị khóa đến khi cả job kết thúc.

Giới hạn phía máy chủ: CSV 10 MiB; ảnh mỗi tệp 20 MiB, tối đa 50 ảnh/tổng 200 MiB; nhạc 50 MiB; logo PNG/JPG/WebP 10 MiB; tổng request tối đa 290 MiB; CSV tối đa 500 dòng dữ liệu. Trình duyệt kiểm tra trước và máy chủ xác thực lại extension, dung lượng, magic header cho ảnh/audio; file vượt giới hạn bị từ chối kèm lỗi cụ thể.

Telegram để trống mặc định. Nếu muốn thông báo, tự điền cả Bot Token và Chat ID; hệ thống chỉ giữ chúng trong bộ nhớ khi job chạy, không ghi vào DB/nhật ký. Thông báo sau khi xong có số thành công/thất bại và link ZIP; trường Public Base URL giúp thiết lập địa chỉ công khai đúng khi dùng reverse proxy. Mục `/credits` được render tự động từ `LICENSES.md`, `CREDITS.md` và các tệp tương ứng của knowledge-pack.

Các tên ngành/mẫu/hook và màu phụ đề trong catalog UI là lựa chọn/ánh xạ nội bộ, dựa trên pipeline và ý tưởng được chắt lọc trong knowledge-pack; không có bộ ảnh stock, tài nguyên thương hiệu hoặc “preset ngành” nguyên bản nào được tuyên bố là kèm theo pack.

### Giai đoạn 3.5 — Thư viện prompt video

Thư viện runtime có một nguồn dữ liệu chuẩn tại `knowledge/video-library/v1/`: **16 nhóm, 85 prompt, 18 skill/checklist**, QA nguồn ghi nhận 55 lượt nguồn thuộc 54 nguồn duy nhất. Các nhóm bao gồm 8 ngành, hook, caption/hashtag, CTA, cảnh/thumbnail, voiceover, kỹ thuật video ngắn, **Đồng nhất nhân vật** và **Khớp khẩu hình thoại**. Loader đối chiếu số lượng với `QA-REPORT.json`, chỉ đưa nhóm QA `PASS` và mục `PASS`/`REVISED` vào API, sinh ID runtime ổn định từ nhóm + tên khi bản ghi nguồn không có ID, và kiểm tra đường dẫn ảnh an toàn.

Trong Studio, tìm kiếm dò cả tên, ngành, mục đích, nội dung prompt, biến, ví dụ và checklist; có bộ lọc nhóm/ngành, tab prompt/skill, phần xem biến và ví dụ đầu ra, rồi chèn nguyên nội dung (giữ xuống dòng) vào ô soạn thảo. Trường biến chỉ sinh từ placeholder có thật trong prompt; nếu nguồn không có ví dụ, ô để trống thay vì tự tạo dữ liệu. Prompt/skill chỉ là bản nháp trong ô soạn thảo, **không được đọc thành voiceover**; TTS khi render lấy lời thoại từ cột `loi_thoai` trong CSV (hoặc cách ghép tiêu đề/mô tả đã cấu hình nếu CSV không có cột này). Hãy đưa kịch bản cuối vào CSV trước khi render.

Mục **Đồng nhất nhân vật** giữ `character_lock`, 5 cảnh Linh An và ảnh tham chiếu gốc; UI cho xem ảnh nhưng engine hiện chưa gắn nó vào pipeline và **không bảo đảm giữ nhất quán danh tính**. Mục **Khớp khẩu hình thoại** giữ bảng thời lượng và ví dụ 5/10/15 giây; đây là ước lượng biên tập, không phải viseme hoặc căn chỉnh thực. Subtitle render vẫn dùng timestamp thực của whisper.cpp; luôn xem và duyệt preview.

`LICENSES.md` chứa cả hồ sơ license GĐ3.5; `CREDITS.md` giữ đủ 54 nguồn duy nhất với tên, URL, trạng thái/phạm vi license, nhóm, phân loại sử dụng và ý tưởng tham khảo. Prompt/skill/checklist được tự viết mới theo ý tưởng, không dùng lại nguyên văn; license repository nguồn không áp lên prompt mới. License của repo không bao trùm model, dịch vụ, ảnh tham chiếu hoặc tài sản bên ngoài; quyền ảnh Linh An cần xác nhận riêng. Trên giao diện, `/credits` hiển thị nội dung tự động từ LICENSES/CREDITS và knowledge-pack, đồng thời có liên kết tải trực tiếp `/credits/licenses.md` và `/credits/credits.md`.

Regression GĐ3.5 nằm trong `tests/test_stage3.py`; báo cáo tích hợp, bằng chứng Chromium và smoke render được lưu riêng tại `reports/gd35-integration/` để không ghi đè QA Stage3 20 video hay QA Stage2. ZIP chỉ được tạo sau khi cả hai bộ gate QA đạt.

QA tích hợp GĐ3.5 đạt **12/12 regression**, API **16/85/18** và browser Chromium **8/8**; viewport 320, 390 và desktop không tràn ngang. Smoke preview qua `/api/previews` render thực trong **32,686 giây**, H.264/AAC **1080×1920**, 2 stream, **−15,32 LUFS-I** (`ebur128` đối chiếu −15,00 LUFS-I), 30 cue whisper.cpp và sai số ASS↔JSON trung bình/tối đa **0,000/0,000 ms**. Prompt đã chèn trong editor được nhận dạng bằng SHA-256 và không xuất hiện trong TTS; lời đọc khớp script từ CSV `loi_thoai`. Xem [`reports/gd35-integration/qa-report.md`](reports/gd35-integration/qa-report.md), dữ liệu [`qa-report.json`](reports/gd35-integration/qa-report.json) và ảnh [`ui-evidence/`](reports/gd35-integration/ui-evidence/). MP4 cùng ASS/JSON smoke giữ ở `reports/gd35-integration/smoke-media/` để audit, nhưng bị loại khỏi ZIP.

Có thể chạy lại browser QA bằng `UI_BASE_URL=http://127.0.0.1:8000 node scripts/qa-ui-gd35-browser.js`. Để audit một preview đã render mà không tạo video mới: `.venv/bin/python scripts/qa-gd35-smoke-audit.py <preview_id> --data-root <VIDEO_APP_DATA_DIR>`; script đo ffprobe/loudnorm và so timestamp ASS thực với sidecar whisper.cpp. Timing ví dụ lip-sync trong thư viện vẫn chỉ là ước lượng biên tập; phải xem/duyệt preview.

### QA Stage3 — riêng với báo cáo Stage2

Giữ nguyên `reports/stage2-batch20/stage2-batch20-report.json`. Lệnh dưới đây đọc đúng 20 dòng `products-20.csv` Stage2 nhưng ghi kết quả sang `reports/stage3-batch20/`:

```bash
.venv/bin/python scripts/qa-stage3-batch20.py
```

Bài thử dùng VieNeu voiceover, whisper.cpp `small`, profile 1080×1920/30 fps và encode H.264/AAC. Quy trình loudnorm đo AAC giao phẩm, áp dụng thông số trong lượt encode AAC hiệu chỉnh rồi đo lại (chỉ lặp encode hiệu chỉnh nếu ngoài dải); loudness nghiệm thu chính được FFmpeg `loudnorm` (`input_i`) đo trên AAC thành phẩm, `ebur128` là phép đối chiếu độc lập, cả hai được lưu theo từng video. QA chạy preset **Chuẩn: 10 video/đợt, 2 luồng**, tuần tự đúng hai đợt. Ngay trong callback kết thúc đợt 1, script tạo ZIP, gọi FastAPI TestClient tải thật qua endpoint batch khi job còn `running` và đợt 2 còn `queued`, kiểm đủ 10 MP4 rồi mới trả callback cho engine. QA lưu thời gian từng đợt (TTS/Whisper/render, ZIP, tổng đến khi ZIP sẵn sàng), timestamp UTC độ chính xác microsecond, từng `*.karaoke.ass`, `timings/*.json` từng từ, số đo ffprobe/LUFS và sai số start/end sau khi parse cue ASS. Browser Chromium desktop/mobile ghi screenshot và browser observations; checklist 9 mục kiểm tiếng Việt, empty/loading, lỗi, preview/approval, Telegram, bản quyền, file limits, responsive và tải ZIP lưu tại `reports/stage3-batch20/ui-business-checklist.json`. Báo cáo tổng là `reports/stage3-batch20/stage3-batch20-report.md` và `.json`; media nặng nằm ngoài ZIP nguồn. Lệnh Stage2 `python -m engine.cli qa20` vẫn là lệnh lịch sử của Giai đoạn 2, không dùng thay bài nghiệm thu mới này.


Sau khi batch QA Stage3 và báo cáo QA GĐ3.5 cùng browser/smoke evidence đạt, chạy `bash scripts/package-stage3.sh` để tạo `/home/ubuntu/video-hang-loat-stage3.zip`. Gate kiểm tra số lượng thư viện, Chromium responsive, 12 regression, H.264/AAC 1080×1920, LUFS, Whisper/ASS và hash Stage2; script chạy `zip -T`, giữ README/license/knowledge-pack và loại virtualenv, build Whisper/model, cấu hình `.env` thật, uploads/exports, MP4 QA batch và toàn bộ `reports/gd35-integration/smoke-media/`.

## Mẫu `phong_canh` — chuyển động ảnh phong cảnh cục bộ

Chọn ngành **Phong cảnh & điểm đến** hoặc mẫu **Phong cảnh chuyển động**. Mẫu chỉ nhận đúng một ảnh. Ảnh dọc xuất khung 9:16, ảnh ngang xuất 16:9; mặc định 30 giây ở 24 fps. Nhánh này không dùng title/CSV thành chữ trong hình, không tạo voiceover/phụ đề, không dùng nhạc hay logo tải lên. Engine tự tổng hợp nhạc nền ballad không lời offline, sau đó đo và chuẩn hóa AAC đầu ra về −15 LUFS (dung sai nghiệm thu −14…−16 LUFS).

Chuyển động dùng NumPy/Pillow và FFmpeg, không nạp model, không gọi API/dịch vụ AI bên ngoài, không yêu cầu SciPy. Bộ ước lượng nhẹ tìm đường chân trời và ranh giới bờ theo biến đổi texture/màu; mask bảo vệ các vùng tương phản như thân thuyền/công trình được giãn trước khi áp sóng. Mặt nước nhận gợn 2D nhỏ và vệt phản chiếu lấp lánh; texture mây trôi chậm; dolly-in/pan toàn khung hình rất nhẹ tạo cảm giác máy quay tiến tới. Engine không tạo vật thể hay pixel mới theo ngữ nghĩa như diffusion model. Đây là biến đổi/lấy mẫu lại ảnh tĩnh: mask heuristic có thể nhầm ở cảnh phức tạp, mây/nước không thực sự được tái dựng 3D, và camera move là một phép biến đổi toàn cảnh. Cần xem preview trên ảnh đầu vào thực tế, nhất là nơi có nhà, cây, đường bờ hoặc nhiều vật thể trong vùng nước.

Với bản clone repo, có thể tạo CSV một dòng và render không cần `--music`:

```bash
printf 'tieu_de,mo_ta,gia\nPhong cảnh,,\n' > input.csv
python3 -m engine.cli render \
  --template phong_canh \
  --csv input.csv \
  --images ./one-landscape-photo \
  --output ./landscape-output
```

Demo thật được render từ ảnh fixture trong repo: [`assets/demo/landscape-sunset.mp4`](assets/demo/landscape-sunset.mp4); script tái lập và JSON số đo ở [`scripts/benchmark_landscape.py`](scripts/benchmark_landscape.py) và [`assets/demo/landscape-sunset-benchmark.json`](assets/demo/landscape-sunset-benchmark.json).

### Benchmark thực tế của template

Lần chạy đầy đủ trên sandbox mất **84,012 giây trong `run_batch`** (84,496 giây wall time), với một worker, affinity giới hạn ở hai CPU logic `[0,1]`, 540×960, 24 fps, 30 giây, H.264 `ultrafast` CRF 21. Tiến trình cha và các tiến trình con có **RSS cộng lớn nhất quan sát được 323,98 MiB**, lấy mẫu mỗi 100 ms trong 842 mẫu; cách cộng RSS tính lặp shared pages và có thể bỏ sót đỉnh ngắn hơn khoảng lấy mẫu. Clip thật dài 30,016 giây, 7.729.590 byte, H.264/AAC stereo 48 kHz, không voice/subtitle; loudness đo trên AAC cuối là **−15,01 LUFS-I**. Trong hai frame tại 0,3 giây và 2,3 giây, sai khác tuyệt đối RGB trung bình bên trong water mask là **2,91/255**, so với **0,52/255** ở vùng trời làm đối chứng. Ở ảnh fixture, mask phân loại 11,67% pixel khung là vùng nước có thể chuyển động và giữ cố định 36,71% của dải nước phát hiện được để bảo vệ vật thể/texture tương phản.

Đây là đo đạc thật trong Manus cloud sandbox Linux aarch64/Python 3.12.3, thấy 6 CPU logic và khoảng 6,45 GiB RAM khả dụng khi render; không tìm thấy cgroup memory cap, GPU hay node NVIDIA và `/dev/shm` ở sandbox là khoảng 1,92 GiB. Affinity hai CPU không tái tạo được CPU chia sẻ quá tải, trần RAM 6 GB, overlay/no-mmap hoặc `/dev/shm` 64 MiB của VPS đích. Vì vậy **84,012 giây và 323,98 MiB là số sandbox, không phải cam kết benchmark VPS**; trên VPS thời gian có thể dài hơn. JSON ghi cả giới hạn đo và điều kiện tái lập.

### Model image-to-video mã nguồn mở

Không có model I2V nào trong task này được chứng minh là chạy thực tế trên cấu hình mục tiêu chỉ CPU, 2 vCPU chia sẻ và RAM 6 GB. Không benchmark SVD, Wan hay LTX trực tiếp trên VPS, nên cũng không khẳng định bằng đo đạc rằng mọi bản lượng tử hóa cộng đồng đều tuyệt đối không thể chạy. Tài liệu chính thức của Stable Video Diffusion XT mô tả 25 frame 576×1024 và khoảng 180 giây trên A100 80 GB; metadata checkpoint chính thức liệt kê U-Net FP16 3.05 GB, image encoder FP16 1.26 GB, VAE FP16 0.20 GB (tổng khoảng 4.20 GiB cho ba thành phần này, chưa tính runtime và working memory). [Model card](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt) [Metadata checkpoint](https://huggingface.co/api/models/stabilityai/stable-video-diffusion-img2vid-xt?blobs=true)

README của Wan2.1 đưa mức 8.19 GB VRAM cho T2V-1.3B và khoảng 4 phút cho 5 giây 480p trên RTX 4090; I2V example dùng checkpoint Wan2.1-I2V-14B, còn bảng benchmark chính thức dựa trên GPU. README của LTX-Video có các model 2B/13B và biến thể FP8, nhưng quy trình inference được tài liệu mô tả với CUDA; không có số liệu CPU-only 2 vCPU/6 GB trong các nguồn này. Các mốc GPU/VRAM đó không được diễn giải thành kết quả benchmark CPU của repo. [Wan2.1 README](https://github.com/Wan-Video/Wan2.1) [LTX-Video README](https://github.com/Lightricks/LTX-Video)
