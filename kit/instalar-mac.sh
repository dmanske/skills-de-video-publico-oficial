#!/bin/bash
# Instalador do kit de vídeos com IA para Mac.
# Pode ser rodado de novo quantas vezes quiser: só instala o que falta e atualiza o resto.
# Uso: bash kit/instalar-mac.sh   (a partir da pasta do repositório skills-de-video-publico-oficial)

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLAUDE_DIR="$HOME/.claude"
SKILLS_DIR="$CLAUDE_DIR/skills"
FONTES="$HOME/.local/share/videos-kit"
OK_LISTA=()
ERRO_LISTA=()

titulo() { printf '\n== %s ==\n' "$1"; }
tem() { command -v "$1" >/dev/null 2>&1; }
ok() { OK_LISTA+=("$1"); }
erro() { ERRO_LISTA+=("$1|$2"); }

if [ "$(uname -s)" != "Darwin" ]; then
  echo "Este instalador é só para Mac. No Windows, siga o arquivo INSTALAR-WINDOWS.md."
  exit 1
fi

echo "Instalador do kit de vídeos com IA (Mac)."
echo "Isso pode demorar alguns minutos. Pode deixar rodando."
echo "Em alguns momentos o Mac vai pedir a senha dele (a senha que você usa para ligar o computador)."
echo "Quando você digitar, as letras não aparecem na tela. É normal. Digite e aperte Enter."

# ---------------------------------------------------------------- Homebrew
titulo "1/8 Homebrew (o instalador de programas do Mac)"
if [ -x /opt/homebrew/bin/brew ]; then eval "$(/opt/homebrew/bin/brew shellenv)"; fi
if [ -x /usr/local/bin/brew ]; then eval "$(/usr/local/bin/brew shellenv)"; fi
if ! tem brew; then
  echo "Instalando o Homebrew (instalador oficial, de brew.sh)..."
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  if [ -x /opt/homebrew/bin/brew ]; then eval "$(/opt/homebrew/bin/brew shellenv)"; fi
  if [ -x /usr/local/bin/brew ]; then eval "$(/usr/local/bin/brew shellenv)"; fi
fi
if tem brew; then
  # Deixa o brew disponível nas próximas vezes que o Terminal abrir.
  LINHA_BREW="eval \"\$($(command -v brew) shellenv)\""
  if ! grep -qsF "brew shellenv" "$HOME/.zprofile"; then
    printf '\n%s\n' "$LINHA_BREW" >> "$HOME/.zprofile"
  fi
  ok "Homebrew"
else
  erro "Homebrew" "Não instalou. Instale pelo site https://brew.sh (copie o comando que está lá), depois rode este instalador de novo."
  echo "Sem o Homebrew não dá para continuar."
  titulo "Resumo"
  for e in "${ERRO_LISTA[@]}"; do echo "❌ ${e%%|*}: ${e#*|}"; done
  exit 1
fi

# ---------------------------------------------------------------- programas básicos
titulo "2/8 Programas básicos (git, node, ffmpeg, uv, gh, python)"
instalar_brew() { # $1 = comando, $2 = fórmula do brew
  if tem "$1"; then
    echo "já tem: $1"
  else
    echo "instalando: $2"
    brew install "$2" || echo "aviso: não consegui instalar $2"
  fi
}
instalar_brew git git
instalar_brew ffmpeg ffmpeg
instalar_brew uv uv
instalar_brew gh gh
instalar_brew python3 python

versao_node() { node -v 2>/dev/null | sed 's/^v//' | cut -d. -f1; }
if ! tem node || [ "$(versao_node)" -lt 22 ] 2>/dev/null; then
  echo "instalando: node (precisa ser versão 22 ou mais nova)"
  brew install node || echo "aviso: não consegui instalar o node"
  brew upgrade node >/dev/null 2>&1 || true
else
  echo "já tem: node $(node -v)"
fi
hash -r

# ---------------------------------------------------------------- Claude Code
titulo "3/8 Claude Code"
if tem claude; then
  echo "já tem: claude $(claude --version 2>/dev/null | head -1)"
elif tem npm; then
  echo "instalando o Claude Code pelo npm (pacote oficial da Anthropic)..."
  npm install -g @anthropic-ai/claude-code || echo "aviso: o npm não conseguiu instalar o Claude Code"
  hash -r
  echo "(Se mudar o jeito oficial de instalar, veja em https://docs.claude.com/en/docs/claude-code/setup)"
fi

# ---------------------------------------------------------------- Higgsfield CLI
titulo "4/8 Higgsfield (programa de linha de comando)"
if tem higgsfield; then
  echo "já tem: higgsfield"
else
  echo "instalando o Higgsfield (instalador oficial do repositório higgsfield-ai/cli)..."
  curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh || echo "aviso: o instalador da Higgsfield falhou"
  hash -r
fi

