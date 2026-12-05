# Quando usar qual skill

Mapa de **para que serve cada skill e quando ela entra**. O que está instalado em cada Mac fica em
`LISTA.md` (na vault) (gerado sozinho); este arquivo é escrito à mão e explica a escolha. Criado em 29/10/2026.

**Como o Claude escolhe:** em toda conversa ele recebe a lista das skills com uma linha de descrição e chama a que
combina com o pedido. Isso é julgamento, não garantia. Por isso as situações importantes estão marcadas como
**Regra** (o `CLAUDE.md` manda usar) e as que dependem de você como **Você chama**.

Legenda: **Regra** = obrigatória na situação · **Auto** = o Claude chama quando o pedido combina · **Você chama** = só
com o comando.

**Quanto custa ter skill instalada:** quase nada. O Claude recebe só o nome e uma linha de cada skill; o texto inteiro
(o `SKILL.md`) só é lido quando ela é usada. Muitas skills parecidas atrapalham mais a escolha do que o contexto.

**Global × projeto × plugin:**
- **Global** (padrão): vale em todos os projetos e em todos os Macs. As do Daniel moram em `skills/` desta pasta; as de
  terceiros entram por `npx skills add` (registro em `skill-lock.json`).
- **Só de um projeto:** fica em `.claude/skills/` do repositório e só aparece quando a conversa é naquele projeto.
  Anotar em `POR-PROJETO.md` (na vault).
- **De plugin** (nome com dois-pontos, ex.: `mercadopago:mp-review`): vêm junto com um plugin do Claude Code.
- **Do próprio Claude Code** (`code-review`, `simplify`, `security-review`, `run`, `loop`, `schedule`, `init`,
  `update-config`, `fewer-permission-prompts`, `plugin-authoring`, `keybindings-help`, `claude-api`): já vêm
  instaladas; não precisam de registro.

## Começar, planejar, terminar

| Situação | Skill | Quando |
|---|---|---|
| Começar um projeto (ou completar o padrão num que já existe) | `projeto-novo` | **Regra** + **Você chama** (`/projeto-novo`). Pastas, docs, arquitetura, vault, catálogo e memória de uma vez. |
| Funcionalidade, módulo, tela ou projeto **novo** | `brainstorming` | **Regra.** Antes de qualquer código: entende o objetivo, faz perguntas uma de cada vez, propõe 2 ou 3 caminhos. Não entra em correção de bug, ajuste pequeno nem pedido de alteração (este tem a `pedido`). |
| Plano com várias etapas (depois do brainstorming) | `writing-plans` | **Regra.** Quando a mudança tem mais de uma etapa ou mexe em vários arquivos. |
| Lista de ajustes de alguém | `pedido` | **Regra** + **Você chama** (`/pedido`). Entendimento item por item antes de mexer. |
| Fim do trabalho | `encerrar` | **Você chama** (`/encerrar`). O Claude lembra uma vez por entrega. |
| Salvar "onde paramos" no meio da tarefa (sessão pode cair, troca de ferramenta ou de Mac) | `retomada` | **Regra** ao fim de cada etapa de tarefa longa + **Você chama** (`/retomada`). Lida ao começar a conversa. |
| Arrumar downloads (torrent, filme, série, foto, aplicativo…) numa pasta `Baixados` | `arrumar-download` | **Você chama** (`/arrumar-download`). Mostra o plano e espera o ok; o lixo vai para a Lixeira. |
| Organizar a coleção XXX do HD (nome, thumb, pastas por artista/site/tipo/qualidade, cópias) | `arrumar-xxx` | **Você chama** (`/arrumar-xxx`, `/arrumar-xxx ~/Downloads`, `/arrumar-xxx tudo`). Tudo entra por `00 - xxx/Entrada/`. Plano antes; o que sai vai para a Lixeira. |
| Filme sem som na TV (DTS) ou tocando só o comentário | `converter-audio-tv` | **Você chama** (`/converter-audio-tv`) ou diz "converte o áudio". Cria uma cópia em Dolby; o original fica. |
| Achar uma skill nova para um assunto | `find-skills` | Auto. |
| Criar uma skill nossa | `anthropic-skills:skill-creator` | Auto. Skill do Daniel vai em `skills/<nome>/` deste repositório. |
| Mudar configuração do Claude Code (permissões, ganchos) | `update-config` | Auto. |

