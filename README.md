# Skills de vídeo (Daniel)

Tudo o que é preciso para fazer os vídeos do Daniel com IA (Reels de divulgação, tutoriais, vídeos no formato de um
Reels de referência e vídeos de brincadeira): **como pedir, como funciona, quem é quem, onde fica cada coisa e como
recuperar tudo num computador novo.** Esta página explica tudo; os arquivos em `docs/` têm o detalhe.

---

## Instalar (jeito simples: peça ao Claude Code)

Abra o Claude Code no seu computador e escreva:

```
Instala o repositório dmanske/skills-de-video-publico-oficial para mim.
```

Ele baixa o repositório, roda o instalador do kit e mostra a lista do que ficou pronto. No fim, ele diz o que só
você consegue fazer: entrar nas suas contas (Claude, Higgsfield e ElevenLabs). O passo a passo à mão, para quem
preferir, está em [`kit/LEIA-PRIMEIRO.md`](kit/LEIA-PRIMEIRO.md).

---

## 1. Como pedir um vídeo (num chat novo)

Abra o Claude Code na pasta **`~/Documents/GitHub/skills-de-video-publico-oficial`**. Ele lê este repositório sozinho (o
`CLAUDE.md`) e já sabe quem é a Claudinha, o Faísca, as regras e onde parou. Depois é só pedir. Exemplos para copiar:

**Vídeo no formato de um Reels que você viu:**
```
/reels-clone Quero um Reels no formato desse aqui: <link ou "o que baixei agora em Downloads">.
Assunto: <ex.: como organizar o financeiro da minha empresa>. Roteiro próprio, com a Claudinha,
sem música, com os efeitos. Me mostra o esboço sem crédito antes.
```

**Vídeo explicando uma skill sua (tutorial):**
```
Quero um vídeo explicando a minha skill de legenda (legendagem-ptbr), uns 40 segundos,
com a Claudinha, no formato do Reels do Claude Code. Me mostra o esboço sem crédito antes.
```

**Caravana da Neto Tours:**
```
/reels-caravana Faz o Reels da caravana Flamengo x Palmeiras, dia 14/12, R$ 450,00,
saídas de Joinville e Curitiba. Formato com o Neto falando. Esboço antes.
```

**Vídeo seu (gravado no celular):**
```
/editonny Baixei em Downloads um vídeo meu falando sobre <assunto>. Corta as pausas,
põe legenda caprichada e o Faísca no canto. Me mostra antes de finalizar.
```

**Vídeo de zoeira:**
```
Quero um vídeo de zoeira pro meu amigo <nome>, uns 30 segundos, sobre <a história>.
Me dá 3 ideias de roteiro antes.
```

**Vídeo ou cenas no Google Flow** (outra opção além da Higgsfield; abrir um chat novo):
```
Confere a minha sessão do Flow. Depois cria a Claudinha lá a partir da foto dela de preto e me mostra 3 fotos de cena (grátis) antes de gerar vídeo.
```

**Criar uma personagem nova:**
```
Quero criar uma personagem nova para vídeos de <assunto>. Me mostra as opções de rosto, roupa e voz.
```

**Versão em inglês de um vídeo pronto:**
```
Faz a versão em inglês do Reels da faisca-reels (o misto). Me manda as vozes para eu escolher e o esboço antes.
```
O processo: roteiro adaptado para o inglês (você aprova lado a lado com o português) → a voz em inglês (a própria
Keren com sotaque ou uma voz americana: 3 ou 4 amostras, ou direto a **definitiva**, se já escolhida) → telas e
legendas em inglês (grátis) → esboço sem crédito → a boca dela de novo na Higgsfield (mesmo custo da versão em
português; pergunta a roupa antes) → conferência. Os arquivos levam `EN` no nome (`16_…_EN.mp4`; final
`…_EN_FINAL.mp4`), na mesma pasta do vídeo.

**Continuar um vídeo que ficou no meio:** `/retomada`

Dicas:
- Baixe tudo em **Downloads** (referência, imagens do ChatGPT, fotos) e diga "baixei agora": o Claude acha e separa.
- Para mudar algo, fale pelo **número do arquivo**: "no 06, tira a música".
- Não precisa lembrar das regras: ele já segue o padrão abaixo.

---

## 2. Como todo vídeo é feito (o padrão)

1. **Roteiro próprio**, curto (~40 s), em frases simples. Nunca copia a fala de ninguém: de um Reels de referência,
   só o formato (ritmo, cortes, telas).
2. **Prévia com abas**, aprovada aba por aba: **Enquadramento** (rosto no meio, nada cortado), **Legenda** (não tampa
   rosto nem mascote), **Elementos** (mascote, logo, tela final), **Som** (música 12 a 15 dB abaixo da voz, se tiver),
   **Custo**.
