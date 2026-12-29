#!/bin/bash
# ./planche.sh EPISODE NOM COLONNES t1 t2 ... : une seule image avec plusieurs instants, pour controler sans tout rendre
cd "$(dirname "$0")"; ep=$1;n=$2;c=$3;shift 3;rm -f episodes/$ep/st/${n}_*
node render.mjs $ep s $n "$@" && ffmpeg -v error -y -framerate 1 -i episodes/$ep/st/${n}_%03d.jpg -vf "scale=330:-1,tile=${c}x$(( ($#+c-1)/c ))" -frames:v 1 episodes/$ep/st/$n.jpg && echo episodes/$ep/st/$n.jpg
