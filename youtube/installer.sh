#!/bin/bash
# Installation complete dans ~/yt (5 a 10 min). Peut etre relancee sans risque.
D=$(cd "$(dirname "$0")"; pwd); mkdir -p ~/yt/geo ~/.fonts; cp "$D"/moteur/polices/*.ttf ~/.fonts/; fc-cache -f
[ -f ~/yt/geo/package/countries-50m.json ] || (cd ~/yt/geo && npm pack world-atlas@2 >/dev/null 2>&1 && tar xzf world-atlas*.tgz)
[ -d ~/yt/v ] || python3 -m venv ~/yt/v; . ~/yt/v/bin/activate
python -c "import torch" 2>/dev/null || pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu
python -c "import qwen_tts,cairo,faster_whisper,num2words,librosa,scipy" 2>/dev/null || pip install -q qwen-tts soundfile librosa scipy num2words faster-whisper pycairo pillow
python -c "import qwen_tts,cairo,faster_whisper,num2words,librosa,scipy,torch" 2>/dev/null && [ -f ~/yt/geo/package/countries-50m.json ] && [ "$(fc-match PfBlack family)" = PfBlack ] && which ffmpeg >/dev/null && echo "INSTALLATION OK" || echo "INSTALLATION INCOMPLETE"
