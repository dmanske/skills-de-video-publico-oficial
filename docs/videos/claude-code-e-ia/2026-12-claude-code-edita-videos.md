# Reels "Deixa o Claude Code editar seus vídeos"

Tutorial em 8 passos de como deixar o Claude Code editar seus vídeos, no mesmo formato do Reels da @larissagomes.ia
(23/11/2026): painel bege com os passos em cima e a pessoa falando embaixo. A pessoa é uma modelo gerada por IA e a voz
é a Keren (ElevenLabs). Vertical 1080×1920, cerca de 80 s.

**Situação (02/12/2026):** o Daniel escolheu a versão **sem música**. Na v4 ela trocava de camiseta (preta e branca) a cada
trecho, o que ele chamou de "erro grave". A **v5** é toda de preta: os trechos 2, 4 e 6 foram gerados de novo (Wan 3.0,
480p, 28,5 créditos). **v5 pronta** em `rascunhos/ClaudeCode_EditaVideos_v05_Preta_SemMusica.mp4` (80,5 s, −15 LUFS,
pico −1,8; boca com atraso de 0 a 0,05 s; fala inteira conferida pela transcrição), **aprovada pelo Daniel em 02/12/2026** ("aprovado, pode botar no final") e copiada para `final/ClaudeCode_EditaVideos_FINAL.mp4`. Inglês ainda a fazer.

## O que tem em cada pasta

| Pasta | O que é |
| --- | --- |
| `final/` | `ClaudeCode_EditaVideos_FINAL.mp4`: a v5 (toda de preta, sem música), aprovada. **É este que vai para o Instagram.** |
| `referencia/` | **o original que foi clonado:** o Reels da @larissagomes.ia (`Referencia_larissagomes_DgFOtpOhgLT.mp4`), com a legenda do post, a transcrição e um quadro por segundo |
| `rascunhos/` | todas as versões em ordem: `ClaudeCode_EditaVideos_v03_Modelo` (rosto baixo, legenda sobre a cabeça, música alta), `v04_Faisca_ComMusica`, `v04_Faisca_SemMusica` (camiseta trocando) e `v05_Preta_SemMusica` (toda de preta). A v1 e a v2 (com o Daniel) foram descartadas ainda na prévia e não chegaram a virar vídeo |
| `previas/enquadramento-legenda-faisca/` | as prévias que levaram à v4 (abrir o `index.html`): 4 enquadramentos, a legenda no bege e o Faísca |

## O que mudou da v3 para a v4 (pedidos do Daniel, 02/12/2026)

- **Enquadramento B:** a modelo subiu no quadro. O rosto fica no meio, com o queixo e o pescoço aparecendo.
- **Legenda B:** a legenda saiu da emenda (onde tampava a cabeça dela) e foi para o bege, logo acima do vídeo, à
  esquerda do mascote.
- **Faísca** no lugar do bonequinho de pixel. É o mascote da Central, desenhado em código, sem custo.
- **Música mais baixa:** antes ela ficava só 6 dB abaixo da voz, em média; agora fica 14 dB abaixo. A outra versão
  sai sem música, mas com os efeitos sonoros.

## v4 → v5

- Toda de camiseta preta (antes intercalava preta e branca a cada trecho de fala).
- Sem música (só voz e efeitos), escolha do Daniel depois de ver as duas versões.
- Qualidade da fala mantida: Wan 3.0, 480p ("ficou ótimo assim").

## Onde está o projeto de trabalho

`~/Downloads/Estúdio/Manda pro Claude/Vídeos/Reels Claude Code edita vídeos/Bastidores/Projeto Técnico/`. O `LEIA-ME.md` de lá tem o passo a passo, as vozes e os custos.
A v4 fica em `04-versoes/v4-faisca/projeto/` e a v5 em `04-versoes/v5-preta/projeto/` (trechos novos em `04-versoes/v4-faisca/gerar-preta/`). Os prompts estão em `Referências/divulgacao-avulsa.md` da vault.
