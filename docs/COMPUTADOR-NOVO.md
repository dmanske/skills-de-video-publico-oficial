# Computador novo (ou formatado): como tudo volta

Resumo: **3 passos**. O resto volta sozinho.

## O que existe e onde fica guardado

| O quê | Onde você trabalha | Onde fica a cópia | Volta sozinho? |
| --- | --- | --- | --- |
| **Vídeos e acervo**: pastas do Estúdio (finais na frente, e em `Bastidores/` as versões numeradas, prévias, referências e o `Projeto Técnico/` com as peças de cada vídeo) e o `Acervo` (Claudinha, Faísca, vozes, fotos) | `~/Downloads/Estúdio` (pasta **local**, no seu Mac) | **iCloud Drive/Estúdio**, atualizada sozinha toda vez que o Claude Code abre | ✅ sim, com o passo 2 |
| **Regras, skills, padrões, fichas, código** | `~/Documents/GitHub/skills-de-video-publico-oficial` e a vault (`segundo-cerebro-oficial`) | GitHub | ✅ sim, com o passo 2 |
| **Ferramentas** (Claude Code, editonny, HyperFrames, Higgsfield) | instaladas no Mac | não precisam de cópia: são programas | ✅ sim, com o passo 2 |
| **Senhas e chaves** (Higgsfield, ElevenLabs) | no Mac (`~/.config/...`) | só anotado **onde** ficam, em `ambientes.md` da vault | ❌ manual (passo 3) |

A pasta `~/Downloads/editonny` é só a **bancada** da ferramenta enquanto um vídeo está sendo feito; fica escondida no
Finder e vazia no fim de cada vídeo (as peças vão para o `trabalho/` do vídeo). Não precisa de cópia.

## Os 3 passos

1. **Entrar na sua conta Apple** no Mac novo, com o **iCloud Drive ligado**. Espere a pasta `Estúdio` aparecer no
   iCloud Drive (pode demorar um pouco, são alguns GB).
2. **Rodar o instalador do segundo cérebro** (Terminal):
   ```
   gh repo clone dmanske/segundo-cerebro-oficial ~/Documents/GitHub/segundo-cerebro-oficial
   python3 ~/Documents/GitHub/segundo-cerebro-oficial/Projetos/regras/configurar-mac.py
   ```
   Ele instala as regras, as skills e as ferramentas, e o `ajustar-mac.py` (que roda sozinho toda vez que o Claude Code
   abre) **traz o Estúdio do iCloud para `~/Downloads/Estúdio`** e esconde a bancada da editonny.
   Depois, para ter este repositório: `gh repo clone dmanske/skills-de-video-publico-oficial ~/Documents/GitHub/skills-de-video-publico-oficial`.
3. **Entrar de novo nos serviços**: `higgsfield auth login` e colar a chave da ElevenLabs em
   `~/.config/legendagem-ptbr/elevenlabs.env` (onde pegar: `ambientes.md` da vault).

Pronto: abra o Claude Code em `~/Documents/GitHub/skills-de-video-publico-oficial` e peça o vídeo (ver `COMO-PEDIR.md`).

## Google Flow (opcional)

Para gerar no Google Flow: instalar o flow-mcp e entrar na conta secundária Pro, passo a passo em
[`GOOGLE-FLOW.md`](GOOGLE-FLOW.md) ("Como instalamos"). A sessão do Google não vai para a nuvem: entra-se de novo à mão.

## Como a cópia do iCloud funciona (para não se perder)

- Você **trabalha sempre na pasta local** `~/Downloads/Estúdio`, sem depender da internet.
- Toda vez que o Claude Code abre, o `espelhar-estudio.sh` (na vault, em `Projetos/regras/`) deixa a cópia do iCloud
  **igual** à do Mac, inclusive o que foi apagado. Para forçar na hora:
  `~/Documents/GitHub/segundo-cerebro-oficial/Projetos/regras/espelhar-estudio.sh`.
- No Mac novo (sem a pasta local), ele faz o contrário: **traz do iCloud para o Mac**.
- **Dois Macs ao mesmo tempo:** a cópia do iCloud fica igual ao **último** Mac que abriu o Claude Code. Para não perder
  nada, trabalhe num Mac de cada vez e abra o Claude Code no outro antes de mexer nos vídeos lá.
