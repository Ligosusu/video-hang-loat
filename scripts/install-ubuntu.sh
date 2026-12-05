#!/usr/bin/env bash
set -Eeuo pipefail

# One-command, repeatable Ubuntu/Debian installer for Video Hang Loạt.
# Run from the published repository URL as: curl -fsSL <raw-url> | sudo bash
REPO_URL="https://github.com/Ligosusu/video-hang-loat.git"
APP_USER="${VIDEO_APP_USER:-${SUDO_USER:-$(id -un)}}"
if ! id "$APP_USER" >/dev/null 2>&1; then
  echo "Không tìm thấy tài khoản chạy ứng dụng: $APP_USER" >&2
  exit 2
fi
APP_HOME="$(getent passwd "$APP_USER" | cut -d: -f6)"
if [[ -z "$APP_HOME" ]]; then
  echo "Không xác định được thư mục home cho $APP_USER." >&2
  exit 2
fi
if [[ -n "${VIDEO_APP_DIR:-}" ]]; then
  APP_DIR="$(realpath -m "$VIDEO_APP_DIR")"
elif [[ "$APP_USER" == "root" ]]; then
  APP_DIR="/opt/video-hang-loat"
else
  APP_DIR="$APP_HOME/video-hang-loat"
fi
APP_GROUP="$(id -gn "$APP_USER")"

if [[ $EUID -ne 0 ]]; then
  echo "Cần quyền root để cài gói hệ thống. Chạy: curl -fsSL https://raw.githubusercontent.com/Ligosusu/video-hang-loat/main/scripts/install-ubuntu.sh | sudo bash" >&2
  exit 2
fi
[[ "$APP_DIR" != "/" ]] || { echo "VIDEO_APP_DIR không được là /." >&2; exit 2; }

if [[ ! -r /etc/os-release ]]; then
  echo "Không nhận diện được hệ điều hành; chỉ hỗ trợ Ubuntu/Debian." >&2
  exit 2
fi
. /etc/os-release
case "${ID:-} ${ID_LIKE:-}" in
  *ubuntu*|*debian*) ;;
  *) echo "Hệ điều hành ${PRETTY_NAME:-không xác định} chưa được hỗ trợ; cần Ubuntu/Debian." >&2; exit 2 ;;
esac

export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y --no-install-recommends \
  ca-certificates git curl wget ffmpeg \
  python3 python3-venv python3-pip python3-dev \
  build-essential cmake pkg-config libsndfile1

mkdir -p "$(dirname "$APP_DIR")" "$APP_DIR"
chown "$APP_USER:$APP_GROUP" "$(dirname "$APP_DIR")" "$APP_DIR" 2>/dev/null || true
run_app_user() {
  runuser -u "$APP_USER" -- env HOME="$APP_HOME" PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin" "$@"
}

if [[ ! -e "$APP_DIR/.git" ]]; then
  if [[ -n "$(find "$APP_DIR" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
    echo "Thư mục đích đã có nội dung nhưng chưa phải Git repo: $APP_DIR" >&2
    echo "Chọn VIDEO_APP_DIR trống hoặc sao lưu/xóa thư mục trước khi cài." >&2
    exit 2
  fi
  run_app_user git clone --depth 1 "$REPO_URL" "$APP_DIR"
else
  origin="$(run_app_user git -C "$APP_DIR" remote get-url origin 2>/dev/null || true)"
  if [[ "$origin" != "$REPO_URL" && "$origin" != "https://github.com/Ligosusu/video-hang-loat" ]]; then
    echo "Remote hiện tại không phải $REPO_URL; giữ nguyên repo và dừng để tránh ghi đè." >&2
    exit 2
  fi
  if [[ -n "$(run_app_user git -C "$APP_DIR" status --porcelain --untracked-files=no)" ]]; then
    echo "Repo có thay đổi được theo dõi; installer không ghi đè. Hãy commit/stash rồi chạy lại." >&2
    exit 2
  fi
  run_app_user git -C "$APP_DIR" fetch --depth 1 origin main
  current="$(run_app_user git -C "$APP_DIR" rev-parse HEAD)"
  remote="$(run_app_user git -C "$APP_DIR" rev-parse origin/main)"
  if [[ "$current" != "$remote" ]]; then
    run_app_user git -C "$APP_DIR" merge --ff-only origin/main
  fi
fi

if [[ ! -x "$APP_DIR/.venv/bin/python" ]]; then
  run_app_user python3 -m venv "$APP_DIR/.venv"
fi
run_app_user "$APP_DIR/.venv/bin/python" -m pip install --upgrade pip wheel
run_app_user "$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/requirements-web.txt" -r "$APP_DIR/requirements-tts.txt"

# setup-whisper.sh pins whisper.cpp to an audited commit and verifies the model SHA-1.
run_app_user env WHISPER_CPP_DIR="$APP_DIR/.local/whisper.cpp" \
  bash "$APP_DIR/scripts/setup-whisper.sh"

if [[ ! -f "$APP_DIR/.env" ]]; then
  run_app_user cp "$APP_DIR/.env.example" "$APP_DIR/.env"
fi
chmod 600 "$APP_DIR/.env"
mkdir -p "$APP_DIR/.video-hang-loat-data"
chown -R "$APP_USER:$APP_GROUP" "$APP_DIR/.venv" "$APP_DIR/.local" "$APP_DIR/.video-hang-loat-data" "$APP_DIR/.env"
chmod +x "$APP_DIR/scripts/run-app.sh" "$APP_DIR/scripts/background-app.sh" "$APP_DIR/scripts/setup-whisper.sh"

printf '\nCài đặt hoàn tất.\nMã nguồn: %s\nTài khoản chạy: %s\n\n' "$APP_DIR" "$APP_USER"
printf 'Tiếp theo: chỉnh VIDEO_APP_PASSWORD trong %s/.env (bắt buộc nếu công khai qua Tunnel), rồi chạy:\n' "$APP_DIR"
printf '  cd %q && scripts/background-app.sh start\n' "$APP_DIR"
printf 'Kiểm tra: scripts/background-app.sh status | dừng: scripts/background-app.sh stop\n'
printf 'Không cài systemd service hoặc cron job.\n'
