# Código do Reels "Somos a Taigh"

Projeto HyperFrames (telas, legenda, voz) e o script que fecha o som. Vídeos, fotos, voz e música não vêm junto (ficam no
Mac, em `~/Downloads/Estúdio/Taigh Imóveis/2026-12 Reels Somos a Taigh/`). Para renderizar de novo, copiar esta pasta
para `trabalho/project/reels/` de lá, que já tem `assets/`.

- `index.html` + `compositions/`: as cenas (brasão, aérea, imóveis, frase, equipe, cartão final) e a legenda.
- `previa-telas.html`: a prévia aprovada antes de montar (as fotos estão em `previas/telas/` no Estúdio).
- `normalizar.py`: junta o vídeo com o áudio (voz ou voz + música) e deixa em −14 LUFS, pico −1 dBFS, em duas passadas.
