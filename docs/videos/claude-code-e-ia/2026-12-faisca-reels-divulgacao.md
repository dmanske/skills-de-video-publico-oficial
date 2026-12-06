# Reels de divulgação da skill faisca-reels

Reels (~36–45 s) para divulgar a skill pública **faisca-reels**: copiar o *formato* de um Reels que deu certo, com
roteiro próprio. Modelo de IA (camiseta branca no vídeo inteiro), voz da Keren, Faísca no canto, sem música, com
"whoosh" nas trocas e "plim" nos ✓.

**Pasta no Estúdio (desde 02/12/2026, uma pasta por versão):** `~/Downloads/Estúdio/Manda pro Claude/Vídeos/Reels faisca-reels/`
(antes "2026-12 Reels divulgação da skill"). O `LEIA-ME.md` de lá tem a tabela de versões.

| Pasta | Final | Situação |
| --- | --- | --- |
| `1 Branca - voz Keren/` | `FINAL Branca - ela o tempo todo.mp4`, `FINAL Branca - misto.mp4` (eram 18 e 17) | aprovado |
| `2 Ingles/` | `FINAL Ingles.mp4` (era 20) | aprovado |
| `3 Terracota - voz dela/` | `FINAL Terracota.mp4` = **45** (Omni 1.2, voz do próprio vídeo, 1,3×, 39,6 s, sem quadro preto no início) | **aprovado 02/12** ("pode deixar esse aí como final") |
| `4 Terracota - voz Keren/` | `44` (boca alinhada à Keren, 36,4 s) | teste |
| `5 Terracota - mais rapida/` | `42` (1,3×), `43` (1,4×), `45` (1,3× sem quadro preto) | 45 escolhido |
| `6 Terracota - voz clonada/` | `46` (voz "Claudinha (inicio T1)" clonada na ElevenLabs, 45,3 s) | **reprovado** ("ficou horrível"; clone feito com só 4,85 s de fala) |

## Versão terracota (Google Flow, 02/12/2026)

- **Trechos:** 7 vídeos **Omni 1.2 Flash, 720p, 9:16**, primeiro quadro = `~/flow-mcp-out/Claudinha-roupas-2k/clip-04.jpeg`
  (tricô terracota), duração do tamanho da fala (5, 10, 5, 9, 9, 7, 7 s; ~156 créditos + testes). Gerados e baixados
  **pelo Daniel** na tela do Flow (o flow-mcp errou downloads e anexos; ver `docs/GOOGLE-FLOW.md`). Ficam em
  `3 Terracota - voz dela/trechos/T1…T7`.
- **Prompt (o mesmo nos 7, trocando só as falas e os tempos):**
  `NO SUBTITLES, NO CAPTIONS, NO TEXT OF ANY KIND ON SCREEN. One continuous shot, no cuts, no transitions, no dissolves: the picture is the same room and the same woman from the first to the last frame. Static locked-off vertical medium close-up, a fixed camera at her eye level; the framing never changes. The woman in the frame, wearing a terracotta-orange knit sweater for the whole clip, sits in a black gaming chair in a bright home office with a window and green plants, and talks straight into the camera like an upbeat Instagram creator, quick and clear, in Brazilian Portuguese, accurate lip sync, natural hand gestures. 0.0-1.5 s: she starts speaking immediately and asks "Viu um Reels que bombou?". 1.5-3.0 s: she says "Não copia o vídeo.". 3.0-4.4 s: she says "Copia o formato.". 4.4-5.0 s: she smiles and stays silent. She says each line exactly once, word for word, no extra words. No music. Never add subtitles, captions, titles, words or letters anywhere in the picture; any speech is heard only, never written.`
- **Montagem:** `projetos/claude-code-e-ia/2026-12-faisca-reels-divulgacao/omni/` (cópia em `_apoio/trabalho/omni*` no
  Estúdio). `prep_omni.py <pasta> <velocidade>` corta cada trecho no fim da fala (+0,45 s), acelera (vídeo e `atempo`) e
  grava os tempos das palavras (Whisper casado com o texto do roteiro); `gerar.py falando A final`; render HyperFrames;
  `finalizar.sh` leva o volume a −14 LUFS e transcreve.
- **Correções no `gerar.py` desta versão:** o fim da fala só conta o silêncio que vai até o fim do áudio (uma pausa
  depois de "confere o som" cortava o trecho 6 e encavalava a fala com o 7, rascunho 40); o vídeo começa em 0 s (com
  0,2 s abria com ~5 quadros pretos, pedido do Daniel). `alinhar_boca.py` (versões 4 e 6): âncoras com 0,5 s entre si,
  para a velocidade do vídeo não pular de 0,1× a 3,7×.
