# Skills de vídeo do Daniel: leia antes de tudo

Este repositório é o **ponto de partida de qualquer vídeo** do Daniel. Se o Daniel abriu um chat aqui, ele quer fazer,
continuar ou mudar um vídeo. Responda em português do Brasil, simples, sem termo técnico.

## Se pedirem para instalar este repositório

Quando alguém escrever algo como "instala o repositório dmanske/skills-de-video-publico-oficial" (de qualquer pasta):

1. Baixe o repositório para `~/Documents/skills-de-video-publico-oficial` (`git clone https://github.com/dmanske/skills-de-video-publico-oficial ~/Documents/skills-de-video-publico-oficial`; se a pasta já existir, `git pull` dentro dela).
2. Rode o instalador do kit a partir dessa pasta: no Mac, `bash kit/instalar-mac.sh`; no Windows, siga `kit/INSTALAR-WINDOWS.md`. Avise antes que o Mac pode pedir a senha dele (Homebrew) e que demora alguns minutos.
3. Mostre o resumo do instalador (as linhas com ✅ e ❌) e explique, em português simples, o que fazer em cada ❌.
4. Diga o que só a pessoa consegue fazer: entrar nas contas dela (`claude`, `higgsfield auth login`, `bash kit/guardar-chave-elevenlabs.sh`). Nunca peça nem mostre senha ou chave.
5. Termine com um exemplo de pedido de vídeo tirado de `kit/COMO-USAR.md`.

## Ao começar

1. Leia `docs/PADRAO.md` (como todo vídeo é feito) e `docs/COMO-PEDIR.md` (os pedidos típicos).
2. Leia o contexto e o ponto de retomada na vault: `~/Documents/GitHub/segundo-cerebro-oficial/Projetos/skills-de-video-oficial/contexto.md`
   e `retomada.md` (se não disser "Nenhuma tarefa em andamento", diga onde parou e pergunte se continua).
3. Se o pedido for vago, **não pergunte o que já está aqui**: proponha com base neste arquivo e mostre o esboço.

## Quem é quem (nomes que o Daniel usa)

| O Daniel diz | É |
| --- | --- |
| **"a Claudinha"** (ou "a modelo", "a Keren", "a Karen") | **a nossa personagem**: a apresentadora gerada por IA (cabelo preto longo, colar dourado, cadeira gamer) **com a voz da Keren**. Ficha completa em `~/Downloads/Estúdio/Acervo/Apresentadores IA/Claudinha/FICHA.md` (fotos, voz, como fazer ela falar). Roupas: camiseta branca (`Claudinha_Branca_Base.jpg`) e preta (`Claudinha_Preta_Base.jpg`): **sempre perguntar qual** (vale para toda personagem com mais de uma roupa); mesma roupa no vídeo inteiro |
| "Keren" sozinha | o nome da **voz** da Claudinha na ElevenLabs: id `33B4UnXyTNbgLmdEDh5P`, `eleven_multilingual_v2`, estabilidade 0,5, semelhança 0,8, estilo 0,15, velocidade 1,1. Chave em `~/.config/legendagem-ptbr/elevenlabs.env` (nunca mostrar) |
| **"o Faísca"** | o mascote (estrelinha laranja de raios com perninhas), `~/Downloads/Estúdio/Acervo/Mascotes/Faisca.svg`. Só em vídeo sobre o Claude ou tutorial de IA; sempre ao lado da legenda, com a legenda centralizada à esquerda dele |
| **"o Neto"** | dono da Neto Tours (caravanas do Flamengo); personagem 3D e voz clonada (com autorização), só nos vídeos da Neto Tours |
| **"a minha skill de legenda"** | a skill **`legendagem-ptbr`** (repositório próprio `dmanske/legendagem-ptbr`): cria, traduz, revisa e sincroniza legendas SRT em português (filmes, séries, clipes, entrevistas), sem SDH |
| **"a skill de Reels" / "faisca-reels"** | `reels-clone` (uso do Daniel) e a versão pública `faisca-reels` (copia o formato de um Reels, roteiro próprio) |
| **"o Reels pronto" / "o do Claude Code"** | `~/Downloads/Estúdio/Manda pro Claude/Vídeos/Reels Claude Code edita vídeos/Reels Claude Code edita vídeos - Final.mp4`: o modelo de visual (bege, painel em cima, modelo embaixo, legenda no bege) |
| **"o Estúdio"** | `~/Downloads/Estúdio` (pasta **local**; cópia de segurança no **iCloud Drive/Estúdio**, espelhada sozinha): `<Tema>/<AAAA-MM Vídeo>/` (final, rascunhos numerados, prévias, referência, material e **`trabalho/`** com as peças do vídeo) e `Acervo/` |

