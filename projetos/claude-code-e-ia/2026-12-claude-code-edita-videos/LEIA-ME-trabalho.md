# Reels "Deixa o Claude Code editar seus vídeos" (clone de um Reels de referência)

Começado em 01/12/2026. Situação: **versão em português pronta** (`exports/reels-claude-code-modelo-pt.mp4`, 80,5 s), esperando o Daniel assistir; inglês ainda não feito.

## O que é

Um Reels igual ao da @larissagomes.ia (23/11/2026, `DgFOtpOhgLT`): tutorial em 8 passos de como deixar o Claude Code
editar seus vídeos. Mesmo formato, mesmos passos e mesma fala; troca a pessoa que aparece e a voz. Versão em português
e depois em inglês.

## Pastas

| Pasta | O que tem |
| --- | --- |
| `00-referencia/` | o vídeo original, a legenda do post, a transcrição completa e um quadro por segundo |
| `01-roteiro/` | roteiro em português e em inglês (o da v1, descartado, ficou para histórico) |
| `02-vozes/` | `amostras/` (todas as vozes testadas) e as narrações completas: Adam PT, Adam EN, Keren PT |
| `03-fotos/` | `daniel/` (fotos de referência e as bases 1 e 2) e `modelo/` (foto original e a base no escritório) |
| `04-versoes/` | um projeto HyperFrames por versão (ver abaixo) |
| `exports/` | o vídeo final, quando aprovado |

## Versões

| Versão | O que é | Situação |
| --- | --- | --- |
| v1 | Daniel, roteiro "do meu jeito" (Reels do Neto como exemplo) | **descartada**: o Daniel queria igual ao vídeo dela, sem nada do Neto |
| v2 | Daniel (foto base 2), roteiro igual ao dela, voz Adam; também em inglês (telas traduzidas, boca ainda do português) | **descartada**: "não gostei de mim" |
| v3 | modelo (mulher gerada por IA, foto Higgsfield 1 de camiseta preta e 3 de branca, intercaladas) + voz Keren | **pronta** em `exports/` (80,5 s, −14,7 LUFS, pico −2,1 dBTP) |

Projeto que serve de base para a v3: `04-versoes/v2-daniel-igual-larissa/projeto/` (português) e `projeto-en/`
(inglês). Tudo sai de `dados/gerar_projeto.py`: telas, legenda e index. Para trocar a pessoa, basta trocar
`assets/video/v1..v6.mp4` (ela falando) e `assets/img/eu.jpg`; para trocar a voz, `assets/audio/narracao.mp3` +
`dados/palavras.json` (transcrição com tempo por palavra) e rodar o gerador de novo.

## Decisões do Daniel (01/12/2026)

- Igual ao vídeo dela: "o mesmo" (roteiro); "os passos fica igual o dela… animação, cores tudo igual?".
- Nada do Neto no vídeo: "por que que tu tá misturando o reels novo… com coisa lá do Neto".
- Pessoa por foto + IA falando, não gravação: opção "b". Em 480p para economizar ("gere em 480 se der").
- Narração do Adam a 1,3× (não 1,45×) na v2.
- Trocar o Daniel pela modelo: "não gostei de mim, vamos usar nossa modelo".
- Voz: as vozes padrão "estão muito ruins"; escolhida a **Keren**, a voz feminina brasileira mais usada da
  ElevenLabs.
- Antes de gerar a modelo falando: escolher a modelo com várias fotos de referência.

## Vozes (ElevenLabs)

| Voz | id | Uso |
| --- | --- | --- |
| **Keren** (brasileira, a nº 1 em uso: 4,5 bi de caracteres no ano) | `33B4UnXyTNbgLmdEDh5P` | **escolhida** para a v3 |
| Adam | `pNInz6obpgDQGcFmaJgB` | v2 (PT 1,3× e EN 1,085×) |
| Daniel (clone, com o `IMG_3641.MOV`) | `QhMERG6DfDwt0Su01NZo` | testada, achada acelerada |
| Amandoca, Raquel, Roberta, Ana Alice | — | testadas e apagadas da conta |

Narração Keren: `eleven_multilingual_v2`, estabilidade 0,5, semelhança 0,8, estilo 0,15, velocidade 1,1 → 80,2 s
(o vídeo dela tem 62 s; a v2 tinha 75 s). Conferida pela transcrição: leu tudo certo.

## Como foi feito (o que deu certo)

1. Transcrever a referência inteira (o Whisper se perdeu com a música; separar a voz com filtro e transcrever o
   trecho do meio à parte) e tirar 1 quadro por segundo.
2. Pessoa: GPT Image 2.6 na Higgsfield, com a foto da cena (`03-fotos/daniel/base1.jpg`) + as fotos de referência;
   "não emagrecer nem embelezar" e selfies reais deram o rosto certo (base 2).
3. Voz cortada nas pausas em partes de até 15 s (completadas com silêncio até segundos inteiros) → Wan 3.0 480p
   (0,75 crédito por segundo) com a foto e o trecho; atraso medido de 0 a 0,05 s em todos.
4. Telas no HyperFrames, com o tempo de cada animação preso à palavra falada. Cuidado: buscar a palavra **a partir da
   tela certa** ("isso" aparece em "Testa isso daqui" e jogou a troca de título para o segundo 0).
5. Conferência: `npx hyperframes check --safe-zone reels` (sem erro) e fotos de 19 momentos.

## Custo até agora

Higgsfield: 361,2 → 176,7 créditos no dia, contando o Reels do Neto. Neste vídeo: fotos 2 + 2 + 2, v1 falando 48,
v2 falando 58,5. ElevenLabs: amostras, narrações e duas trilhas (63 s e 77 s).

## v3 (modelo): o que foi feito

- Fotos: 4 na Higgsfield (`03-fotos/modelo/higgsfield/`, a 1 e a 3 usadas) e as do ChatGPT guardadas
  (`03-fotos/modelo/chatgpt/` e `chatgpt/roupas/`: cetim preto, regata branca, camisa jeans, blusa de um ombro) para
  intercalar depois. As do ChatGPT têm o braço de selfie; as melhores para usar são a camisa jeans e a de um ombro.
- Ela falando: 6 vídeos Wan 3.0 480p (preta nas partes 1, 3 e 5; branca nas 2, 4 e 6), atraso 0,00 s em todos,
  62,25 créditos. Projeto: `04-versoes/v3-modelo/projeto/`; geração: `04-versoes/v3-modelo/gerar/`.
- Conferido: check sem erro, 16 fotos do vídeo, transcrição do vídeo pronto (fala inteira), som medido (não ouvido).
- Saldo Higgsfield no fim: 106,45 créditos.

## Próximo passo

1. O Daniel assiste e aprova (ou pede ajustes).
2. Inglês: escolher uma voz feminina americana entre as mais usadas da ElevenLabs, narrar (o roteiro já está em
   `01-roteiro/roteiro-en.txt`), gerar ela falando em inglês (~60 créditos), copiar `04-versoes/v2-daniel-igual-larissa/projeto-en/`
   (telas já traduzidas) com a foto e os vídeos dela.
3. Aprovado: copiar o vídeo para o iCloud Drive (`Divulgação/`) e atualizar `Referências/divulgacao-avulsa.md`.
