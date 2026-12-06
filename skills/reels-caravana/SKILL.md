---
name: reels-caravana
description: Faz o Reels de divulgação de uma caravana de jogo da Neto Tours (GoFans), vertical 9:16, com narração, mapa do trajeto de satélite, cenas em vídeo de IA, legenda palavra por palavra e cartão final com a logo e o WhatsApp. Pergunta o que muda (jogo, data, preço, embarques, formato), pesquisa o jogo, escreve o roteiro, mostra a prévia de todas as telas antes de gastar crédito e só depois gera (ElevenLabs, Higgsfield) e monta no HyperFrames. Formatos aprovados: mascote urubu (v6) e apresentadora no estilo do @tiagolemosx (v7); também narração só e vídeo do próprio Daniel. Use quando o Daniel digitar /reels-caravana ou disser "faz o Reels da caravana", "vídeo da caravana do jogo X", "Reels do Flamengo x Y", "vídeo de divulgação da viagem".
---

# Reels de caravana (Neto Tours)

Escreva em português do Brasil, curto, sem termo técnico. Siga as regras gerais de vídeo (transcrever antes; prévia de
todas as telas antes de montar) e a skill `hyperframes` para montar.

**Referência completa** (o que deu certo e errado em 01/12/2026, com custo e modelos): vault
`Referências/solucoes/edicao-de-video-com-ia.md`, seções "Qual Reels fazer" e "Modelos usados". Exemplos aprovados:
`dmanske/gofans-oficial:docs/divulgacao/reels-fla-chape-2026-12/README.md`.
**Moldes** (cenas, mapa, legenda e índice, só código): `modelos/mascote/` (v6) e `modelos/apresentadora/` (v7) nesta pasta.

## 1. O que muda (perguntar só isto, de uma vez)

- Jogo (times), campeonato e fase, data e horário. **Pesquisar** antes (WebSearch, fonte oficial ou imprensa) e mostrar a
  fonte: na v1 a data falada estava errada (dia 3, era dia 2).
- Preço (com centavos: "R$ 690,00") ou "sem preço".
- Cidades de embarque. "As de sempre": Blumenau, Gaspar, Itajaí, Piçarras, Joinville, Curitiba (a arte usa também
  Ilhota e Balneário Camboriú; perguntar).
- **Formato** (tabela abaixo). Com GoFans no final ou só Neto Tours.
- Fixo, não perguntar: "o que inclui" (ônibus leito master, passeio na Gávea, ingresso do jogo, tour pelo RJ),
  WhatsApp (47) 99999-9999, lema "Realizando sonhos, criando histórias", logo atual em
  `~/Downloads/Estúdio/Caravanas Neto Tours/Marca/Logo atual/logo-netotours-atual.png`.

| Formato | Quando | Custo aproximado (Higgsfield) |
| --- | --- | --- |
| **Apresentadora** (v7, recomendado) | pessoa falando, estilo @tiagolemosx: cartões escuros com laranja em cima, ela no quadro embaixo; no mapa ela recortada na frente | ~115 créditos |
| **Mascote urubu** (v6) | urubu falando no canto direito embaixo (esquerdo na cena com jogadores) | ~70 + 15 por cena |
| Narração só (v2) | sem ninguém na tela | ~0 |
| Vídeo do Daniel (v3) | ele gravou; corta, recorta o fundo, voz dele ou trocada | só ElevenLabs |

## 2. Roteiro (uns 25 s, ~60 palavras)

Molde aprovado: "Bora pro Maracanã! Quarta, dia 2 de dezembro, tem Flamengo e Chapecoense, e a nossa caravana sai de
Santa Catarina. A partida é em Blumenau, com embarque em Gaspar, Itajaí, Piçarras, Joinville e Curitiba. No Rio,
passeio pelos pontos turísticos. Depois, o Mengão em campo, já campeão, na festa do deca! Garanta já a sua vaga! Neto
Tours Viagens: realizando sonhos, criando histórias." Trocar só o que muda; não inventar fato (preço, título, horário).
Mostrar o roteiro e esperar o ok.

## 3. Voz (ElevenLabs, chave em `~/.config/legendagem-ptbr/elevenlabs.env`, sem imprimir)

- `eleven_v3`. Feminina macia: **Carla** `ZP7ctTmcovXNUmOj695o`, depois `atempo=1.488` para caber em ~25 s.
  Masculina: **Matheus** `36rVQA1AOIPwpA3Hg1tC`.
- Pronúncia: escrever "Blumenáu" e "Gô Fans". Gerar 2–3 tomadas e **transcrever cada uma** (Whisper local da
  `editonny`); usar a que leu tudo certo.

## 4. Imagens (o Daniel faz no Gemini quando é pessoa; mandar os prompts prontos num bloco)

- Apresentadora: a mesma moça em 5 fotos 9:16 (Maracanã, de frente boca fechada, porta do ônibus, Sede Gávea, **fundo
  verde chroma key** para o mapa). Pedir camisa sem patrocinador, se o Daniel quiser evitar marca de terceiro.
- Cenas: torcida na frente do ônibus, festa no Maracanã, Maracanã aéreo à noite, ônibus de drone; interior do ônibus
  leito e ingresso na mão (para o "o que inclui").
