#!/bin/bash
# One-time setup in a fresh session: python deps, Kokoro TTS models (+ duration output), fonts check.
set -e
P=$(cd "$(dirname "$0")" && pwd)
pip install --break-system-packages -q kokoro-onnx==0.6.1 onnx cairocffi soundfile scipy pillow numpy
mkdir -p "$(readlink -f "$P/models")"
cd "$P/models"
[ -s kokoro-v1.0.onnx ] || curl -sSL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -s voices-v1.0.bin ] || curl -sSL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
[ -s kokoro-timed.onnx ] || python3 "$P/patch_model.py" kokoro-v1.0.onnx kokoro-timed.onnx
fc-list | grep -qi "Archivo Black" || echo "WARNING: font Archivo Black missing (install from github.com/google/fonts ofl/archivoblack)"
fc-list | grep -qi "Poppins" || echo "WARNING: font Poppins missing (install from github.com/google/fonts ofl/poppins)"
which ffmpeg >/dev/null || echo "WARNING: ffmpeg missing"
python3 -c "from kokoro_onnx import Kokoro; k=Kokoro('$P/models/kokoro-timed.onnx','$P/models/voices-v1.0.bin'); print('kokoro ok, timings:', k.has_timings)"
