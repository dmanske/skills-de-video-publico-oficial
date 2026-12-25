#!/bin/bash
# Instala o VoiceStudio no Mac: baixa a última versão oficial, confere o SHA-256 publicado e põe em Aplicativos.
# Já existe: não mexe. Uso: bash instalar-voicestudio.sh [pasta de destino]
set -euo pipefail
DESTINO="${1:-/Applications}"
[ "$(uname -s)" = Darwin ] || { echo "Baixe em https://github.com/debpalash/VoiceStudio/releases/latest"; exit 1; }
[ -d "$DESTINO/VoiceStudio.app" ] && { echo "O VoiceStudio já está em $DESTINO."; exit 0; }
case "$(uname -m)" in arm64) TIPO=mac-arm64 ;; *) TIPO=mac-x64 ;; esac
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
LISTA="$(curl -fsSL https://api.github.com/repos/debpalash/VoiceStudio/releases/latest | grep -o 'https://github.com/debpalash/VoiceStudio/releases/download/[^"]*')"
ZIP="$(printf '%s\n' "$LISTA" | grep -E -- "-$TIPO\.zip$" | head -1)"; SOMAS="$(printf '%s\n' "$LISTA" | grep 'SHA256SUMS.txt$' | head -1)"
[ -n "$ZIP" ] && [ -n "$SOMAS" ] || { echo "Não achei o arquivo certo na página oficial."; exit 1; }
curl -fsSL -o "$T/somas.txt" "$SOMAS"; curl -fL --progress-bar -o "$T/vs.zip" "$ZIP"
ESPERADO="$(awk -v n="$(basename "$ZIP")" '{f=$2; sub(/^\*/,"",f); if (f==n) print $1}' "$T/somas.txt")"
[ -n "$ESPERADO" ] && [ "$ESPERADO" = "$(shasum -a 256 "$T/vs.zip" | cut -d' ' -f1)" ] || { echo "O arquivo não bateu com o oficial. Não instalei."; exit 1; }
ditto -x -k "$T/vs.zip" "$T/app"; APP="$(find "$T/app" -maxdepth 2 -name VoiceStudio.app | head -1)"
[ -n "$APP" ] || { echo "O pacote veio sem o aplicativo."; exit 1; }
ditto "$APP" "$DESTINO/VoiceStudio.app"; echo "VoiceStudio em $DESTINO. Abra uma vez para ele baixar as vozes."
