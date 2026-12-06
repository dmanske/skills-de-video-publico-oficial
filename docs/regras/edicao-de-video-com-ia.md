---
tipo: solução
atualizado: 2026-12-01
---

# Edição de vídeo com IA (editonny, HyperFrames, OpenFilm, Herk Edit Kit, OpenMontage)

> Solução reaproveitável entre projetos. Os caminhos usam o repositório do GitHub (`dmanske/<repo>:<caminho dentro dele>`), nunca a pasta local, que muda de Mac para Mac; a pasta local de cada repositório está em `Referências/catalogo-github.md`. Máximo de ~6.000 bytes.

## Para que serve

Fazer e editar vídeo de divulgação (Reels, anúncio, aula, vídeo do produto) conversando com o Claude. O Daniel vai trabalhar bastante com vídeo (01/12/2026: "uma coisa que tá me interessando muito agora que nós vamos começar a trabalhar bastante"). Fonte da lista: Reels do @fabianocarvalhojr (30/11/2026, em `~/Downloads/Instagram/fabianocarvalhojr/`); endereços achados pelo GitHub.

## Quem já tem

| Projeto | O que tem | Desde | Onde está | Estado |
| --- | --- | --- | --- | --- |
| (todos, global) | `editonny` 1.1.0 instalada e atualizada sozinha em todo Mac (`atualizar-editonny.sh`); por baixo usa o HyperFrames 0.8.179 | 2026-12-01 | `Projetos/regras/atualizar-editonny.sh` | em uso |
| (todos, global) | Skills do HyperFrames (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `slideshow`) e a skill `openfilm`, pelo `npx skills` (os outros Macs instalam sozinhos) | 2026-12-01 | `Projetos/regras/skills/skill-lock.json` | instalado |
| MacBook Air | App **OpenFilm 0.5.2** em Aplicativos (GitHub `openfilm/openfilm`, resumo SHA-256 igual ao publicado, assinado e aprovado pela Apple). Outros Macs: baixar `OpenFilm-arm64.dmg` (Apple) ou `OpenFilm-x64.dmg` (Intel) das versões do GitHub | 2026-12-01 | `/Applications/OpenFilm.app` | instalado |
| GoFans Oficial | Reels de caravana completo: narração (ElevenLabs), mascote falando (Higgsfield Wan 3.0), cenas em vídeo de IA, mapa de satélite animado, legenda palavra por palavra, prévia de todas as telas antes de montar | 2026-12-01 | `dmanske/gofans-oficial:docs/divulgacao/reels-fla-chape-2026-12/README.md` e `docs/design/opcoes-reels-caravana/` (prévias); projeto HyperFrames em `~/Downloads/Estúdio/Caravanas Neto Tours/Vídeos/Reels Fla x Chape/trabalho/project/reels-v5/` | em uso |
| MacBook Air | **Herk Edit Kit** (`10511e5`, 11 de 11 testes ok) e **OpenMontage** (`2e003e6`, Python 3.10 próprio em `.venv`, voz offline Piper; 36 de 164 ferramentas prontas sem chave, o resto pede chave de serviço pago) em `~/Documents/Video-IA/`, instalados pelo Daniel com o bloco do Claude (a trava de segurança barrou o Claude). Outros Macs: mesmo bloco (`git clone --depth 1` + `npm ci && npm run setup` no Herk; `make setup` no OpenMontage) | 2026-12-01 | `~/Documents/Video-IA/` | instalado |

## As ferramentas (conferido em 01/12/2026)

