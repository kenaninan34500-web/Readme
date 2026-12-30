#!/bin/bash
# bash punch.sh dossier SUFFIXE_SOURCE SUFFIXE_SORTIE : debit +8 %, graves pleins, presence, compression serree
for f in $1/*_$2.wav; do ffmpeg -v error -y -i "$f" -af "highpass=f=70,atempo=1.08,equalizer=f=140:t=q:w=0.9:g=3.5,equalizer=f=350:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=4.5,equalizer=f=8000:t=q:w=1:g=2,acompressor=threshold=-24dB:ratio=4:attack=4:release=70:makeup=3,alimiter=limit=0.9:level=0" "${f%_$2.wav}_$3.wav"; done
