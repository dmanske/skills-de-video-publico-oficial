---
name: reels-clone
description: Clona um Reels de referência do Instagram (outra pessoa ou perfil) num vídeo seu com o mesmo formato, os mesmos passos, as mesmas telas e a mesma fala, trocando só quem aparece (você, uma modelo ou um personagem gerado por IA) e a voz, em português e, se pedir, em inglês. Transcreve e decompõe o original, gera a pessoa no cenário (Higgsfield GPT Image), a voz (ElevenLabs), a pessoa falando (Wan 3.0 480p) e refaz as telas animadas no HyperFrames, presas a cada palavra falada. Use quando o usuário digitar /reels-clone ou disser "quero fazer um vídeo igual esse", "clona esse Reels", "faz igual ao da fulana trocando o personagem", "troca a pessoa desse vídeo pela modelo".
---

# Clonar um Reels de referência

Escreva em português do Brasil, curto, sem termo técnico (a pessoa que usa não é programadora). Valem as regras de
vídeo do `~/.claude/CLAUDE.md` (transcrever antes; prévia antes de gastar crédito) e a skill `hyperframes` para
montar. Os moldes ficam em `modelos/` desta pasta.

## 0. Entender o pedido (o erro que já aconteceu)

**"Igual esse" = mesmo roteiro, mesmos passos, mesmas telas e cores.** Só troca a pessoa e a voz. Não inventar um
roteiro novo nem pôr exemplo de outro trabalho. Se a resposta do usuário for ambígua ("o meu jeito" e "o mesmo" na
mesma mensagem), perguntar de novo antes de gastar crédito.

## 1. Decompor a referência (sem custo)

- Achar o vídeo da referência. Se o usuário mandou um arquivo, usar o arquivo. Se mandou um link do Instagram,
  pedir para ele baixar o vídeo e dizer onde salvou (padrão: `~/Downloads/Instagram/<perfil>/`).
- Organizar a pasta de trabalho: `00-referencia/`, `01-roteiro/`, `02-vozes/`, `03-fotos/`, `04-versoes/vN-.../`,
  `exports/`, `LEIA-ME.md`. Projeto de trabalho em `~/Downloads/editonny/<AAAA-MM-DD>-<video>/`.
- **Transcrever a fala inteira.** Com música alta o Whisper repete uma frase ou pula trechos: filtrar a voz
  (`highpass=f=120,lowpass=f=6000,afftdn=nf=-25,loudnorm`), `--condition-on-previous-text False` e, se faltar um trecho,
  transcrever só ele à parte.
- 1 quadro por segundo numa grade + 3 quadros em tamanho real: anotar o layout (onde fica a pessoa, o painel, a legenda),
  as telas de cada passo, as trocas de título no meio do passo, as cores e o fecho.
- Mostrar ao usuário: roteiro, visual e o que dá para fazer, e as perguntas (pessoa por foto ou gravação; idiomas).

## 2. Pessoa no cenário (Higgsfield GPT Image 2.6, 9:16, 2k, `high`, 2 créditos)

- Primeiro uma foto da cena com qualquer pessoa (vira a "imagem 1"); depois a pessoa certa nela: "Image 1 shows the
  scene… Images 2–4 are the person… Recreate image 1 exactly… but the person must look exactly like…".
- **Pessoa real:** usar selfies reais como referência e escrever "do not slim or beautify". Só usar a imagem de uma
  pessoa real com a autorização dela.
- **Modelo/personagem de IA:** sem chapéu, roupa lisa (camiseta), mãos fora do quadro como se o celular estivesse num
  tripé. Foto de selfie com o braço esticado atrapalha a IA na hora de falar.
- **A pessoa usa a mesma roupa no vídeo inteiro**, em todos os trechos de fala, a não ser que o usuário peça outra
  coisa. Trocar a roupa de um trecho para outro foi um erro caro (refazer custou ~28,5 créditos). Gerar todos os
  trechos com a mesma foto.
- Sempre 1 foto primeiro, comparação lado a lado aberta no computador, e só depois as outras.

## 3. Voz (ElevenLabs)

