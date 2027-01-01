#!/bin/bash
# copie de moteur/faire.sh avec le rendu.js de ce dossier (gros sous-titres). bash episodes/07-tromelin/faire.sh episodes/07-tromelin Nom_du_fichier   -> videos/Nom_du_fichier.mp4
set -euo pipefail; cd "$(dirname "$0")/../.."; E=$1; N=$2; mkdir -p "$E/out" videos
n=$(node "$E/rendu.js" "$E" infos | python3 -c 'import json,sys;print(json.load(sys.stdin)["images"])'); h=$((n/2))
python3 "$E/son.py"
node "$E/rendu.js" "$E" 0 $h "$E/out/a.mp4" & p=$!; node "$E/rendu.js" "$E" $h $n "$E/out/b.mp4"; wait $p
printf 'file a.mp4\nfile b.mp4\n' > "$E/out/l.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$E/out/l.txt" -i "$E/out/mix.wav" -map 0:v -map 1:a -c:v copy -af "${SON:-loudnorm=I=-11.8:TP=-2},apad" -ar 44100 -c:a aac -b:a 192k -movflags +faststart -shortest "$E/out/$N.mp4"
got=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$E/out/$N.mp4"); [ "$got" = "$n" ] || { echo "ERREUR : $got images au lieu de $n"; exit 1; }
cp "$E/out/$N.mp4" "videos/$N.mp4"; ffmpeg -v error -y -i "$E/out/$N.mp4" -vf "fps=24/($n/30),scale=270:-1,tile=8x3" -frames:v 1 "$E/out/planche.jpg"
echo "OK videos/$N.mp4 ($n images). Regarder $E/out/planche.jpg puis lancer controle_son.py"