3. **Esboço em vídeo sem gastar crédito**: a personagem em foto parada, a voz de verdade, as telas, as legendas e os
   efeitos já como no final. As variações saem **numeradas** (`01_`, `02_`…) para você escolher pelo número.
4. Você escolhe. **Só então** a personagem é gerada falando (Higgsfield, ~0,75 crédito por segundo, custo mostrado
   antes) e o vídeo é montado.
5. **Conferência no fim**: fotos de vários momentos, volume medido (perto de −14 LUFS, sem estourar), a fala do vídeo
   pronto transcrita (para ver se não cortou nada) e **a boca da personagem não pode mexer sem voz** (cada cena dela
   acaba quando a voz acaba).
6. O aprovado vai para a pasta `final/` do vídeo, e tudo fica documentado.

**Regras que valem sempre:**
- **Fazer só o que foi escolhido:** se o pedido já diz o formato (ex.: "só o misto"), fazer **só esse**, no esboço e
  no final. Sem formato dito: **perguntar antes** qual (misto × ela o tempo todo, com o custo de cada um), sem montar os
  dois à toa. Se o Daniel deixar um formato **definitivo**, usar direto sem perguntar. (Pedido dele, 02/12/2026: "se eu
  já escolher um vídeo, não precisar fazer os 2".)
- **Legenda e texto na tela caprichados:** letra maiúscula no começo, pontuação no fim, frase inteira (nunca "cada
  cena…" solto).
- **Mesma roupa no vídeo inteiro**; se a personagem tem mais de uma roupa, o Claude **pergunta qual**.
- **Sem música** a não ser que você peça; efeitos "whoosh" nas trocas de tela e "plim" nos ✓.
- **Mascote só no tema dele** (Faísca em vídeo sobre o Claude ou de IA; urubu na caravana), ao lado da legenda.
- A **tela do Claude** trabalhando é desenhada em código, no estilo do app do Claude (conversa com balão), nunca
  gerada por IA de imagem.
- Nada é publicado sozinho: quem posta é você.

Detalhe: [`docs/PADRAO.md`](docs/PADRAO.md).

---

## 3. Quem é quem (personagens)

| Nome | O que é | Voz |
| --- | --- | --- |
| **Claudinha** | nossa apresentadora gerada por IA (cabelo preto longo, colar dourado, cadeira gamer). Roupas: camiseta branca e camiseta preta (o Claude pergunta qual) | **Keren**, uma voz da ElevenLabs ("Keren" é o nome da voz; "Claudinha" é a personagem) |
| **Neto** | dono da Neto Tours, em personagem 3D; só nos vídeos da Neto Tours | a voz dele, clonada com autorização |
| **Faísca** | mascote: estrelinha laranja de raios com perninhas | não fala |
| **Urubu** | mascote da caravana do Flamengo | não fala |

**Escolhas definitivas:** o que você escolhe uma vez (a voz em português, a voz em inglês, o visual) fica gravado na
ficha da personagem ou no padrão, e nenhum chat pergunta de novo, até você dizer "troca a voz…". Só a **roupa** (sempre
pergunta) e o **formato** (misto ou ela o tempo todo, porque muda o custo) são perguntados a cada vídeo, e só se o
pedido não disser; dito o formato, sai **só aquele** (e dá para deixar um formato definitivo).

Cada uma tem uma ficha no acervo (`~/Downloads/Estúdio/_Acervo/Modelos IA/<Nome>/FICHA.md`). **Para criar uma
personagem nova**, o Claude mostra 4 rostos numerados (você gera no ChatGPT com os prompts dele, de graça, ou ele gera
na Higgsfield), 2 ou 3 roupas, 3 ou 4 vozes para ouvir, você escolhe o nome, e ele registra tudo.
Detalhe: [`docs/PERSONAGENS.md`](docs/PERSONAGENS.md).

---

## 4. Onde fica cada coisa

```
~/Downloads/Estúdio/                     ← os vídeos (pasta local; cópia no iCloud Drive, atualizada sozinha)
├── _Acervo/                             ← o que se reaproveita: Claudinha, Neto, Faísca, urubu, vozes, fotos
├── Claude Code e IA/
│   └── 2026-12 Reels faisca-reels/      ← vídeo com várias versões: uma pasta por versão
│       ├── LEIA-ME.md                   ← tabela: versão · arquivo para ver · situação · próximo número
│       ├── 1 Branca - voz Keren/        ← "FINAL …mp4" em cima + rascunhos/
│       ├── 3 Terracota - voz dela/      ← "FINAL Terracota.mp4" + trechos/ (T1…T7) + testes/
│       └── _apoio/                      ← prévias e código (você não precisa abrir)
│   (vídeo de uma versão só: final/, rascunhos/, previas/, referencia/, material/, trabalho/)
├── Caravanas Neto Tours/…
└── Zoeira e Amigos/…
```

| O quê | Onde |
| --- | --- |
| Os vídeos e o acervo | `~/Downloads/Estúdio` (local) + cópia em **iCloud Drive/Estúdio** |
| Regras, skills, padrão, fichas, código das telas | **este repositório** (GitHub) e o segundo cérebro |
| Reels baixados do Instagram | `~/Downloads/Instagram/<perfil>/` (a extensão InstaGrabber salva ali) |
| Bancada da ferramenta enquanto um vídeo é feito | `~/Downloads/editonny` (pasta **escondida**; esvazia no fim de cada vídeo) |
| Chaves e senhas | só no Mac (`~/.config/…`); onde estão, anotado em `ambientes.md` do segundo cérebro |

**Nome dos arquivos:** sempre com número de referência na frente (`06_…`) e depois
`<Projeto>_<Vídeo>_<OQueMuda>.mp4`; o aprovado em `final/` termina em `_FINAL.mp4`. Vídeo com várias versões:
`FINAL <Versão>.mp4` na pasta da versão e os rascunhos como `45 Terracota 1.3x.mp4` (número único, nunca repete).

---

## 5. Computador novo ou formatado: como tudo volta

São **3 passos**; o resto volta sozinho.

1. **Entre na sua conta Apple** com o **iCloud Drive ligado** e espere a pasta `Estúdio` aparecer lá (alguns GB).
2. **Rode o instalador do segundo cérebro** no Terminal:
   ```
   gh repo clone dmanske/segundo-cerebro-oficial ~/Documents/GitHub/segundo-cerebro-oficial
   python3 ~/Documents/GitHub/segundo-cerebro-oficial/Projetos/regras/configurar-mac.py
   gh repo clone dmanske/skills-de-video-publico-oficial ~/Documents/GitHub/skills-de-video-publico-oficial
   ```
   Ele instala as regras, as skills e as ferramentas, **traz o Estúdio do iCloud para `~/Downloads/Estúdio`** e esconde
   a bancada.
3. **Entre de novo nos serviços:** `higgsfield auth login` e cole a chave da ElevenLabs em
   `~/.config/legendagem-ptbr/elevenlabs.env` (onde pegar: `ambientes.md` do segundo cérebro).

**Como a cópia do iCloud funciona:** você trabalha na pasta local; toda vez que o Claude Code abre, a cópia do iCloud
fica igual ao Mac (inclusive o que foi apagado). No Mac novo, ela faz o contrário e traz para o Mac. Com dois Macs,
trabalhe num de cada vez. Detalhe: [`docs/COMPUTADOR-NOVO.md`](docs/COMPUTADOR-NOVO.md).

---

## 6. Ferramentas e custos

| Ferramenta | Para quê | Custo |
| --- | --- | --- |
| **HyperFrames** | monta o vídeo (telas, legendas, animações) | grátis, no Mac |
| **Higgsfield** (Wan 3.0, 480p) | a personagem falando | ~0,75 crédito por segundo (Reels de 40 s com ela falando só no começo e no fim ≈ 12 créditos; o tempo todo ≈ 31) |
| **Higgsfield** (GPT Image 2.6) | fotos de personagem e de cena | ~2 créditos por foto (ou grátis no ChatGPT, você gera) |
| **Google Flow (Veo)**, pelo flow-mcp | personagem fixa, fotos de cena (grátis), clipes de vídeo; **a voz é a do Veo, não a da Keren** | créditos do plano Google AI (conta secundária Pro); ver [`docs/GOOGLE-FLOW.md`](docs/GOOGLE-FLOW.md) |
| **ElevenLabs** | a voz (Keren), clone de voz, efeitos | ~650 caracteres por Reels de 40 s |
| **Whisper** (da editonny) | transcrever a fala | grátis, no Mac |
| **ffmpeg** | som e recortes | grátis, no Mac |

Skills do Claude Code: `reels-clone`, `reels-caravana`, `editonny`, `hyperframes`, `legendagem-ptbr` (a sua skill de
legenda). A versão pública da skill de Reels é a **[faisca-reels](https://github.com/dmanske/faisca-reels-oficial)**.
Lista completa e como instalar: [`docs/SKILLS.md`](docs/SKILLS.md).

---

## 7. O que mais tem neste repositório

| Pasta | O que é |
| --- | --- |
| `docs/` | o detalhe de tudo acima, a ficha de cada vídeo (`docs/videos/`) e as cópias das regras (`docs/regras/`) |
| `projetos/` | o código das telas de cada vídeo (sem os vídeos, que ficam no Estúdio) |
| `scripts/` | conferência (medir o som, frases mais compridas da legenda, molde da prévia) e a atualização das cópias do segundo cérebro |
| `skills/` | cópia das nossas skills de vídeo (o original fica no segundo cérebro) |
| `kit/` | para instalar em outro computador (Mac ou Windows) com as contas da própria pessoa, com guia para leigos |

Repositório público. Nenhuma chave ou senha aqui.
