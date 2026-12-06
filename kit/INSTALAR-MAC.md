# Instalar no Mac

Tempo: uns 20 a 40 minutos, quase todo esperando. Você só cola um comando.

Antes, confira que você já baixou a pasta `skills-de-video-publico-oficial` e a colocou em **Documentos** (veja o `LEIA-PRIMEIRO.md`,
passo 3).

## 1. Abrir o Terminal

O Terminal é uma janela onde você digita ordens para o computador. Ele já vem no Mac.

1. Aperte as teclas **Command** e **barra de espaço** juntas. Abre a busca do Mac.
2. Digite a palavra **Terminal**.
3. Aperte **Enter**.

Vai abrir uma janela branca ou preta, com um texto e um cursor piscando. É ali.

## 2. Entrar na pasta do kit

Copie a linha abaixo, cole no Terminal (**Command + V**) e aperte **Enter**:

```
cd ~/Documents/skills-de-video-publico-oficial
```

Se a sua pasta tem outro nome (por exemplo `skills-de-video-publico-oficial-main`), troque o nome na linha.

Se aparecer "No such file or directory", a pasta não está em Documentos. Mova ela para lá e tente de novo.

## 3. Rodar o instalador

Copie, cole e aperte **Enter**:

```
bash kit/instalar-mac.sh
```

### O que vai acontecer

- Aparecem muitas linhas de texto passando. É normal.
- Se o Homebrew ainda não estiver no seu Mac, ele pede a **senha do seu Mac** (a que você usa para ligar o
  computador). Ao digitar, as letras **não aparecem**. É normal. Digite e aperte **Enter**.
- O Homebrew também pode pedir para você apertar **Enter** para continuar. Aperte.
- O Mac pode abrir uma janelinha pedindo para instalar as "ferramentas de linha de comando". Clique em **Instalar** e
  espere terminar. Depois rode o `bash kit/instalar-mac.sh` outra vez.
- Pode ficar vários minutos sem mexer a tela. Espere.

### O que deve aparecer no fim

Uma lista chamada **Resumo**, com uma linha para cada item:

```
✅ Homebrew
✅ git
✅ ffmpeg
✅ Claude Code (claude)
✅ skill editonny
✅ skill reels-clone
...
```

Se todas as linhas tiverem ✅, deu certo.

Se aparecer alguma linha com ❌, ao lado dela está escrito o que fazer. Faça isso e rode o `bash kit/instalar-mac.sh`
de novo. Rodar de novo é seguro: ele só instala o que falta.

## 4. Fechar e abrir o Terminal

Feche a janela do Terminal e abra de novo (passo 1). Isso faz o Mac "enxergar" o que acabou de ser instalado.

## 5. Entrar nas suas contas (só uma vez)

Entre na pasta de novo (`cd ~/Documents/skills-de-video-publico-oficial`) e faça um de cada vez.

**Claude.** Digite `claude` e aperte Enter. Ele abre o navegador para você entrar com a sua conta do Claude.
Depois volte ao Terminal. Para sair do Claude, digite `/exit` e Enter.

**Higgsfield.** Digite:

```
higgsfield auth login
```

Ele abre o navegador. Entre com a sua conta da Higgsfield. Para conferir, digite `higgsfield account status`.

**ElevenLabs.** No site https://elevenlabs.io, entre na sua conta, abra o menu do seu perfil e escolha **API Keys**.
Crie uma chave e copie. Depois, no Terminal, digite:

```
bash kit/guardar-chave-elevenlabs.sh
```

Cole a chave (as letras não aparecem) e aperte Enter. Deve aparecer "Pronto. A chave ficou guardada em ...".
A chave fica num arquivo só seu: `~/.config/videos/elevenlabs.env`. Ela nunca é mostrada na tela.

**GitHub (opcional).** Digite `gh auth login` e escolha **GitHub.com**, **HTTPS** e **Login with a web browser**. Serve
para baixar as atualizações do repositório depois.

## 6. Onde ficam os vídeos

O instalador criou a pasta `Downloads/Estúdio/Acervo` com três pastas dentro: `Pessoas`, `Apresentadores IA` e `Mascotes`.
Os vídeos prontos vão para `Downloads/Estúdio/<Marca>/Vídeos/<Nome do vídeo>/` (o final na frente, o resto em `Bastidores/`).

## Se você quiser instalar à mão

Para quem prefere ver cada passo. O instalador faz tudo isto:

1. Instala o Homebrew (https://brew.sh).
2. `brew install git node ffmpeg uv gh python`
3. `npm install -g @anthropic-ai/claude-code` (o Claude Code). Se o jeito oficial mudar, confira em
   https://docs.claude.com/en/docs/claude-code/setup
4. `curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh | sh` (o programa da Higgsfield)
5. `git clone https://github.com/soumatheusgomes/editonny` e, dentro da pasta, `python3 install.py --target both`
6. `npx skills add heygen-com/hyperframes -g -y -a claude-code -s '*'` e o mesmo com `higgsfield-ai/skills`
   e baixa o **VoiceStudio** (vozes de graça no próprio Mac, de github.com/debpalash/VoiceStudio, que conhecemos pelo
   Reels "9 assinaturas que têm versão grátis no GitHub" do @danielolli.web): pega o arquivo certo para o seu Mac
   (`-mac-arm64.zip` no M1/M2/M3, `-mac-x64.zip` no Intel), confere o SHA256 oficial e põe em Aplicativos. Abra o app
   uma vez para ele baixar a voz (2,4 GB). A voz é só para uso não comercial.
7. Copia as pastas de `kit/skills/` para `~/.claude/skills/`
8. Copia `kit/CLAUDE-video.md` para `~/.claude/regras-video.md` e põe a linha `@~/.claude/regras-video.md` no seu
   `~/.claude/CLAUDE.md` (cria o arquivo se não existir; se já existir, não apaga nada).
9. Cria as pastas `~/Downloads/Estúdio/Acervo/{Pessoas,Apresentadores IA,Mascotes}`.

## Problemas comuns

- **"command not found: brew" depois de instalar:** feche o Terminal e abra de novo.
- **Pede senha e não aparece nada:** é normal, digite e aperte Enter.
- **"permission denied" ao rodar o instalador:** use sempre `bash kit/instalar-mac.sh` (com o `bash` na frente).
- **O instalador parou no meio:** rode de novo. Ele continua de onde faltava.
- **❌ na skill `editonny`:** rode `cd ~/.local/share/videos-kit/editonny && python3 install.py --target both`.
- **Mac muito antigo:** o Homebrew pode avisar que o seu macOS não é mais suportado. Nesse caso, avise quem te ajuda.
