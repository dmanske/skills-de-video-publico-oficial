# Matteo pelo Mundo, EP01: A construção da Estátua da Liberdade

Filme de aventura histórica para a família, horizontal 16:9 (1920×1080, 24 qps), com aparência de cinema e atores
fotorrealistas. Plano do episódio: 7 atos e 28 cenas. Não usa mascote, apresentadora nem formato de Reels dos outros
vídeos, e não tem relação com o jogo de Mac "Matteo pelo Mundo".

**Situação (04/12/2026, noite):** **sequência 1** (C01–C05) aprovada ("perfeito é isso", rascunho 06 → `final/`).
**Sequência 2** (C06–C08) aprovada com a **trilha 2** ("a trilha 2 ficou melhor"): `final/MatteoPeloMundo_EP01_Seq02_FINAL.mp4`
(= rascunho 08) e a versão junta `final/MatteoPeloMundo_EP01_Seq01+02_FINAL.mp4` (= rascunho 10, 77,1 s). As cenas seguintes ainda vão ser animadas por ele no Google Flow.

## Onde está (`~/Downloads/Estúdio/Matteo pelo Mundo/Vídeos/EP01 - A construção da Estátua da Liberdade/`)

| Pasta | O que é |
| --- | --- |
| `final/` | `MatteoPeloMundo_EP01_Seq01_FINAL.mp4` (= 06; 47,3 s), `…_Seq02_FINAL.mp4` (= 08; 29,75 s) e `…_Seq01+02_FINAL.mp4` (= 10; 77,1 s, −13,3 LUFS, pico −1,6) |
| `rascunhos/` | 01 teste do corte 16:9; 02 e 03 só no Mac (VoiceStudio + efeitos sintetizados); 04 e 05 ElevenLabs (trilha 1 e 2); 06 a 05 com o nome certo |
| `material/` | `01_fotos/` C01 a C08 (Flow, 1920×1280) e `02_videos-flow/` C01 a C05 (1280×720, 7,93 s, sem som); `nomes-originais.md` |
| `previas/` | conferência do corte a 8 qps (01), vozes (02, página `index.html`), fotos dos renders (03, 05), comparação local × ElevenLabs (04), pronúncia do nome (06) |
| `trabalho/` | `videos-16x9/` (cenas cortadas), `roteiro/`, `audio/` (narração, trilha, efeitos), `hyperframes/seq01/` (o projeto), `mapa-de-cenas.md` |

## A sequência 1, cena por cena

| Tempo | Cena | Narração (Adam Borges) | Efeitos |
| --- | --- | --- | --- |
| 0–5,5 s | Título "Episódio 1 · Matteo pelo Mundo · A Estátua da Liberdade" (Playfair Display e EB Garamond, dourado sobre preto) | — | só a trilha |
| 5,5 s | C01 quarto: entra e vai à escrivaninha | "Toda tarde, depois da escola, o Matteo entrava no quarto e ia direto para a escrivaninha." | passos na madeira |
| 13,4 s | C02 globo: aponta | "Naquele dia, o dedo dele parou num ponto do outro lado do oceano: Nova York." | globo girando, energia mágica |
| 21,4 s | C03 o globo brilha | "O velho globo começou a brilhar, e o Matteo prendeu a respiração." | energia mágica |
| 29,3 s | C04 portal; clarão em ~35,9 s | "Uma porta de luz se abriu no meio do quarto. Do outro lado, cavalos e carruagens passavam por uma rua de pedra." | portal abrindo, clarão |
| 37,2 s | C05 Paris, a 0,85× (para a fala caber); escurece no fim | "O Matteo atravessou, esperando ver Nova York. Chegou a Paris, no ano de 1876." | cavalos no paralelepípedo, carruagens |

Mistura: narração a −16 LUFS em cada fala; trilha com curva (cheia no título, −6 dB embaixo das falas), 14 a 19 dB
abaixo da voz; final em −13,5 LUFS.

