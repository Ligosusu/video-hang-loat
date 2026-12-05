#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WHISPER_COMMIT="86c40c3bd6fc86f1187fb751d111b49e0fc18e84"
MODEL_SHA1="55356645c2b361a969dfd0ef2c5a50d530afd8d5"
WHISPER_DIR="${WHISPER_CPP_DIR:-$ROOT/.local/whisper.cpp}"
MODEL="$WHISPER_DIR/models/ggml-small.bin"

for tool in git cmake c++ make sha1sum ffmpeg; do
  command -v "$tool" >/dev/null || { echo "Thiếu công cụ '$tool'. Cài git, cmake, build-essential, sha1sum và ffmpeg rồi chạy lại." >&2; exit 2; }
done

if [[ ! -d "$WHISPER_DIR/.git" ]]; then
  mkdir -p "$(dirname "$WHISPER_DIR")"
  git clone --filter=blob:none --no-checkout https://github.com/ggml-org/whisper.cpp.git "$WHISPER_DIR"
fi
git -C "$WHISPER_DIR" fetch --depth 1 origin "$WHISPER_COMMIT"
git -C "$WHISPER_DIR" checkout --detach "$WHISPER_COMMIT"

if [[ ! -x "$WHISPER_DIR/build/bin/whisper-cli" ]]; then
  cmake -S "$WHISPER_DIR" -B "$WHISPER_DIR/build" \
    -DCMAKE_BUILD_TYPE=Release -DWHISPER_BUILD_EXAMPLES=ON -DWHISPER_BUILD_TESTS=OFF
  cmake --build "$WHISPER_DIR/build" --config Release --parallel "${WHISPER_BUILD_JOBS:-2}" --target whisper-cli
fi

mkdir -p "$WHISPER_DIR/models"
if [[ ! -f "$MODEL" ]] || [[ "$(sha1sum "$MODEL" | awk '{print $1}')" != "$MODEL_SHA1" ]]; then
  bash "$WHISPER_DIR/models/download-ggml-model.sh" small
fi
echo "$MODEL_SHA1  $MODEL" | sha1sum --check --status || {
  echo "Sai checksum cho ggml-small.bin; không sử dụng model này." >&2
  exit 3
}

printf 'whisper.cpp v1.9.0 (%s) sẵn sàng.\nBinary: %s\nModel: %s\nSHA-1: %s\n' \
  "$WHISPER_COMMIT" "$WHISPER_DIR/build/bin/whisper-cli" "$MODEL" "$MODEL_SHA1"
