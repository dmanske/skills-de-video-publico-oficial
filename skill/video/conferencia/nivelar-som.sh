#!/bin/bash
# Deixa o volume em -14 LUFS (pico -1,5 dB) sem recodificar a imagem, em duas passadas. Não grava por cima.
# Uso: bash nivelar-som.sh <video.mp4> <novo.mp4>
set -euo pipefail
I="${1:-}"; O="${2:-}"
[ -f "$I" ] && [ -n "$O" ] || { echo "uso: bash nivelar-som.sh <video.mp4> <novo.mp4>"; exit 2; }
[ ! -e "$O" ] || { echo "Já existe: $O. Dê outro número de versão."; exit 2; }
J=$(ffmpeg -nostdin -nostats -i "$I" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
M=$(printf '%s' "$J" | python3 -c 'import json,sys;d=json.load(sys.stdin);print("measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}".format(**d))')
ffmpeg -nostdin -v error -n -i "$I" -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:${M}:linear=true" -ar 48000 -c:a aac -b:a 192k "$O"
echo "gravado $O"
ffmpeg -nostdin -nostats -i "$O" -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E " I:| Peak:"
