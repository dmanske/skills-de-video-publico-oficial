# Google Flow (Omni e Veo): a segunda forma de gerar vídeo

Desde 02/12/2026 temos, além da Higgsfield, o **Google Flow** (o gerador de vídeo do Google, modelo Veo), comandado
pelo Claude por meio do **flow-mcp** (`github.com/GTAI-1/flow-mcp`). Já usado de verdade: Reels faisca-reels terracota
(final 45), Reels "Somos a Taigh" e zoeira "Tá tranquilo". **Modelo recomendado: Omni 1.2** (ver o fim desta página).

## O que é e como funciona

- O flow-mcp é um programa que roda **no Mac**. Ele abre uma **janela própria do Chrome**, já logada na conta Google, e
  clica nos botões do Flow pelo Claude. Não é extensão, não tem servidor de terceiros.
- Usa os **créditos do plano Google AI** da conta (todo Google dá 50 por dia; o Pro dá mais e libera 1080p), e não a
  API paga por uso.
- **Conta usada: a conta Google secundária do Daniel, plano Pro** (escolha dele, para proteger a conta principal:
  automatizar o site pode contrariar os termos do Google). Nunca usar a conta principal.

## O que ele faz de bom para nós

| Função | Para quê |
| --- | --- |
| Personagem fixa (Character Maker) | criar a Claudinha no Flow, a partir da foto dela, e manter o rosto igual em todos os clipes |
| Fotos de cena (stills) | **grátis**: acertar o visual antes de gastar crédito |
| Clipes de vídeo (até ~10 s, 720p ou 1080p) | pessoa falando, cenas, movimento; custo lido do próprio Flow antes, com teto por cena |
| Continuar do último quadro | dois clipes que parecem uma tomada só |
| Narração, legendas, juntar clipes | também tem, mas para isso já usamos ElevenLabs e HyperFrames |

## Diferença importante em relação à Higgsfield

- **Higgsfield (Wan 3.0):** a gente manda a **voz da Keren** e ela desenha a boca em cima. Voz igual em todo vídeo,
  mas a boca precisa de ajuste (`alinhar_boca.py`).
- **Flow (Veo):** a pessoa fala, mas **o Veo cria a própria voz** a partir do texto: não usa a voz da Keren. A boca já
  nasce casada com a fala, só que a voz pode mudar de um clipe para outro. Bom para cenas, B-roll, personagem em
  movimento e vídeos em que a voz não precisa ser a da Claudinha (ou narração por cima).
- Teste combinado (ainda a fazer): **8 s da Claudinha de preto falando a frase 1** no Flow × o mesmo trecho da
  Higgsfield, para comparar boca, rosto e voz. Mostrar o custo antes.

## Onde fica cada coisa

| O quê | Onde |
| --- | --- |
| O programa | `~/flow-mcp` (fora de Documents/Downloads/Desktop, que o macOS protege) |
| A sessão do Google (Chrome separado) | `~/.flow-mcp/chrome-profile` (nunca copiar para o git nem para a vault) |
| Os vídeos que ele baixa | `~/flow-mcp-out/<projeto>/` (no fim, mover para o `trabalho/` do vídeo no Estúdio) |
| Projeto de teste no Flow | "Claudinha teste" (`flow.google.com/project/a4d54988-…`) |
| Ligação com o Claude Code | `~/.claude.json` → `mcpServers.flow` (`/opt/homebrew/bin/node ~/flow-mcp/dist/index.js`); cópia de antes em `~/.claude.json.antes-flow-mcp` |

## Como instalamos (e como refazer num computador novo)

1. **Auditoria antes de rodar** (02/12/2026, versão `770e001`): só fala com `flow.google.com`, a API do Google AI Studio
   (voz, opcional), o Hugging Face (modelo de voz) e o próprio Mac; não lê cookie nem senha; roda só Chrome, ffmpeg,
   whisper e `open`; apaga só temporários, mandando para a Lixeira; sem script escondido na instalação. Repetir a
   auditoria ao atualizar (`git -C ~/flow-mcp pull`).
2. Instalar:
   ```
   git clone https://github.com/GTAI-1/flow-mcp.git ~/flow-mcp
   cd ~/flow-mcp && npm install && npm run build
   ```
   (~480 MB; o pacote `sharp` fica sem o passo de instalação, só serve para a voz/legenda do próprio flow-mcp.)
3. Ligar ao Claude Code: o comando `claude` não existe no Terminal deste Mac (usamos a extensão do VS Code), então
   acrescentar em `~/.claude.json`, dentro de `mcpServers`:
   ```json
   "flow": { "type": "stdio", "command": "/opt/homebrew/bin/node", "args": ["/Users/<usuário>/flow-mcp/dist/index.js"], "env": {} }
   ```
   (com o `claude` no Terminal: `claude mcp add --scope user flow -- node ~/flow-mcp/dist/index.js`).