- **Jogadores: só foto real do clube** (pasta `~/Downloads/Estúdio/Caravanas Neto Tours/Materiais Reutilizáveis/Arte de jogo/Jogadores/`). Pedir
  "jogadores comemorando" à IA desenhou o Milan com "Emirates".

## 5. Prévia (obrigatória, antes de gastar crédito)

Página HTML em `docs/design/opcoes-reels-<assunto>/` do GoFans: um quadro de celular por cena na ordem do vídeo, com
tempo, fala, título, legenda, personagem e a área do Instagram (linha a 65% da altura); custo em créditos no fim.
Abrir no navegador, fotografar com o Playwright e corrigir texto cortado ou encavalado antes de mostrar. Esperar o ok.

Antes de montar, a **conferência do vídeo** (regra geral): a página `modelos/conferencia/previa-conferencia.html` da
skill `reels-clone`, com as abas Enquadramento (3–4 alturas em 4 momentos), Legenda (posição e as frases mais
compridas, por `frases-longas.py`), Elementos (de perto), Som (`medir-som.sh`: música 12–15 dB abaixo da voz) e Custo.
O Daniel aprova aba por aba. Passo a passo: "Conferência do vídeo" em `Referências/solucoes/edicao-de-video-com-ia.md`.

## 6. Gerar (Higgsfield, `higgsfield` CLI)

- Plano Starter: **no máximo 2 gerações ao mesmo tempo**; Seedance 2.5 exige o Pro. Usar **Wan 3.0** (`wan3_0`, 1080p).
- Pessoa ou mascote falando: subir antes com `higgsfield upload create` (evita erro 520); a foto como `--image`, o
  trecho da voz como `--audio`, cortado **na pausa** e completado com silêncio até um número inteiro de segundos
  (até ~15 s por vídeo). Molde: `modelos/apresentadora/gerar-higgsfield.sh`.
- Cenas: `--start-image`, 5 s, `--generate_audio false`. Olhar o fim de cada uma (a IA pode inventar jogador/marca).
- **Conferir o atraso** de cada trecho falado: `python3 modelos/conferir-atraso.py <video.mp4> <trecho.mp3>`; se
  passar de 0,1 s, usar `data-media-start` com o atraso no vídeo (um veio +0,46 s).

## 7. Montar (HyperFrames, partindo do molde do formato)

- Copiar `modelos/<formato>/` para um projeto novo (`npx hyperframes init` e depois os arquivos), trocar textos e tempos.
- Tempos: transcrever a voz final e usar o tempo de cada palavra (títulos e pinos entram na palavra falada).
- Mapa: satélite Esri pelo `export` do ArcGIS (uma imagem larga e uma detalhada da região, em EPSG:4326) e
  `dados/gerar_cena_mapa.py`; crédito "Imagens: Esri, Maxar, Earthstar Geographics" na tela.
- Recorte: pessoa no fundo verde = máscara por "grau de verde" (verde − max(vermelho, azul) < 30) + `despill`
  (o `chromakey`/`colorkey` apagou o microfone); mascote no cinza = diferença para o cinza + recorte da IA.
- Legenda: palavra por palavra, centralizada, até a linha de 65% (y ≤ 1248); acima da cabeça quando a pessoa está no
  quadro embaixo ou no mapa.
- Cartão final: branco, alto, com logo, "Caravana X × Y", botão "Garanta sua vaga", lema e WhatsApp; vídeo do fundo
  descido para os rostos aparecerem embaixo do cartão.
- Som: trilha ElevenLabs Music baixa (0,18) que sobe no final; whoosh nas trocas, "plim" nos pinos, torcida na festa.

## 8. Conferir e entregar

- `npx hyperframes check --safe-zone reels` sem erro; render 1080×1920, 30 fps; −14 LUFS e pico ≤ −1 dBTP (`medir-som.sh` da skill `reels-clone`); transcrever o
  vídeo pronto (todas as palavras); quadros a cada 0,5 s.
- Entregar em `~/Downloads/Estúdio/Caravanas Neto Tours/<AAAA-MM> Reels <jogo>/rascunhos/` (número de referência no nome) e,
  no fim, mover a pasta de trabalho (`~/Downloads/editonny/<data>-reels-<jogo>/`, bancada escondida) para `trabalho/`
  dentro da pasta do vídeo; abrir, e dizer o que foi conferido e o que não
  (o som é medido, não ouvido).
- Guardar em `~/Downloads/Estúdio/<Tema>/<AAAA-MM Vídeo>/` (regra geral): `LEIA-ME.md`, `rascunhos/` (cada versão
  renderizada, numerada), `final/` (quando aprovado), `previas/`, `referencia/` (o Reels que serviu de modelo) e `material/`;
  tema `Caravanas Neto Tours`. O `LEIA-ME.md` leva roteiro, cenas, modelos e créditos; uma linha no `divulgacao.md`
  da vault com os prompts. (Até 01/12/2026 ia para `docs/divulgacao/` do GoFans.) Dizer os créditos gastos (`higgsfield account status`).
- Não publicar no Instagram nem mandar para ninguém.