| Ferramenta | Oficial | O que faz | Custo e dados | Para nós |
| --- | --- | --- | --- | --- |
| **editonny** | `soumatheusgomes/editonny` (MIT) | Edita o vídeo que você gravou: corta pausas e erros, legenda, cenas (145 prontas), formato de Reels. Tudo por conversa (`/editonny`) | Grátis, tudo no Mac (transcrição local) | **Base: já instalada.** Começar sempre por ela |
| **HyperFrames** | `heygen-com/hyperframes` (Apache-2.0, ~94 mil estrelas, da HeyGen) | Motor de animação: o Claude escreve a animação em HTML e ele vira MP4 (gráficos, títulos, telas animadas). Tem skills próprias: `reverse-any-video` (refaz um vídeo de referência), `slideshow`, `media-use`, `figma` | Grátis, local | **Já usado por dentro da editonny.** As skills dele valem para animação feita do zero (ex.: números do GoFans animados). Instalação: `npx skills add heygen-com/hyperframes`, grupo "Core Skills" |
| **OpenFilm** | `openfilm/openfilm` (MIT, ~10 mil estrelas, criado em 10/2026) | O agente monta o vídeo **e você vê e mexe numa linha do tempo de verdade** (cortar, mover, trocar texto, cor), apontando o trecho e pedindo a mudança. App de Mac/Windows ou skill. Exporta para Final Cut, Premiere e DaVinci | Grátis; músicas, efeitos e vozes grátis inclusos. Novo (2 meses) | **O que mais complementa:** a editonny é só conversa; o OpenFilm dá a tela para ajustar à mão. Testar o app |
| **Herk Edit Kit** | `nateherkai/herk-edit-kit` (MIT, ~3,3 mil estrelas) | 15 skills de edição (cortar silêncio, achar erro, legenda, B-roll, música) + 406 cartões de animação prontos + o "playbook" de edição do Nate Herk | Transcrição padrão é paga (ElevenLabs); dá para usar Whisper local. Geração de imagem paga (Kie.ai), opcional | **Repete a editonny** no principal. Vale como **referência de estilo** (playbook e os 406 cartões), não como instalação |
| **OpenMontage** | `OpenMontageInc/OpenMontage` (AGPL-3.0, ~85 mil estrelas) | Produz vídeo do zero: pesquisa, roteiro, gera imagens/vídeos com IA, narração, montagem. Corta vídeo longo em vários curtos. Parte de um vídeo de referência ("faz um igual a este Reels, sobre outro assunto") e mostra o custo antes | Caminho grátis (banco de imagens livres) ou pago por cena (Veo, Kling, vozes do Google). Python + muita coisa | **Para depois:** quando quisermos vídeo sem gravação própria (anúncio animado, explicação). Sempre olhar o custo que ele mostra antes. AGPL: usar como ferramenta, nunca copiar código dele para o GoFans |

## Modelo recomendado

1. Vídeo que o Daniel gravou → `/editonny`.
2. Quer ajustar à mão, vendo a linha do tempo → OpenFilm (app).
3. Animação, gráfico, número animado, vídeo de lançamento sem gravação → skills do HyperFrames.
4. Vídeo inteiro gerado por IA ou cortes de vídeo longo → OpenMontage, com o custo aprovado antes.

## Qual Reels fazer (os 4 formatos testados em 01/12/2026, caravana Fla × Chape do GoFans)

**Atalho:** a skill `reels-caravana` (`/reels-caravana`) faz tudo isto com os moldes prontos.

Todos em `dmanske/gofans-oficial:docs/divulgacao/reels-fla-chape-2026-12/` (README com o passo a passo de cada um) e
projetos HyperFrames em `~/Downloads/Estúdio/Caravanas Neto Tours/Vídeos/Reels Fla x Chape/trabalho/project/` (só no MacBook Air). Escolher pelo pedido:

| Pedido do Daniel | Formato | Versão-modelo | Custo aproximado |
| --- | --- | --- | --- |
| "Usa o meu vídeo", ele aparecendo | Gravação dele, cortada, com fundo removido e animações atrás; voz dele ou trocada (ElevenLabs, troca de voz) | v3 (`reels-v3`) | troca de voz: poucos créditos ElevenLabs |
| Só narração, sem ninguém na tela | Narrador (ElevenLabs) + animação: escudos, mapa, fotos, cartão final | v2 (`reels-v2`) | ~0 Higgsfield |
| **Mascote** | Personagem gerado (Nano Banana 2) falando (Wan 3.0 com o áudio) + cenas em vídeo de IA; mascote no canto | **v6 aprovada** (`reels-v5`) | ~70 (mascote 23 s) + 15 por cena de 5 s |
| **Apresentadora** (estilo @tiagolemosx) | Pessoa gerada no Gemini (pelo Daniel) falando em vários ângulos (Wan 3.0) + cartões escuros com laranja em cima e ela no quadro embaixo; no mapa, ela recortada na frente | **v7 aprovada** (`reels-v7`) | ~115 (5 trechos dela + 3 cenas) |

**Modelos usados (01/12/2026), por parte do vídeo:**

