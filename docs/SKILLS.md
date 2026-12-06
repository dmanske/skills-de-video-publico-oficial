# Skills e ferramentas que usamos nos vídeos

O original de tudo mora no segundo cérebro (`~/Documents/GitHub/segundo-cerebro-oficial`, repositório privado
`dmanske/segundo-cerebro-oficial`). Aqui fica uma **cópia**, para ter tudo num lugar só.

## Nossas (escritas para o Daniel), copiadas em `skills/`

| Skill | Para quê |
| --- | --- |
| `reels-clone` | Clonar um Reels de referência: mesmo formato, passos e fala, trocando a pessoa e a voz; conferência antes de montar (molde e scripts em `skills/reels-clone/modelos/conferencia/`) |
| `reels-caravana` | Reels de divulgação de caravana da Neto Tours (apresentadora, mascote, mapa de satélite) |
| `arte-jogo` | Arte de divulgação de jogo da Neto Tours (feed/stories), editando as artes-mestras no GPT Image |

Instalar num Mac: estão no segundo cérebro, em `Projetos/regras/skills/`, e o `./instalar-skills.sh` de lá liga
todas no `~/.claude/skills/`.

## De terceiros (instaladas pelo `npx skills add`, não copiadas aqui)

| Skill | De onde | Instalar |
| --- | --- | --- |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `reverse-any-video`, `style-sampling`, `slideshow` | `heygen-com/hyperframes` | `npx skills add heygen-com/hyperframes` |
| `higgsfield-generate` e as outras `higgsfield-*` | `higgsfield-ai/skills` | `npx skills add higgsfield-ai/skills` |
| `openfilm` | `openfilm/openfilm` | `npx skills add openfilm/openfilm` |
| `motionsites-web-builder` | `Motionsites-AI/claude-skill` | `npx skills add Motionsites-AI/claude-skill` |
| `legendagem-ptbr` | `dmanske/legendagem-ptbr` | ver `Projetos/regras/skills/externas.txt` no segundo cérebro |
| `editonny` | `soumatheusgomes/editonny` | instalador próprio (`python3 install.py --target both`); atualiza sozinho ao abrir o Claude Code |

## Regras e notas (cópia em `docs/regras/`)

| Arquivo | O que é |
| --- | --- |
| `QUANDO-USAR-CADA-SKILL.md` | o mapa de qual skill usar em cada pedido e por que cada uma foi instalada |
| `edicao-de-video-com-ia.md` | o passo a passo, a conferência do vídeo e as lições de cada vídeo feito |
| `prompts-divulgacao-avulsa.md`, `prompts-divulgacao-gofans.md` | os prompts usados em cada peça (fotos, vozes, vídeos de IA), por inteiro |

## Serviços

- **Higgsfield** (plano Starter): GPT Image 2.6 para fotos, Wan 3.0 para pessoa falando (480p, 0,75 crédito/s),
  Nano Banana 2 para personagem de desenho. CLI `higgsfield`.
- **ElevenLabs:** vozes (Keren, Carla, Matheus), clone de voz (Neto, com autorização), música e efeitos. Chave em
  `~/.config/legendagem-ptbr/` (nunca neste repositório).
- **Whisper local** (`large-v3-turbo`, da `editonny`) para transcrever; **ffmpeg** para som e recortes.
- **VoiceStudio** (de graça, roda no Mac): a voz "Portuguese Explainer" dos Reels sem personagem
  (`voicestudio speak --voice dd6acdcd --language pt --seed 7`, depois 1,3×). App de código aberto de
  `debpalash/VoiceStudio` (GitHub, página Releases: `-mac-arm64.zip` no Mac M1/M2/M3, `-mac-x64.zip` no Mac Intel).
  Conhecemos pelo Reels "9 assinaturas que têm versão grátis no GitHub" do **@danielolli.web** (05/11/2026). O
  `kit/instalar-mac.sh` já instala. O modelo de voz (OmniVoice, 2,4 GB, baixado ao abrir pela 1ª vez) é só para uso
  **não comercial**: Reels de venda vão pela ElevenLabs.
