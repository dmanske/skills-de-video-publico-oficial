#!/bin/bash
# Guarda a chave da ElevenLabs num arquivo só seu, sem mostrar a chave na tela.
# Uso: bash kit/guardar-chave-elevenlabs.sh
PASTA="$HOME/.config/videos"
ARQ="$PASTA/elevenlabs.env"
mkdir -p "$PASTA"
chmod 700 "$PASTA" 2>/dev/null || true

echo "Cole a chave da ElevenLabs e aperte Enter."
echo "As letras não aparecem na tela. É normal."
printf 'Chave: '
IFS= read -r -s CHAVE
echo

# Tira espaços e aspas que vêm junto quando se copia.
CHAVE="$(printf '%s' "$CHAVE" | tr -d '[:space:]"'"'")"
if [ -z "$CHAVE" ]; then
  echo "Nada foi colado. Rode de novo."
  exit 1
fi

umask 077
printf 'ELEVENLABS_API_KEY=%s\n' "$CHAVE" > "$ARQ"
chmod 600 "$ARQ"
unset CHAVE
echo "Pronto. A chave ficou guardada em $ARQ"
echo "Ela não aparece em nenhum outro lugar."