## Telas e visual

| Situação | Skill | Quando |
|---|---|---|
| Revisar, corrigir ou documentar uma tela | `impeccable` | **Regra** em pedido de tela. Comandos no guia `Referências/guia-skills-design-e-texto.md`. Projeto sem `PRODUCT.md`/`DESIGN.md`: `/impeccable init` e `document`. |
| Tela nova sem design system definido (direção estética) | `frontend-design` | Auto. Junto com a regra das 3 ou 4 opções. |
| Consultar estilos, paletas, pares de fontes, regras de UX | `ui-ux-pro-max` | Auto, como consulta. |
| Tokens de design (cores, espaçamento) e design system | `design-system` | Auto. |
| Componentes shadcn/Tailwind | `ui-styling` | Auto. |
| Logo, identidade, banner, apresentação | `design`, `brand`, `banner-design`, `slides` | Auto. |
| Gráfico, painel de números | `dataviz` | Auto. |
| Animação | `gsap-*` | Auto. |
| Página publicada como Artifact | `artifact-design` | Auto. |
| Página publicada como Artifact **grande** (várias telas, estado, shadcn), para usar no celular ou compartilhar | `web-artifacts-builder` | Auto. Monta um projeto React + Tailwind + shadcn e junta num HTML só. Página simples: só `artifact-design`. Site ou sistema de verdade (login, Supabase, pagamento): não, vai pelo padrão de projeto. |

`ckm-design-suite:*` (plugin sincronizado do claude.ai) **está desligado** em `skillOverrides`: é cópia das
skills de design acima.
| Landing, site, página de venda com animação (hero com vídeo, rolagem, 3D) | `motionsites-web-builder` | Auto ao pedir site/landing. Nas telas do sistema, `impeccable` e o design system mandam. Opções de estilo também em getdesign.md e componentes no 21st.dev (`Referências/solucoes/referencias-de-design.md`). |

## Texto

| Situação | Skill | Quando |
|---|---|---|
| Qualquer texto que alguém vai ler (site, WhatsApp, e-mail, post, textos de tela) | `stop-slop` ao escrever + `humanizer` na revisão final, antes de entregar | **Regra.** Contrato e termo jurídico, não. |
| Reescrever um texto que já existe e está com cara de IA (seu, de outra pessoa ou de outra IA) | `humanizer` | Você chama (`/humanizer`). |
| Contrato: revisar cláusulas e riscos | `contrato-review` | Você chama. |
| Pesquisa de direito brasileiro, minuta, parecer | `legalbr` | Você chama. |
| Word, PDF, Excel, PowerPoint | `anthropic-skills:docx`, `pdf`, `xlsx`, `pptx` | Auto. |

## Banco, código e integrações

| Situação | Skill | Quando |
|---|---|---|
| Migração, tabela, RLS, policy, índice, consulta lenta | `supabase-postgres-best-practices` | **Regra.** Antes de escrever a migração. |
| CLI do Supabase, edge functions | `supabase` | Auto. Sempre pelo CLI (regra "Serviços externos sempre pelo CLI"). |
| Pagamento, PIX, Mercado Pago | `mercado-pago` | **Regra.** |
| Desempenho de React | `vercel-react-best-practices` | Auto. |
| Dividir tela ou componente grande em partes (arquivo perto do teto de 600 linhas, refatoração de arquivo grande) | `vercel-composition-patterns` | **Regra** "Tamanho de arquivo". Antes de dividir um componente React. A parte de React 19 só vale em projeto com React 19. |
| Deploy e configuração na Vercel | `vercel:*` | Auto, só em projeto na Vercel. |
| Chamar a API do Claude num sistema | `claude-api` | Auto. |