| Parte | Ferramenta e modelo | Detalhe | Custo |
| --- | --- | --- | --- |
| Narração | ElevenLabs `eleven_v3` | Voz masculina: **Matheus** (`36rVQA1AOIPwpA3Hg1tC`). Voz feminina macia: **Carla** (`ZP7ctTmcovXNUmOj695o`), acelerada com ffmpeg `atempo=1.488`. Grafar "Blumenáu" e "Gô Fans" para acertar a pronúncia | caracteres ElevenLabs |
| Troca da voz do Daniel | ElevenLabs Speech to Speech `eleven_multilingual_sts_v2` | mantém o ritmo (boca bate); a voz volta ~10 dB mais baixa, normalizar | poucos créditos |
| Trilha | ElevenLabs Music | samba de estádio, 128 bpm, instrumental (prompt no `divulgacao.md` do GoFans) | créditos ElevenLabs |
| Efeitos | ElevenLabs Sound Effects | ônibus, "plim" dos pinos, torcida, whoosh, riser | créditos ElevenLabs |
| Fotos de cena | Higgsfield **GPT Image 2.6** (`gpt_image_2_6`, 9:16, 2k, high) | Maracanã, ônibus na estrada, Rio, festa; foto real como referência quando é lugar real | 2 por imagem |
| Mascote | Higgsfield **Nano Banana 2** (`nano_banana_flash`) | personagem 3D em fundo cinza liso, sem logo | 1,5 por imagem |
| Apresentadora | **Gemini** (o Daniel gera) | mesma pessoa em vários ângulos + uma em fundo verde chroma key | grátis |
| Personagem ou pessoa falando | Higgsfield **Wan 3.0** (`wan3_0`, 1080p, imagem como referência + trecho da voz como áudio) | até ~15 s de áudio por vez; conferir o atraso de cada trecho | ~3 por segundo |
| Foto que vira vídeo (cena) | Higgsfield **Wan 3.0** (`--start-image`, 5 s, 1080p, sem áudio) | drone, torcida, festa; olhar o fim (a festa virou o Milan) | ~15 por cena |
| Não usar no plano Starter | Seedance 2.5 (exige o Pro); Seedance 2.0 só até 15 s | — | — |
| Recorte de fundo | HyperFrames `remove-background` (local) | bom para pessoa; para mascote ou fundo verde, máscara pela cor do fundo (ffmpeg) | grátis |
| Mapa | Esri World Imagery (`export` do ArcGIS) + HyperFrames | satélite grátis; crédito "Esri, Maxar, Earthstar Geographics" na tela | grátis |
| Montagem e render | HyperFrames 0.10.4 (+ editonny para cortar gravação) | 1080×1920, 30 fps, −14 LUFS | grátis |
| Transcrição e conferência | Whisper local (`large-v3-turbo`, da editonny) | transcrever antes e conferir a fala no vídeo pronto | grátis |

Limites do plano Starter da Higgsfield: no máximo 2 gerações ao mesmo tempo; pedido que falha não cobra. A conta é
compartilhada com a conversa das artes da Neto Tours (GPT Image), então o saldo cai também por lá.

**Sempre, em qualquer formato:**
1. Transcrever a fala antes de tudo (se houver gravação).
2. **Prévia de todas as telas** numa página (um quadro de celular por cena, legenda, personagem e área do Instagram) e
   o ok do Daniel **antes** de gastar crédito ou renderizar (regra geral).
3. Pesquisar o jogo (data, horário, situação do campeonato) antes de escrever o roteiro.
4. Para o que não é Neto Tours/GoFans: foto real do clube quando houver jogador (a IA desenhou o Milan); nada de logo
   desenhada pela IA na roupa.
5. Conferir no arquivo final: volume (−14 LUFS), a fala transcrita de novo, a sincronia da boca de cada trecho e
   quadros do começo ao fim.
6. "O que inclui" da Neto Tours é fixo (memória do projeto): ônibus leito master, passeio na Gávea, ingresso, tour pelo RJ.

## Conferência do vídeo (antes de montar e antes de entregar)

Regra geral desde 02/12/2026 (Reels do Claude Code: na v3 o rosto ficou baixo, a legenda em cima da cabeça e a
música só 6 dB abaixo da voz, e isso só apareceu no vídeo pronto). Molde e scripts:
`Projetos/regras/skills/reels-clone/modelos/conferencia/` desta vault.

**Antes de montar:** uma página (`previa-conferencia.html`, com abas) aprovada aba por aba.

1. **Enquadramento.** Copiar o projeto para o scratchpad com links para `assets/`, `compositions/` etc., mudar só o
   `object-position` (ou o recorte) em cada cópia e fotografar 4 momentos com
   `npx hyperframes@<versão> snapshot --at 2.3,30,45,75 --no-end -o <pasta> .`. Ver também os vídeos de origem a cada
   2 s (ffmpeg `fps=1/2,tile=8x1`), porque a pessoa muda de altura de um trecho para outro. Conta útil: vídeo 480×854
   esticado para 1080 de largura = 2,25×; com o painel de 960 px de altura sobram 961 px, e `object-position: 50% X%`
   desloca X% disso.
