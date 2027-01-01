#!/bin/bash
# bash essayer.sh [dossier] [larmes|visages] : verifie TOUTE la chaine en une commande (avatars, rendu de 5 s, son, montage, planche). Environ 2 min. Regarder planche.jpg.
set -e
M=$(cd "$(dirname "$0")";pwd);O=${1:-/tmp/essai};E=${2:-larmes};mkdir -p $O;cd $M;[ -d node_modules ]||npm i --no-audit --no-fund >/dev/null
grep -qx Male_Adult_16 avatars.txt||echo Male_Adult_16>>avatars.txt;for a in m_gestic_talk_sad_01 f_gestic_talk_sad_01;do grep -qx $a animations.txt||echo $a>>animations.txt;done
bash recuperer.sh ${RB:-$HOME/rb} >/dev/null
rm -rf $O/image.mp4.img;s=$(date +%s);node rendu.mjs essais/$E $O/image.mp4|grep -v page;r=$(($(date +%s)-s));echo "rendu 150 images : $r s, soit $((r*6)) s pour 30 s et $((r*13)) s pour 65 s"
bash monter.sh essais/$E $M/../../voix/gaspard $O/image.mp4 $O/essai.mp4
ffmpeg -v error -y -i $O/essai.mp4 -vf "fps=2.4,scale=300:-1,tile=6x2" -frames:v 1 $O/planche.jpg;echo "a regarder : $O/planche.jpg"
