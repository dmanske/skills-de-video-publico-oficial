# Reels "Apartamento à venda na Meia Praia" (Taigh Imóveis)

Reels vertical (1080×1920, 30,5 s) de demonstração para a **TAIGH | Curadoria Imobiliária**: apartamento de 112 m² na
Meia Praia, em Itapema. O **Pamplona** (feito com IA) apresenta no começo e no fim, com a voz clonada dele na ElevenLabs.
No meio, o vídeo do imóvel gravado no celular, com textos na tela e legenda que marca a palavra falada.

**Situação:** pronto. Aprovado pelo Daniel em 02/12/2026, do jeito que está, com o Pamplona em 360p ("deixa assim
aprovado"). Antes de postar: o Pamplona aprova, e o post leva a etiqueta "feito com IA".

## Onde está (`~/Downloads/Estúdio/Taigh Imóveis/2026-12 Reels Apartamento a venda/`)

| Pasta | O que é |
| --- | --- |
| `final/` | `45_Taigh_Apartamento_FINAL.mp4` (cópia do 44). **É este que vai para o Instagram.** |
| `rascunhos/` | 18–21 (cor e 1,3×), 26 (texto novo e legenda C), 34–37 (Pamplona, cartão, cor), 38–40 (opções de final), 44 (aprovado) |
| `previas/` | `05_Texto_e_legenda_v03.html`, `06_Opcoes_do_final_e_cor.html` e as fotos |
| `trabalho/` | `voz/` (frases da ElevenLabs), `pamplona/flow/` (27–33), `montagem/` (scripts `montar_v05.py`, `finais_v06.py`, gravadores das camadas), `descartados/` (41–43 com o Pamplona cortado) |

## Como foi feito

- **Texto** (stop-slop + humanizer; sem "a gente"): "Veja este apartamento que acabamos de receber na Meia Praia, em
  Itapema. / São 112 metros quadrados privativos, com três dormitórios, sendo uma suíte, e duas vagas de garagem. / A
  sala integrada se abre para a sacada com churrasqueira e vista para o mar. / Porcelanato na área social e piso vinílico
  nos quartos. / E tudo isso a 300 metros da praia. / Venha conhecer e agende sua visita conosco. / Tái, curadoria
  imobiliária. Onde moram as melhores histórias."
- **Voz:** ElevenLabs `eleven_multilingual_v2`, voz clonada do Pamplona, **frase por frase** (as tomadas inteiras
  tropeçavam); cada frase só foi aceita quando a Scribe (`scribe_v1`, tempos por palavra) ouviu igual ao texto.
- **Pamplona falando:** Google Flow, Omni 1.2 Flash 360p (1 crédito/s, 20 créditos), a partir de foto da cintura para cima
  (Nano Banana Pro, 0 crédito); voz do Omni trocada pela clonada (STS). O "Tái" saiu "Tyr": colado o "Tái" da narração.
  O Omni às vezes grava legenda na imagem: conferir a 8 q/s.
- **Cor:** abertura tratada (`lutrgb`); da porta até o piso vinílico, cru (azul do fim da tarde, escolha do Daniel); do
  "300 m" em diante, a correção volta.
- **Legenda:** opção C (palavra falada em creme, negrito, `scale` 1,08), camadas em HTML gravadas pelo Playwright.
- **Final em tela única** (escolha do Daniel): no "Tái, curadoria imobiliária" o brasão se desenha (animação oficial
  `.mov` acelerada 4,5×) e entram TAIGH curadoria imobiliária, o telefone e o site; no "Onde moram…" a frase se soma.
- **Som:** `loudnorm` em duas passadas, −14 LUFS (medido −13,9).

## Lições

- **Juntar cenas sem `concat` por cópia:** o trecho do Pamplona veio com tempos que recomeçavam do zero; com `-ss` o
  ffmpeg descartava os quadros dele (sumia em 22 s). Juntar pelo filtro `concat` com `setpts=PTS-STARTPTS` em cada
  cena e conferir o total de quadros (914) e os cortes (`select=gt(scene,0.3)`).
- Prévia em foto não bastou para escolher o final: o Daniel pediu **vídeos curtos de cada opção**.
