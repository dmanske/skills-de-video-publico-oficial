# Reels: caravana Flamengo × Chapecoense (2/12/2026)

## Modelos usados (para repetir)

| Parte | Ferramenta e modelo |
| --- | --- |
| Narração | ElevenLabs `eleven_v3`: voz Matheus (`36rVQA1AOIPwpA3Hg1tC`) nas v2, v4–v6; Carla (`ZP7ctTmcovXNUmOj695o`, acelerada 1,488×) na v7; **voz clonada do Neto** (`bHbTDjlAA6GIgiRkKYkM`, `eleven_multilingual_v2`) na v9 |
| Troca da voz do Daniel (v3) | ElevenLabs Speech to Speech `eleven_multilingual_sts_v2` |
| Trilha e efeitos | ElevenLabs Music e Sound Effects |
| Fotos de cena | Higgsfield GPT Image 2.6 (`gpt_image_2_6`, 9:16, 2k) |
| Mascote urubu | Higgsfield Nano Banana 2 (`nano_banana_flash`) |
| Apresentadora | Gemini (fotos feitas pelo Daniel) |
| Neto nas cenas (v9) | Higgsfield GPT Image 2.6: a foto da cena do v7 + a foto do personagem, "troca a moça por este homem" |
| Mascote e apresentadora falando; cenas em movimento | Higgsfield Wan 3.0 (`wan3_0`, 1080p) |
| Recorte de fundo | HyperFrames `remove-background` + máscara por cor no ffmpeg (fundo cinza ou verde) |
| Mapa | Esri World Imagery (satélite) + contornos do IBGE |
| Montagem | HyperFrames 0.10.4; corte da gravação com a editonny |
| Transcrição | Whisper local (`large-v3-turbo`) |

Guia de qual formato usar em cada pedido: `Referências/solucoes/edicao-de-video-com-ia.md` da vault ("Qual Reels fazer").

## Versão 9 (com o Neto, sem GoFans): `reels-fla-chape-v009-neto-final.mp4`

Aprovada pelo Daniel em 01/12/2026 ("aprovado comita e encerra"). É o v7 com o personagem e a voz trocados; roteiro,
cenas, mapa, trilha e cartões iguais. 29,5 s, 1080×1920, 30 fps, −13,8 LUFS, pico −4,8 dBTP. Projeto editável:
`~/Downloads/Estúdio/Caravanas Neto Tours/2026-12 Reels Fla x Chape/trabalho/project/reels-v8-A/` (geração em `project/v8-neto/`).

- **Personagem:** o Neto em 3D (imagem enviada pelo Daniel, fundo cinza). Colar a foto recortada por cima do v7 não
  serviu: a moça aparecia atrás dele e a pose era sempre a mesma. As 5 cenas foram refeitas no GPT Image 2.6, cada
  uma com a foto da cena do v7 e a foto do Neto (2 créditos cada, qualidade `high`). Fotos em `neto/`. Saiu mais
  realista que a imagem de origem; o Daniel aprovou assim ("ficou legal assim").
- **Voz:** clonada na ElevenLabs (clone instantâneo) com um áudio de WhatsApp do Neto, só ~6 s de fala; o Neto
  autorizou. O clone com o áudio sem tratamento (sem tirar ruído) ficou mais parecido. Escolhida a tomada 6
  (`eleven_multilingual_v2`, estabilidade 0,45, semelhança 1,0), acelerada 1,034× para 27,55 s. Final refeito à parte
  ("Neto Tours Viagens... realizando sonhos... criando histórias.", velocidade 0,95), escolhido entre 3 ritmos (A).
- **Falando:** Wan 3.0, 5 vídeos (2 + 5 + 3 + 7 + 3 s), atraso medido de 0 a 0,02 s. Mapa recortado pelo "grau de verde".
- **Tempos:** o Neto fala mais devagar no meio; cenas, pinos, legenda e efeitos foram passados palavra por palavra
  da voz da Carla para a dele (`dados/retemporizar_v8.py` no projeto). O mapa entra em 8,9 s e o cartão final em 22,5 s.
- **Ajustes:** 3 títulos entram antes (ficavam < 1 s na tela); a legenda sai na troca de cena; a miniatura "passeio na
  Gávea" do "o que inclui" passou a ser a foto do Neto.
