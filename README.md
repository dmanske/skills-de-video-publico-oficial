# video: uma skill para fazer vídeo com IA, da ideia ao arquivo pronto

Você diz "vamos fazer um vídeo" ao [Claude Code](https://claude.com/claude-code), e ele conduz: roteiro, referências, ensaio em 3D, cenas, som e montagem. Uma etapa por vez, e a próxima só começa com o seu ok.

Serve para filme, clipe, cena refeita, história inventada e Reels. Também corta e legenda uma gravação sua, anima números e telas e monta carrossel. **Você usa os geradores que já tem** (Muse, Flow, Higgsfield, Kling, ElevenLabs ou outros): a skill pergunta na primeira vez e adapta os pedidos.

![Ensaio em 3D do exemplo: dois manequins se encontram e apertam as mãos, em três planos](docs/ensaio-exemplo.jpg)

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

O instalador liga a skill e mostra o que falta no computador. Não apaga nem substitui nada seu. Detalhes em [docs/INSTALACAO.md](docs/INSTALACAO.md).

## Usar

Abra uma conversa nova e conte a ideia:

| Você fala | Ela entende |
| --- | --- |
| "Quero refazer aquela cena do filme, comigo" | refazer cena: o original manda no tempo |
| "Vamos fazer um clipe dessa música" | clipe: a música manda |
| "Tive uma ideia: meus amigos numa luta de brincadeira" | do zero: vocês criam o roteiro |

## O passo a passo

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

## Receitas prontas

Para pedidos que não precisam das nove etapas:

| Você fala | Receita | Gasta? |
| --- | --- | --- |
| "Corta os erros e põe legenda nesse vídeo" | [editar gravação](skill/video/receitas/editar-gravacao/RECEITA.md): tira pausas e erros, legenda e confere | não |
| "Faz um carrossel sobre tal assunto" | [carrossel](skill/video/receitas/carrossel/RECEITA.md): telas em HTML fotografadas, com a marca num arquivo só | não |
| "Um vídeo com os números do mês" | [animação](skill/video/receitas/animacao/RECEITA.md): títulos, números e telas com HyperFrames | não |
| "Faz um igual a esse Reels, comigo" | [formato de referência](skill/video/receitas/clonar-reels/RECEITA.md): o mesmo ritmo, com outro texto, outra pessoa e outra voz | o gerador de vídeo |

Em `skill/video/conferencia/` ficam os [programas que conferem o vídeo](skill/video/conferencia/LEIA-ME.md): volume, quadro preto, imagem parada, boca fora da voz e legenda comprida.

## Onde fica cada coisa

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

## O que precisa ter

- Claude Code.
- ffmpeg, Node, Google Chrome e Python 3. Para transcrever e legendar, também o Whisper. O `bash skill/video/conferir-programas.sh --instalar` instala o que dá.
- Um gerador de imagem e um de vídeo, com a sua conta. Sem eles, dá para ir até o ensaio em 3D, editar gravação, animar e fazer carrossel.

Feito e testado em Mac com chip Apple. Os programas têm caminho para Linux, **ainda sem teste**. No Windows, só pelo WSL, também sem teste.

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
