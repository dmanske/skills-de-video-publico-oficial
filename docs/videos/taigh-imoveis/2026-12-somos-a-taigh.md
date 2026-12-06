# Reels "Somos a Taigh" (surpresa para a Taigh Imóveis)

Reels vertical (1080×1920, 32 s) de apresentação da **TAIGH | Curadoria Imobiliária** (Blumenau e Litoral de SC,
@taighimoveis, taigh.com.br), imobiliária de um amigo do Daniel. A Claudinha fala como se fosse da equipe, de uniforme
da Taigh, nas cores da marca. **Surpresa:** nada foi pedido a eles; todo o material é público (site e Instagram).

**Situação:** pronto. Aprovado pelo Daniel em 02/12/2026, **com música** ("o final vai ser com a música. Tá pronto,
aprovado").

## O que tem em cada pasta (`~/Downloads/Estúdio/Taigh Imóveis/Vídeos/Reels Somos a Taigh/`)

| Pasta | O que é |
| --- | --- |
| `final/` | `12_Taigh_SomosATaigh_FINAL.mp4`: a versão com música. **É este que vai para o Instagram.** |
| `rascunhos/` | `10_…_v01_ComMusica.mp4` (= o final) e `11_…_v01_SemMusica.mp4` (só a voz, para usar música do Instagram) |
| `material/` | `01`–`04`: as 4 fotos da Claudinha de uniforme (sala, terraço, cozinha, recepção); a escolhida foi a **04 (recepção com jardim vertical)** |
| `previas/` | `01_Previa_telas_Somos_a_Taigh.html` (abas: telas, enquadramento, legenda, elementos, som, custo) e as fotos dela |
| `referencia/` | logo (300 e 901 px), aérea do litoral, fotos e nomes da equipe e fotos dos imóveis, tudo do site |
| `trabalho/` | `05`–`08`: os 4 trechos da Claudinha (Flow); `09`: a música; `project/reels/`: o HyperFrames |

## Como foi feito

- **Marca:** cores medidas no logo e nos posts (oliva #454A38, oliva médio #535848, linho #EDDFCC); letreiro Marcellus
  (parecido com o do logo), frases em EB Garamond, legenda em Inter. Logo em 901 px (imagem de compartilhamento do site),
  pintado de linho.
- **Claudinha de uniforme:** Nano Banana Pro no Flow (0 crédito), com 3 referências: o **recorte só do rosto**
  (`Acervo/Apresentadores IA/Claudinha/referencia-rosto/01_…`), o peito da polo da equipe (`02_Uniforme_Taigh_Polo.jpg`) e o
  logo. A foto inteira dela como referência fez a IA copiar a cadeira gamer; o Daniel parou ("não combina com nada com o
  mundo corporativo"). Ela fica em pé, mostrando o ambiente. A linha pequena embaixo de "TAIGH" na camisa sai embaralhada
  (o Daniel: "pode ignorar").
- **Fala:** 4 trechos de 8 s no Google Flow, **Omni 1.2 Flash 720p**, a partir da foto 04, gerados pelo Daniel (24
  créditos cada, 96 no total; ele pôs 8 s em todos). Voz do próprio Omni. **Pronúncia "TÁI"** (escolha "1" do Daniel):
  no prompt, `"Tái"` + "pronounced exactly like 'tie', one syllable"; na tela continua "Taigh".
- **Montagem:** a voz dos 4 trechos foi cortada nos silêncios e emendada (30,44 s, cada trecho em −16 LUFS); a imagem da
  Claudinha entra só onde ela aparece, e o resto vira áudio por baixo dos cartões (brasão, aérea, imóveis em moldura
  linho, "Sem pressa. Sem pressão.", equipe, cartão final).
- **Música:** Higgsfield **Sonilo Music**, 34 s, 2,19 créditos. Prompt: "Warm, elegant and calm instrumental for a
  boutique real estate brand video. Soft felt piano melody with fingerpicked nylon acoustic guitar and light warm strings,
  about 76 BPM, hopeful and trustworthy, quiet luxury, no drums, no vocals. Gentle start, subtle lift in the middle, soft
  resolved ending on the last 3 seconds."
- **Som:** música −15,5 dB, e −19 dB entre 11,2 e 18,4 s (onde ela cresce); medido por trecho com fala: 13 a 17 dB abaixo
  da voz. Final −14,0 LUFS, pico −1,0 dBFS (`normalizar.py`, duas passadas).

## Mudanças em relação à prévia aprovada

- Títulos desceram para fora da faixa de cima do Instagram (a checagem do HyperFrames apontou).
- Nas cenas da Claudinha a legenda vai numa faixa oliva: com a câmera chegando perto, o logo bordado ficava embaixo dela.
- Saiu a legenda repetida de "Sem pressa. Sem pressão." (já está no título) e a faixa de luz do cartão do brasão.

## Conferido

Os 4 trechos a 8 quadros/s (sem defeito; a mão borrada em 6,4 s do trecho 4 é só movimento), a fala transcrita de cada um
e do vídeo pronto (igual ao roteiro, "Tai" certo), fotos de 5 momentos do arquivo final, nomes da equipe batendo com as
fotos do site.

## Ficou fraco

- Em 20,5 s, na troca de uma foto de imóvel para outra, as duas aparecem meio transparentes por um instante.
- O cartão final termina com a música quase sumindo (a faixa acaba suave).

## Aprendizado: texto sem stop-slop + humanizer (02/12/2026)

As falas e legendas não passaram pelas duas skills. Resultado: voz misturada ("Nós somos a Taigh" × "a gente escolhe com cuidado"), "Não estamos aqui só para fechar negócio" (o "não é X, é Y") e frases de efeito ("Sem pressa. Sem pressão."). O Daniel manteve o vídeo e fez disso regra geral: todo texto, inclusive o de vídeo, passa pelas duas antes da prévia.

Versão revisada, para um dia refazer: "Taigh quer dizer casa, em gaélico." / "Somos a Taigh, curadoria imobiliária em Blumenau e no Litoral de Santa Catarina." / "Acompanhamos você na escolha do imóvel, sem pressa e sem pressão." / "Para morar ou para investir, selecionamos cada imóvel antes de mostrar a você." / "Somos a Taigh." Título na tela: "Escolha com calma."

## Código

`projetos/taigh-imoveis/2026-12-somos-a-taigh/` (cenas, legenda, prévia e `normalizar.py`).
