#!/usr/bin/env bash
set -Eeuo pipefail
APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$APP_DIR"

# .env is local-only (mode 0600); it is intentionally never committed.
if [[ -f "$APP_DIR/.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  . "$APP_DIR/.env"
  set +a
fi

export WHISPER_CPP_BIN="${WHISPER_CPP_BIN:-$APP_DIR/.local/whisper.cpp/build/bin/whisper-cli}"
export WHISPER_MODEL_PATH="${WHISPER_MODEL_PATH:-$APP_DIR/.local/whisper.cpp/models/ggml-small.bin}"
export VIDEO_APP_HOST="${VIDEO_APP_HOST:-127.0.0.1}"
export VIDEO_APP_PORT="${VIDEO_APP_PORT:-8000}"

exec "$APP_DIR/.venv/bin/python" "$APP_DIR/run_web.py" \
  --host "$VIDEO_APP_HOST" --port "$VIDEO_APP_PORT"
