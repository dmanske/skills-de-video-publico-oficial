---
name: arte-jogo
description: Faz a arte de divulgação de jogo da Neto Tours Viagens para o Instagram (feed 1080×1350; Stories/Reels 1080×1920 só quando o Daniel pedir), no padrão visual aprovado em 01/12/2026 (pôster com bandeiras, painéis vermelhos, preço dourado, Maracanã). Edita as artes-mestras no GPT Image pelo Higgsfield, trocando só o que muda (times, escudos, bandeiras, campeonato, data, preço, saídas, jogador), pesquisa nome e logo oficiais do campeonato, mostra 3 ou 4 fotos de jogador para o Daniel escolher, gera primeiro o feed com e sem jogador, confere cada texto ampliado e entrega na pasta da marca. Use quando o Daniel digitar /arte-jogo ou disser "faz a arte do jogo", "arte do Flamengo x Vasco", "arte da próxima viagem", "post do jogo", "divulgação da caravana".
---

# Arte de jogo (Neto Tours)

Escreva em português do Brasil, curto, sem termo técnico.

**Pasta da marca:** `~/Downloads/Estúdio/Caravanas Neto Tours/` (Estúdio V2.0 desde 05/12/2026, com cópia no iCloud. Se
mudar de lugar, trocar o caminho aqui, na `reels-caravana` e nas notas que citam a pasta). Lá ficam: `Marca/Manual da marca.md`,
`Marca/Logo atual/`, `Marca/Fontes/`; em `Materiais Reutilizáveis/Arte de jogo/`: `Modelo da arte.md`, `Ficha do jogo.md`,
`Artes mestras/`, `Jogadores/`, `Peças/`, `Fundos Higgsfield/`; e as entregues em `Redes Sociais/Artes de jogos aprovadas/`.
**Ler o `Manual da marca.md` e o `Modelo da arte.md`
antes de gerar**: eles têm as cores, as regras e os prompts completos.

**Ferramenta:** GPT Image 2.6 (`gpt_image_2_6`, o gerador do ChatGPT) pelo CLI `higgsfield`, qualidade alta,
2 créditos por imagem. Ver o saldo com `higgsfield account status` antes de começar e dizer o gasto no fim.

## O que foi decidido (Daniel, 01/12/2026) e não muda

- **Estilo pôster**, o da arte original: bandeiras dos clubes nos cantos, escudos, faixas vermelhas brilhantes,
  preço dourado com volume, estádio no pôr do sol embaixo, rodapé escuro. **Nunca** arte limpa ou minimalista
  (testada e recusada).
- **Nunca começar do zero:** toda arte sai da **edição de uma arte-mestra**, para o layout ficar igual. O
  "modelo fixo" (fundo + texto escrito por fonte, como a skill `arrumar-ingresso`) foi testado e recusado.
- **Fixos em toda arte:**
  - **O que inclui:** ÔNIBUS LEITO MASTER · PASSEIO NA GÁVEA · INGRESSO DO JOGO · TOURS PELO RJ ("isso nunca muda");
  - **WhatsApp:** (47) 99999-9999;
  - **Rodapé:** "Neto Tours Viagens — Realizando sonhos, criando histórias.";
  - **"PIX FACILITADO"** e **"RETORNO APÓS O JOGO"**, salvo aviso.
- **Preço sempre com centavos:** "R$ 690,00".
- **Campeonato:** nome oficial e fase (ex.: "CAMPEONATO CARIOCA 2027 · TAÇA GUANABARA"), e a **logo oficial do
  campeonato** quando já tiver sido divulgada.
- **Duas versões de layout, as duas válidas:** com o nome dos times e **só com os escudos** (escudos grandes com um
  "X" no meio). Perguntar qual usar, ou fazer as duas.
- **Jogador:** sempre a partir de foto real, escolhida pelo Daniel entre 3 ou 4 que eu levanto antes. A IA redesenha
  o jogador a partir da foto (versão preferida); avisar que o rosto foi redesenhado. Direito de imagem: a Neto Tours
  sabe do risco e escolheu usar.
- **Tamanhos:** feed 1080×1350 (4:5) e story 1080×1920 (9:16). No story, nada importante nos 250 px de cima nem nos
  340 px de baixo.

## Passo a passo

1. **Dados do jogo.** O Daniel manda o que muda (times, campeonato, data, preço, saídas). Faltando algo, perguntar
   pela `Ficha do jogo.md`. Não inventar data nem preço. Saídas, se ele disser "as de sempre": Blumenau, Gaspar,
   Ilhota, Itajaí, Balneário Camboriú, Piçarras, Joinville, Curitiba.
2. **Pesquisa** (WebSearch; fonte oficial primeiro: federação, CBF, site do clube):
   - nome oficial do campeonato, fase/rodada, data ou janela de datas, estádio e mando;
   - se a logo oficial do campeonato já saiu (se sim, baixar para `Peças/` e mandar como imagem de referência).
   Mostrar a fonte de cada informação ao Daniel.