4. **Entrar na conta (o Daniel, à mão, uma vez):** `cd ~/flow-mcp && node dist/login.js` abre o Chrome do flow-mcp;
   entrar com a **conta secundária Pro** e abrir ou criar um projeto no Flow. A sessão fica guardada.
5. Abrir um **chat novo** no Claude Code: as ferramentas `flow_*` aparecem. Pedir: *"confere a minha sessão do Flow"*.

## Como usar

- **Num chat novo** (o flow-mcp aparece como ferramenta): pedir em português, por exemplo *"confere a sessão do Flow"*,
  *"cria a personagem Claudinha no Flow a partir desta foto"*, *"faz 3 fotos de cena dela"* (grátis), *"agora um clipe
  de 8 s, 720p, no máximo 15 créditos"* (pago, com o custo antes).
- **Sem reiniciar o chat:** o painel local `cd ~/flow-mcp && node dist/studio.js` (abre em `http://127.0.0.1:8787`) e
  as mesmas funções por `POST /api/<função>` com o cabeçalho `x-flow-token` (o token fica em `~/.flow-mcp/token`).
- A janela do Chrome do flow-mcp **tem que ficar aberta** e o Mac **acordado** durante a geração.
- Seguir o nosso padrão: esboço/fotos grátis primeiro, opções numeradas, custo antes, você aprova, só então gerar;
  mesma roupa no vídeo inteiro; legenda caprichada; conferir no fim.

## Padrão de qualidade e custo

- **Sempre pedir na qualidade maior:** `download_quality: "upscaled"` em toda cena (foto em **2K**, vídeo em **1080p**;
  grátis, só demora mais). Sem isso a foto vem pequena (768×1376). Já baixada pequena: rebaixar com `flow_download`
  (`quality: "upscaled"`).
- **Foto é grátis; vídeo custa.** Em foto, mandar `max_credits: 0` (se o Flow cobrar, pula sem gastar). Em vídeo, o
  teto do pedido + o custo mostrado ao Daniel antes.
- Personagem fixa: `reference_images: ["asset:<Nome>"]` + `outfit` (a roupa da cena; o programa acrescenta a "trava" do
  rosto). A versão "do zero" é a mesma cena sem a referência, só com a descrição.

## Primeiro uso (02/12/2026)

- Plano **Pro, 1.050 créditos**; nada gasto em fotos. Projeto "Claudinha - video 18" com a personagem **Claudinha**
  (criada da foto de branco). Fotos de roupa em `~/flow-mcp-out/Claudinha-roupas/` (01 branca, 02 jeans, 03 blazer creme,
  04 tricô terracota, 05 gola alta preta, 06 "do zero"): a 01 saiu igual à Claudinha.
- Outra sessão gerou ao mesmo tempo (`GoFans-Wallpaper`) e descobriu a trava do painel do assistente.

## Pessoa falando no Flow (teste do trecho 1 do 18, 02/12/2026)

- **Preços reais (sondagem com `max_credits: 1`: o Flow cota e recusa sem gastar):** Veo 3.1 Lite 10 · Omni 1.2 Flash
  3/s em 720p (12 por 4 s) · **Veo 3.1 Fast 20** · Veo 3.1 Quality 100 (sai do Flow em 5/12). Download em 1080p grátis.