## Segurança (6 skills; a porta de entrada é a `seguranca`)

| Situação | Skill | Quando |
|---|---|---|
| "Teste de segurança", "auditoria", "posso publicar?" | `seguranca` | **Regra** + **Você chama** (`/seguranca`). Ela decide qual das de baixo usar. |
| Projeto com Supabase + front (quase todos) | `auditoria-seguranca` | Chamada pela `seguranca`. Método principal, em fases. |
| Projeto sem Supabase (app de Mac, CLI, API própria) | `security-audit` (Cloudflare) | Chamada pela `seguranca`. |
| Segunda opinião independente, varredura grande | `claude-security` | Você chama. Gasta muitos tokens. |
| Só as mudanças do branch atual | `security-review`, `find-bugs` | Auto, antes de publicar uma mudança grande. |
| Modelagem de ameaças geral | `007` | Só se as outras não cobrirem. |

## Revisão de código

| Situação | Skill | Quando |
|---|---|---|
| Revisar o que mudou (bugs) | `code-review` | Você chama (`/code-review`). |
| Limpar e simplificar o que mudou | `simplify` | Você chama. |
| Erro, bug, teste falhando: achar a causa antes de corrigir | `systematic-debugging` | **Regra.** Reproduzir, uma hipótese por vez, sem correção no chute. |
| Correção ou função nova: teste que falha antes e passa depois | `test-driven-development` | **Regra** em correção de erro. Teste de dinheiro: estragar a conta numa cópia e ver o teste falhar. |
| Antes de dizer "pronto", "corrigido", "passou" e antes do commit | `verification-before-completion` | **Regra.** Mostrar o resultado da conferência. |
| Mudança grande (dinheiro, permissão, banco, várias etapas) antes do commit | `requesting-code-review` | **Regra.** Revisão por agente separado, sem a conversa. Para revisar só o diff à mão, `/code-review`. |

## Mídia

