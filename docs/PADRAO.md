# Como todo vídeo é feito

Decidido pelo Daniel em 01 e 02/12/2026. A mesma regra está nas regras gerais dele (vault, `Projetos/regras/CLAUDE.md`,
"Vídeo: prévia de todas as telas" e "Peças de divulgação").

## 1. Antes de tudo

- Transcrever a fala inteira (Whisper local) de qualquer vídeo ou áudio que o Daniel mandar, antes de perguntar
  qualquer coisa.
- Clone ("igual esse") é **igual**: mesmo roteiro, mesmos passos, mesmas telas. Só troca quem aparece e a voz.

- **Fazer só o que foi escolhido:** se o pedido já diz o formato (ex.: "só o misto"), fazer **só esse**, no esboço e
  no final. Sem formato dito: **perguntar antes** qual (misto × ela o tempo todo, com o custo de cada um), sem montar os
  dois à toa. Se o Daniel deixar um formato **definitivo**, usar direto sem perguntar. (Pedido dele, 02/12/2026: "se eu
  já escolher um vídeo, não precisar fazer os 2".)

## 2. Conferência antes de montar (prévia com abas)

Uma página (`scripts/conferencia/previa-conferencia.html`) com um quadro de celular por momento, aprovada aba por aba.
Nada que gaste crédito antes do ok.

| Aba | O que mostra | O que precisa estar certo |
| --- | --- | --- |
| Enquadramento | a pessoa em 3–4 alturas, em 4 momentos | rosto no meio; cabeça e queixo inteiros em todos os trechos |
| Legenda | a posição e as frases mais compridas (`frases-longas.py`) | não tampa rosto, mascote nem cartão; fora da área que o Instagram cobre |
| Elementos | mascote, logo, cartões e tela final, de perto | nada encostando |
| Som | voz, música e efeitos medidos (`medir-som.sh`) | música **12 a 15 dB abaixo da voz**, inclusive nas falas baixas |
| Custo | o que é local e o que gasta crédito | — |

## 3. Pessoa e mascote

- **A personagem é a Claudinha**: o rosto da modelo de IA com a voz da Keren. Ficha em
  `~/Downloads/Estúdio/Acervo/Apresentadores IA/Claudinha/FICHA.md`. Tem camiseta branca e preta: **sempre perguntar qual** (vale para toda personagem com mais de uma roupa).

- **Mesma roupa no vídeo inteiro.** Intercalar camiseta preta e branca foi um "erro grave" (v3 do Reels do Claude
  Code); refeito de preta.
- **Qualidade da pessoa falando: Wan 3.0, 480p, 9:16** (0,75 crédito por segundo). Aprovada: "ficou ótimo assim".
- **Mascote só quando combina com o tema:** o **Faísca** (mascote da Central) em vídeo sobre o Claude ou tutorial de
  IA; o **urubu** na caravana da Neto Tours. Não é padrão de todo vídeo.
- Legenda nunca na emenda de duas metades da tela (tampa a cabeça): no painel, acima do vídeo.

## 4. Depois de renderizar, antes de entregar

- Fotos de 5 momentos do vídeo pronto.
- Som: perto de **−14 LUFS**, pico abaixo de **−1**. O HyperFrames entrega uns −23 LUFS. Subir com limitador:
  `ffmpeg -i v.mp4 -c:v copy -af "aresample=192000,volume=<dB>,alimiter=limit=0.79:attack=3:release=60:level=false,aresample=48000" -c:a aac -b:a 192k saida.mp4`
- Transcrever a fala do vídeo pronto (para ver se a narração não cortou nada).
- Copiar para `~/Downloads/Estúdio/` (abaixo) e atualizar o `LEIA-ME.md` da pasta do vídeo e a ficha aqui em `docs/videos/`.

- **Boca sem voz:** a cena da personagem acaba 0,15 s depois do fim da voz; conferir com
  `scripts/conferencia/conferir_boca_muda.py index.html` antes de renderizar.

## 5. Onde guardar

```
~/Downloads/Estúdio/   (local; cópia no iCloud Drive/Estúdio, espelhada sozinha; ver COMPUTADOR-NOVO.md)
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

## 6. Nome dos arquivos

- **Sempre começa por um número de referência** em ordem dentro do trabalho (`V01`, `V02`…), para dizer
  "gostei do 06" sem confusão; ao mostrar opções, citar o número.
- Versões (em `Bastidores/Versões/`): `V07 - Apresentadora.mp4`; com versão interna: `V08 - Painel e apresentadora (versão 5).mp4`.
- Aprovado (na frente): `<Nome do vídeo> - Final.mp4`; post com várias imagens: `<Nome> - 1.jpg`, `- 2.jpg`… ou `- Capa.jpg`.
- Referência: `Referencia_<perfil>_<código>.mp4`.

## 7. Neste repositório

Cada vídeo ganha uma ficha em `docs/videos/<tema>/<AAAA-MM-vídeo>.md` e, se tiver telas em HyperFrames, o código em
`projetos/<tema>/<AAAA-MM-vídeo>/<versão>/` (sem `assets/`: os vídeos e áudios ficam no Mac).

## Texto caprichado (legenda e telas)

Cada pedaço de legenda e cada texto na tela começa com letra maiúscula e termina com pontuação, cortado em frase
inteira, nunca no meio de uma frase ("cada cena…", "isso você…"). A legenda entra no tempo da primeira palavra dela
(tempo por palavra da transcrição da voz), não em pedaços de tempo iguais.

## Imagens do assunto (ChatGPT) e tela do Claude (ideia de 02/12, ainda não testada)

- A tela do Claude Code trabalhando é **desenhada em código** (HyperFrames) ou gravada de verdade, nunca gerada
  por IA de imagem (embaralha o texto).
- Imagens do **assunto** do vídeo (ex.: confeitaria) podem ser geradas no ChatGPT pelo Daniel: eu escrevo os
  prompts (vertical 9:16, sem texto na imagem, no estilo do vídeo), ele gera e salva em `material/` do vídeo.
