# Instalar no Windows

**Aviso honesto:** este kit foi feito primeiro para Mac. A parte do Windows **não foi testada** num computador de
verdade. Algumas peças (a skill `editonny` e partes do HyperFrames) foram feitas para Mac e Linux e podem não
funcionar direto no Windows. Por isso há dois caminhos:

- **Caminho A (tentar direto no Windows):** é o mais simples. Funciona para o Claude Code, a Higgsfield e a ElevenLabs.
  Pode falhar na `editonny` (a parte que transcreve e edita vídeo).
- **Caminho B (WSL, o "Linux dentro do Windows"):** é o mais seguro para a `editonny` e o HyperFrames. Dá mais
  trabalho e pede para reiniciar o computador.

Comece pelo A. Se aparecer alguma linha de erro no resumo (veja a parte "O que deve aparecer"), siga o B.

Antes, confira que você já baixou a pasta `skills-de-video-publico-oficial` e a colocou em **Documentos** (veja o `LEIA-PRIMEIRO.md`,
passo 3).

## Caminho A: direto no Windows

### 1. Abrir o PowerShell

O PowerShell é uma janela onde você digita ordens para o computador. Ele já vem no Windows.

1. Clique no botão **Iniciar** (o ícone do Windows).
2. Digite **PowerShell**.
3. Clique em **Windows PowerShell** (pode ser clique direito e **Executar como administrador**, se algum passo
   reclamar de permissão).

### 2. Entrar na pasta do kit

Copie a linha, clique com o botão direito dentro da janela para colar e aperte **Enter**:

```
cd $HOME\Documents\skills-de-video-publico-oficial
```

Se a sua pasta tem outro nome (por exemplo `skills-de-video-publico-oficial-main`), troque o nome na linha.

### 3. Rodar o instalador

```
powershell -ExecutionPolicy Bypass -File kit\instalar-windows.ps1
```

O que ele faz: usa o `winget` (o instalador de programas do Windows) para instalar o Git, o Node, o ffmpeg, o uv, o
GitHub CLI e o Python; instala o Claude Code; tenta instalar as skills (HyperFrames, Higgsfield, editonny); copia as
skills e as regras de vídeo do kit; cria as pastas do Estúdio.

Durante o processo, o Windows pode perguntar "Deseja permitir que este aplicativo faça alterações?". Clique em **Sim**.

### O que deve aparecer no fim

Uma lista chamada **Resumo**: as linhas em verde (`OK`) deram certo e as vermelhas (`FALTOU`) não. Ao lado de cada
vermelha está o que fazer. Rodar o instalador de novo é seguro.

### 4. Fechar e abrir o PowerShell

Feche a janela e abra de novo. Isso faz o Windows "enxergar" o que foi instalado.

### 5. Entrar nas suas contas (só uma vez)

- **Claude:** digite `claude` e entre pelo navegador com a sua conta.
- **Higgsfield:** se o programa `higgsfield` estiver instalado, digite `higgsfield auth login`. Se aparecer que o
  comando não existe, veja a parte "Higgsfield no Windows" abaixo.
- **ElevenLabs:** no site https://elevenlabs.io, abra o menu do perfil, **API Keys**, crie uma chave e copie. Depois
  digite:

  ```
  powershell -ExecutionPolicy Bypass -File kit\guardar-chave-elevenlabs.ps1
  ```

  Cole a chave (as letras não aparecem) e aperte Enter. Ela fica no arquivo `.config\videos\elevenlabs.env` da sua
  pasta de usuário.
- **GitHub (opcional):** `gh auth login`.

### Higgsfield no Windows (incerto)

O programa `higgsfield` tem instalador oficial para Mac e Linux. Não sabemos se existe um para Windows. Se não existir,
use o Caminho B (WSL), onde ele funciona como no Linux.

## Caminho B: WSL (Linux dentro do Windows)

Use se o Caminho A mostrou erro na `editonny`, no HyperFrames ou na Higgsfield. Todos estes comandos são digitados
no PowerShell, a não ser quando dito o contrário.

