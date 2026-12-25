#!/bin/bash
# Confere os programas de cada etapa de um vídeo (tecnica.md). Sem --instalar, só olha.
# Uso: bash conferir-programas.sh              (todas as etapas)
#      bash conferir-programas.sh 4            (só o que a etapa 4 usa)
#      bash conferir-programas.sh --instalar   (instala a base que falta; login e senha são com a pessoa)
#      bash conferir-programas.sh --tudo       (a base e os complementos: editonny, HyperFrames, Higgsfield, VoiceStudio)
# Cada item: etapas | nome | teste | como conseguir | o que fazer sem ele | comando que instala (opcional)
INST=""; TUDO=""; ETAPA=""
for a in "$@"; do case "$a" in --instalar) INST=1 ;; --tudo) INST=1; TUDO=1 ;; *) ETAPA="$a" ;; esac; done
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
ver 4,9 "git (baixa a skill e os complementos)" "command -v git" "$I git" "baixar o ZIP na página do GitHub" "$I git"
ver 1,2,7,8,9 "ffmpeg (corta, junta e mede)" "command -v ffmpeg && command -v ffprobe" "$I ffmpeg" "não tem substituto; instalar" "$I ffmpeg"
ver 1,8 "Whisper (transcreve com o tempo)" "command -v whisper-cli || command -v whisper" "whisper.cpp (no Mac: brew install whisper-cpp) e um modelo de voz" "vídeo sem fala nem letra não precisa" "$([ "$SISTEMA" = Darwin ] && echo 'brew install whisper-cpp')"
ver 1,8 "Modelo de voz do Whisper (488 MB)" "ls \"$HOME\"/.cache/whisper/ggml-*.bin || [ -f \"${WHISPER_MODELO:-}\" ] || command -v whisper" "huggingface.co/ggerganov/whisper.cpp, arquivo ggml-small.bin, em ~/.cache/whisper/" "sem ele o Whisper não transcreve" 'mkdir -p "$HOME/.cache/whisper" && curl -fL --progress-bar -o "$HOME/.cache/whisper/ggml-small.bin.parte" https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-small.bin && mv "$HOME/.cache/whisper/ggml-small.bin.parte" "$HOME/.cache/whisper/ggml-small.bin"'
ver 4,5,6,9 "Node 22 ou mais novo (ensaio em 3D, carrossel e animação)" "[ \"\$(node -v | tr -dc 0-9. | cut -d. -f1)\" -ge 22 ]" "site nodejs.org, ou $I node" "não tem substituto para o ensaio em 3D" "$([ "$SISTEMA" = Darwin ] && echo 'brew install node')"
ver 4,5,6 "Google Chrome (mostra e grava o ensaio)" "[ -n \"\$CHROME\" ] || ls '/Applications/Google Chrome.app' || command -v google-chrome" "site google.com/chrome" "outro navegador mostra o ensaio, mas não grava" "$([ "$SISTEMA" = Darwin ] && echo 'brew install --cask google-chrome')"
ver 4,5,6,7,9 "Pasta programas/ (ensaio, câmera, montagem)" "ls '$PROG/package.json'" "baixar o repositório inteiro, e não só a skill (LEIA-ME)" "as etapas 1 a 3 seguem"
ver 4,5,6 "Peças do ensaio em 3D" "ls '$PROG/node_modules/three/package.json'" "npm ci, na pasta programas" "as etapas 1 a 3 seguem" "(cd '$PROG' && npm ci --silent)"
ver 7,9 "Python 3" "command -v python3" "$I python3" "não tem substituto; instalar" "$I python3"

# ---- Complementos: a skill funciona sem eles. Só instala com --tudo.
FB=$FALTA; VB=$VISTOS; IB=$INST; INST=$TUDO; FALTA=0; VISTOS=0; echo; echo "Complementos (opcionais):"
ver 8,9 "uv (roda programas em Python; a editonny usa)" "command -v uv" "docs.astral.sh/uv" "só faz falta com a editonny" "$([ "$SISTEMA" = Darwin ] && echo 'brew install uv')"
ver 8,9 "editonny (corta e legenda gravação)" "ls \"$HOME/.claude/skills/editonny/SKILL.md\"" "github.com/soumatheusgomes/editonny" "usar a receita editar gravação" 'T="$(mktemp -d)" && git clone -q --depth 1 https://github.com/soumatheusgomes/editonny.git "$T/e" && (cd "$T/e" && python3 install.py --target claude)'
ver 9 "Skills do HyperFrames (animação em HTML)" "ls \"$HOME/.claude/skills/hyperframes/SKILL.md\"" "npx skills add heygen-com/hyperframes" "a receita de animação ensina o básico" "npx --yes skills add heygen-com/hyperframes -g -y -a claude-code -s '*'"
ver 7 "Higgsfield (imagem e vídeo de IA)" "command -v higgsfield" "github.com/higgsfield-ai/cli" "usar outro gerador" "curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh"
ver 7 "Skills da Higgsfield" "ls -d \"$HOME/.claude/skills/higgsfield-generate\"" "npx skills add higgsfield-ai/skills" "gerar pelo site" "npx --yes skills add higgsfield-ai/skills -g -y -a claude-code -s '*'"
ver 8 "VoiceStudio (voz no próprio computador)" "ls -d /Applications/VoiceStudio.app || command -v voicestudio" "github.com/debpalash/VoiceStudio, página Releases" "ElevenLabs, ou gravar a voz no celular" "$([ "$SISTEMA" = Darwin ] && echo "bash '$AQUI/instalar-voicestudio.sh'")"
FX=$FALTA; VX=$VISTOS; FALTA=$FB; VISTOS=$((VB+VX))
[ "$VISTOS" -gt 0 ] || { echo "Etapa sem programa próprio ou número errado: use de 1 a 9."; exit 2; }
echo
if [ "$FALTA" -gt 0 ]; then echo "Base: faltam $FALTA de $VB. Para instalar: bash conferir-programas.sh --instalar"; else echo "Base: tudo certo, $VB de $VB."; fi
if [ "$FX" -gt 0 ]; then echo "Complementos: faltam $FX de $VX. Para instalar tudo: bash conferir-programas.sh --tudo"; else echo "Complementos: tudo certo, $VX de $VX."; fi
echo "Gerador de imagem, de vídeo e voz: os que a pessoa usa (programas-da-pessoa.md)."
