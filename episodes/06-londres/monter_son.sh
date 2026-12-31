#!/bin/bash
# apres faire.sh : remet le son seul sur l'image, volume regle a -12 LUFS (regle du proprietaire). bash monter_son.sh Nom
cd "$(dirname "$0")/out"; ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-11.8:TP=-2,volume=${G:-0.4}dB,alimiter=limit=0.84:level=0,apad" -ar 44100 -c:a aac -b:a 192k -movflags +faststart -shortest $1.mp4 && cp $1.mp4 ../../../videos/
