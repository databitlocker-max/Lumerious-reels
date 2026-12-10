#!/bin/bash
# One-time setup per session for the locked Lumerious voice (Bella, Kokoro-82M, Apache-2.0).
set -e
pip install --break-system-packages -q kokoro-onnx soundfile huggingface_hub
D=~/.cache/lumerious/kokoro; mkdir -p $D
REPO=$(cd "$(dirname "$0")/.." && pwd)
[ -f $D/onnx/model.onnx ] || python3 -c "from huggingface_hub import hf_hub_download as h; h('onnx-community/Kokoro-82M-v1.0-ONNX','onnx/model.onnx',local_dir='$D')"
python3 -c "import numpy as np; np.savez('$D/voices.npz', af_bella=np.fromfile('$REPO/brand/voice/af_bella.bin',dtype=np.float32).reshape(510,1,256))"
echo "voice ready: $D"
