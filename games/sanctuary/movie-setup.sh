#!/bin/sh
set -eu
cd "$(dirname "$0")/.local"
export PATH="$HOME/.cargo/bin:$PWD/tools/bin:$PATH"
if ! test -x tools/bin/cmake; then
  uv venv tools
  uv pip install --python tools/bin/python cmake==3.31.10
fi
if ! test -d movie; then
  mkdir movie
  git -C engine archive HEAD | tar -xf - -C movie
  (cd movie && patch -p1 < ../../engine.patch && patch -p1 < ../../movie.patch)
fi
cd movie
if ! grep -q 'Recording with NullAudio' src/framework/backend_sdl2.rs; then
  patch -p1 < ../../mute.patch
fi
cargo build --locked --release --no-default-features --features exe,ogg-playback,backend-sdl
