# As 9 etapas em detalhe

"Original" é a cena, o clipe ou o exemplo que a pessoa trouxe. No vídeo do zero, vale o roteiro que ela aprovou.

## 1. Roteiro

- **Com original:** ver todos os quadros, achar os cortes, transcrever com o tempo de cada palavra. Anotar risos, suspiros e silêncios com o segundo. Anotar a expressão quadro a quadro ("0 a 1 s focado; 2,1 s sorri; 3,4 s ri").
- **Clipe:** a música com o tempo de cada palavra e das viradas.
- **Do zero:** propor uma tabela (`modelos/roteiro.md`), com começo e desfecho. Dizer qual cena é a mais difícil.
- Fechar o formato: deitado (16:9) ou em pé (9:16).

## 2. Juntar referências

`banco-de-referencia.md`: perguntar o que ela tem, separar nas pastas e entregar a lista "tenho / falta / quem consegue", salva em `2 - Referências/Tenho e falta.md`. Ela aprova a lista; sem esse ok, a trava não deixa pedir imagem.

## 3. Criar o que falta

- Ordem: lugar vazio, roupa sem cabeça, rostos, objetos.
- Cada rosto **edita uma foto real que já está naquela posição**; mudam só roupa e fundo.
- Mostrar uma folha com o que foi inventado circulado e numerado. Aprovadas vão para o catálogo.

## 4. Ensaio em 3D

- Manequins simples bastam: servem para câmera, lente, posição, gesto e tempo (`tecnica.md`).
- Ela aprova o ensaio **antes de qualquer crédito**. Trocar um gesto aqui é de graça.
- Depois, voltar às referências: cada plano precisa do ângulo do lugar e da posição da pessoa que a câmera dele vê.

## 5. Ficha de plano

`ficha-de-plano.md`. Os números de câmera saem do ensaio, não do olho. Mudou o ensaio, medir de novo.

## 6. Primeiro quadro

- Lugar, roupa e pessoa juntos, na câmera do ensaio. O quadro do 3D vai como molde: "copie dele só a câmera".
- Se o gerador copiar o manequim ou a textura do 3D, cobrir essa parte de cinza no molde e dizer que ela só marca o lugar.

## 7. Vídeo

- Uma cena por vez, a mais difícil primeiro. Passar o pedido na trava: `python3 conferir-pedido.py "<pedido.txt>" "<pasta das imagens>"`.
- Tomadas de 5 a 12 s, com um movimento de câmera cada. A seguinte começa no último quadro da anterior.
- Planos com a mesma câmera saem numa tomada só e se cortam depois.
- Conferir com `folha-de-quadros.sh`: a ação acontece? Some ou aparece algo? É a pessoa? Parece foto de verdade, também de longe e de costas?

| Defeito | O que costuma resolver |
| --- | --- |
| O rosto muda quando a pessoa vira | menos giro; foto real na posição final; rosto de perto numa tomada só dele |
| Dentes ou boca estranhos | boca fechada, ou o sorriso de uma foto real; ampliar antes de aprovar |
| Dois corpos se misturam | um gesto por tomada, corte rápido, rostos separados |
| O começo fica parado | cortar o início na montagem |
| O lugar troca no meio | a mesma imagem do lugar em todos os pedidos |
| Comparação vira ação ("como um nadador") | descrever a posição de cada braço, sem comparar |
| Defeito descrito aumenta ("sem papada") | escrever só o que se quer ver |
| A pessoa parece voar de lado | o fundo tem de encolher atrás da cabeça, igual dos dois lados |

## 8. Som

- Do zero: voz, efeitos e música, cada efeito no quadro em que acontece.
- Com fala por cima: levar cada frase ao segundo certo; boca e som com até 0,1 s de diferença.
- A imagem de quem fala fica entre 92% e 106% da velocidade. Não coube, cortar para outra pessoa.
- Música 12 a 15 dB abaixo da voz; final em −14 LUFS.
- Legenda: começa com maiúscula, termina com pontuação, frase inteira, no tempo da primeira palavra.

**Boca e legenda:** os programas de medir estão em `conferencia/LEIA-ME.md`.

## 9. Montagem

- Uma lista só de cortes (`montagem.json`) e o `montar.py`. Mudou um corte, muda uma linha.
- Não emendar a pessoa com ela mesma sem outra imagem no meio.
- Antes de mostrar: duração, som, começo, fim e uma folha de quadros do vídeo inteiro.
- Aprovado: o final na frente da pasta, a comparação definitiva (original, 3D e final), as cenas não usadas guardadas, a documentação completa e a limpeza (`pasta-e-limpeza.md`).
