# Como pedir um vídeo novo (num chat novo)

Abra o Claude Code na pasta **`~/Documents/GitHub/skills-de-video-publico-oficial`**. Assim ele já lê o padrão
([`PADRAO.md`](PADRAO.md)) e o que está em andamento. Depois é só pedir do seu jeito. Exemplos prontos para copiar:

## Vídeo no formato de um Reels que você viu

```
/reels-clone Quero um Reels no formato desse aqui: <link ou "o que baixei agora em Downloads">.
Assunto: <ex.: como organizar o financeiro da minha empresa>. Roteiro próprio, com a Claudinha,
sem música, com os efeitos. Me mostra o esboço sem crédito antes.
```

Quando o repositório público estiver no ar, dá para usar `/faisca-reels` no lugar do `/reels-clone`, do mesmo jeito.

## Vídeo explicando uma skill sua (tutorial)

```
Quero um vídeo explicando a minha skill de legenda (legendagem-ptbr), uns 40 segundos,
com a Claudinha, no formato do Reels do Claude Code. Me mostra o esboço sem crédito antes.
```

O Claude lê a skill para tirar os passos de verdade, escreve o roteiro e monta o esboço (formato misto ou ela o tempo
todo, temas numerados). O `CLAUDE.md` da raiz deste repositório diz quem é a Claudinha (a personagem, com a voz da Keren), o Faísca e qual skill é
qual.

## Criar uma personagem nova

```
Quero criar uma personagem nova para vídeos de <assunto>. Me mostra as opções de rosto, roupa e voz.
```

Ele segue o `docs/PERSONAGENS.md`: 4 rostos numerados, roupa padrão, 3–4 vozes, nome e a ficha no acervo.

## Caravana da Neto Tours

```
/reels-caravana Faz o Reels da caravana Flamengo x Palmeiras, dia 14/12, R$ 450,00,
saídas de Joinville e Curitiba. Formato com o Neto falando. Esboço antes.
```

## Vídeo seu (gravado no celular)

```
/editonny Baixei em Downloads um vídeo meu falando sobre <assunto>. Corta as pausas,
põe legenda caprichada e o Faísca no canto. Me mostra antes de finalizar.
```

## Vídeo de zoeira

```
Quero um vídeo de zoeira pro meu amigo <nome>, uns 30 segundos, sobre <a história>.
Me dá 3 ideias de roteiro antes.
```

## Continuar um vídeo que ficou no meio

```
/retomada
```

Ele lê onde parou e pergunta se continua dali.

## Dicas

- Baixe tudo em **Downloads** (referência, imagens do ChatGPT, fotos) e diga "baixei agora": o Claude acha lá e separa
  para a pasta certa do Estúdio.
- Não precisa lembrar das regras: ele já segue o padrão (esboço sem crédito, numerado, você escolhe, só depois gasta
  crédito).
- Para mudar algo, fale pelo número do arquivo: "no 06, tira a música".
- Mascote só quando combina com o tema: o Faísca em vídeo sobre o Claude ou de tutorial de IA.
