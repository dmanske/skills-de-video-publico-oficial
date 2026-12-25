#!/bin/bash
# Confere os programas de cada etapa de um vídeo (tecnica.md). Sem --instalar, só olha.
# Uso: bash conferir-programas.sh              (todas as etapas)
#      bash conferir-programas.sh 4            (só o que a etapa 4 usa)
#      bash conferir-programas.sh --instalar   (instala o que falta e dá; login e senha são com a pessoa)
# Cada item: etapas | nome | teste | como conseguir | o que fazer sem ele | comando que instala (opcional)
INST=""; ETAPA=""
for a in "$@"; do if [ "$a" = --instalar ]; then INST=1; else ETAPA="$a"; fi; done
[ -d /opt/homebrew/bin ] && PATH="/opt/homebrew/bin:$PATH"
export PATH="$PATH:/usr/local/bin:$HOME/.local/bin"
AQUI="$(cd "$(dirname "$0")" && pwd -P)"; PROG="$AQUI/../../programas"
SISTEMA="$(uname -s)"; FALTA=0; VISTOS=0
ver() {
  if [ -n "$ETAPA" ]; then case ",$1," in *",$ETAPA,"*) ;; *) return ;; esac; fi
  VISTOS=$((VISTOS+1))
  if eval "$3" >/dev/null 2>&1; then echo "tem    $2"; return; fi
  if [ -n "$INST" ] && [ -n "${6:-}" ]; then
    echo "instalando: $2"
    if eval "$6" && eval "$3" >/dev/null 2>&1; then echo "tem    $2 (instalado agora)"; return; fi
    echo "       não consegui instalar sozinho"
  fi
  FALTA=$((FALTA+1))
  echo "FALTA  $2 (etapa ${1//,/, })"
  echo "       como conseguir: $4"
  echo "       sem ele: $5"
}
if [ "$SISTEMA" = Darwin ]; then
  I="brew install"
  ver 1,7,8,9 "Homebrew (instala os outros)" "command -v brew" "site brew.sh" "baixar cada programa no site dele"
else
  I="sudo apt-get install -y"
fi
ver 1,2,7,8,9 "ffmpeg (corta, junta e mede)" "command -v ffmpeg && command -v ffprobe" "$I ffmpeg" "não tem substituto; instalar" "$I ffmpeg"
ver 1,8 "Whisper (transcreve com o tempo)" "command -v whisper-cli || command -v whisper" "whisper.cpp (no Mac: brew install whisper-cpp) e um modelo de voz" "vídeo sem fala nem letra não precisa" "$([ "$SISTEMA" = Darwin ] && echo 'brew install whisper-cpp')"
ver 4,5,6 "Node (roda o ensaio em 3D)" "command -v node" "site nodejs.org, ou $I node" "não tem substituto para o ensaio em 3D" "$([ "$SISTEMA" = Darwin ] && echo 'brew install node')"
ver 4,5,6 "Google Chrome (mostra e grava o ensaio)" "[ -n \"\$CHROME\" ] || ls '/Applications/Google Chrome.app' || command -v google-chrome" "site google.com/chrome" "outro navegador mostra o ensaio, mas não grava" "$([ "$SISTEMA" = Darwin ] && echo 'brew install --cask google-chrome')"
ver 4,5,6,7,9 "Pasta programas/ (ensaio, câmera, montagem)" "ls '$PROG/package.json'" "baixar o repositório inteiro, e não só a skill (LEIA-ME)" "as etapas 1 a 3 seguem"
ver 4,5,6 "Peças do ensaio em 3D" "ls '$PROG/node_modules/three/package.json'" "npm ci, na pasta programas" "as etapas 1 a 3 seguem" "(cd '$PROG' && npm ci --silent)"
ver 7,9 "Python 3" "command -v python3" "$I python3" "não tem substituto; instalar" "$I python3"
[ "$VISTOS" -gt 0 ] || { echo "Etapa sem programa próprio ou número errado: use de 1 a 9."; exit 2; }
echo
if [ "$FALTA" -gt 0 ]; then echo "Faltam $FALTA de $VISTOS."; else echo "Tudo certo: $VISTOS de $VISTOS."; fi
echo "Gerador de imagem, de vídeo e voz: os que a pessoa usa (programas-da-pessoa.md)."
