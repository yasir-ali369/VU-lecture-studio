#!/usr/bin/env bash
# Same install as the Infinite Uplift studio (CPU torch + Parler-TTS). Used by every workflow.
set -e
pip install -q -r requirements.txt
pip install -q "torch==2.6.0" "torchaudio==2.6.0" --index-url https://download.pytorch.org/whl/cpu
pip install -q git+https://github.com/huggingface/parler-tts.git soundfile
pip install -q -U "protobuf>=5.28"
pip install -q --force-reinstall --no-deps "torch==2.6.0" "torchaudio==2.6.0" --index-url https://download.pytorch.org/whl/cpu
