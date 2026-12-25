# Carrossel em código

**O que faz:** monta um carrossel de feed (1080×1350) em HTML e fotografa cada tela no Chrome. Não gasta crédito, o
texto sai sem erro de grafia e qualquer ajuste é uma linha.

**Quando usar:** "faz um carrossel", "um post com várias telas sobre tal assunto".

## O molde

| Arquivo, em `molde/` | O que tem |
| --- | --- |
| `marca.js` | nome, perfil, logo, cores e fontes: a marca se troca só aqui |
| `telas.js` | o conteúdo, uma entrada por tela (capa, lista, comparação, prova, final) |
| `carrossel.html` | o desenho; mexer só para criar um tipo novo de tela |

"Padaria Exemplo" é uma marca inventada para mostrar o molde.

## Passo a passo

1. **Entender o assunto.** Ler o material de verdade e separar exemplos com número. Perguntar a marca, o público e o que
   a pessoa quer no fim (salvar, comentar, chamar).
2. **Mostrar 3 jeitos de contar** (ex.: passo a passo, erro e conserto, um caso do começo ao fim) e 3 capas, com a sua
   recomendação. Esperar a escolha.
3. **Textos:** 3 opções por tela. Revisar antes de mostrar: frase inteira, maiúscula no começo, pontuação no fim, uma voz
   só, números iguais aos da fonte. Se a pessoa tiver as skills `stop-slop` e `humanizer`, passar as duas.
4. **Pasta:** `<marca>/Carrosséis/<Nome>/` (ou a pasta que ela usa). Copiar o conteúdo de `molde/` para
   `6 - Versões/Montagem/` e trocar `marca.js` e `telas.js`. Fotos e logo ficam ao lado do `carrossel.html`.
5. **Fotografar:** `node <skill>/receitas/carrossel/fotografar.mjs "6 - Versões/Montagem/carrossel.html" "6 - Versões/V01"`
6. **Conferir as fotos** numa folha só:
   `ffmpeg -pattern_type glob -i "6 - Versões/V01/*.jpg" -vf "scale=360:-1,tile=5x2" -frames:v 1 "6 - Versões/V01 - folha.jpg"`
   Nada encostando, nenhum número quebrado, contador certo. O programa avisa o que não coube. No Windows o `-pattern_type glob`
   não existe: usar `-i "6 - Versões/V01/%02d.jpg"`.
7. **Ajustes:** cada rodada é uma versão nova (`V02`, `V03`).
8. **Entregar:** as fotos aprovadas na frente da pasta e a legenda do post num `.txt`. Não publicar sem o ok.

Foto de pessoa só com autorização dela. Imagem, logo e texto de outra marca não entram.

Precisa do Node, do Chrome e de `npm ci` na pasta `programas/` do repositório.
