# Ficha de plano

Cada cena ganha uma ficha com números, e o pedido ao gerador sai dela. Sem ficha, o gerador escolhe a câmera sozinho, e o resultado sai duro ou parado.

## O que anotar

| Gaveta | O que anotar | De onde sai |
| --- | --- | --- |
| Tempo | começo, fim e o segundo de cada gesto | roteiro, ensaio, música |
| Lente | mm, o que fica em foco | ensaio (`medir-cameras.mjs`) |
| Câmera | altura, distância, ângulo, caminho, tremor | ensaio; tremor, da tabela abaixo |
| Quadro | tamanho e lugar da pessoa no começo e no fim | ensaio |
| Corpo | peso, respiração, o que se mexe primeiro | roteiro, original |
| Sentimento | o que ela sente e em que segundo muda | roteiro, fotos |
| Vento e roupa | força, direção, rajada; lugar fechado: "indoor, still air" | roteiro |
| Luz e cor | de onde vem, o que muda | referências |
| Som e emenda | o que se ouve; como entra e sai | roteiro |

## Lente

| Lente | O que faz sentir |
| --- | --- |
| 18 a 24 mm | velocidade, chão passando rente |
| 26 a 35 mm | dentro da ação, com o lugar visível |
| 40 a 50 mm | olhar natural |
| 70 a 110 mm | intimidade; o fundo desmancha |

Conta no three.js: `mm = 18 / (tan(fov / 2) × proporção)`. Em 16:9, fov 28 dá 41 mm.

## Tremor da câmera, em % da largura da tela por segundo

| Momento | Quanto | O que escrever |
| --- | --- | --- |
| Rosto parado | 2 | "handheld, breathing, almost still" |
| Andando junto | 3 a 7 | "handheld, small corrections" |
| Perseguição | 12 a 60 | "a human operator who struggles to keep up" |

## O que dá sentimento

O corpo começa antes do gesto: o ar entra, o peito sobe, e só depois o queixo. A pessoa pisca antes de virar. O olho fecha devagar. O vento vem em rajada, nunca igual.

## Molde do pedido

Em inglês, que os geradores entendem melhor; falas na língua do vídeo, entre aspas. Os títulos são obrigatórios: a trava `conferir-pedido.py` recusa o pedido sem eles. **O conteúdo se escreve de novo a cada vídeo.**

```text
STYLE AND LIGHT: photorealistic live-action..., 16:9, 24 fps; time of day, where the light comes from, colors.
IMAGES: Image 1 is the opening frame... Images 2 to 9 are real photographs and decide the face...
LOOK, <Name>: the fixed block of each person, copied from blocos-fixos.txt (skin, hair, beard, makeup, marks).
PLACE, <place>: the fixed block of the place, copied from blocos-fixos.txt.
FEELING: what the person feels, how strong (1 to 5), what causes it, the second it changes, where the eyes go.
BODY: posture, weight, breath, what moves first, what follows.
WEATHER AND STATE: rain or dry; skin, hair and clothes dry or wet; sweat, dirt, breath.
WIND AND CLOTH: direction, strength, gusts, how the cloth answers.
FX: fire, water, smoke, explosion: size, direction, duration; or none.

SHOT 1, 0 to 4 s
LENS: 75 mm, shallow focus, background melting.
CAMERA: height, distance, angle, path, shake.
FRAME: size and place at the start and at the end.
ACTION: 0 to 1.6 ... 1.6 to 4 ...
CUT: how it joins the take before and the take after; screen direction; "starts on the last frame of take N" when it continues.

SOUND: ...
LIMITS: no text, no logos, nobody else in the frame.
```

Antes de escrever, responder para este vídeo: qual a lente e a câmera, qual o vento, de onde vem a luz, o que se sente e **qual o maior risco**. O maior risco decide a primeira cena a gerar.
