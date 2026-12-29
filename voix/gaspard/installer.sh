#!/bin/bash
# Installe ZONOS3-Mini (Apache 2.0) sur processeur, environ 10 min. A lancer en arriere-plan (run_in_background), puis attendre la ligne "pret". Relancable sans tout refaire.
set -e
Z=${1:-$HOME/zonos}; mkdir -p $Z; cd $Z
[ -d s ] || git clone -q https://github.com/Zyphra/ZONOS3-Mini.git s
cd s; git checkout -q 9d9dfaae33f8b8303f22966e7b047fb976f261b2
git submodule update --init --depth 1 servers/ggml/ggml third_party/zyphra-textnorm
cd servers/ggml; mkdir -p gguf
for f in backbone-ptq.gguf zac-keep2.gguf spk-encoder.gguf steer.gguf; do [ -s gguf/$f ] || curl -sfL -o gguf/$f https://huggingface.co/Zyphra/ZONOS3-Mini/resolve/main/gguf/$f; done
[ -d $Z/v ] || python3 -m venv $Z/v; $Z/v/bin/pip install -q faster-whisper librosa soundfile
cmake -B build -DCMAKE_BUILD_TYPE=Release > /dev/null
cmake --build build -j2 --target zonos3-cli | tail -1
echo pret