**Personagem nova** ("quero criar uma personagem"): seguir `docs/PERSONAGENS.md` (rosto em 4 opções numeradas, roupa padrão,
voz em 3–4 amostras, nome, teste curto opcional, ficha no `Acervo`). As que já existem estão lá também.

## Skills para cada pedido

| Pedido | Skill |
| --- | --- |
| Vídeo no formato de um Reels de referência, com roteiro próprio | `reels-clone` |
| Reels de caravana da Neto Tours | `reels-caravana` |
| Editar vídeo gravado pelo Daniel (cortar, legendar) | `editonny` |
| Legenda SRT de filme/série/clipe | `legendagem-ptbr` |
| Montagem em HTML → vídeo (telas, animações) | `hyperframes` |
| Gerar no **Google Flow (Omni 1.2)** em vez da Higgsfield (mesmo rosto do começo ao fim, fotos de cena grátis; a voz é a do próprio vídeo, acelerada 1,3×). **Imagem eu gero; vídeo o Daniel gera** com o prompt que eu passo | ferramentas `flow_*` (flow-mcp, conta secundária Pro); ler `docs/GOOGLE-FLOW.md` |
| **Vídeo explicando uma skill do Daniel** (tutorial) | `reels-clone` sem referência: usar o formato do Reels do Claude Code (painel bege com os passos + a modelo falando ou formato misto) e o gerador de esboço `projetos/claude-code-e-ia/2026-12-faisca-reels-divulgacao/esboco/gerar.py` (formatos `misto`/`falando`, temas A/B/C). Ler o `SKILL.md` da skill explicada para tirar os passos reais |

## O padrão (resumo; detalhe em `docs/PADRAO.md`)

- **Fazer só o que foi escolhido:** se o pedido já diz o formato (ex.: "só o misto"), fazer **só esse**, no esboço e
  no final. Sem formato dito: **perguntar antes** qual (misto × ela o tempo todo, com o custo de cada um), sem montar os
  dois à toa. Se o Daniel deixar um formato **definitivo**, usar direto sem perguntar. (Pedido dele, 02/12/2026: "se eu
  já escolher um vídeo, não precisar fazer os 2".)

1. Transcrever o que o Daniel mandar; roteiro próprio, curto (~40 s), em frases simples.
2. **Esboço em vídeo sem crédito da Higgsfield**: foto parada da modelo com zoom lento, voz real (a Keren), telas,
   legendas, Faísca e efeitos (whoosh nas trocas, plim nos ✓), **sem música** a não ser que ele peça. Variações
   numeradas `01_`, `02_`… em `~/Downloads/Estúdio/.../rascunhos/`; citar sempre o número.
3. Legenda e texto na tela com maiúscula, pontuação e frase inteira; legenda no tempo da primeira palavra.
4. O Daniel escolhe; só então gerar a modelo falando (Higgsfield Wan 3.0, 480p, 9:16, ~0,75 crédito/s; mostrar o
   custo antes) e montar.
5. Conferir (fotos, `scripts/conferencia/medir-som.sh`, transcrição do vídeo pronto) e copiar para `final/`.
6. Material que o Daniel baixar vai para `~/Downloads`: achar lá (mais recentes) e separar para o Estúdio, mostrando
   antes de mover.
7. As peças (vídeos da IA, áudios, código) começam em `~/Downloads/editonny` (pasta escondida, bancada da editonny) e, no
   fim do vídeo, vão para `trabalho/` dentro da pasta dele.
8. No fim: atualizar a ficha em `docs/videos/`, o `LEIA-ME.md` da pasta do vídeo e as notas da vault (`/encerrar`).

## Git sempre atualizado (combinado do projeto, 02/12/2026)

Toda alteração neste repositório (e no público `faisca-reels-oficial`) vai para o git **na hora**: commit só dos
arquivos alterados nesta conversa (lista à mão, `git add` por nome) e push, sem esperar pedido.
Pedido do Daniel: "sempre
que alterar algo, peço pra você sempre alterar o meu git também".
