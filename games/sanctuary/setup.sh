#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PATH="$HOME/.cargo/bin:$PATH"
mkdir -p .local
cd .local
if ! test -d engine/.git; then
  git clone --no-checkout --depth 1 https://github.com/doukutsu-rs/doukutsu-rs engine
  git -C engine fetch --depth 1 origin da78c397a384647d42bf2040ccb217b2bb1c4a83
  git -C engine checkout --detach da78c397a384647d42bf2040ccb217b2bb1c4a83
fi
test "$(git -C engine rev-parse HEAD)" = da78c397a384647d42bf2040ccb217b2bb1c4a83
if ! test -f dou.zip; then
  curl -fsSL https://studiopixel.jp/binaries/dou_1006.zip -o dou.zip
fi
echo "68d0dfab0afa2bfb0c6f750638d6a8883576cbbe33f65be8ff51d74272d0eea0  dou.zip" | shasum -a 256 -c -
unzip -nq dou.zip
cd engine
if ! git apply --reverse --check ../../engine.patch 2>/dev/null; then
  git apply ../../engine.patch
fi
cargo build --locked --release --no-default-features --features exe,ogg-playback
