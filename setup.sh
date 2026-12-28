#!/bin/bash
# Run once on a new Ubuntu/Debian machine: installs the tools and downloads the Kokoro voice.
set -e
cd "$(dirname "$0")"
SUDO=""; [ "$(id -u)" = 0 ] || SUDO=sudo
$SUDO apt-get install -y ffmpeg libegl1 libgl1 fonts-inter
pip install -r requirements.txt
mkdir -p models build output
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s models/$f ] || { curl -fSL --retry 3 -o models/$f.part https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f && mv models/$f.part models/$f; }
done