- **Ritmo medido:** 18 = 3,5 palavras/s; 41 (1,2×) = 3,0 (+18% de tempo); 42/45 (1,3×) ≈ 3,2; 43 (1,4×) ≈ 3,45. O
  Omni emenda as frases (1,9 s de pausas contra 2,7 s no 18), por isso parece mais fluido.
- **Voz clonada (ElevenLabs, IVC):** o "brilho" da voz do T1 (978 Hz) é mais quente que o dos outros trechos
  (1.280–1.385 Hz); o Daniel quer a do início. Clones: `Claudinha (inicio T1)` (`BTB01mPsX3bElsNpyrzq`, 4,85 s de fala) e
  `Claudinha (7 trechos)` (`9M66FJHL9UtzupSnIbvl`, 51 s). Teste da fala 1: o mais parecido com o T1 foi o **início +
  `eleven_multilingual_v2`** (distância de timbre 0,97 contra 2,4–2,9). Áudios em `_apoio/voz-clone/`.

## Versão branca (Higgsfield), antes da reorganização

**Situação (02/12/2026): pronto e aprovado pelo Daniel** ("aprovado os 2"). **Versão em inglês do 18 pronta e aprovada** ("aprovado o do inglês"): `final/FaiscaReels_Divulgacao_ElaOTempoTodo_EN_FINAL.mp4` (rascunho 20; Claudinha de preto, voz da Keren em inglês, telas e legendas em inglês, boca alinhada; 35 s, 29,25 créditos Higgsfield). Os dois formatos viraram finais, com a Claudinha falando de branco (Higgsfield Wan 3.0
480p, 30,75 créditos; boca de 0 a 0,05 s, o trecho final corrigido em 0,28 s), voz da Keren, sem música, efeitos, tela do
Claude no estilo do app: `final/FaiscaReels_Divulgacao_Misto_FINAL.mp4` (misto) e
`final/FaiscaReels_Divulgacao_ElaOTempoTodo_FINAL.mp4` (ela o tempo todo). 36 s, −15,5 LUFS. **Corrigidos em 02/12 (rascunhos 17 e 18):** a boca mexia sem voz no fim de cada trecho e não batia com a voz
(a Higgsfield estica a fala); agora cada cena acaba junto com a voz e o vídeo da boca segue o ritmo da Keren (ver `docs/correcoes/2026-12-02_boca-mexendo-sem-voz.md` do `skills-de-video-publico-oficial`).

| Pasta | O que é |
| --- | --- |
| `final/` | os dois finais (misto e ela o tempo todo) |
| `rascunhos/` | `01` a `13`, numerados em ordem: 01 voz do Mac; 02–05 os 4 primeiros (misto e ela o tempo todo no bege, misto noite neon, misto pop colorido); 06–07 Faísca de volta ao lado da legenda; 08–09 legendas caprichadas (maiúscula, pontuação, frase inteira); 10–11 tela do Claude no estilo do app; 12–13 os primeiros finais (boca mexendo sem voz no fim de cada trecho); 14–15 boca sem voz corrigida; 16 teste com o som da Higgsfield; **17–18 os finais: boca no ritmo da voz da Keren**; 19 esboço em inglês; **20 final em inglês** (opção 3, escolhida pelo Daniel: balão com o pedido, ✓ de cada etapa, "Responder ao Claude…") |
| `previas/formatos/` | a página com os dois formatos e os nomes (abrir `index.html`) |
| `previas/ingles/` | roteiro em inglês lado a lado e as 4 vozes testadas (escolhida a 01, Keren) |
| `previas/pronuncia-reels/` | 5 pronúncias de "Faísca Reels" (não usadas: o problema era o som da Higgsfield) |
| `previas/tela-do-claude/` | as 3 opções de como mostrar o Claude trabalhando (escolhida a 3, app do Claude) |
| `previas/comparar-legendas.png` | a legenda do Reels pronto × a do esboço 06 |

Projeto: `~/Downloads/Estúdio/Manda pro Claude/Vídeos/Reels faisca-reels/Bastidores/Projeto Técnico/trabalho/esboco/` (`python3 gerar.py <misto|falando> <A|B|C>`
e `npx hyperframes@0.10.4 render`). Código e roteiro também em `dmanske/skills-de-video-publico-oficial`,
`projetos/claude-code-e-ia/2026-12-faisca-reels-divulgacao/`.

Próximo: o repositório público `faisca-reels-oficial` (montado no Mac, esperando 4 decisões do Daniel) com um destes
vídeos de demonstração.