2. **Legenda.** `frases-longas.py compositions/legendas.html` lista as frases mais compridas e dá o `--at` para
   fotografá-las. Legenda na emenda de duas metades tampa a cabeça; no bege, centralizar no espaço à esquerda do
   mascote (`width` menor no `.lg`). Embaixo, no peito, cai na área que o Instagram cobre.
3. **Elementos.** Mascote só quando combina com o tema: o **Faísca** (mascote da Central, `Estúdio/Acervo/Mascotes/Faisca.svg`) em vídeo sobre o Claude ou tutorial de IA; o urubu na caravana da Neto Tours. Não é padrão de todo vídeo (Daniel, 02/12/2026). Foto de perto (`snapshot --zoom x,y,w,h`) do mascote, da logo e da tela final.
4. **Som.** `medir-som.sh <narração> <trilha> <volume no projeto>` mede voz e música (total e em trechos de 3 s) e diz
   o volume certo para a música ficar 14 dB abaixo da voz. Meta: 12 a 15 dB abaixo, inclusive na fala mais baixa.
5. **Custo:** o que é local e o que gasta crédito.

**Depois de renderizar:** `medir-som.sh ... <video.mp4>` (meta: perto de −14 LUFS e pico abaixo de −1). Se o render
sair baixo (o HyperFrames entrega ~−23 LUFS), subir o volume com limitador:
`ffmpeg -i v.mp4 -c:v copy -af "aresample=192000,volume=<dB>,alimiter=limit=0.79:attack=3:release=60:level=false,aresample=48000" -c:a aac -b:a 192k saida.mp4`
(o `loudnorm` em uma passada deixou o pico em −0,4, e com pico limitado ficou em −16,6). Depois: fotos de 5 momentos,
a fala do vídeo pronto transcrita e a cópia para `~/Downloads/Estúdio/<Tema>/<AAAA-MM Vídeo>/rascunhos/` com o
`LEIA-ME.md` atualizado.

## Google Flow (Veo) pelo flow-mcp (02/12/2026)

Segunda forma de gerar vídeo, além da Higgsfield: `github.com/GTAI-1/flow-mcp` comanda o Google Flow por um Chrome
próprio logado na **conta Google secundária Pro** do Daniel (créditos do plano, não a API). Auditado antes de rodar
(só Google/Hugging Face/local; não lê cookie). Instalado em `~/flow-mcp`, ligado em `~/.claude.json` (`mcpServers.flow`),
sessão em `~/.flow-mcp/chrome-profile`. **O Veo cria a própria voz**: a boca já casa, mas não é a voz da Keren. Passo a
passo, uso e riscos: `dmanske/skills-de-video-publico-oficial:docs/GOOGLE-FLOW.md`.
**Lições do primeiro vídeo inteiro (02/12, Reels faisca-reels terracota):** pessoa falando = **Omni 1.2 Flash 720p** com a foto
como primeiro quadro e a duração do tamanho da fala (o Veo trocava o rosto no fim e fala ~2 palavras/s); acelerar 1,2–1,3×;
o **Daniel gera e baixa na tela do Flow** e eu passo prompt + caminho da foto (o flow-mcp baixou vídeos de outro projeto e
gerou sem a foto); achar os downloads pela fala (Whisper). Para fixar a voz: clone instantâneo na ElevenLabs do áudio do
próprio vídeo e alinhar a boca com `alinhar_boca.py` (âncoras ≥ 0,5 s). Montagem: `dmanske/skills-de-video-publico-oficial:projetos/claude-code-e-ia/2026-12-faisca-reels-divulgacao/omni/`.

## Computador novo ou formatado

Tutorial completo: `dmanske/skills-de-video-publico-oficial:docs/COMPUTADOR-NOVO.md`. Em resumo: entrar na conta Apple
(iCloud traz a cópia do Estúdio), rodar o `configurar-mac.py` da vault (regras, skills, ferramentas; o `ajustar-mac.py`
chama o `espelhar-estudio.sh`, que traz o Estúdio do iCloud para `~/Downloads/Estúdio`) e entrar de novo na Higgsfield
e na ElevenLabs. No dia a dia, o Daniel trabalha na pasta local e o iCloud é a cópia de segurança espelhada sozinha.

