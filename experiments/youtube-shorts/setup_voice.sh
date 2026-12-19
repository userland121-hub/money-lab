#!/bin/bash
# One-time setup for rendering Shorts: Python venv with the Kokoro voice (Apache-2.0) + model files.
# Run from experiments/youtube-shorts/. Creates .venv/ and model/ (both git-ignored).
set -e
cd "$(dirname "$0")"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install -q kokoro-onnx==0.4.9 soundfile pillow numpy
mkdir -p model
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "model/$f" ] || curl -fsSL -o "model/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
command -v ffmpeg >/dev/null || { echo "ffmpeg missing: apt-get install -y ffmpeg"; exit 1; }
echo "ready: run scripts with .venv/bin/python <script>.py"
