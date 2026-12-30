#!/bin/bash
# bash monter.sh episode dossier_voix image.mp4 sortie.mp4 : mixe et assemble
set -e
E=$1;V=$2;I=$3;O=$4;P=${PY:-python3};$P $E/mix.py $V $O.wav
ffmpeg -v error -y -i $I -i $O.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $O; rm $O.wav
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact $O
ffmpeg -hide_banner -i $O -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (Int|True)"
