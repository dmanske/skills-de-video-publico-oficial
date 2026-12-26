# video: uma skill para fazer vídeo com IA, da ideia ao arquivo pronto

Para uma amostra gratuita isolada, use o caminho `rapido`. Para edição sem cena nova, use `curto`. Para produzir cenas com IA, use `completo`. Veja “Escolha do caminho” em skill/video/SKILL.md.

Você diz "vamos fazer um vídeo" ao [Claude Code](https://claude.com/claude-code), e ele conduz: roteiro, referências, ensaio em 3D, cenas, som e montagem. É possível aprovar em conjunto as etapas já apresentadas.

**Não precisa saber editar nem programar.** Você conversa, aprova e escolhe. O Claude Code faz o trabalho no seu computador.

![Ensaio em 3D do exemplo: dois manequins se encontram e apertam as mãos, em três planos](docs/ensaio-exemplo.jpg)

**Neste README:** [o que dá para fazer](#o-que-dá-para-fazer) · [instalar](#instalar) · [seu primeiro vídeo](#seu-primeiro-vídeo-sem-gastar-nada) · [as nove etapas](#as-nove-etapas-de-um-filme) · [as receitas](#as-receitas-uma-por-uma) · [conferência](#os-programas-que-conferem-o-vídeo) · [o que tem em cada pasta](#o-que-tem-em-cada-pasta) · [os programas](#os-programas-que-ela-usa) · [quanto custa](#quanto-custa) · [cuidados](#usar-com-cuidado)

## O que dá para fazer

| Você fala | O que sai | Precisa de gerador pago? |
| --- | --- | --- |
| "Corta os erros e põe legenda nesse vídeo" | a sua gravação sem pausa nem erro, com legenda | não |
| "Faz um carrossel sobre tal assunto" | até 10 imagens de 1080×1350, com a sua marca | não |
| "Um vídeo com os números do mês" | títulos, números e telas animadas, sem câmera | não |
| "Quero um no jeito desse Reels, comigo" | o mesmo ritmo, com outro texto, outra pessoa e outra voz | sim |
| "Quero refazer aquela cena do filme, comigo" | a cena com as mesmas câmeras, com quem topou participar | sim |
| "Vamos fazer um clipe dessa música" | um clipe que segue o tempo da música | sim |
| "Tive uma ideia: meus amigos numa luta de brincadeira" | um filme do zero, com roteiro criado junto | sim |

**Você usa os geradores que já tem** (Muse, Flow, Higgsfield, Kling, ElevenLabs ou outros). A skill pergunta na primeira vez, guarda a resposta e adapta os pedidos.

## Por que ela existe

Gerar vídeo com IA custa crédito, e a maior parte vai embora em tentativa. Esta skill resolve isso com três ideias:

1. **Ensaiar antes em 3D, de graça.** Manequins mostram câmera, lente, gesto e tempo. Trocar um gesto ali não custa nada.
2. **Juntar as referências antes de criar imagem.** É o que faz a pessoa e o lugar saírem iguais em todas as cenas.
3. **Pedido com números.** Lente, distância e movimento saem do ensaio. Uma trava recusa pedido incompleto antes de gastar.

## Instalar

No Claude Code, escreva:

```
Instale a skill do repositório github.com/dmanske/video-oficial-publica para mim.
```

Ou à mão, no terminal:

```
git clone https://github.com/dmanske/video-oficial-publica.git
cd video-oficial-publica
bash instalar.sh
```

O instalador liga a skill e mostra o que falta no computador. Não apaga nem substitui nada seu. Para pôr todos os programas de uma vez, veja [os programas que ela usa](#os-programas-que-ela-usa). Detalhes em [docs/INSTALACAO.md](docs/INSTALACAO.md).

## Seu primeiro vídeo, sem gastar nada

Comece pelo mais simples: cortar e legendar uma gravação sua.

1. Grave no celular 1 ou 2 minutos falando e passe o vídeo para o computador.
2. Abra uma conversa nova no Claude Code e escreva: "corta os erros e põe legenda no vídeo que está em Downloads".
3. Ele transcreve a fala e mostra a lista do que quer cortar, com a frase de cada corte. Você aprova ou muda.
4. Ele corta, legenda, confere e entrega um arquivo novo. **O seu original não é alterado.**

Para um filme, é só contar a ideia: "tive uma ideia de vídeo". Ele diz o que entendeu e começa pelo roteiro.

## As nove etapas de um filme

Toda cena criada por IA passa por aqui, com ou sem pessoa real: filme, clipe, cena refeita ou inventada. Uma etapa por vez, sempre com o seu ok. A skill faz o papel de diretor: pergunta, sugere com exemplo e explica (`direcao.md`). No Claude Code, dois programas guardam a ordem: `etapas.py` anota cada ok com as suas palavras e não deixa pular etapa, e `conferir-etapa.py` barra pedido de imagem ou de vídeo fora de ordem.

| Etapa | O que acontece | O que você faz | Gasta? |
| --- | --- | --- | --- |
| 1. Roteiro | a história vira uma tabela de tempo, imagem e som | aprova | não |
| 2. Juntar referências | a skill pergunta o que você tem e mostra o que falta | manda fotos, links e exemplos | não |
| 3. Criar o que falta | lugar, roupa, rostos e objetos | aprova cada imagem | depende |
| 4. Ensaio em 3D | o vídeo inteiro com manequins | assiste e corrige | não |
| 5. Ficha de plano | a câmera de cada cena em números | nada | não |
| 6. Primeiro quadro | a imagem de abertura de cada cena | confere | depende |
| 7. Vídeo | uma cena por vez, a mais difícil primeiro | libera o custo | **sim** |
| 8. Som | voz, efeitos, música, legenda | escolhe a voz | pode |
| 9. Montagem | final, revisão, documentação e limpeza | aprova | não |

## As receitas, uma por uma

Pedidos comuns não precisam das nove etapas. Cada receita tem o passo a passo num arquivo só.

**[Editar gravação](skill/video/receitas/editar-gravacao/RECEITA.md).** Transcreve tudo, propõe tirar as pausas de mais de 0,6 s e as frases repetidas, espera o seu ok, corta e põe legenda. Você ajusta a altura da legenda para não cobrir o rosto.

**[Carrossel](skill/video/receitas/carrossel/RECEITA.md).** As telas são feitas em HTML e fotografadas no Chrome, então o texto sai sem erro de grafia e mudar uma palavra é rápido. Nome, logo, cores e fontes ficam num arquivo só, o `marca.js`. O molde vem com uma padaria inventada.

**[Animação](skill/video/receitas/animacao/RECEITA.md).** Vídeo sem gravação: títulos que entram, números que sobem, telas de um sistema com zoom no botão certo. Usa o [HyperFrames](https://github.com/heygen-com/hyperframes).

**[Formato de um Reels](skill/video/receitas/clonar-reels/RECEITA.md).** Você traz um Reels de que gostou. A skill anota a ordem das cenas, o ritmo e onde fica cada coisa, e faz um sobre o **seu** assunto. Copia o formato; nunca a marca, o texto por inteiro, o rosto ou a voz de quem fez.

## Os programas que conferem o vídeo

Rodam no seu computador, sem custo. Os comandos estão no [LEIA-ME da conferência](skill/video/conferencia/LEIA-ME.md).

| Programa | O defeito que ele pega |
| --- | --- |
| `conferir-final.py` | volume errado, quadro preto, imagem parada, trecho mudo |
| `medir-som.sh` e `nivelar-som.sh` | música cobrindo a voz; vídeo baixo ou alto demais |
| `medir_pulsacao.py` | cena de IA que pisca de leve |
| `frases-longas.py` | legenda comprida demais para ler |
| `conferir-atraso.py` e `alinhar_boca.py` | boca fora da voz: um mede, o outro acerta |
| `conferir_boca_muda.py` | cena que continua mexendo depois que a fala acabou |
| `conferir-pedido.py` | pedido de vídeo incompleto: recusa antes de gastar crédito |
| `etapas.py` | etapa pulada ou sem o seu ok: mostra onde o vídeo está e o que falta |
| `conferir-etapa.py` | pedido fora de ordem, rosto sem as 8 posições, lente diferente da medida no ensaio |
| `fichas.py` | personagem sem os traços fixos, pedido que muda o texto fixo, tomada que não emenda na anterior, cena sem conferência |

Eles medem. Quem olha e ouve no fim é você.

## O que tem em cada pasta

| Pasta | O que é |
| --- | --- |
| `skill/video/` | o que o Claude lê: a ordem, as regras e os moldes |
| `skill/video/receitas/` | as quatro receitas de cima |
| `skill/video/conferencia/` | os programas que conferem |
| `skill/video/modelos/` | moldes em branco: roteiro, pedidos de imagem, "como foi feito", página do vídeo |
| `programas/` | o ensaio em 3D com manequins, a medida da câmera e a montagem |
| `docs/` | instalação, perguntas, histórico e de onde veio cada regra |
| `instalar.sh` | liga a skill ao Claude Code |

## Onde ficam os seus vídeos

```
Projetos Vídeos/
├── Ver meus vídeos.html                todos os vídeos, separados por tipo
└── Filmes/
    └── Luta dos amigos/
        ├── Luta dos amigos - Final.mp4
        ├── Abrir a página do vídeo.html
        ├── 1 - Roteiro e documentos/
        ├── 2 - Referências/
        ├── 3 - Ensaio em 3D/
        ├── 4 - Cenas geradas/
        ├── 5 - Som e legenda/
        ├── 6 - Versões/
        └── Chegando/                   o que a IA acabou de entregar, até você aprovar
```

Faz vídeo e carrossel para mais de uma marca? Ponha uma pasta por marca, com `Vídeos/`, `Carrosséis/` e `Logo e marca/` dentro. A página geral vira `Ver meus projetos.html`, com filtro por marca e por tipo.

Cada vídeo tem a própria página, atualizada ao fim de cada etapa, com as imagens, os pedidos, as versões e os documentos. Ela funciona sem internet, e a pasta pode ir inteira para um HD.

![Página geral, com os vídeos separados por tipo](docs/pagina-exemplo.jpg)

Quando você diz "terminamos", a skill mostra a lista do que não serve mais e, com o seu ok, manda para a Lixeira.

## Os programas que ela usa

Você não instala um por um. Dentro da pasta baixada, um destes comandos resolve no Mac:

```
bash skill/video/conferir-programas.sh              mostra o que você já tem e o que falta
bash skill/video/conferir-programas.sh --instalar   instala a base que falta
bash skill/video/conferir-programas.sh --tudo       instala a base e os complementos
```

Ou peça ao Claude: "instala tudo o que a skill de vídeo precisa". Ele mostra a lista e espera o seu ok. O que você já tem não é mexido.

### Base

| Programa | Para que serve aqui | Preço | Instala sozinho? |
| --- | --- | --- | --- |
| [Claude Code](https://claude.com/claude-code) | é com ele que você conversa | plano pago do Claude | não, vem antes |
| [Homebrew](https://brew.sh) | instala os outros no Mac | grátis | não: siga o site |
| [git](https://git-scm.com) | baixa a skill e as atualizações | grátis | sim |
| [ffmpeg](https://ffmpeg.org) | corta, junta e mede vídeo e som | grátis | sim |
| [Whisper](https://github.com/ggml-org/whisper.cpp) (whisper.cpp) | escreve a fala, com o tempo de cada palavra | grátis | sim |
| Modelo de voz do Whisper (488 MB) | sem ele o Whisper não transcreve | grátis | sim |
| [Node](https://nodejs.org) 22 ou mais novo | ensaio em 3D, carrossel e animação | grátis | sim |
| [Google Chrome](https://www.google.com/chrome) | mostra e fotografa as telas | grátis | sim |
| Python 3 | montagem e conferência | grátis | no Mac, vem com as ferramentas da Apple |
| [three.js](https://threejs.org) | desenha os manequins do ensaio | grátis | sim, dentro de `programas/` |

### Complementos

A skill funciona sem eles. Cada um melhora uma parte.

| Programa | O que você ganha | Preço |
| --- | --- | --- |
| [editonny](https://github.com/soumatheusgomes/editonny) | edição completa de gravação: cortes, legenda e cenas animadas | grátis |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | mais modelos de animação, gráficos e legendas em movimento | grátis |
| [Higgsfield](https://github.com/higgsfield-ai/cli), programa e skills | gera imagem e vídeo sem sair da conversa | grátis para instalar; gerar gasta crédito da sua conta |
| [VoiceStudio](https://github.com/debpalash/VoiceStudio) | voz narrada no próprio computador | grátis; confira a licença da voz: a padrão não é para uso comercial |
| [uv](https://docs.astral.sh/uv/) | a editonny usa para rodar | grátis |

### Contas

Entrar nas contas é sempre com você. A skill não pede nem guarda senha.

| Conta | Para quê | É obrigatória? |
| --- | --- | --- |
| Claude | conversar com o Claude Code | sim |
| Um gerador de imagem (Muse, Flow, ChatGPT ou outro) | lugar, roupa e a imagem de abertura | só para filme e clipe |
| Um gerador de vídeo (Higgsfield, Kling, Flow ou outro) | as cenas em movimento | só para filme e clipe |
| ElevenLabs, ou outra voz | narração e efeitos | não: dá para gravar no celular |
| GitHub | nada aqui exige | não |

Feito e testado em Mac com chip Apple. Os programas têm caminho para Linux, **ainda sem teste**. No Windows, só pelo WSL, também sem teste.

## Quanto custa

A skill é de graça. Você paga o Claude Code e os geradores que usar. Editar gravação, carrossel, animação e o ensaio em 3D não gastam crédito de gerador. Num filme, conte de duas a três vezes os segundos do vídeo final, porque teste e correção entram na conta. O custo aparece antes de cada cena, e nada é gerado sem o seu ok.

## Usar com cuidado

- Ponha no vídeo só quem topou. Menor de idade, só com os responsáveis, em cena leve.
- Filme, música e voz de outras pessoas: o vídeo fica em casa.
- De um Reels de referência, só o formato e o ritmo: nunca a marca, o texto por inteiro ou a pessoa.
- Ao postar, diga que foi feito com IA.

## Documentos

| Documento | Para quem |
| --- | --- |
| [docs/INSTALACAO.md](docs/INSTALACAO.md) | instalar, atualizar e tirar |
| [docs/PERGUNTAS.md](docs/PERGUNTAS.md) | dúvidas e problemas comuns |
| [docs/COMO-FOI-CRIADA.md](docs/COMO-FOI-CRIADA.md) | de onde veio cada regra |
| [docs/HISTORICO.md](docs/HISTORICO.md) | o que mudou em cada versão |
| [skill/video/SKILL.md](skill/video/SKILL.md) | o que o Claude segue |
| [skill/video/tecnica.md](skill/video/tecnica.md) | os programas, para quem quer mexer |

Licença [MIT](LICENSE): use, mude e distribua.