# ---------------------------------------------------------------- editonny
titulo "5/8 Skill editonny (editar vídeo, transcrever, legendar)"
mkdir -p "$FONTES"
if tem git; then
  if [ -d "$FONTES/editonny/.git" ]; then
    git -C "$FONTES/editonny" pull --ff-only || echo "aviso: não consegui atualizar a editonny (segue com a que já está aí)"
  else
    git clone https://github.com/soumatheusgomes/editonny "$FONTES/editonny" || echo "aviso: não consegui baixar a editonny"
  fi
  if [ -f "$FONTES/editonny/install.py" ] && tem python3; then
    (cd "$FONTES/editonny" && python3 install.py --target both) || echo "aviso: o instalador da editonny falhou"
  fi
fi

# ---------------------------------------------------------------- skills de terceiros
titulo "6/8 Ferramentas de terceiros (HyperFrames, Higgsfield e VoiceStudio)"
if tem npx; then
  npx --yes skills add heygen-com/hyperframes -g -y -a claude-code -s '*' || echo "aviso: não consegui instalar as skills do HyperFrames"
  npx --yes skills add higgsfield-ai/skills -g -y -a claude-code -s '*' || echo "aviso: não consegui instalar as skills da Higgsfield"
else
  echo "aviso: o npx não existe; pulei as skills de terceiros"
fi

# VoiceStudio: vozes no próprio Mac, de graça (a voz "Portuguese Explainer" dos Reels sem personagem).
# É o app de código aberto github.com/debpalash/VoiceStudio; conhecemos pelo Reels "9 assinaturas que têm versão grátis
# no GitHub" do @danielolli.web. Baixa a versão certa para o processador, confere o SHA256 e só instala se não existir.
if [ -d "/Applications/VoiceStudio.app" ]; then
  echo "VoiceStudio: já está em Aplicativos"
else
  case "$(uname -m)" in arm64) VS_ARQ="mac-arm64" ;; *) VS_ARQ="mac-x64" ;; esac
  VS_TMP="$(mktemp -d)"
  VS_URL="$(curl -fsSL https://api.github.com/repos/debpalash/VoiceStudio/releases/latest | grep -o "https://[^\"]*-${VS_ARQ}\.zip" | head -1)"
  VS_SOMAS="$(curl -fsSL https://api.github.com/repos/debpalash/VoiceStudio/releases/latest | grep -o 'https://[^"]*SHA256SUMS.txt' | head -1)"
  if [ -n "$VS_URL" ] && curl -fsSL -o "$VS_TMP/vs.zip" "$VS_URL" && curl -fsSL -o "$VS_TMP/somas.txt" "$VS_SOMAS"; then
    VS_ESPERADO="$(grep "$(basename "$VS_URL")\$" "$VS_TMP/somas.txt" | awk '{print $1}')"
    VS_TEM="$(shasum -a 256 "$VS_TMP/vs.zip" | awk '{print $1}')"
    if [ -n "$VS_ESPERADO" ] && [ "$VS_ESPERADO" = "$VS_TEM" ]; then
      (cd "$VS_TMP" && unzip -q vs.zip && cp -R VoiceStudio.app /Applications/) && echo "VoiceStudio instalado em Aplicativos (abra uma vez para ele baixar a voz)"
    else
      echo "aviso: o VoiceStudio baixado não bateu com o SHA256 oficial; não instalei"
    fi
  else
    echo "aviso: não consegui baixar o VoiceStudio (instale à mão: github.com/debpalash/VoiceStudio, página Releases)"
  fi
  rm -rf "$VS_TMP"
fi

