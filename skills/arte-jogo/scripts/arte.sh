#!/bin/zsh
# Apoio da skill arte-jogo (Neto Tours). Uso:
#   arte.sh gerar    <mestra.png> <4:5|9:16> <saida.png> <prompt.txt> [foto-extra ...]
#   arte.sh conferir <imagem.png> <pasta-das-faixas>
#   arte.sh entregar <imagem.png> <saida.png> <feed|story>
set -e
cmd="${1:-}"; [[ $# -gt 0 ]] && shift

case "$cmd" in
  gerar)
    mestra="$1"; ar="$2"; saida="$3"; prompt="$4"; shift 4
    extras=(); for f in "$@"; do extras+=(--image "$f"); done
    registro="${saida%.png}.json"
    higgsfield generate create gpt_image_2_6 --prompt "$(cat "$prompt")" --image "$mestra" "${extras[@]}" \
      --aspect_ratio "$ar" --resolution 2k --quality high --wait --json > "$registro" 2>&1
    url=$(grep -oE 'https://d8j0ntlcm91z4[^"]+[0-9a-f]\.png' "$registro" | head -1)
    if [[ -z "$url" ]]; then echo "ERRO: sem imagem no resultado ($registro)"; tail -5 "$registro"; exit 1; fi
    curl -s -o "$saida" "$url"
    echo "ok $saida $(sips -g pixelWidth -g pixelHeight "$saida" | awk '/pixel/{printf $2" "}')"
    ;;
  conferir)
    img="$1"; pasta="$2"; mkdir -p "$pasta"
    h=$(sips -g pixelHeight "$img" | awk '/pixelHeight/{print $2}')
    w=$(sips -g pixelWidth "$img" | awk '/pixelWidth/{print $2}')
    faixa=$(( h / 4 ))
    for i in 0 1 2 3 4; do
      y=$(( i * (h - faixa) / 4 ))
      ffmpeg -loglevel error -y -i "$img" -vf "crop=$w:$faixa:0:$y,scale=1400:-1" "$pasta/faixa-$((i+1)).jpg"
    done
    ls "$pasta"/faixa-*.jpg
    ;;
  entregar)
    img="$1"; saida="$2"; tipo="$3"
    [[ "$tipo" == story ]] && altura=1920 || altura=1350
    mkdir -p "$(dirname "$saida")"
    cp "$img" "$saida"
    sips -z $altura 1080 "$saida" >/dev/null
    echo "ok $saida (1080x$altura)"
    ;;
  *)
    sed -n 2,5p "$0"; exit 1;;
esac
