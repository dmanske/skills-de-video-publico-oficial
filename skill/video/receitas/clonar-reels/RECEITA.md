# Refazer o formato de um Reels de referência

**O que faz:** pega o formato de um Reels que a pessoa gostou (ordem das cenas, ritmo, onde ficam o rosto, a tela e a
legenda) e faz um vídeo sobre o assunto dela, com outra pessoa e outra voz.

**Quando usar:** "quero um igual a esse Reels", "faz no jeito desse vídeo, comigo".

**Caminho:** se a pessoa em cena for gerada por IA, o `video.json` leva `caminho: completo` e valem as 9 etapas da skill, com ensaio em 3D. Com a pessoa gravada de verdade, `curto`.

## O que pode e o que não pode

- **Rosto e voz só de quem autorizou.** A própria pessoa, alguém que topou ou um personagem inventado. Nunca o rosto ou a
  voz de quem aparece na referência.
- **Copia o formato e o ritmo, nunca o conteúdo:** nada da marca, do logo, do nome, das imagens, da música nem do texto
  por inteiro. O roteiro é novo, sobre o assunto da pessoa.
- Voz clonada só com autorização do dono dela. Ao postar, dizer que é IA.

"Igual a esse" pode querer dizer o mesmo jeito ou o mesmo texto. Confirmar: "Vou usar as mesmas cenas e o mesmo ritmo,
falando da sua padaria, por exemplo. É isso?"

## 1. Desmontar a referência (sem custo)

1. A pessoa traz o arquivo do vídeo. Guardar em `2 - Referências/` do projeto.
2. `python3 <skill>/transcrever.py referencia.mp4 palavras-referencia.json`. Música alta faz o Whisper repetir ou pular
   frase: conferir ouvindo, ou pedir para a pessoa conferir.
3. Um quadro por segundo numa folha: `ffmpeg -i referencia.mp4 -vf "fps=1,scale=270:-1,tile=6x5" -frames:v 1 folha.jpg`
4. Anotar numa tabela: tempo, o que a cena faz (gancho, passo, prova, convite), onde fica a pessoa, onde fica a tela, onde
   fica a legenda, quantos cortes. Mostrar e perguntar quem aparece e em que língua.

## 2. Roteiro e prévia

Roteiro novo, no mesmo número de cenas e perto da mesma duração. Mostrar a tabela e as telas antes de gastar crédito.

## 3. Pessoa e voz

- **Imagem:** uma foto da pessoa no cenário, no gerador que ela usa, a partir de fotos reais dela. Uma só primeiro, lado a
  lado com a foto real, e só depois o resto. A mesma roupa no vídeo inteiro, salvo se ela pedir diferente.
- **Voz:** gravada por ela, ou uma voz do gerador de voz que ela usa. Se o ritmo da referência for mais rápido, mostrar
  duas velocidades (`ffmpeg -i voz.mp3 -af atempo=1.2 voz-rapida.mp3`) e deixar escolher.

## 4. Pessoa falando

1. `python3 <skill>/receitas/clonar-reels/falas.py partir narracao.mp3 falas/`
2. No gerador de vídeo com áudio de entrada (o que a pessoa usa), uma geração por `aNN.wav`, com a mesma foto. Dizer o
   custo antes (preço: conferir no site do gerador) e esperar o ok. Salvar como `falas/vNN.mp4`.
3. Conferir cada um: folha de quadros a 8 por segundo e
   `python3 <skill>/conferencia/conferir-atraso.py falas/v01.mp4 falas/a01.wav`.
4. Boca fora da voz: `python3 <skill>/conferencia/alinhar_boca.py falas/v01.mp4 falas/a01.wav falas/v01-alinhado.mp4`
   e trocar o nome em `falas.json`.
5. `python3 <skill>/receitas/clonar-reels/falas.py juntar falas/ "V01 - falando.mp4"`

## 5. Telas, legenda e som

- Telas animadas (passos, números, títulos): `../animacao/RECEITA.md`, presas ao tempo de cada palavra da transcrição.
- Legenda: `../editar-gravacao/RECEITA.md`, passos 5 a 7.
- Trilha nova, nunca a da referência, 12 a 15 dB abaixo da voz (`conferencia/medir-som.sh`).

## 6. Entregar

`conferencia/nivelar-som.sh`, depois `conferencia/conferir-final.py`. Guardar o final na frente da pasta do vídeo, as
versões em `6 - Versões/` e o que foi pedido a cada gerador no `COMO-FOI-FEITO.md`. Não publicar sem o ok.
