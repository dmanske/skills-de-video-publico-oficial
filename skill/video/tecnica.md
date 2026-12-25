# Técnica: os programas de `programas/`

A pasta `programas/` vem junto do repositório. O endereço dela fica em `~/.config/video/programas.json`, na chave `programas` (o instalador grava).

## Ensaio em 3D

1. Copiar `src/ensaios/exemplo/` para `src/ensaios/<nome>/` e pôr uma linha em `src/ensaios/lista.ts`.
2. `planos.ts`: tempo, lente e câmera de cada plano. `index.ts`: manequins, gestos e cenário. Sinais das poses em `src/base/poses.ts`.
3. `npm run dev` e abrir `http://localhost:5173/?ensaio=<nome>`. A barra anda no tempo.

| Comando, em `programas/` | O que faz |
| --- | --- |
| `node scripts/gravar.mjs folha <nome> "<folha.jpg>"` | começo, meio e fim de cada plano numa imagem só |
| `node scripts/gravar.mjs video <nome> "<V01 - Ensaio.mp4>" ["<som.wav>"]` | grava o ensaio; vai para `3 - Ensaio em 3D/` |
| `node scripts/medir-cameras.mjs <nome> "<ficha.md>"` | tabela com os números de câmera, para a ficha |
| `node scripts/quadros.mjs <nome> "<pasta do pedido>"` | molde de câmera de cada plano, para o primeiro quadro |
| `node scripts/carimbo.mjs <nome> "<ficha.md>"` | diz se o ensaio mudou depois da ficha |

Os quatro primeiros precisam do `npm run dev` ligado. Porta ocupada: `npx vite --port 5174` e `PORTA=5174` antes do comando.

## Vídeo e montagem

| Comando | O que faz |
| --- | --- |
| `bash scripts/folha-de-quadros.sh "<video.mp4>" "<folha.jpg>"` | 8 quadros por segundo, para conferir |
| `bash scripts/gerar-higgsfield.sh "<pasta do pedido>" V01 <segundos> <saldo mínimo>` | gera pelo Higgsfield, com trava do pedido, do ensaio e do saldo |
| `python3 scripts/comparar-final.py "<comparacao.json>" "<pasta>"` | folha por plano: original, 3D e final |
| `python3 scripts/montar.py "<pasta do vídeo>" "V01 - <nome>.mp4"` | monta pela lista `6 - Versões/Montagem/montagem.json` |

Transcrição com o tempo das palavras: `whisper-cli -m <modelo> -l <língua> -ml 1 -oj <audio.wav>` (whisper.cpp) ou o que a pessoa usar.

Não alterar os programas para um vídeo só: o que é daquele vídeo fica no ensaio dele ou na pasta dele.
