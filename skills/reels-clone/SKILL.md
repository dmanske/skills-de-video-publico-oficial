---
name: reels-clone
description: Clona um Reels de referência do Instagram (outra pessoa ou perfil) num vídeo do Daniel com o mesmo formato, os mesmos passos, as mesmas telas e a mesma fala, trocando só quem aparece (o Daniel, uma modelo ou um personagem gerado por IA) e a voz, em português e, se pedir, em inglês. Transcreve e decompõe o original, gera a pessoa no cenário (Higgsfield GPT Image), a voz (ElevenLabs), a pessoa falando (Wan 3.0 480p) e refaz as telas animadas no HyperFrames, presas a cada palavra falada. Use quando o Daniel digitar /reels-clone ou disser "quero fazer um vídeo igual esse", "clona esse Reels", "faz igual ao da fulana trocando o personagem", "troca a pessoa desse vídeo por mim/pela modelo".
---

# Clonar um Reels de referência

Escreva em português do Brasil, curto, sem termo técnico. Valem as regras gerais de vídeo (transcrever antes; prévia
antes de gastar crédito) e a skill `hyperframes` para montar. Caso feito e aprovado: Reels "Deixa o Claude Code editar
seus vídeos" (clone da @larissagomes.ia, 01/12/2026), tudo em `~/Downloads/Estúdio/Manda pro Claude/Vídeos/Reels Claude Code edita vídeos/Bastidores/Projeto Técnico/`
(`LEIA-ME.md`); índice e prompts em `Referências/divulgacao-avulsa.md` da vault. Moldes em `modelos/` desta pasta.

- **A boca não pode mexer sem voz:** a Higgsfield recebe cada fala completada com silêncio até segundo inteiro e, nesse
  silêncio, inventa movimento de boca. A cena em que a pessoa aparece **acaba 0,15 s depois do fim da voz** (medido com
  `silencedetect`), e se a cena precisar durar mais (ex.: cartão final), o resto mostra o **quadro congelado** de boca
  fechada. Conferir com `modelos/conferencia/conferir_boca_muda.py index.html` (falha se sobrar mais de 0,2 s). Medir
  o "atraso" pelo som do vídeo da Higgsfield **não** prova a boca: o som dele é a nossa voz **esticada** (às vezes com palavra repetida ou pronúncia
  estranha). **Alinhar a boca à voz limpa:** transcrever o som do vídeo e a voz original com tempo por palavra e rodar
  `modelos/conferencia/alinhar_boca.py <n> <atraso>`, que estica/encolhe o vídeo palavra por palavra (gera
  `v<n>_k.mp4`); usar esse vídeo com a voz original. Nunca usar o som da Higgsfield no final.

## 0. Entender o pedido (o erro que já aconteceu)