- A chave da ElevenLabs do usuário fica no arquivo `~/.config/videos/elevenlabs.env` (uma linha:
  `ELEVENLABS_API_KEY=...`). O guia do kit ensina a criar. **Nunca mostrar, imprimir nem copiar a chave.** Ler do
  arquivo só dentro do comando que chama a API. Se o arquivo não existir, parar e pedir ao usuário para criá-lo
  seguindo o `COMO-USAR.md`.
- As vozes prontas padrão costumam soar fracas. **Procurar as mais usadas** na biblioteca:
  `GET /v1/shared-voices?language=pt&gender=female&sort=usage_character_count_1y`, adicionar as 4–5 do topo
  (`POST /v1/voices/add/{public_owner_id}/{voice_id}`), gerar o mesmo trecho com cada uma, deixar o usuário ouvir e
  apagar as não escolhidas (o plano tem um número limitado de vagas de voz).
- Configuração de partida: `eleven_multilingual_v2`, estabilidade 0,5, semelhança 0,8, estilo 0,15, `speed` 1,1.
- Clone de voz de uma pessoa: só com autorização dela.
- A referência costuma ser mais rápida: mostrar duas velocidades (`atempo`) e deixar o usuário escolher.
- Transcrever a narração final com tempo por palavra (`--word-timestamps True`): é a base de toda a montagem.

## 4. Pessoa falando (Higgsfield Wan 3.0, **480p**: 0,75 crédito por segundo)

**Qualidade padrão: Wan 3.0, 480p, 9:16.** Só subir para 720p/1080p se o usuário pedir (e mostrar o custo antes).

- Cortar a narração nas pausas (`silencedetect=n=-40dB:d=0.18`) em partes de até 15 s, completar com silêncio até
  segundos inteiros; subir com `higgsfield upload create`; no máximo 2 gerações ao mesmo tempo (plano de entrada).
- Script molde: `modelos/gerar-falando.sh` (foto como `--image`, trecho como `--audio`, `--resolution 480p`).
- Conferir se a boca está sincronizada: `python3 ~/.claude/skills/reels-clone/modelos/conferir-atraso.py vN.mp4 aN.mp3`
  (o normal é 0 a 0,05 s) e uma grade de quadros de cada vídeo. O ffmpeg às vezes encurta um trecho ao gravar mp3
  (12,92 em vez de 13 s): medir a duração de cada parte antes de subir.
- Custo de referência: ~60 créditos por idioma num Reels de 75–80 s.

- **A boca não pode mexer sem voz:** a Higgsfield recebe cada fala completada com silêncio e, nesse silêncio, inventa
  movimento de boca. A cena da pessoa acaba 0,15 s depois do fim da voz; se precisar durar mais, o resto mostra o
  quadro congelado de boca fechada. Conferir com `modelos/conferencia/conferir_boca_muda.py index.html`.
- **Alinhar a boca à voz limpa:** o som do vídeo da Higgsfield é a voz esticada. Transcrever o som do vídeo e a voz
  original com tempo por palavra e rodar `modelos/conferencia/alinhar_boca.py <n> <atraso>` (gera `v<n>_k.mp4`); usar
  esse vídeo com a voz original. Nunca usar o som da Higgsfield no final.

### Outro caminho: pessoa falando pelo Google Flow (Omni 1.2)

Para quem tem o Google Flow (plano do Google com créditos de IA). O Omni manteve o rosto da pessoa do começo ao fim, e
as fotos saem de graça (Nano Banana). A voz é a do próprio vídeo, não a da ElevenLabs.
- Foto: gerar no Flow como imagem (0 crédito), a partir da foto aprovada, com a mesma roupa.
- Um vídeo por cena: Omni 1.2, 720p, 9:16, 1 variante, a foto como quadro de início. Entregar ao usuário, num bloco
  para colar, o prompt em inglês com a fala em português marcada segundo a segundo (`0-2s: "…"`), "static camera, no
  cuts", "no text, no subtitles, no music"; e o custo (uns 3 créditos por segundo em 720p; 360p custa um terço).
  Quem gera é o usuário, no site; ele salva `T1….mp4`, `T2….mp4`… (um por cena).
