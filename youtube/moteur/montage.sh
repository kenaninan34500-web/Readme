#!/bin/bash
# son + images + montage + controle -> video.mp4, sous-titres.srt, chapitres.txt
set -eo pipefail; D=$(cd "$(dirname "$0")"; pwd); PY=~/yt/v/bin/python; export PYTHONPATH="$D"; cd "$1"
$PY "$D/son.py" | tee chapitres.txt; rm -f part*.mp4
N=$(nproc); for k in $(seq 0 $((N-1))); do $PY "$D/rendu.py" $k $N & done; wait
: > l.txt; for k in $(seq 0 $((N-1))); do test -f part$k.mp4; echo "file part$k.mp4" >> l.txt; done
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart video.mp4
$PY "$D/controle.py"