**"Igual esse" = mesmo roteiro, mesmos passos, mesmas telas e cores.** Só troca a pessoa e a voz. Não inventar um
roteiro "do jeito do Daniel" nem pôr exemplo de outro trabalho (na v1 entrou o Reels do Neto e o Daniel reclamou: "não
tem nada a ver"). Se a resposta dele for ambígua ("o meu jeito" e "o mesmo" na mesma mensagem), perguntar de novo
antes de gastar.

## 1. Decompor a referência (sem custo)

- Achar o vídeo em `~/Downloads/Instagram/<perfil>/<código>/` (vem com a legenda do post `.txt`).
- Organizar a pasta de trabalho: `00-referencia/`, `01-roteiro/`, `02-vozes/`, `03-fotos/`, `04-versoes/vN-.../`,
  `exports/`, `LEIA-ME.md`.
- **Transcrever a fala inteira.** Com música alta o Whisper repete uma frase ou pula trechos: filtrar a voz
  (`highpass=f=120,lowpass=f=6000,afftdn=nf=-25,loudnorm`), `--condition-on-previous-text False` e, se faltar um trecho,
  transcrever só ele à parte.
- 1 quadro por segundo numa grade + 3 quadros em tamanho real: anotar o layout (onde fica a pessoa, o painel, a legenda),
  as telas de cada passo, as trocas de título no meio do passo, as cores e o fecho.
- Mostrar ao Daniel: roteiro, visual e o que dá para fazer, e as perguntas (pessoa por foto ou gravação; idiomas).

## 2. Pessoa no cenário (Higgsfield GPT Image 2.6, 9:16, 2k, `high`, 2 créditos)

- Primeiro uma foto da cena com qualquer pessoa (vira a "imagem 1"); depois a pessoa certa nela: "Image 1 shows the
  scene… Images 2–4 are the person… Recreate image 1 exactly… but the person must look exactly like…".
- **Pessoa real:** usar selfies reais como referência e escrever "do not slim or beautify"; foto gerada por outra IA
  (Venice) como referência deixa a pessoa mais magra e "arrumada" (o Daniel não se reconheceu).
- **Modelo/personagem de IA:** sem chapéu, roupa lisa (camiseta), mãos fora do quadro como se o celular estivesse num
  tripé. Foto de selfie com o braço esticado (o ChatGPT costuma fazer) atrapalha a IA na hora de falar.
- **Texto caprichado:** legenda e texto na tela sempre com maiúscula no começo e pontuação no fim, cortados em frase
  inteira; legenda no tempo da primeira palavra (pedido do Daniel, 02/12/2026).
- **A pessoa usa a mesma roupa no vídeo inteiro**, em todos os trechos de fala, a não ser que o Daniel peça outra
  coisa. Na v3 do Reels do Claude Code eu intercalei camiseta preta e branca por conta própria e o Daniel achou um
  "erro grave" (refazer custou ~28,5 créditos). Gerar todos os trechos com a mesma foto.
- Sempre 1 foto primeiro, comparação lado a lado aberta no Mac, e só depois as outras.

## 3. Voz (ElevenLabs, chave em `~/.config/legendagem-ptbr/elevenlabs.env`, sem imprimir)

- As vozes prontas padrão (Sarah, Jessica, Carla rápida) o Daniel achou "muito ruins". **Procurar as mais usadas** na
  biblioteca: `GET /v1/shared-voices?language=pt&gender=female&sort=usage_character_count_1y`, adicionar as 4–5 do topo
  (`POST /v1/voices/add/{public_owner_id}/{voice_id}`), gerar o mesmo trecho com cada uma, deixar o Daniel ouvir e
  apagar as não escolhidas (o plano tem 10 vagas).
- Escolhidas: **Keren** `33B4UnXyTNbgLmdEDh5P` (feminina BR, a nº 1 em uso) e **Adam** `pNInz6obpgDQGcFmaJgB` (masculina;
  ótima em inglês). `eleven_multilingual_v2`, estabilidade 0,5, semelhança 0,8, estilo 0,15, `speed` 1,1.
- Clone da voz do Daniel: `QhMERG6DfDwt0Su01NZo` (achada acelerada). Clonar voz de outra pessoa só com autorização dela.
- A referência costuma ser mais rápida: mostrar duas velocidades (`atempo`) e deixar o Daniel escolher (na v2: 1,3×).
- Transcrever a narração final com tempo por palavra (`--word-timestamps True`): é a base de toda a montagem.

## 4. Pessoa falando (Higgsfield Wan 3.0, **480p**: 0,75 crédito por segundo)

**Qualidade padrão, aprovada pelo Daniel em 02/12/2026 ("ficou ótimo assim"): Wan 3.0, 480p, 9:16.** Só subir para
720p/1080p se ele pedir.

- Cortar a narração nas pausas (`silencedetect=n=-40dB:d=0.18`) em partes de até 15 s, completar com silêncio até
  segundos inteiros; subir com `higgsfield upload create`; no máximo 2 gerações ao mesmo tempo (plano Starter).
- Script molde: `modelos/gerar-falando.sh` (foto como `--image`, trecho como `--audio`, `--resolution 480p`).
- Conferir: `python3 ~/.claude/skills/reels-caravana/modelos/conferir-atraso.py vN.mp4 aN.mp3` (deu 0 a 0,05 s) e uma
  grade de quadros de cada vídeo. O ffmpeg às vezes encurta um trecho ao gravar mp3 (12,92 em vez de 13 s): medir a
  duração de cada parte antes de subir.
- Custo de referência: ~60 créditos por idioma num Reels de 75–80 s.

### Outro caminho: pessoa falando pelo Google Flow (Omni 1.2)

Usado no Reels faisca-reels terracota (02/12/2026, final 45): o Omni manteve o rosto da Claudinha do começo ao fim (o
Veo trocava no fim) e as fotos saem de graça. A voz é a do próprio vídeo, não a da Keren (a voz clonada da Claudinha
foi reprovada: "ficou horrível").
- **Imagem eu gero** pelo flow-mcp (`flow_generate`, `type: "image"`, `max_credits: 0`, `download_quality: "upscaled"`).
- **Vídeo o Daniel gera** no Flow: eu passo, num bloco para colar, o prompt em inglês com a fala em português marcada
  segundo a segundo, e fora do bloco o modelo (Omni 1.2), 720p, 9:16, 1 variante, a foto de início (caminho completo) e
  os créditos (3 por segundo em 720p até 10 s; 360p custa um terço). Ele baixa; eu acho os arquivos
  (`~/Downloads` ou `~/.flow-mcp/downloads`), identifico cada um pela fala (Whisper) e renomeio `T1…`, `T2…`.
- Conferir cada trecho a 8 quadros por segundo antes de usar.
- **Montagem:** o esboço no molde `modelos/esboco/` (`cenas.json` + `gerar.py`); depois
  `python3 modelos/flow/prep_flow.py <pasta do esboço> <pasta dos trechos> 1.3` (corta no fim da fala, acelera 1,3×,
  casa as palavras com a legenda), `python3 gerar.py falando A final`, renderizar e
  `modelos/flow/finalizar.sh <render.mp4> <final.mp4>` (−14 LUFS, mede e transcreve). O vídeo começa em 0 s (com 0,2 s
  abria com quadros pretos) e o fim da fala só conta o silêncio que vai até o fim do arquivo (pausa no meio não é fim).
- Voz de outra pessoa num vídeo que já fala (com autorização): **trocador de voz da ElevenLabs** (speech-to-speech)
  sobre a fala do vídeo, que mantém a boca.

## 5. Telas (HyperFrames, sem custo)

- Molde: `modelos/gerar_projeto.py` (gera `index.html`, uma cena por passo, a legenda e o som). Cada passo é uma lista
  de **estados** (início, título, HTML, animações); o tempo de cada animação vem de `ts("palavra", depois)`.
- **Sempre buscar a palavra a partir da tela certa** (`ts('isso', 30)`): "isso" aparece em "Testa isso daqui" e a troca
  de título caiu no segundo 0, com dois títulos um em cima do outro. O mesmo com "bruto", "edite", "precisar", "pede".
- Pessoa: metade de baixo (`top:960px`, 1080×960, `object-fit: cover`) e tela cheia no gancho; legenda numa tarja escura
  com a palavra falada destacada; a legenda sai na troca de cena.
- Área do Instagram: o check acusa o topo do painel acima de 288 px; no vídeo de referência o painel também fica lá em
  cima. Descer tudo deixa bege vazio: ficou em 175 px (decisão visual, combinada com o Daniel).
- Texto ≥ 28 px; laranja `#c15f3c` (o `#d97757` não dá contraste no bege); trilha nova do tamanho do vídeo (ElevenLabs
  Music; se responder `system_busy`, tentar de novo).
- `npx hyperframes check --safe-zone reels` sem erro, fotos de ~19 momentos, estúdio aberto para o Daniel antes do
  arquivo final.

## 6. Inglês

Mesmo projeto copiado (`projeto-en`), roteiro traduzido, voz em inglês, âncoras `ts()` em inglês e todos os textos das
telas traduzidos (lista de trocas com `assert` para não esquecer nenhum); conferir que não sobrou texto em português.
Mostrar primeiro com os vídeos de fala em português (sem custo) e só gerar a fala em inglês depois do ok.

## 7. Entregar

Antes de montar, a **conferência do vídeo** (regra geral): a página `modelos/conferencia/previa-conferencia.html` desta
skill, com as abas Enquadramento (3–4 alturas em 4 momentos), Legenda (posição e as frases mais
compridas, por `frases-longas.py`), Elementos (de perto), Som (`medir-som.sh`: música 12–15 dB abaixo da voz) e Custo.
O Daniel aprova aba por aba. Passo a passo: "Conferência do vídeo" em `Referências/solucoes/edicao-de-video-com-ia.md`.

Render 1080×1920 30 fps; volume perto de −14 LUFS com pico abaixo de −1 (`medir-som.sh ... video.mp4`; se sair baixo,
volume + `alimiter`, ver a nota); transcrever o vídeo pronto; fotos de 5 momentos. Guardar em `~/Downloads/Estúdio/<Tema>/<AAAA-MM Vídeo>/` (regra geral): `LEIA-ME.md`, `rascunhos/` (cada versão
renderizada, numerada), `final/` (quando aprovado), `previas/`, `referencia/` (**o vídeo original
clonado**, a legenda e a transcrição). Abrir e dizer o que foi conferido e o que não (o som é medido, não ouvido).
Atualizar o `LEIA-ME.md` da pasta de trabalho e a linha em `Referências/divulgacao-avulsa.md` da vault com os prompts.
Não publicar.
