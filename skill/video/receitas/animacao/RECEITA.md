# Animação: vídeo sem gravação

**O que faz:** números, telas e títulos animados, em HTML, transformados em vídeo pelo
[HyperFrames](https://github.com/heygen-com/hyperframes). Não precisa de câmera nem gasta crédito de gerador.

**Quando usar:** "um vídeo com os números do mês", "mostra como funciona tal função", "abertura com o título".

Se a pessoa tiver as skills do HyperFrames, abrir a `hyperframes` e seguir o contrato dela. O HyperFrames precisa do Node
22 ou mais novo e do ffmpeg; na primeira vez o `npx` baixa o programa (perguntar antes). Ele pode mandar dados de uso:
para desligar, `export DO_NOT_TRACK=1` antes dos comandos.

## Passo a passo

1. **Levantar o que é verdade.** Ler a fonte (tela, planilha, documento) e separar o que acontece sozinho do que a pessoa
   clica. Número sem fonte não entra.
2. **Roteiro em tabela:** tempo, o que se fala, o que aparece. Uma ideia por cena. Esperar o ok.
3. **Telas reais, quando for de um sistema:** fotografar com dados de teste, nunca com dado de cliente. Tela parada não
   prende: rolar, aproximar o trecho de que a voz fala e desfocar o resto, contorno no botão na hora da palavra.
4. **Projeto:** `npx hyperframes init animacao` e trocar o `index.html` pelo de `molde/`, ou partir do molde e ajustar.
   As cores ficam no `:root`; duração em `data-start` e `data-duration` de cada cena e no `data-duration` do `#root`.
   O molde carrega o GSAP da internet: para renderizar sem rede, baixar o arquivo para a pasta e trocar o endereço.
5. **Voz (se houver):** gravar ou gerar, `python3 <skill>/transcrever.py voz.mp3 palavras.json` e amarrar cada animação
   ao segundo da palavra.
6. **Conferir:** `npx hyperframes check` sem erro, `npx hyperframes snapshot --at 1,4,8` e olhar as fotos.
7. **Prévia** (`npx hyperframes preview`), ok da pessoa e só então `npx hyperframes render --output "V01.mp4"`.
8. **Som e final:** `conferencia/medir-som.sh`, `conferencia/nivelar-som.sh` e `conferencia/conferir-final.py`.

Para vídeo em pé, deixar livre o alto (cerca de 250 px) e o pé (cerca de 400 px), onde a rede social põe botões.
Deitado: `data-width="1920"`, `data-height="1080"` e o mesmo no `viewport` e no CSS.