## Como foi feito e o que aprendemos

1. **Corte 16:9.** O Flow animou fotos 3:2 dentro do quadro 16:9: C02, C03 e C05 vieram com faixa preta de 100 px
   de cada lado. Corte igual nas 5 (`crop=1080:608:100:56,scale=1920:1080:flags=lanczos`), conferido em 188/188 quadros.
   Para as próximas: animar já a partir da foto em 16:9.
2. **Local × ElevenLabs.** Primeiro tudo no Mac, de graça: VoiceStudio ("Portuguese Explainer" e uma variação grave),
   efeitos sintetizados em Python (`trabalho/audio/04_efeitos/sintetizar_efeitos_locais.py`) e o banco Pixabay do
   OpenMontage. O Daniel preferiu a ElevenLabs, "mais profissional". As falas do VoiceStudio vieram com volumes
   diferentes (até 4,5 dB): normalizar cada fala antes de montar.
3. **Voz.** O Daniel queria a voz do canal Fatos Desconhecidos. O narrador é pessoa real: não clonamos (nem
   localmente, nem "só para testar"). Medimos o estilo (118 Hz, ~3 palavras/s) e comparamos 14 vozes da biblioteca; a
   mais parecida nos números foi a Wesley Bessa, mas ele escolheu o **Adam Borges** (`ZqE9vIHPcrC35dZv0Svu`,
   `eleven_multilingual_v2`, estabilidade 0,5, similaridade 0,75, estilo 0,25).
4. **Nome.** Escrito "Matteo", a voz lê "Matel"/"Matheus". No texto para a voz vai **"Mateu"** (igual ao jogo); na
   tela continua "Matteo". Conferir pela transcrição; se sair "Matheus", outra semente (usada: 21 na fala de Paris).
5. **HyperFrames.** Uma variável com `data-var-src` passa por cima do `src`: trocar a trilha só pelo `src` gerou duas
   versões idênticas. Véus (clarão, escurecer) precisam de `opacity: 0` no CSS, senão a conferência acusa que cobrem o
   filme. Toda `<audio>` com `data-duration`, senão a conferência acha que vai até o fim.

## Prompts por inteiro

**Trilha (ElevenLabs Music, `music_v1`, 47 s, 2 versões; escolhida a 2):**
> Orchestral cinematic score for a family adventure film, no vocals, 47 seconds. 0 to 6 seconds: dark and mysterious opening, soft low strings and a single celesta motif under a title card. 6 to 21 seconds: warm and curious, gentle woodwinds, harp and pizzicato strings as a boy enters his bedroom and points at an old globe. 21 to 29 seconds: wonder and magic, shimmering celesta, glockenspiel and airy choir-like pads as the globe begins to glow. 29 to 36 seconds: building tension, rising strings, timpani rolls and a crescendo as a portal of light opens. 36 to 47 seconds: a warm triumphant brass and full orchestra reveal of 19th century Paris, then a soft gentle ending.

**Efeitos (ElevenLabs `sound-generation`, `prompt_influence` 0,4):**
- Passos (4,5 s): "Footsteps of a small child in sneakers walking slowly across old creaky wooden floorboards in a quiet bedroom, seven steps, close perspective, no music"
- Globo girando (3,5 s): "Antique wooden desk globe spinning on its brass axis, soft rotating whir and a gentle creak, quiet room"
- Energia mágica (8 s): "Magical shimmering energy, sparkling glitter twinkles and a warm rising hum, fantasy family film, gentle and wondrous"
- Portal abrindo (6,5 s): "Magical portal opening in a room, deep swirling airy whoosh slowly building in intensity, glowing hum, fantasy film"
- Clarão (3 s): "Bright magical flash burst, big airy whoosh into shimmering sparkle tail, fantasy transition"
- Cavalos (8 s): "Horses trotting on a cobblestone street, clear hooves clip-clop, 19th century city, passing by"
- Carruagens (8 s): "Old horse-drawn carriages with wooden wheels rolling over cobblestones, creaking, distant crowd chatter in a 19th century Paris street"