| Situação | Skill | Quando |
|---|---|---|
| Imagem, vídeo, áudio, fotos de produto, sites Higgsfield | `higgsfield-*` | Você chama (gasta crédito). |
| Editar vídeo seu no Mac conversando (Reels, anúncio, aula, juntar tomadas, legenda, cenas visuais, adaptar uma referência) | `editonny` | **Você chama** (`/editonny` no Claude Code, `$editonny` no Codex). Tudo local, sem custo; os trabalhos ficam em `~/Downloads/editonny`. |
| Legendas em português (SRT), inclusive "ressincronizar" (tempo do inglês + texto PT) | `legendagem-ptbr` | Auto. |
| Ingresso de jogo para o app do GoFans: todo ingresso no padrão único 1080×1197 (layout do Fla x Chape), a partir do print do fornecedor ou gerado para quem não recebeu; o exemplo do jogo dá só escudos, data e estádio | `arrumar-ingresso` | **Você chama** (`/arrumar-ingresso`) ou diz "arrumar ingresso". Local, sem custo; não usa Higgsfield. |
| Arte de divulgação de jogo da Neto Tours para o Instagram (feed; story só se pedir), no padrão pôster aprovado: troca times, escudos, bandeiras, campeonato, data, preço e jogador editando as artes-mestras; feed com e sem jogador primeiro | `arte-jogo` | **Você chama** (`/arte-jogo`) ou diz "faz a arte do jogo". Usa o Higgsfield (GPT Image, ~2 créditos por imagem). Pasta da marca: `~/Downloads/Estúdio/Caravanas Neto Tours/_Marca Neto Tours/` |
| Reels de divulgação de caravana de jogo da Neto Tours (apresentadora ou mascote falando, mapa de satélite do trajeto, cenas em vídeo de IA, legenda e cartão final) | `reels-caravana` | **Você chama** (`/reels-caravana`) ou diz "faz o Reels da caravana". Mostra a prévia de todas as telas antes de gastar crédito; usa ElevenLabs e Higgsfield (Wan 3.0), uns 70 a 115 créditos. |
| Clonar um Reels de referência (outro perfil): mesmo formato, passos, telas e fala, trocando quem aparece (o Daniel, uma modelo ou personagem de IA) e a voz; português e inglês | `reels-clone` | **Você chama** (`/reels-clone`) ou diz "quero um vídeo igual esse", "clona esse Reels". Transcreve e decompõe a referência, mostra foto e vozes antes de gastar; Higgsfield (GPT Image + Wan 3.0 480p, ~60 créditos por idioma) e ElevenLabs. |
| QR codes do Museu Flamengo (PDF da ElevenTickets, um ingresso por página) para subir no GoFans em "QR Codes dos Passeios": tira o QR original de cada página como 01.jpg, 02.jpg… e confere com o código impresso | `museu` | **Você chama** (`/museu`) ou diz "recorta os QR do museu". Local, sem custo; substitui o iLovePDF. |
| Animação, gráfico, número animado, título, vídeo de lançamento sem gravação; refazer um vídeo de referência; apresentação animada | `hyperframes` (+ `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `slideshow`) | Auto ao pedir vídeo animado. Vídeo gravado pelo Daniel: `editonny` primeiro. Guia: `Referências/solucoes/edicao-de-video-com-ia.md` |
| Montar ou ajustar vídeo vendo a linha do tempo (o Daniel mexe à mão) | `openfilm` + app OpenFilm | Você chama, ou abre o app OpenFilm |
| "Assiste esse vídeo" com link (YouTube, Instagram, outros sites do `yt-dlp`) ou arquivo local: quadros com o tempo + legenda/transcrição para resumir, achar um trecho ou conferir o que aparece | `watch` (plugin `watch@claude-video`, `/watch`) | Auto ou você chama. Modo **local** (sem chave, nada sai do Mac além do download); vídeo sem legenda: transcrever com o `whisper-cli` local (regra "Vídeo ou áudio do Daniel"). Gemini só com o ok do Daniel (o vídeo vai para o Google). |

## Engenharia reversa e plugin do Mercado Pago

| Situação | Skill | Quando |
|---|---|---|
| Estudar o app original (Tuxera, Typeless, WhatsApp Web…) pelo binário ou pela página | `reverse-engineer-anything` (REA) | Auto. Regra "Engenharia reversa" do `CLAUDE.md`: comparar com o original antes de concluir a causa. |
| Integrar, revisar ou testar o Mercado Pago com as ferramentas oficiais | `mercadopago:mp-*` (plugin oficial) | Auto, **junto** com a nossa `mercado-pago`, que manda nas regras (inventário, uma aplicação por projeto). |

## Ferramentas do Orca (terminal)

`orca-cli`, `orchestration`, `computer-use`: só quando o trabalho é no Orca.

## Por que temos cada skill (registro de instalação)

**Precisa?** **Essencial** = uma Regra depende dela; não tirar · **Útil** = entra sozinha e ajuda · **Opcional** = só
quando você chama; pode tirar sem perder nada. "Motivo não registrado" = instalada antes deste registro (01/11/2026).

| Skill | Desde | Por que instalamos | Precisa? |
|---|---|---|---|
| `encerrar`, `pedido`, `retomada`, `projeto-novo`, `seguranca` | 28 a 29/10/2026 | Nossas: fim de sessão, pedidos da equipe, ponto de retomada, projeto no padrão, porta de entrada da segurança | Essencial |
| `arrumar-download` | 01/11/2026 | Nossa: o Daniel baixa torrents com filme, legenda e lixo na mesma pasta e queria tudo arrumado por tipo, com o nome da pasta, sem apagar de vez (decidir o tipo exige julgamento, por isso skill e não regra do FinderX) | Opcional |
| `vercel-composition-patterns` | 28/11/2026 | Da Vercel (`vercel-labs/agent-skills`, MIT): como montar componente grande em partes (dados num provedor, peças pequenas, sem prop de liga/desliga). Instalada junto com a regra do teto de 600 linhas, para dividir as telas gigantes do almoxarifado (ContratoForm com 2.003 linhas) sem refatorar de novo depois. Só texto, conferida | Essencial (Regra "Tamanho de arquivo") |
| `arrumar-xxx` | 26/11/2026 | Nossa: a coleção do HD (1,4 TB, ~1.100 vídeos) tinha nomes em 10 estilos, 118 GB de cópias e 537 vídeos sem thumb; o Daniel decidiu as regras (nome com pontos, filme → favorita → site → cenas, pastas "Tipo Qualidade") e quer repetir a cada download, em qualquer Mac. Favoritas e sites ficam no `_config.json` do HD, fora do git | Opcional |
| `arrumar-ingresso` | 28/11/2026 | Nossa: os prints do fornecedor/clube chegam com o ingresso misturado aos dados do pedido, e as imagens que faltavam eram feitas no ChatGPT. Recorta e reescreve nome/CPF no Mac (Swift + fonte Montserrat), sem crédito do Higgsfield e sem errar dígito | Opcional |
| `arte-jogo` | 01/12/2026 | Nossa: a arte de cada jogo da Neto Tours era refeita do zero e saía carregada. Em 01/12 o Daniel aprovou o padrão (pôster editado no GPT Image a partir da arte original) e quer repetir só trocando adversário, data, preço e jogador. A skill guarda as regras ("O que inclui" fixo, preço com ,00, logo oficial do campeonato, feed primeiro com e sem jogador, 3 ou 4 fotos de jogador antes) e a conferência do texto, que a IA erra | Opcional |
| `reels-caravana` | 01/12/2026 | Nossa: no Reels da caravana Fla × Chape testamos 7 versões até achar os formatos aprovados (mascote e apresentadora). A skill guarda o passo a passo, os modelos (Carla/Matheus na ElevenLabs, Wan 3.0 na Higgsfield), os erros que já aconteceram (data errada, Milan, boca atrasada, recorte do microfone) e os moldes do projeto, para a próxima caravana sair numa conversa curta | Opcional |
| `reels-clone` | 01/12/2026 | Nossa: o Daniel pediu para clonar o Reels da @larissagomes.ia ("Deixa o Claude Code editar seus vídeos") trocando o personagem; depois de 3 versões (ele com roteiro próprio, ele igual ao dela, a modelo com a voz Keren) a skill guarda o que deu certo: entender "igual" como igual, decompor a referência, foto da pessoa no cenário, escolher voz entre as mais usadas da ElevenLabs, fala no Wan 3.0 480p e telas presas a cada palavra, com os erros que já aconteceram. Pedido do Daniel: "atualiza essa skill para quando clonar você já saber como é que se faz… uma nova, reels-clone" | Opcional |
| `museu` | 30/11/2026 | Nossa: o Daniel tirava os QR do PDF do museu no iLovePDF, que devolve arquivos com número aleatório (`img27.jpg`) misturados com logos. Extrai no Mac (Swift/PDFKit) o pixel original de cada página, numera 01, 02… na ordem e confere cada QR com o código da página e repetidos; o app GoFans faz o resto | Opcional |
| `converter-audio-tv` | 25/11/2026 | Nossa: a TV LG CX não toca DTS e caía na faixa de comentários; guarda o comando e a conferência que funcionaram no Rocky | Opcional |
| `mercado-pago` | 27/10/2026 | Nossa: o webhook do Glow aceitava qualquer chamada e o Glow usava a aplicação do GoFans sem ninguém saber | Essencial |
| `impeccable` | 29/10/2026 | Design e revisão de telas | Essencial |
| `stop-slop` | 29/10/2026 | Tirar a cara de IA de texto que alguém vai ler | Essencial |
| `auditoria-seguranca` | antes de 27/10/2026 | Método de auditoria para projetos com Supabase | Essencial (via `seguranca`) |
| `security-audit` (Cloudflare) | 27/10/2026 | Auditoria de projeto sem Supabase | Útil |
| `supabase-postgres-best-practices`, `supabase` | motivo não registrado | Migração, RLS, CLI do Supabase | Essencial (Regra de migração) |
| `brainstorming`, `writing-plans` | motivo não registrado | Funcionalidade nova e plano em etapas | Essencial (Regra) |
| `higgsfield-*` (8), `ui-ux-pro-max` (7), Orca (3), `find-skills`, `frontend-design` | 22/10/2026 | Igualar o Mac Pro ao outro Mac; motivo original não registrado | Higgsfield e Orca: Opcional · resto: Útil |
| `editonny` | 01/12/2026 | De terceiro (`soumatheusgomes/editonny`, MIT, versão 1.1.0). Edição de vídeo local por conversa. **Não usa `npx skills`**: tem instalador próprio (`python3 install.py --target both` de um clone do repositório), que guarda uma cópia em `~/.local/share/editonny` e liga `~/.claude/skills/editonny` e `~/.agents/skills/editonny` (Codex) nela; atualizar é rodar o instalador de um clone novo (guarda backup em `~/.local/share/editonny-backups/` e mantém o `.env`). Precisa de `uv`, FFmpeg, Node 22+; baixa o Chrome do HyperFrames 0.8.179 e o modelo `whisper-large-v3-turbo` (1,5 GB); a pasta instalada ocupa 1,8 GB. Instala e atualiza sozinha em todo Mac ao abrir o Claude Code (`atualizar-editonny.sh`, chamado pelo `atualizar-ao-abrir.sh`: clone em `~/.local/share/editonny-checkout`, instala o que faltar pelo Homebrew, baixa navegador e modelo, roda o diagnóstico e guarda só os 2 backups mais novos) | Opcional |
| `systematic-debugging`, `test-driven-development`, `verification-before-completion`, `requesting-code-review` | 01/12/2026 | Do mesmo pacote da `brainstorming` (`obra/superpowers`). Vieram da análise do curso de vibecoding (`soumatheusgomes/curso-vibecoding`): os prompts dele se apoiam nelas e nós só tínhamos 2 das 14. Conferidas: só texto, mais um script local (`find-polluter.sh`) que só roda `npm test` | Essencial (Regra) |
| `motionsites-web-builder` | 01/12/2026 | De terceiro (`Motionsites-AI/claude-skill`; instruções e scripts MIT, exemplos e mídias com licença própria). Visto num vídeo do Instagram (@cardoso.work) com getdesign.md, 21st.dev e skills.sh; o Daniel pediu para usar e não esquecer. 16 designs, 76 vídeos de fundo e 55 receitas; o único script (`shoot.py`) só tira foto da página | Útil |
| `claude-code-setup` (plugin oficial da Anthropic, skill `claude-automation-recommender`) | 01/12/2026 | Instalado por `claude plugin install claude-code-setup@anthropic-plugin-directory` (vale só neste Mac: plugin não entra no `skill-lock.json`). Só lê o projeto e recomenda ganchos, skills, agentes e MCPs. Primeiro uso: GoFans (`docs/planos/AUTOMACOES_CLAUDE_CODE_2026-12-01.md`) | Útil |
| `hyperframes` e mais 6 da HeyGen, `openfilm` | 01/12/2026 | Do Reels do @fabianocarvalhojr sobre vídeo com IA; o Daniel quis tudo instalado para testar ("já deixava tudo instaladinho"). Oficiais: `heygen-com/hyperframes` (Apache-2.0) e `openfilm/openfilm` (MIT) | Útil |
| `humanizer` | 01/12/2026 | De terceiro (`blader/humanizer`, MIT). O Daniel pediu para ter em todos os Macs. Só texto (SKILL.md em inglês, ~500 linhas): reescreve texto com cara de IA sem mudar o conteúdo, com os padrões numerados do mais forte ao mais fraco. Desde 01/12/2026 é a revisão final de todo texto que alguém vai ler, depois da `stop-slop` | Essencial (Regra) |
| `web-artifacts-builder` | 30/11/2026 | Da Anthropic (`anthropics/skills`): o Daniel quer poder fazer ferramentas grandes publicadas no claude.ai (ex.: controle de gastos no celular), com várias telas e peças prontas. Scripts conferidos: só instalam pacotes pelo `pnpm` na pasta do projeto criado (e o `pnpm` com `npm -g`, se faltar). As outras 18 do repositório não entraram: repetem o que já temos ou são internas da Anthropic | Opcional |
| `watch` (plugin `watch@claude-video`) | 02/12/2026 | De terceiro (`bradautomates/claude-video`, MIT, v0.3.2). Visto no Reels do @matheus.borges ("Agency Machine"): a parte de "o Claude assiste um vídeo do YouTube quadro a quadro" é esta skill aberta. Instalada por `claude plugin marketplace add bradautomates/claude-video` + `claude plugin install watch@claude-video` (plugin: vale só neste Mac, não entra no `skill-lock.json`); precisa do `yt-dlp` (`brew install yt-dlp`) e do `ffmpeg`. Configurada no modo local (`~/.config/watch/.env`, sem chave). Scripts conferidos: só chamam yt-dlp/ffmpeg e, se escolhido, Gemini/Groq/OpenAI. Testada com um vídeo do YouTube (19 quadros + legenda). Pedido do Daniel: "pode instalar" | Útil |
| `gsap-*` (8) | 20/10/2026 | Animações | Opcional |
| `reverse-engineer-anything` | motivo não registrado | Engenharia reversa (NTFS × Tuxera, FalaAi × Typeless) | Útil |
| `contrato-review`, `legalbr`, `007`, `claude-security`, `find-bugs`, `legendagem-ptbr`, `dataviz`, `vercel-react-best-practices`, `ckm-*` | motivo não registrado | Ver a seção de cada uma acima | Opcional ou Útil (ver "Quando") |
| Plugin `mercadopago` (`mp-*`) | motivo não registrado | Ferramentas oficiais do Mercado Pago | Útil |

## Como manter

- **Skill nova instalada:** no mesmo dia, (1) uma linha na seção certa dizendo **quando** usar e (2) uma linha em "Por
  que temos cada skill" com data, por que instalamos, o que faz e se precisa. Só de um projeto: anotar também em
  `POR-PROJETO.md`. Anotar em `HISTORICO.md`.
- **Skill nossa nova:** antes de criar, explicar ao Daniel o que ela faz e por que precisa ser skill (e não uma nota em
  `Referências/solucoes/`); só criar depois do "ok".
- Duas skills fazendo a mesma coisa: escolher uma e escrever aqui qual; desligar a outra em `skillOverrides` se for
  cópia.
- Mudou uma **Regra**: mudar também a seção "Qual skill usar" do `CLAUDE.md` e o `kiro/steering/qual-skill-usar.md`.

## MCPs instalados fora das skills

| MCP | Instalado em | Por que temos | O que faz | Necessário? |
| --- | --- | --- | --- | --- |
| `flow` (flow-mcp, `GTAI-1/flow-mcp`) | 02/12/2026 | O Daniel quis testar o Google Flow (Veo) como alternativa à Higgsfield para os vídeos ("essa com certeza é uma outra alternativa muito interessante") | Comanda o Google Flow por um Chrome próprio logado na conta Google secundária Pro: personagem fixa, fotos de cena grátis, clipes de vídeo com os créditos do plano. Auditado antes; `~/flow-mcp`, ligado em `~/.claude.json`. Guia: `dmanske/skills-de-video-publico-oficial:docs/GOOGLE-FLOW.md` | Opcional |