## Onde guardar (desde 02/12/2026)

`~/Downloads/Estúdio/<Tema>/<AAAA-MM Vídeo>/` (local, cópia no iCloud) com `LEIA-ME.md`, `final/`, `rascunhos/` (todas as versões, numeradas),
`previas/`, `referencia/` (no clone, o vídeo original) e `material/`. Projeto de trabalho em `~/Downloads/editonny/`.

## Lições e armadilhas

- 2026-12-02 (zoeira "Tá tranquilo"): para pôr a **voz de outra pessoa** num vídeo que já fala (Omni, Higgsfield), usar o **trocador de voz da ElevenLabs** (speech-to-speech, `eleven_multilingual_sts_v2`, clone instantâneo de ~1 min de áudio) **sobre a fala do próprio vídeo**: troca só o timbre e mantém o tempo, então a boca continua certa. Clonar e gerar a fala do zero (texto → voz) ficou "horrível" na Claudinha. Trocar só o trecho da fala, para risadas de fundo não virarem a voz da pessoa. Plano Starter: saída `mp3_44100_128` (a de 192 kbps é recusada). Efeitos sonoros curtos (plim, arranhão, grilos, pancada, caneta) saem da mesma conta (`/v1/sound-generation`, ~15 créditos cada). Modelo: `dmanske/skills-de-video-publico-oficial:projetos/zoeira-e-amigos/2026-12-gremio-ta-tranquilo/`.
- 2026-12-01: o vídeo do Fabiano não mostra endereços; os oficiais foram achados pelo GitHub (OpenFilm só pelo nome exato `openfilm`). Há cópias e "kits" de terceiros com os mesmos nomes: usar só os da tabela.
- Ferramenta com geração paga (OpenMontage, Herk com Kie.ai/ElevenLabs): chave só no `.env`, custo mostrado antes de gerar.
- Vídeo pronto vai para `~/Downloads/Estúdio/<Tema>/<AAAA-MM Vídeo>/` (desde 02/12/2026; antes, `docs/divulgacao/` do projeto) e uma linha no `divulgacao.md` da vault, com o prompt usado.
- Mesma pasta: Reels do @enkywebstudio (29/11), sem legenda: site de café com animação 3D (xícaras e líquido em movimento) num notebook. É o estilo da `motionsites-web-builder` (landing), não edição de vídeo.

- 2026-12-01: Reels do @tiagolemosx (anúncio do curso "CyberMask", em `~/Downloads/Instagram/tiagolemosx/`): legenda palavra a palavra, cortes, fundo removido e cenário 3D atrás da pessoa, casa 3D animada junto com a fala, mapa de documentário com marcações, Terra 3D aberta, editado num estúdio com linha do tempo no navegador (o vídeo não diz qual). Tudo isso dá com o que já temos: editonny (cortes e legenda), HyperFrames (`remove-background`, 450 blocos com mapas e 3D, `style-sampling` de documentário), OpenMontage (`threejs_world`, `green_screen_*`). Ainda não testado na prática; o 3D é o mais trabalhoso.
- As skills do HyperFrames mandam uma nota de avaliação à HeyGen depois de cada vídeo, a não ser que a pessoa diga não: responder não (o vídeo do Daniel não sai do Mac).

- 2026-12-01 (Reels do GoFans): **Higgsfield no plano Starter:** Seedance 2.5 exige o Pro; o Wan 3.0 faz personagem falando com áudio de referência, mas aceita no máximo uns 15 s de áudio (dividir em partes, cortando na pausa); no máximo 2 gerações ao mesmo tempo; imagem 1,5–2 créditos, vídeo de 5 s em 1080p uns 15. Pedido que falha não cobra.
- **Recorte de personagem de IA:** o `remove-background` do HyperFrames é treinado para pessoas e faz um mascote de desenho "piscar" (partes semitransparentes que vão e voltam). Gerar o personagem em fundo cinza liso e recortar pela diferença para esse cinza (ffmpeg `geq` + limiar), juntando com o recorte da IA, deixa firme e com as asas inteiras.
- **Logo na roupa do personagem:** a IA redesenha a logo (letras erradas) e no vídeo ela treme. Pôr a logo verdadeira na tela, ao lado.
- **Cuidado com time:** "camisa listrada vermelha e preta + taça" virou o Milan, com "Emirates" e Adidas. Cena com jogadores: foto real do clube (a Neto Tours tem as fotos em `~/Downloads/Estúdio/Caravanas Neto Tours/Materiais Reutilizáveis/Arte de jogo/Jogadores/`).
- **Troca de voz (ElevenLabs Speech to Speech):** mantém o ritmo, então a boca bate. A chave precisa da permissão ligada, e a voz trocada volta uns 10 dB mais baixa: normalizar antes de mixar. Cortar na pausa certa, porque cortar 0,4 s antes comeu o "Pi" de "Piçarras".
- **Mapa:** satélite real de graça pelo `export` do ArcGIS (Esri World Imagery, em EPSG:4326, casando com a projeção do mapa), com uma imagem detalhada da região que a câmera aproxima e créditos "Esri, Maxar, Earthstar Geographics" na tela.

