#!/bin/zsh
# Uso: finalizar.sh <render.mp4> <saida.mp4>
# Deixa o volume em -14 LUFS (pico -1,5) sem mexer na imagem; depois mede e transcreve, para conferir antes de entregar.
I="$1"; O="$2"; S="${TMPDIR:-/tmp}"
[ -f "$I" ] && [ -n "$O" ] || { echo "uso: finalizar.sh <render.mp4> <saida.mp4>"; exit 1; }
J=$(ffmpeg -nostats -i "$I" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
mi=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y -i "$I" -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:${mi}:linear=true" -ar 48000 -c:a aac -b:a 192k "$O"
echo "== $(basename "$O")  $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O") s"
ffmpeg -nostats -i "$O" -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E " I:| Peak:"
ffmpeg -v error -y -i "$O" -ar 16000 -ac 1 "$S/fin_x.wav"
whisper-cli -m ~/.cache/whisper/ggml-small.bin -l pt -f "$S/fin_x.wav" 2>/dev/null | grep -v '^$' | sed 's/^\[.*\]  *//' | tr '\n' ' '; echo