1. Abra o PowerShell **como administrador** (Iniciar, digite PowerShell, clique direito, **Executar como
   administrador**).
2. Digite `wsl --install` e aperte Enter. Espere. Quando pedir, **reinicie o computador**.
3. Depois de reiniciar, abre sozinha uma janela do Ubuntu pedindo para você criar um nome de usuário e uma senha.
   Crie (a senha não aparece ao digitar; anote ela).
4. Dentro dessa janela do Ubuntu, digite estes comandos, um de cada vez:

   ```
   sudo apt update
   sudo apt install -y git curl ffmpeg python3 python3-pip pipx build-essential
   curl -LsSf https://astral.sh/uv/install.sh | sh
   curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
   sudo apt install -y nodejs
   sudo apt install -y gh
   ```

   Se o `gh` não for encontrado, veja https://github.com/cli/cli/blob/trunk/docs/install_linux.md.
5. Instale o Claude Code: `npm install -g @anthropic-ai/claude-code`
   (confira o jeito oficial em https://docs.claude.com/en/docs/claude-code/setup).
6. A pasta que você baixou no Windows aparece no Ubuntu em `/mnt/c/Users/<seu usuário>/Documents/skills-de-video-publico-oficial`.
   Entre nela: `cd /mnt/c/Users/<seu usuário>/Documents/skills-de-video-publico-oficial`
7. Instale a Higgsfield: `curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh`
8. Instale as skills:

   ```
   npx --yes skills add heygen-com/hyperframes -g -y -a claude-code -s '*'
   npx --yes skills add higgsfield-ai/skills -g -y -a claude-code -s '*'
   git clone https://github.com/soumatheusgomes/editonny ~/editonny-fonte
   cd ~/editonny-fonte && python3 install.py --target both
   cd -
   mkdir -p ~/.claude/skills ~/.config/videos
   cp -R kit/skills/. ~/.claude/skills/
   cp kit/CLAUDE-video.md ~/.claude/regras-video.md
   echo '@~/.claude/regras-video.md' >> ~/.claude/CLAUDE.md
   mkdir -p ~/Downloads/Estúdio/Acervo/Pessoas "$HOME/Downloads/Estúdio/Acervo/Apresentadores IA" ~/Downloads/Estúdio/Acervo/Mascotes
   bash kit/guardar-chave-elevenlabs.sh
   ```

9. Daí em diante, **sempre trabalhe dentro do Ubuntu**: abra pelo Iniciar o programa **Ubuntu**, entre na pasta
   (passo 6) e digite `claude`.

Observação: no Caminho B, os vídeos ficam dentro do Ubuntu (`~/Downloads/Estúdio`). Para ver no Windows, abra o
Explorador de Arquivos e digite na barra de endereço `\\wsl$\Ubuntu\home\<seu usuário>\Downloads`.

## O que é incerto (e precisa de teste)

- Se o `winget` encontra todos os programas com os nomes usados (Git.Git, OpenJS.NodeJS.LTS, Gyan.FFmpeg,
  astral-sh.uv, GitHub.cli, Python.Python.3.12).
- Se o instalador da `editonny` funciona no Windows.
- Se o HyperFrames (que usa um navegador interno para gravar o vídeo) roda no Windows.
- Se existe instalador da Higgsfield para Windows.
- Se o comando do Claude Code pelo `npm` continua sendo o jeito oficial. Confira em
  https://docs.claude.com/en/docs/claude-code/setup.

Se algo disso falhar, não tente consertar sozinha. Copie a mensagem de erro e mande para quem te ajuda.

## Problemas comuns

- **"a execução de scripts foi desabilitada":** use o comando completo com `-ExecutionPolicy Bypass`, como está acima.
- **"winget não é reconhecido":** abra a Microsoft Store, procure **Instalador de Aplicativo** e atualize.
- **Instalou, mas "o comando não existe":** feche o PowerShell e abra de novo.