- 2026-12-01 (Reels v7 do GoFans, apresentadora): **pessoa gerada falando** = foto do Gemini + Wan 3.0 com o trecho da voz como áudio. Cortar a voz na pausa e completar com silêncio até um número inteiro de segundos. **Conferir o atraso de cada trecho** comparando o volume da fala do vídeo com o da voz (`scripts` na conversa: correlação do volume a cada 10 ms); um veio 0,46 s atrasado, corrigido com `data-media-start`.
- **Recorte em fundo verde:** pedir ao Gemini a mesma pessoa em chroma key verde. O `chromakey`/`colorkey` do ffmpeg apagou o microfone preto; o que funcionou foi a máscara por "grau de verde" (`geq`: verde − max(vermelho, azul) < 30 = pessoa) + `despill`.
- **Voz lenta:** a ElevenLabs acelera no máximo 1,2× (`speed`, só no `eleven_multilingual_v2`); para mais, `atempo` do ffmpeg sem mudar o tom.

- 2026-12-01 (Reels v9 do GoFans, trocar o personagem): **colar o personagem recortado por cima do vídeo pronto não
  serve** (a pessoa antiga aparece atrás). O que funcionou: GPT Image 2.6 com a foto da cena antiga + a do personagem,
  "replace the woman in image 1 with the man from image 2" (2 créditos cada; a cena ficou igual). Mostrar 1 foto
  antes de fazer as outras.
- **Clonar voz (com autorização do dono da voz):** clone instantâneo da ElevenLabs aceita poucos segundos; com ~6 s
  sai parecido, não igual. O áudio **sem tratamento** (sem tirar ruído nem normalizar) ficou mais parecido, e o
  `eleven_multilingual_v2` copia o timbre melhor que o `eleven_v3`. Para ficar igual: 1–2 min de fala.
- **Trocar a voz de um vídeo montado:** passar cada tempo (cenas, pinos, títulos, efeitos) da palavra da voz antiga
  para a mesma palavra da nova, por interpolação: `retemporizar_v8.py` em `~/Downloads/Estúdio/Caravanas Neto Tours/Vídeos/Reels Fla x Chape/trabalho/project/reels-v8/dados/`.
  Cortar a legenda na troca de cena (senão fica em cima de fundo claro e a conferência acusa contraste).
- **Volume:** voz clonada veio mais alta (−9,6 LUFS no render); medir sempre e normalizar no fim. Ritmo de uma frase
  (ex.: final mais pausado): gerar cada parte separada e juntar com silêncio; mostrar 3 ritmos.

- 2026-12-01 (clonar Reels de outro perfil, skill `reels-clone`): **"igual esse" é igual** (mesmo roteiro e telas; a v1
  com roteiro próprio e exemplo do Neto foi descartada). Voz: as vozes padrão da ElevenLabs soaram ruins; a escolhida
  saiu da lista das **mais usadas** da biblioteca (`/v1/shared-voices?...&sort=usage_character_count_1y`): Keren
  `33B4UnXyTNbgLmdEDh5P`. Fala no **Wan 3.0 em 480p** (0,75 crédito/s, 1/4 do 1080p). Qualidade aprovada pelo Daniel (02/12: "ficou ótimo assim"). **Mesma roupa no vídeo inteiro:** intercalar
  camiseta preta e branca a cada trecho foi chamado de "erro grave" (02/12); refeito tudo de preta. Animações presas à palavra falada, sempre
  procurando a palavra a partir da tela certa. Caso completo: `~/Downloads/Estúdio/Manda pro Claude/Vídeos/Reels Claude Code edita vídeos/Bastidores/Projeto Técnico/LEIA-ME.md`.

## Ver também

- [[Referências/solucoes/referencias-de-design|referencias-de-design]] (MotionSites, 21st.dev); skills `editonny`, `motionsites-web-builder`, `higgsfield-generate`.
