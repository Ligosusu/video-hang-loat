#!/usr/bin/env bash
set -Eeuo pipefail
APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$APP_DIR"

if [[ -f "$APP_DIR/.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  . "$APP_DIR/.env"
  set +a
fi
DATA_DIR="${VIDEO_APP_DATA_DIR:-$APP_DIR/.video-hang-loat-data}"
PID_FILE="$DATA_DIR/app.pid"
LOG_FILE="$DATA_DIR/app.log"
mkdir -p "$DATA_DIR"

is_our_process() {
  local pid="${1:-}"
  [[ "$pid" =~ ^[0-9]+$ ]] || return 1
  kill -0 "$pid" 2>/dev/null || return 1
  ps -p "$pid" -o args= 2>/dev/null | grep -F "$APP_DIR/run_web.py" >/dev/null
}

case "${1:-}" in
  run)
    # Foreground child mode: a process keeper (including supervise.sh) should invoke this.
    exec "$APP_DIR/scripts/run-app.sh"
    ;;
  start)
    if [[ -f "$PID_FILE" ]] && is_our_process "$(cat "$PID_FILE")"; then
      echo "Ứng dụng đang chạy (PID $(cat "$PID_FILE"))."
      exit 0
    fi
    rm -f "$PID_FILE"
    nohup "$APP_DIR/scripts/background-app.sh" run >>"$LOG_FILE" 2>&1 </dev/null &
    pid=$!
    printf '%s\n' "$pid" > "$PID_FILE"
    for _ in {1..30}; do
      if is_our_process "$pid"; then
        echo "Đã chạy Video Hàng Loạt ở nền (PID $pid). Nhật ký: $LOG_FILE"
        exit 0
      fi
      if ! kill -0 "$pid" 2>/dev/null; then
        echo "Ứng dụng thoát sớm; xem nhật ký: $LOG_FILE" >&2
        rm -f "$PID_FILE"
        exit 1
      fi
      sleep 1
    done
    echo "Đã khởi chạy PID $pid; chưa xác nhận được listener. Xem nhật ký: $LOG_FILE"
    ;;
  stop)
    if [[ ! -f "$PID_FILE" ]]; then
      echo "Không có PID file; ứng dụng chưa chạy."
      exit 0
    fi
    pid="$(cat "$PID_FILE")"
    if ! is_our_process "$pid"; then
      rm -f "$PID_FILE"
      echo "Ứng dụng không chạy; đã dọn PID file cũ."
      exit 0
    fi
    kill -TERM "$pid"
    for _ in {1..20}; do
      if ! kill -0 "$pid" 2>/dev/null; then
        rm -f "$PID_FILE"
        echo "Đã dừng ứng dụng."
        exit 0
      fi
      sleep 1
    done
    echo "Ứng dụng chưa dừng sau 20 giây; không tự gửi SIGKILL. PID: $pid" >&2
    exit 1
    ;;
  status)
    if [[ -f "$PID_FILE" ]] && is_our_process "$(cat "$PID_FILE")"; then
      echo "Video Hàng Loạt đang chạy (PID $(cat "$PID_FILE"))."
      exit 0
    fi
    echo "Video Hàng Loạt đang dừng."
    exit 3
    ;;
  *)
    echo "Cách dùng: $0 {start|stop|status|run}" >&2
    echo "Dùng 'run' để process keeper bên ngoài quản lý tiến trình foreground." >&2
    exit 2
    ;;
esac
