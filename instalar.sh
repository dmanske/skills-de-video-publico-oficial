#!/bin/bash
# Instala a skill video no Claude Code: liga ~/.claude/skills/video na pasta deste repositório.
# Uso, dentro da pasta baixada: bash instalar.sh
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd -P)"
ORIGEM="$AQUI/skill/video"; DESTINO="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/video"
[ -f "$ORIGEM/SKILL.md" ] || { echo "Não achei a skill em $ORIGEM. Baixe o repositório inteiro."; exit 1; }
if [ -L "$DESTINO" ] && [ "$(cd "$DESTINO" 2>/dev/null && pwd -P)" = "$ORIGEM" ]; then
  echo "A skill já está instalada."
elif [ -e "$DESTINO" ] || [ -L "$DESTINO" ]; then
  echo "Você já tem outra skill chamada \"video\" em $DESTINO."
  echo "Não mexi nela. Mude o nome ou tire essa pasta de lá e rode de novo."
  exit 1
else
  mkdir -p "$(dirname "$DESTINO")"
  ln -s "$ORIGEM" "$DESTINO"
  echo "Instalada em $DESTINO"
fi
echo; echo "O que este computador já tem:"; echo
bash "$ORIGEM/conferir-programas.sh"
echo; echo "Abra uma conversa nova no Claude Code e diga: vamos fazer um vídeo"