- Conferir cada trecho a 8 quadros por segundo antes de usar.
- Montar no molde `modelos/esboco/` (`cenas.json` + `gerar.py`), depois
  `python3 modelos/flow/prep_flow.py <pasta do esboço> <pasta dos trechos> 1.3`, `python3 gerar.py falando A final`,
  renderizar e `modelos/flow/finalizar.sh <render.mp4> <final.mp4>` (volume em −14 LUFS, mede e transcreve).
- Voz de outra pessoa num vídeo que já fala (só com autorização dela): trocador de voz da ElevenLabs (speech-to-speech)
  sobre a fala do vídeo, que mantém a boca.

## 5. Telas (HyperFrames, sem custo)

- Molde: `modelos/gerar_projeto.py` (exemplo que gera `index.html`, uma cena por passo, a legenda e o som). Cada passo
  é uma lista de **estados** (início, título, HTML, animações); o tempo de cada animação vem de `ts("palavra", depois)`.
- **Sempre buscar a palavra a partir da tela certa** (`ts('isso', 30)`): uma palavra que aparece duas vezes faz a
  troca de título cair no lugar errado (dois títulos um em cima do outro).
- Pessoa: metade de baixo (`top:960px`, 1080×960, `object-fit: cover`) e tela cheia no gancho; legenda numa tarja escura
  com a palavra falada destacada; a legenda sai na troca de cena.
- Área do Instagram: `npx hyperframes check --safe-zone reels` acusa conteúdo em cima ou embaixo onde o Instagram
  cobre com botões e nome. Respeitar.
- Texto com pelo menos 28 px; conferir o contraste; trilha nova do tamanho do vídeo (ElevenLabs Music; se responder
  `system_busy`, tentar de novo).
- `npx hyperframes check --safe-zone reels` sem erro, fotos de ~19 momentos, estúdio aberto para o usuário ver antes
  do arquivo final.

## 6. Inglês (só se pedir)

Mesmo projeto copiado (`projeto-en`), roteiro traduzido, voz em inglês, âncoras `ts()` em inglês e todos os textos das
telas traduzidos (lista de trocas com `assert` para não esquecer nenhum); conferir que não sobrou texto em português.
Mostrar primeiro com os vídeos de fala em português (sem custo) e só gerar a fala em inglês depois do ok.

## 7. Entregar

Antes de montar, a **conferência do vídeo**: a página `modelos/conferencia/previa-conferencia.html` desta skill, com
as abas Enquadramento (3–4 alturas em 4 momentos), Legenda (posição e as frases mais compridas, por
`frases-longas.py`), Elementos (de perto), Som (`medir-som.sh`: música 12–15 dB abaixo da voz) e Custo. O usuário
aprova aba por aba, e só depois se gasta crédito.

Render 1080×1920 30 fps; volume perto de −14 LUFS com pico abaixo de −1 (`medir-som.sh ... video.mp4`). Se sair
baixo (o HyperFrames entrega uns −23 LUFS), subir o volume com limitador:
`ffmpeg -i v.mp4 -c:v copy -af "aresample=192000,volume=<dB>,alimiter=limit=0.79:attack=3:release=60:level=false,aresample=48000" -c:a aac -b:a 192k saida.mp4`

Depois: transcrever o vídeo pronto (para ver se a narração não cortou nada) e tirar fotos de 5 momentos. Guardar em
`~/Downloads/Estúdio/<Tema>/<AAAA-MM Vídeo>/` com `LEIA-ME.md`, `rascunhos/` (cada versão renderizada, numerada),
`final/` (quando aprovado), `previas/`, `referencia/` (o vídeo original clonado, a legenda e a transcrição) e
`material/`. Nomes: `<Projeto>_<Vídeo>_v<NN>_<OQueMuda>.mp4` e `<Projeto>_<Vídeo>_FINAL.mp4`. Abrir o vídeo e dizer o
que foi conferido e o que não (o som é medido, não ouvido). Anotar no `LEIA-ME.md` os prompts usados, por inteiro.
**Nunca publicar nada sozinho.**