3. **Fotos do jogador.** Buscar 3 ou 4 fotos recentes do time da casa:
   - **Flamengo:** o site oficial guarda as fotos em `storage.googleapis.com/crf-strapi-media-prd/`, achadas nas
     notícias de `flamengo.com.br/noticias/futebol`;
   - **outros clubes:** o site oficial ou notícias.
   Salvar em `Jogadores/<AAAA-MM> <Casa x Visitante>/`, abrir no Pré-Visualização (`open`) e **esperar a escolha**.
   Dizer a qualidade de cada uma (resolução, se dá para recortar).
4. **Feed primeiro: duas artes, uma com jogador e uma sem** (pedido do Daniel). Gerar as duas em paralelo:
   - **com jogador:** `Artes mestras/mestra-feed-jogador.png` + a foto escolhida;
   - **sem jogador:** `Artes mestras/mestra-feed.png` (com nomes) ou `Artes mestras/mestra-feed-so-escudos.png`, conforme o Daniel.
   Conferir (passo 6), abrir as duas e **esperar o Daniel definir** qual segue.
5. **Story só quando o Daniel pedir** ("vamos gerar sempre do feed; se precisar para as próximas, a gente pede",
   01/12/2026). Não oferecer nem gerar por conta própria. Quando pedir: `Artes mestras/mestra-story.png` ou
   `Artes mestras/mestra-story-so-escudos.png`; com jogador, mandar também a foto e pedir o jogador no meio, fora das
   faixas de cima e de baixo.
6. **Conferir cada imagem** com `scripts/arte.sh conferir`, que corta faixas ampliadas, e ler cada faixa (Read):
   times, escudos no lado certo (casa à esquerda), bandeiras, campeonato, data, preço com ",00", os 4 itens fixos
   (sem dois-pontos sobrando), cidades com acento, telefone dígito por dígito, rodapé, logo da Neto Tours igual,
   área segura do story. Erro: pedir uma edição **só daquele ponto** ("Change ONLY the text X to Y. Keep absolutely
   everything else identical."). O "J" de "RJ" com perninha é o desenho da letra, não erro.
7. **Entregar** com `scripts/arte.sh entregar` em `Artes de jogos aprovadas/<AAAA-MM> <Casa x Visitante>/` (1080×1350 e
   1080×1920), abrir a pasta, acrescentar o jogo no "Histórico" do `Modelo da arte.md` e guardar os prompts usados
   num `prompts.txt` na pasta do jogo. Dizer os créditos gastos.

## Prompt de edição (base)

Inglês para as instruções, português entre aspas para o que vai escrito. Sempre terminar mandando manter o resto.
Os prompts completos (só data/preço, jogo novo, jogador, correção pontual) estão no `Modelo da arte.md`. Jogo novo:

```
Edit this exact poster for a new match. Change ONLY:
- Team names: "<CASA> x <VISITANTE>" (same bold condensed italic style)   ← omitir na versão só com escudos
- Left crest: official <CASA> crest. Right crest: official <VISITANTE> crest.
- Top-left waving flag in <CASA> colors; top-right waving flag in <VISITANTE> colors.
- Competition banner: "<CAMPEONATO> · <FASE>".
- Date: "<DATA>" and "<DATA A CONFIRMAR, se for o caso>".
- Price: "R$ <VALOR>" (the ",00" must be clearly visible).
- Bottom stadium: <ESTÁDIO> at golden hour, labeled "<NOME>".   ← só se não for o Maracanã
- "SAÍDAS: <cidades>."
Keep absolutely everything else identical: layout, Neto Tours logo, "O QUE INCLUI" list, "PIX FACILITADO",
"RETORNO APÓS O JOGO", WhatsApp "(47) 99999-9999", footer, colors, glossy red panels, golden 3D price.
```

Escudo de clube menos conhecido pode sair errado: comparar com o escudo oficial. Se errar, colar o oficial por cima
(baixar do Wikimedia Commons para `Peças/escudo-<clube>.png`).

## Script

`scripts/arte.sh` (passar caminhos como argumento):

- `gerar <mestra.png> <4:5|9:16> <saida.png> <arquivo-do-prompt.txt> [foto-extra ...]` gera no Higgsfield e baixa a
  imagem em resolução cheia (o link certo é o `.png` de `d8j0ntlcm91z4`, não o `_min.webp` nem o da imagem enviada).
- `conferir <imagem.png> <pasta>` corta 5 faixas sobrepostas, ampliadas, para ler o texto.
- `entregar <imagem.png> <saida.png> <feed|story>` redimensiona para 1080×1350 ou 1080×1920.

## Cuidados

- Não apagar nem sobrescrever `Artes mestras/`. Arte nova que o Daniel quiser como base vira mestra nova, com outro nome.
- Trabalhos do Higgsfield que não foram lançados nesta conversa (aparecem em `higgsfield generate list`) não são
  meus: não baixar nem mexer.
- Não publicar no Instagram nem mandar para ninguém: entregar os arquivos ao Daniel.
