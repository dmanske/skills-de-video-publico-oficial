# Instalar, atualizar e tirar

## Instalar

1. Baixe o repositório inteiro. Só a pasta da skill não basta: o ensaio em 3D e a montagem ficam em `programas/`.
   ```
   git clone https://github.com/dmanske/video-oficial-publica.git
   ```
2. Guarde a pasta num lugar fixo. A skill é um atalho para ela: se a pasta mudar de lugar, rode o instalador de novo.
3. Dentro da pasta:
   ```
   bash instalar.sh
   bash skill/video/conferir-programas.sh --instalar
   ```
   O primeiro liga a skill. O segundo instala a base que falta; no Mac, usa o [Homebrew](https://brew.sh). Com `--tudo` no lugar de `--instalar`, entram também os complementos: editonny, HyperFrames, Higgsfield e VoiceStudio. A lista com o que cada um faz está no [README](../README.md#os-programas-que-ela-usa).
4. Abra uma conversa nova no Claude Code e diga "vamos fazer um vídeo".

O que só você faz: criar e entrar nas contas dos geradores. A skill não guarda senha nem chave.

## Já tenho uma skill chamada "video"

O instalador percebe, não mexe nela e para. Mude o nome da sua pasta em `~/.claude/skills/` ou não instale esta.

## Atualizar

```
cd video-oficial-publica
git pull
cd programas && npm ci
```

## Tirar

```
rm ~/.claude/skills/video
```

Isso apaga só o atalho. Os seus vídeos ficam onde estão. A resposta sobre os seus programas fica em `~/.config/video/programas.json`; pode apagar também.