- **Custo:** 72 créditos Higgsfield (7 fotos + 5 vídeos); ~3 mil caracteres ElevenLabs.
- **Para ouvir antes de publicar:** "Bora pro" no começo (uma transcrição ouviu "para o") e "Piçarras".

## Versão 7 (com a apresentadora, sem GoFans): `reels-fla-chape-v007-apresentadora-final.mp4`

Aprovada pelo Daniel em 01/12/2026 ("aprovado, salva e encerra"). 29,5 s, 1080×1920, 30 fps, −13,6 LUFS, pico
−1,0 dBTP. Estilo do Reels do @tiagolemosx: painel escuro com cartões e destaque laranja em cima, apresentadora num quadro
arredondado embaixo, e momentos em tela cheia. Sem GoFans. Projeto: `~/Downloads/Estúdio/Caravanas Neto Tours/2026-12 Reels Fla x Chape/trabalho/project/reels-v7/`.

- **Apresentadora:** gerada pelo Daniel no Gemini (não é pessoa real), em 5 fotos (Maracanã, de frente, porta do
  ônibus, fundo verde, Sede Gávea). Cada foto virou vídeo dela falando no Wan 3.0 (Higgsfield, 1080p), com a voz
  sincronizada. No mapa, ela fica recortada na frente (fundo verde, recortado pelo "grau de verde") e o mapa de
  satélite passa atrás.