## Custo

Só ElevenLabs (créditos do plano Starter, sem cobrança à parte): ~2.180 créditos no total (testes de voz e de
pronúncia, narração, 7 efeitos, 2 trilhas). Usados no mês: 27.033 → 29.214; sobram 26.318 (renova em 09/12).
Flow: as animações foram feitas pelo Daniel. Nenhum outro serviço.

## Sequência 2 (C06 a C08)

Texto da narração e prompt da trilha escritos pelo Daniel; mesmo padrão técnico da sequência 1; sem abertura e sem
fade-out final. Orçamento mostrado antes ("ok"): 1.000 a 1.450 créditos; gasto real: **1.146**.

| Tempo (na sequência 2) | Cena | Narração (Adam Borges, 1ª tomada) | Efeito |
| --- | --- | --- | --- |
| 0–9,81 s | C06 Laboulaye no escritório (vídeo a 0,8×) | "Tudo começou em mil oitocentos e sessenta e cinco, quando um francês teve uma grande ideia: presentear os Estados Unidos com uma estátua." (9,0 s) | biblioteca: papel e madeira |
| 9,81–19,62 s | C07 Bartholdi no ateliê (0,8×) | "Para transformar esse sonho em realidade, o escultor francês Auguste Bartholdi começou a desenhar um monumento gigantesco." (8,7 s) | oficina: papel, lápis, ferramentas |
| 19,62–29,75 s | C08 a maquete de gesso (0,775×) | "Ela representaria a amizade entre os dois países e a liberdade. Mas como transformar aquela pequena maquete em uma estátua gigante?" (9,6 s) | oficina calma, gesso na mesa |

- Vídeos do Flow já vieram em 1920×1080 sem faixa preta (animados a partir de imagem 16:9).
- Trilha (ElevenLabs Music, `music_v1`, 30 s, 2 versões; **escolhida a 2**), entrada de 0,8 s; 12,6 a 14,1 dB abaixo da voz. Prompt:
  > Orchestral cinematic score for a historical family adventure film, approximately 30 seconds, instrumental, no vocals. This is a seamless continuation of an existing magical adventure soundtrack. 0–10 seconds: warm intellectual curiosity, gentle woodwinds, soft strings and delicate piano as a great historical idea is introduced. 10–20 seconds: artistic discovery, light pizzicato strings, harp and expressive woodwinds as a sculptor presents his drawings. 20–30 seconds: growing wonder, shimmering celesta and gradually rising orchestral strings as a child discovers a miniature model of a monumental statue. End with an unresolved musical phrase suggesting that an extraordinary construction adventure is about to begin. No dramatic final ending. Maintain a warm, elegant, historically inspired family adventure atmosphere.
- Efeitos (`sound-generation`, 8 s, `prompt_influence` 0,4): "Quiet old 19th century library study ambience, soft rustling of paper documents being moved on a wooden desk, a discreet creak of old wood, very calm" (−9 dB); "19th century sculptor's workshop ambience, large paper sheets being unrolled, pencil sketching on paper, soft clink of metal tools, distant hammering and work activity" (−9 dB); "Calm sculptor's workshop ambience, a small plaster statue gently set down on a wooden table, soft room tone, distant quiet workshop activity" (−10,5 dB).
- A "elevação de descoberta" da C08 veio da própria trilha (o prompt pede cordas subindo nos 20–30 s).
- Versão junta (77,1 s): `concat` do FFmpeg com o arquivo final da sequência 1 sem mudança (PSNR 47,7 dB contra o
  original) + a sequência 2, que volta do escuro. Final −13,3 LUFS, pico −1,6.
- Projeto: `trabalho/hyperframes/seq02/`. Custo real da narração: ~0,4 crédito por caractere (histórico da ElevenLabs).