# ---------------------------------------------------------------- skills do kit e regras
titulo "7/8 Skills do kit, regras de vídeo e pastas"
mkdir -p "$SKILLS_DIR"
if [ -d "$KIT/skills" ]; then
  for d in "$KIT"/skills/*/; do
    nome="$(basename "$d")"
    if [ -L "$SKILLS_DIR/$nome" ]; then
      echo "aviso: $SKILLS_DIR/$nome é um atalho; não mexi nele"
    else
      mkdir -p "$SKILLS_DIR/$nome"
      cp -R "$d". "$SKILLS_DIR/$nome/"
      echo "copiada: $nome"
    fi
  done
fi

# Regras de vídeo: sempre atualiza o arquivo regras-video.md; o CLAUDE.md dela só ganha uma linha que importa esse arquivo.
if [ -f "$KIT/CLAUDE-video.md" ]; then
  cp "$KIT/CLAUDE-video.md" "$CLAUDE_DIR/regras-video.md"
  LINHA_IMPORT='@~/.claude/regras-video.md'
  if [ ! -f "$CLAUDE_DIR/CLAUDE.md" ]; then
    printf '# Regras de vídeo (kit)\n%s\n' "$LINHA_IMPORT" > "$CLAUDE_DIR/CLAUDE.md"
    echo "criado: $CLAUDE_DIR/CLAUDE.md (com as regras de vídeo)"
  elif ! grep -qsF "regras-video.md" "$CLAUDE_DIR/CLAUDE.md"; then
    printf '\n%s\n' "$LINHA_IMPORT" >> "$CLAUDE_DIR/CLAUDE.md"
    echo "acrescentei uma linha no seu $CLAUDE_DIR/CLAUDE.md (o resto ficou como estava)"
  else
    echo "o CLAUDE.md já importa as regras de vídeo"
  fi
fi

mkdir -p "$HOME/Downloads/Estúdio/Acervo/Pessoas" "$HOME/Downloads/Estúdio/Acervo/Apresentadores IA" "$HOME/Downloads/Estúdio/Acervo/Mascotes"
mkdir -p "$HOME/.config/videos"
chmod 700 "$HOME/.config/videos" 2>/dev/null || true
echo "pastas prontas: ~/Downloads/Estúdio/Acervo e ~/.config/videos"

# ---------------------------------------------------------------- conferência
titulo "8/8 Conferência"
confere_cmd() { # $1 nome, $2 comando, $3 o que fazer se faltar
  if tem "$2"; then ok "$1"; else erro "$1" "$3"; fi
}
confere_cmd "git" git "Rode: brew install git"
confere_cmd "ffmpeg" ffmpeg "Rode: brew install ffmpeg"
confere_cmd "uv" uv "Rode: brew install uv"
confere_cmd "gh (GitHub)" gh "Rode: brew install gh"
confere_cmd "python3" python3 "Rode: brew install python"
if tem node && [ "$(versao_node)" -ge 22 ] 2>/dev/null; then
  ok "node $(node -v)"
else
  erro "node 22 ou mais novo" "Rode: brew install node  (depois feche e abra o Terminal)"
fi
confere_cmd "Claude Code (claude)" claude "Rode: npm install -g @anthropic-ai/claude-code  (ou veja https://docs.claude.com/en/docs/claude-code/setup)"
confere_cmd "Higgsfield (higgsfield)" higgsfield "Rode: curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh"

confere_skill() { # $1 nome da skill, $2 o que fazer
  if [ -f "$SKILLS_DIR/$1/SKILL.md" ]; then ok "skill $1"; else erro "skill $1" "$2"; fi
}
confere_skill editonny "Rode: cd ~/.local/share/videos-kit/editonny && python3 install.py --target both"
confere_skill hyperframes "Rode: npx --yes skills add heygen-com/hyperframes -g -y -a claude-code -s '*'"
confere_skill higgsfield-generate "Rode: npx --yes skills add higgsfield-ai/skills -g -y -a claude-code -s '*'"
if [ -d "/Applications/VoiceStudio.app" ]; then ok "VoiceStudio (vozes no Mac)"; else erro "VoiceStudio (vozes no Mac)" "Baixe em github.com/debpalash/VoiceStudio (Releases): -mac-arm64.zip em Mac M1/M2/M3, -mac-x64.zip em Mac Intel"; fi
confere_skill reels-clone "Rode este instalador de novo, dentro da pasta skills-de-video-publico-oficial"

if grep -qsF "regras-video.md" "$CLAUDE_DIR/CLAUDE.md" && [ -f "$CLAUDE_DIR/regras-video.md" ]; then
  ok "regras de vídeo ligadas ao Claude"
else
  erro "regras de vídeo" "Rode este instalador de novo, dentro da pasta skills-de-video-publico-oficial"
fi
if [ -d "$HOME/Downloads/Estúdio/Acervo/Pessoas" ] && [ -d "$HOME/Downloads/Estúdio/Acervo/Apresentadores IA" ] && [ -d "$HOME/Downloads/Estúdio/Acervo/Mascotes" ]; then
  ok "pastas do Estúdio"
else
  erro "pastas do Estúdio" "Crie as pastas Pessoas, Apresentadores IA e Mascotes dentro de Downloads/Estúdio/Acervo"
fi

titulo "Resumo"
for o in "${OK_LISTA[@]}"; do echo "✅ $o"; done
for e in "${ERRO_LISTA[@]}"; do echo "❌ ${e%%|*}  ->  ${e#*|}"; done

echo
echo "Falta fazer à mão (só na primeira vez, o instalador não consegue por você):"
echo "  1. Entrar no Claude:        digite  claude  e siga o login pelo navegador."
echo "  2. Entrar na Higgsfield:    digite  higgsfield auth login  e siga o navegador."
echo "  3. Guardar a chave da ElevenLabs:  bash kit/guardar-chave-elevenlabs.sh"
echo "  4. Entrar no GitHub:        digite  gh auth login  (se ainda não entrou)."

if [ "${#ERRO_LISTA[@]}" -eq 0 ]; then
  echo
  echo "Tudo certo! Feche o Terminal, abra de novo e siga o arquivo COMO-USAR.md."
  exit 0
else
  echo
  echo "Alguma coisa não deu certo (linhas com ❌). Faça o que está escrito do lado e rode este instalador de novo."
  exit 1
fi