- **Voz:** Carla (ElevenLabs, `ZP7ctTmcovXNUmOj695o`, `eleven_v3`), acelerada 1,488× sem mudar o tom. O final ("Garanta
  já a sua vaga! Neto Tours Viagens: realizando sonhos, criando histórias.") foi gerado à parte e emendado.
- **Cenas animadas (Wan 3.0, 5 s):** drone sobre o Maracanã, festa da torcida, torcida na frente do ônibus.
- **"O que inclui":** 4 fotos (interior do ônibus leito, Sede Gávea, ingresso, Rio).
- **Correção feita:** no 1º trecho, a Higgsfield atrasou a fala 0,46 s. O vídeo passou a começar em 0,46 s (atraso
  medido depois: 0,00 s).
- **Prévias:** `docs/design/opcoes-reels-apresentadora/` (`telas.html` com as 8 telas, vozes e o mapa).
- **Cuidado:** a camisa da apresentadora tem o escudo e o "Betano" do Flamengo, desenhados pelo Gemini.

## Versão 6 (final, com o mascote): `reels-fla-chape-v006-final.mp4`

Aprovada pelo Daniel em 01/12/2026 com a condição "se ficar bom desse jeito, pra mim tá com urubu, aprovado".
26,5 s, 1080×1920, 30 fps, −14,2 LUFS, pico −1,1 dBTP. Projeto editável:
`~/Downloads/Estúdio/Caravanas Neto Tours/2026-12 Reels Fla x Chape/trabalho/project/reels-v5/` (a versão sem urubu fica em `reels-v5-sem/`).

- **Cenas (estilo "cinema em movimento"):**
  1. Maracanã lotado em vídeo de IA, com escudos e "Quarta · 2/12 · 21h30"
  2. Ônibus na estrada ao pôr do sol, em vídeo de IA
  3. Mapa de satélite (Esri) com a linha e os pinos das cidades
  4. Rio do alto em vídeo de IA
  5. Foto real dos jogadores com a taça do deca, da pasta da Neto Tours
  6. Cartão branco da Neto Tours com "Garanta sua vaga", sobre a festa da torcida (imagem de IA)
- **Mascote urubu** (Higgsfield: imagem Nano Banana 2; fala no Wan 3.0, em 2 partes de 13,45 s e 9,59 s, sincronizada
  com a narração). Recortado pelo fundo cinza, para não perder as asas. Fica no canto direito embaixo e passa para o
  esquerdo só na cena da taça.
- **Legenda:** palavra por palavra, centralizada embaixo.
- **Descartado:** o vídeo de IA da festa, porque gerou jogadores com a camisa do Milan e o patrocinador "Emirates".
- **Prévias:** `docs/design/opcoes-reels-caravana/` (opções de cena, mapas, tela final, cena do deca, posição do urubu).
- **Imagens de IA (GPT Image 2.6, 9:16, 2k):** Maracanã à noite (referência: foto real do Maracanã), ônibus na BR-101
  ao pôr do sol, Rio do alto com o Cristo (referência: foto CC0), festa da torcida. Prompts no `divulgacao.md` da vault.

## Versão 2 (narração e animação, sem mascote)

Reels vertical (9:16, 1080×1920, 30 fps, 25,5 s) de divulgação da caravana da Neto Tours para a última rodada do
Brasileirão no Maracanã, com chamada para o GoFans. Aprovado pelo Daniel em 01/12/2026 ("ficou show de bola").

- **Arquivo:** `reels-fla-chape-v002-final.mp4`. O git ignora `*.mp4` (`.gitignore`), então o vídeo fica só neste
  Mac. Cópia de trabalho e versão 1 em `~/Downloads/Estúdio/Caravanas Neto Tours/2026-12 Reels Fla x Chape/trabalho/exports/`.
- **Projeto editável (HyperFrames):** `~/Downloads/Estúdio/Caravanas Neto Tours/2026-12 Reels Fla x Chape/trabalho/project/reels-v2/`.
- **Como foi feito:** animação no HyperFrames. Roteiro tirado da fala do Daniel (`IMG_3641.MOV`) e corrigido pela
  pesquisa: o jogo é **quarta, 2/12, às 21h30**, e não dia 3.

## Roteiro (narração)

> Bora pro Maracanã! Quarta, dia 2 de dezembro, tem Flamengo e Chapecoense, e a nossa caravana sai de Santa Catarina.
> A partida é em Blumenau, com embarque em Gaspar, Itajaí, Piçarras, Joinville e Curitiba. No Rio, passeio pelos
> pontos turísticos. Depois, o Mengão em campo, já campeão, na festa do deca! Caravana Neto Tours. Garanta sua vaga
> no GoFans!

## Cenas

1. Abertura "Bora pro Maracanã!": data, horário e os escudos dos dois times.
2. Mapa (contornos do IBGE): a linha do ônibus sai de Blumenau e passa por Gaspar, Itajaí, Piçarras, Joinville e
   Curitiba até o Maracanã. Cada pino aparece quando a cidade é falada.
3. Passeio no Rio: foto do Corcovado.
4. "Mengão em campo, já campeão, na festa do deca": foto do Maracanã, escudo e confete.
5. Final: logo da Neto Tours, foto do grupo da caravana, GoFans e o botão "Garanta sua vaga".

## Som (ElevenLabs)

- **Voz:** Matheus (biblioteca, id `36rVQA1AOIPwpA3Hg1tC`), modelo `eleven_v3`, tomada 2. No texto enviado foi
  usado "Blumenáu" e "Gô Fans" para acertar a pronúncia. Cada tomada foi conferida por transcrição.
- **Trilha:** gerada no ElevenLabs Music com o prompt "Upbeat energetic Brazilian football stadium anthem
  instrumental, samba percussion with surdo and tamborim, punchy brass stabs, festive celebration, 128 bpm, starts
  strong immediately with no slow intro, big bright ending hit, no vocals" (28 s, instrumental).
- **Efeitos:** ônibus, "plim" dos pinos, torcida, whoosh nas trocas de cena e riser antes do "deca".
- **Mixagem final:** −14,1 LUFS, pico −1,0 dBTP.

## Imagens e créditos

| Imagem | Fonte | Licença |
|---|---|---|
| Escudo do Flamengo | Wikimedia Commons, `Flamengo braz logo.svg` | Domínio público (marca registrada do clube) |
| Escudo da Chapecoense | Wikimedia Commons, `Logo Associação Chapecoense de Futebol.svg` | Domínio público (marca registrada do clube) |
| Corcovado e Baía de Botafogo | Wikimedia Commons, foto de Wilfredor | CC0 |
| Maracanã iluminado | Wikimedia Commons, `Maracanã Stadium.jpeg`, foto de Rodrigo Padula | CC BY-SA 3.0 (crédito no vídeo) |
| Logo e foto da caravana Neto Tours | repositório `netogofans` (`src/assets/landing/`) | do cliente |
| Emblema e nome GoFans | `landpage/assets/logo-leve/` | do GoFans |

Escudos de clube são marca registrada. O Daniel decidiu usar mesmo assim (01/12/2026), ciente de que o clube pode
pedir para tirar o post.
