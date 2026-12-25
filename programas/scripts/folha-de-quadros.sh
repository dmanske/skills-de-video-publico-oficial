#!/bin/bash
# Folha com 8 quadros por segundo de um vídeo, do começo ao fim: é assim que se confere cena de IA.
# Uso: bash scripts/folha-de-quadros.sh "<video.mp4>" "<folha.jpg>" [quadros por segundo]
set -euo pipefail
[ $# -ge 2 ] || { echo 'uso: folha-de-quadros.sh "<video.mp4>" "<folha.jpg>" [quadros por segundo]'; exit 1; }
[ -e "$2" ] && { echo "já existe: $2"; exit 1; }
Q=${3:-8}
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
N=$(awk -v d="$D" -v q="$Q" 'BEGIN{n=int(d*q+0.999); l=int((n+7)/8); print (l<1?1:l)}')
ffmpeg -v error -n -i "$1" -vf "fps=$Q,scale=300:-2,tile=8x$N" -frames:v 1 -q:v 4 "$2"
echo "folha: $2 (cada linha tem $(awk -v q="$Q" 'BEGIN{printf "%.2f",8/q}') s)"
