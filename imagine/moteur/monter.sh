#!/bin/bash
# bash monter.sh episode dossier_voix image.mp4 sortie.mp4 : mixe et assemble. Volume final -12 LUFS, crete vraie sous -0,5 dB (limiteur a 192 kHz, mesure sur le fichier fini).
set -e
E=$1;V=$2;I=$3;O=$4;P=${PY:-python3};$P $E/mix.py $V $O.wav
mes(){ ffmpeg -hide_banner -i "$1" -af loudnorm=print_format=json -f null - 2>&1 | grep -oP "\"input_$2\" : \"\K[^\"]+"; }
G=0;L=-2.6
for k in 1 2 3 4 5; do
ffmpeg -v error -y -i $I -i $O.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=${L}dB:attack=2:release=60:level=false,aresample=44100" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $O
i=$(mes $O i);t=$(mes $O tp);echo "essai $k : $i LUFS, crete $t dB"
r=$(python3 -c "
i,t,G,L=$i,$t,$G,$L
ok=abs(i+12)<.25 and t<-.6
print(int(ok),round(G+(-12-i),2),round(L-(t+.9),2) if t>=-.6 else L)");set -- $r;[ $1 = 1 ]&&break;G=$2;L=$3;done
rm $O.wav;ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact $O
