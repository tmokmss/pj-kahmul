#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p .work/home
cd .work
revision=511bf179e9c1b72c5155106e21ac26e0a95633e5
if [ ! -d source/.git ]; then
    git clone --no-checkout https://bitbucket.org/JohnGabrielUK/only.git source
fi
git -C "$PWD/source" checkout --detach "$revision"
if [ ! -f engine.zip ]; then
    curl -fsSL https://github.com/godotengine/godot/releases/download/3.6.1-stable/Godot_v3.6.1-stable_osx.universal.zip -o engine.zip.tmp
    mv engine.zip.tmp engine.zip
fi
echo '5f3744623f92205ae2cdd1df123bbfbb4dae864837ddfc2d04df7a3167b503fa  engine.zip' | shasum -a 256 -c -
unzip -qo engine.zip
mkdir -p clean measured
git -C "$PWD/source" archive "$revision" > source.tar
tar -xf source.tar -C clean
HOME="$PWD/home" Godot.app/Contents/MacOS/Godot --no-window --audio-driver Dummy --path clean --editor --quit
tar -xf source.tar -C clean
diff -qr -x .git -x .import source clean
cp -R clean/ measured/
cp ../Replay.gd measured/
sed -i '' '/^\[autoload\]$/a\
Replay="*res://Replay.gd"
' measured/project.godot
