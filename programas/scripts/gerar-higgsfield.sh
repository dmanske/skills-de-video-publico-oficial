#!/bin/bash
# Gera uma cena pelo comando do Higgsfield. É só um exemplo de gerador: quem usa outro segue skill/video/programas-da-pessoa.md.
# Uso: bash scripts/gerar-higgsfield.sh "<pasta do pedido>" <V01> <segundos> <saldo que tem de sobrar> [proporção, ex.: 16:9]
# A pasta tem pedido.txt e Imagens/ (01-..., 02-..., na ordem do texto). Opcionais: MODELO=..., GUIA="ensaio.mp4",
# ENSAIO=<nome> FICHA="<ficha.md>" (recusa se o 3D mudou depois da ficha).
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
T=${1:?falta a pasta do pedido}; V=${2:?falta a versão}; SEG=${3:?faltam os segundos}; SOBRA=${4:?falta o saldo mínimo}; PROP=${5:-16:9}
SAIDA="$T/$V.mp4"; JOB="$T/$V - job.json"
{ [ -e "$SAIDA" ] || [ -e "$JOB" ]; } && { echo "já existe: $V"; exit 1; }
python3 "$AQUI/../../skill/video/conferir-pedido.py" "$T/pedido.txt" "$T/Imagens"
[ -z "${ENSAIO:-}" ] || node "$AQUI/carimbo.mjs" "$ENSAIO" "${FICHA:?falta FICHA}"
saldo() { higgsfield account status | grep -oE '[0-9.]+ credits' | cut -d. -f1 | cut -d' ' -f1; }
S0=$(saldo); [ -n "$S0" ] || { echo "não li o saldo: higgsfield auth login"; exit 1; }
[ $((S0 - SEG)) -ge "$SOBRA" ] || { echo "passaria do combinado: saldo $S0"; exit 1; }
A=(); for i in "$T"/Imagens/*; do A+=(--image-references "$i"); done
[ -z "${GUIA:-}" ] || A+=(--video-references "$GUIA")
cp "$T/pedido.txt" "$T/$V - pedido usado.txt"
higgsfield generate create "${MODELO:-muse_video_2_0}" --prompt "$(cat "$T/pedido.txt")" --duration "$SEG" --aspect_ratio "$PROP" "${A[@]}" --wait --wait-timeout 9m --json > "$JOB" || { echo "não gerou: $V"; [ -s "$JOB" ] || rm -f "$JOB"; exit 1; }
curl -sfL "$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))[0]["result_url"])' "$JOB")" -o "$SAIDA"
echo "pronto: $SAIDA | saldo: $S0 → $(saldo)"
