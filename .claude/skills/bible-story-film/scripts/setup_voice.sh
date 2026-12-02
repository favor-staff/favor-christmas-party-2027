#!/usr/bin/env bash
# One-time setup for the free Kokoro voice (runs locally; nothing is sent anywhere).
# usage: bash setup_voice.sh <tts-dir>     e.g. bash setup_voice.sh ~/.cache/kokoro
# Downloads ~350 MB of model files from GitHub and installs kokoro-onnx in a venv.
set -euo pipefail
D="${1:?give a folder for the voice model, e.g. ~/.cache/kokoro}"
mkdir -p "$D/models"
cd "$D/models"
base=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s kokoro-v1.0.onnx ] || curl -sSLf -O "$base/kokoro-v1.0.onnx"
[ -s voices-v1.0.bin ]  || curl -sSLf -O "$base/voices-v1.0.bin"
[ -x "$D/venv/bin/python" ] || python3 -m venv "$D/venv"
"$D/venv/bin/pip" -q install kokoro-onnx soundfile
"$D/venv/bin/python" -c "import kokoro_onnx; print('kokoro ready in $D')"
