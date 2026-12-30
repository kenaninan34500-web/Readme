#!/bin/bash
# ./faire.sh EPISODE N=voix/hugo.mp3 H=voix/hajja.mp3 [J=voix/hajj.mp3] : fabrique la video finale (environ 20 min)
set -e; cd "$(dirname "$0")"; ep=$1; shift; M=$PWD; cd episodes/$ep; mkdir -p out
python3 tl.py; python3 ../../voix.py "$@"; python3 mix.py
N=$(python3 -c "import json;print(int(json.load(open('tl.json'))['T']*30))"); H=$((N/2)); rm -f out/a.mp4 out/b.mp4
node $M/render.mjs $ep r 0 $H out/a.mp4 & node $M/render.mjs $ep r $H $N out/b.mp4 & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > out/l.txt
ffmpeg -v error -y -f concat -safe 0 -i out/l.txt -i out/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 21 -maxrate 9M -bufsize 14M -pix_fmt yuv420p -af loudnorm=I=-11.8:TP=-2 -ar 44100 -c:a aac -b:a 192k -movflags +faststart -shortest out/final.mp4
echo "episodes/$ep/out/final.mp4"
