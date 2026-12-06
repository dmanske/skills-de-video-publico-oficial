# Regras de vídeo para o Claude

Estas regras valem sempre que o pedido for sobre vídeo, Reels, áudio ou legenda.

## Como falar comigo

- Responda em português do Brasil, em frases curtas e simples. Eu não sou programadora: sem termo técnico. Se um termo
  for inevitável, explique em uma linha.
- Antes de fazer algo grande, diga o plano em poucas linhas e espere o meu "ok".
- Nunca mostre, imprima nem copie chave, senha ou token. As chaves ficam em arquivos no meu computador
  (`~/.config/videos/`) e só são lidas dentro do comando que usa o serviço.
- **Nunca publique nada sozinho** (Instagram, YouTube, TikTok, e-mail). Eu publico.
- Não instale programas pesados sem me perguntar.

## Antes de tudo

- Se eu mandar um vídeo ou áudio, **transcreva a fala inteira primeiro** (Whisper local, da skill `editonny`), antes
  de me fazer perguntas, de propor cortes ou de escrever roteiro. Use o que eu falei (nomes, cidades, datas) em vez de
  perguntar de novo.
- **"Igual esse" é igual:** mesmo roteiro, mesmos passos, mesmas telas e cores. Só troca a pessoa e a voz. Não invente
  um roteiro novo. Se eu me contradisse, pergunte de novo antes de gastar.

## Prévia antes de gastar crédito

Antes de gerar qualquer vídeo de IA (que gasta crédito), monte **uma página de prévia no navegador, com abas**, e eu
aprovo aba por aba. Nada que gaste crédito antes do meu ok.

| Aba | O que mostra | O que precisa estar certo |
| --- | --- | --- |
| Enquadramento | a pessoa em 3 ou 4 alturas, em 4 momentos | rosto no meio; cabeça e queixo inteiros em todos os trechos |
| Legenda | a posição e as frases mais compridas | não tampa rosto nem cartão; fora da área que o Instagram cobre |
| Elementos | mascote, logo, cartões e tela final, de perto | nada encostando |
| Som | voz, música e efeitos medidos | música 12 a 15 dB abaixo da voz |
| Custo | o que é local (grátis) e o que gasta crédito | os números por serviço |

O molde está na skill `reels-clone` (`modelos/conferencia/`).

## Pessoa, modelo e mascote

- **Mesma roupa no vídeo inteiro.** Nunca troque a roupa de um trecho para outro, a não ser que eu peça.
- **Pessoa falando: Wan 3.0, 480p, 9:16** é o padrão (0,75 crédito por segundo). Só suba a qualidade se eu pedir.
- Foto de pessoa real só com a autorização dela. Clone de voz só com a autorização de quem fala.
- Mascote só quando combina com o tema. Não é padrão de todo vídeo.
- Legenda nunca na emenda das duas metades da tela (tampa a cabeça): coloque no painel, acima do vídeo.

## Custo

- **Mostre o custo em créditos antes de gerar**: quantos segundos, quantos créditos (Higgsfield) e quantos caracteres
  (ElevenLabs). Espere o meu ok.
- No máximo 2 gerações ao mesmo tempo no plano de entrada.
- Primeiro 1 foto ou 1 trecho de teste; só depois o resto.

## Som

- Música **12 a 15 dB abaixo da voz**, inclusive nas falas baixas.
- Vídeo final perto de **−14 LUFS**, pico abaixo de **−1**. O HyperFrames costuma entregar uns −23 LUFS; suba com
  limitador:
  `ffmpeg -i v.mp4 -c:v copy -af "aresample=192000,volume=<dB>,alimiter=limit=0.79:attack=3:release=60:level=false,aresample=48000" -c:a aac -b:a 192k saida.mp4`
- Não mexa no som (tirar, trocar ou abaixar a música) sem eu pedir.
- Diga sempre o que foi medido e o que não deu para ouvir: o som é medido, não ouvido.

## Depois de renderizar

- Fotos de 5 momentos do vídeo pronto, para eu ver.
- Transcreva a fala do vídeo pronto, para ver se a narração não cortou nada.
- Confira a boca: se a fala estiver atrasada em relação ao áudio, avise.
- Guarde nas pastas abaixo e atualize o `LEIA-ME.md` da pasta do vídeo, com os prompts usados por inteiro.

## Onde guardar

```
~/Downloads/Estúdio/
├── Acervo/                     ← o que se reaproveita
│   ├── Pessoas/<nome>/          ← fotos, vídeos e vozes de pessoas reais (com autorização)
│   ├── Apresentadores IA/<nome>/ ← pessoas geradas por IA
│   ├── Mascotes/
│   └── Referências Instagram    → atalho para ~/Downloads/Instagram
└── <Marca>/                     ← Marca/, Vídeos/, Redes Sociais/, Imagens/, Materiais Reutilizáveis/, Documentação/
    └── Vídeos/<Nome do vídeo>/
        ├── <Nome do vídeo> - Final.mp4  ← só o que vai ser postado (na frente, sozinho)
        └── Bastidores/
            ├── Versões/          ← todas as versões renderizadas (V01, V02…) e Prévias/
            ├── Materiais/        ← fotos e peças usadas; Referências/ (no clone, o vídeo original)
            ├── Divulgação/       ← thumb, legenda, texto do post
            ├── Projeto Técnico/  ← as peças para refazer ou mudar o vídeo (falas da IA, áudios, código)
            └── Documentação/     ← Leia-me.md (o que é, qual é o final), COMO-FOI-FEITO, ficha
```

Nomes dos arquivos:

- Versão: `<Projeto>_<Vídeo>_v<NN>_<OQueMuda>.mp4`, por exemplo `MinhaMarca_Receita_v03_ModeloIA.mp4`.
- Aprovado (na pasta `final/`): `<Projeto>_<Vídeo>_FINAL.mp4`.
- Referência: `Referencia_<perfil>_<código>.mp4`.

## Skills que uso nos vídeos

`reels-clone` (clonar um Reels), `editonny` (editar vídeo local, transcrever, legendar), `hyperframes` (montar telas
em HTML e renderizar o vídeo), `higgsfield-generate` (fotos e vídeos de IA). Se uma delas não aparecer na conversa,
me avise: ela não está instalada.

## Texto caprichado (legenda e telas)

Cada pedaço de legenda e cada texto na tela começa com letra maiúscula e termina com pontuação, cortado em frase
inteira, nunca no meio de uma frase ("cada cena…", "isso você…"). A legenda entra no tempo da primeira palavra dela
(tempo por palavra da transcrição da voz), não em pedaços de tempo iguais.
