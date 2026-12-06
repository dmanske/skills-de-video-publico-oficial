# Personagens

Personagem = **um nome + um rosto + uma ou mais roupas + uma voz**, sempre juntos. Quando o Daniel diz o nome, é ela
inteira, e nenhum chat troca rosto, voz ou roupa sem ele pedir. **Mais de uma roupa: sempre perguntar qual antes de gerar ou montar** (vale para todas as personagens; pedido do Daniel, 02/12/2026); a roupa escolhida fica no vídeo inteiro. Cada uma tem uma ficha em
`~/Downloads/Estúdio/Acervo/Apresentadores IA/<Nome>/FICHA.md` (pessoa real, como o Neto, fica em `Acervo/Pessoas/`).

**Escolhas definitivas:** voz (em cada idioma) e visual escolhidos uma vez ficam gravados na ficha e não se
perguntam de novo, até o Daniel pedir para trocar. A roupa (se houver mais de uma) e o formato são perguntados a cada
vídeo.

## As que já existem

| Nome | O que é | Voz | Ficha |
| --- | --- | --- | --- |
| **Claudinha** | apresentadora gerada por IA (também criada no **Google Flow**, projeto "Claudinha - video 18", a partir da foto de branco) (cabelo preto longo, colar dourado, cadeira gamer); roupas: camiseta branca, camiseta preta e tricô terracota (Flow; perguntar qual); **uniforme de empresa** em pé mostrando o ambiente (Reels da Taigh, polo oliva com brasão), gerado com o recorte só do rosto `referencia-rosto/01_…` (a foto inteira traz a cadeira gamer) | Keren (ElevenLabs); no Flow (Omni), a voz do próprio vídeo (o clone dela na ElevenLabs foi reprovado em 02/12) | `Acervo/Apresentadores IA/Claudinha/FICHA.md` |
| **Neto** | pessoa real (dono da Neto Tours), em personagem 3D; só nos vídeos da Neto Tours | clone da voz dele (autorizado) | `Acervo/Pessoas/Neto/` |
| **Faísca** (mascote) | estrelinha laranja de raios com perninhas; só em vídeo sobre o Claude ou tutorial de IA, ao lado da legenda | não fala | `Acervo/Mascotes/Faisca.svg` |
| **Urubu** (mascote) | urubu com camisa listrada rubro-negra; só na caravana da Neto Tours | não fala | `Acervo/Mascotes/Urubu_Caravana.png` |

## Como criar uma personagem nova (o Daniel pede "quero criar uma personagem")

Sempre pelo nosso padrão: opções numeradas, o Daniel escolhe, nada pago antes do ok.

1. **Para que ela serve** (uma pergunta só): em que tipo de vídeo vai aparecer e para quem. Isso decide o estilo
   (realista, 3D, desenho) e a roupa.
2. **Rosto: 4 opções numeradas** (`01_` a `04_`), vertical 9:16, do peito para cima, olhando para a câmera, boca
   fechada, fundo do cenário onde ela vai falar. Dois jeitos:
   - **ChatGPT (grátis):** eu escrevo os 4 prompts, o Daniel gera e baixa em Downloads, e eu separo;
   - **Higgsfield GPT Image 2.6:** eu gero (~2 créditos cada, mostrar o custo antes).
   Nunca imitar pessoa real conhecida nem usar foto de alguém sem autorização.
3. **Roupa padrão:** com o rosto escolhido, 2 ou 3 roupas na mesma foto (mesma pessoa, mesmo cenário); o Daniel
   escolhe as que ficam. Em cada vídeo, se houver mais de uma, **perguntar qual**; mesma roupa no vídeo inteiro.
4. **Voz: 3 ou 4 amostras numeradas** da mesma frase curta, escolhidas entre as vozes mais usadas da biblioteca da
   ElevenLabs no idioma (gasta poucos caracteres). Pessoa real só com a autorização dela (clone de voz).
5. **Nome:** o Daniel escolhe (posso sugerir uma lista).
6. **Teste curto (opcional, ~4 créditos):** 5 s dela falando na Higgsfield (Wan 3.0, 480p) para ver rosto e voz
   juntos antes de usar num vídeo.
7. **Registrar:** pasta `Acervo/Apresentadores IA/<Nome>/` com as fotos base (`<Nome>_<Roupa>_Base.jpg`) e a `FICHA.md`
   (molde abaixo); uma linha na tabela acima; uma linha em "Quem é quem" do `CLAUDE.md`; a decisão na vault
   (`Projetos/skills-de-video-oficial/decisões.md`) e a memória.

## Molde da ficha (`FICHA.md`)

```markdown
# <Nome> (personagem)

<Uma frase: quem é, para que tipo de vídeo, se é IA ou pessoa real (com autorização).> Criada em <data>.

## Rosto e roupa
- <descrição curta: cabelo, traços, acessórios, cenário, enquadramento>
- Roupas: <roupa> → `<Nome>_<Roupa>_Base.jpg` (uma linha por roupa). Mais de uma: perguntar qual em cada vídeo. Mesma roupa no vídeo inteiro.
- Origem: <ChatGPT/Higgsfield, prompt usado em prompts.md>

## Voz
- Português: <nome da voz> (ElevenLabs), id `<id>`, modelo `<modelo>`, estabilidade <x>, semelhança <x>, estilo <x>, velocidade <x>.
- Inglês (ou outro idioma): <a escolher na primeira vez; depois, definitiva aqui>.

## Falando
- Higgsfield Wan 3.0, 480p, 9:16 (~0,75 crédito/s), foto base + trecho da voz (até ~15 s).

## Onde já apareceu
- <vídeo e pasta no Estúdio>
```