- **Veo 3.1 Fast** com `first_frame` = foto 2K da Claudinha (tricô terracota) e a fala em português no prompt: veio
  **1080×1920 nativo, 8 s**, muito mais expressiva que a Higgsfield (gestos, sorriso) — o Daniel gostou mais. Mas fala
  **devagar** e **tropeçou** ("copia o vato, copia o formato"). O Omni foi recusado pelo Flow ("Start generation
  disabled") com `first_frame` + 4 s + 720p.
- **Voz da Keren por cima não serve no Veo:** o Veo fala ~2× mais devagar; alinhar a boca à Keren acelera o vídeo 2–3×
  ("ficou muito acelerado"). **Usar a voz do próprio Veo**, acelerar no máximo **1,2×** (vídeo e `atempo`), cortar o
  silêncio do fim.
- **Tropeço:** cortar o pedaço errado deixa um pulo; zoom no corte o Daniel não gostou; transição de 0,15 s quase some,
  mas o ideal é **não ter corte**: gerar de novo com o prompt de fala "quickly and clearly… exactly this line once, word
  for word, with no extra words and no repetition… After the line she smiles and stays silent", **2 variantes**
  (`variants: 2`, 40 créditos) e conferir pela transcrição qual saiu exata.
- Pessoa falando no Flow: a cena precisa do `first_frame` (a personagem por referência e o quadro inicial não andam
  juntos no compositor).

## Se travar (lições de 02/12/2026)

- **Erro "waiting for getByRole('button', { name: /^(Flow )?Agent$/ })":** o **painel do assistente do Flow** (à direita,
  "Untitled session") está aberto; com ele aberto, a caixa de pedido comum e o botão "Flow Agent" somem. Fechar o painel
  (ícone `right_panel_close`, botão "Close" dentro de `flow-agent-panel`) e repetir o pedido (`flow_retry`). Pelo
  código, por CDP (porta 9333, `playwright-core` do `~/flow-mcp`):
  `page.locator('flow-agent-panel').getByRole('button', { name: 'Close', exact: true }).click()`.
  A janela também precisa estar na **tela do projeto** (não na tela da personagem).
- **Uma sessão por vez no Flow:** todas as sessões do Claude usam o **mesmo Chrome** (porta 9333). Duas mexendo ao
  mesmo tempo se atrapalham. Antes de gerar, perguntar às outras sessões (`ListAgents`/`SendMessage`) se alguma está
  usando o Flow.
- **A criação de personagem pode parar numa tela de termos** na primeira vez da conta: o Daniel aceita na janela, e a
  personagem fica como "Untitled character" até receber o nome e o "Done".
- **Alternativa sempre disponível:** o Daniel gera direto na tela do Flow com os prompts que eu escrevo (adiciona a
  personagem pelo "+"), baixa em Downloads, e eu separo.

## Reels terracota inteiro no Omni 1.2 (02/12/2026)

- **Omni 1.2 Flash, 720p, duração do tamanho da fala** (3 a 15 s; 3 créditos/s até 10 s) com o `first_frame` da
  Claudinha: mesma pessoa e sala do começo ao fim, fala exata e **mais rápida que o Veo** (~2,7 palavras/s contra ~2,0).
  O Veo 3.1 Fast trocava o rosto no fim do clipe (5,2 s em diante). Teste barato antes: 360p (um terço do preço).
- **Não dá para gerar em 1080p:** o Omni gera em 360p/720p; o 1080p é o download "upscaled", grátis, de um vídeo pronto.
- **Imagem (Nano Banana, 0 crédito): eu gero e baixo pelo flow-mcp** e sigo o trabalho (combinado de 02/12/2026, Reels
  da Taigh: "pra gerar imagem, tu consegue resolver bem os problemas direto no Flow… Vamos manter assim pra vídeo").
  Para personagem em cenário novo, usar o recorte só do rosto como referência (a foto inteira traz o fundo junto).
- **Vídeo: combinado com o Daniel: ele gera e baixa, eu passo o prompt e o caminho da foto.** Motivo (o flow-mcp, nesse dia):
  deixou na caixa fotos de referência de outra sessão (saiu outra mulher), parou na tela de editar foto (botão de gerar
  desligado), **baixou vídeos de outro projeto** no lugar dos trechos (achar pelo título na grade é frágil), ficou preso
  em "gerando", gerou um trecho **sem anexar a foto** (27 créditos perdidos) e disputava a mesma aba com os cliques dele.
- **Onde caem os downloads:** pelo Chrome do Daniel, em `~/Downloads` com o título do Flow (`Woman_talking_in_office_….mp4`);
  pelo Chrome do flow-mcp, em `~/.flow-mcp/downloads/` com **nome de código**. Eu acho os dois, identifico cada trecho pela
  fala (Whisper) e numero.
- Detalhes, prompts e montagem: `docs/videos/claude-code-e-ia/2026-12-faisca-reels-divulgacao.md`.
- **Montagem (moldes na skill `reels-clone`):** esboço em `modelos/esboco/` (`cenas.json` + `gerar.py`);
  `python3 modelos/flow/prep_flow.py <pasta do esboço> <pasta dos trechos T1…> 1.3` corta cada trecho no fim da fala
  (só conta o silêncio que vai até o fim do arquivo), acelera e casa as palavras com a legenda; depois
  `python3 gerar.py falando A final`, renderizar e `modelos/flow/finalizar.sh <render.mp4> <final.mp4>` (−14 LUFS,
  mede e transcreve). Testado em 02/12/2026 com os 7 trechos do terracota: 39,6 s, sem quadro preto, boca OK nos 7.
- **Voz de outra pessoa num vídeo que já fala** (com autorização): trocador de voz da ElevenLabs (speech-to-speech)
  sobre a fala do Omni; troca o timbre e mantém o tempo da boca.
