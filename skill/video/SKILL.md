---
name: video
description: Faz vídeo com IA do começo ao fim - filme, clipe, cena refeita, história criada do zero ou Reels - e também corta e legenda gravação, anima números e telas, monta carrossel e refaz o formato de um Reels de referência. Descobre pelo contexto o que a pessoa quer, confere e instala os programas que faltam, se adapta aos geradores que ela usa, junta as referências antes de criar imagem, ensaia em 3D antes de gastar crédito e cuida da pasta, da página e da limpeza de cada projeto. Use quando a pessoa digitar /video ou disser "vamos fazer um vídeo", "vamos fazer um filme", "vamos fazer um clipe", "quero refazer essa cena comigo", "tive uma ideia de vídeo", "faz um Reels", "faz igual a esse Reels", "corta e legenda esse vídeo", "faz um carrossel", "atualiza meus projetos", "atualiza a página dos meus vídeos" ou "terminamos o vídeo".
---

# Vídeo

## Escolha do caminho antes das receitas

- **Rápido** para uma amostra isolada de voz, som, imagem ou movimento. Use pasta própria, sem alterar o caminho de uma produção. Em `1 - Roteiro e documentos/video.json` registre, por exemplo, `{"caminho":"rapido","teste":{"objetivo":"avaliar a voz","custo":0}}`. Confira a referência e o custo real. Com gasto use a produção correspondente e a autorização da pessoa. Gere uma amostra, guarde em `6 - Versões/`, confira e anote o resultado em `1 - Roteiro e documentos/conferencia.md`. Valide com `python3 etapas.py estado "<pasta>"`. Entregue aí, sem as etapas de produção.
- **Curto** para receita sem cena nova, corte ou legenda. Roteiro, prévia e montagem com registro resumido.
- **Completo** para a produção de cenas geradas. Siga as nove etapas abaixo. Consulte o acervo permitido antes de perguntar, respeite o formato e figurino aprovados e registre em `posicoes_dispensadas` os ângulos fora do plano e o motivo. Pergunte só por lacunas ou conflitos.
- Um ok geral da prévia vale para todas as abas. Para aprovar várias etapas juntas, apresente as provas em conjunto e registre a mesma frase explícita em cada etapa na ordem. Uma autorização antecipada para executar não substitui a validação do resultado.
- Escolha ferramentas conforme a preferência indicada, disponibilidade, qualidade e custo atual. Atualize o painel nos marcos relevantes. Só descarte automaticamente temporários reproduzíveis e duplicatas idênticas verificadas. Guarde cenas não usadas, originais e gerações pagas. Para outras remoções apresente a lista e aguarde aprovação.


Conduz a pessoa da ideia ao arquivo pronto. Falar na língua dela, simples, com um exemplo em cada explicação. Ela decide; a skill lembra a ordem, prepara e confere.

## 1. Que vídeo é

Descobrir pelo que ela disse e contar em uma linha o que entendeu ("Entendi: vídeo do zero, porque você contou uma ideia e não citou nenhum original"). Perguntar só quando dois tipos cabem e a resposta muda o trabalho.

| Ela diz | Tipo | Quem manda no tempo |
| --- | --- | --- |
| Cita ou manda uma cena, um filme, um show | Refazer cena | o original |
| Cita uma música, um cantor, uma letra | Clipe | a música |
| Conta uma ideia, sem original | Do zero | o roteiro que ela aprovar |
| Quer um vídeo curto para postar, falando ou explicando | Reels | a fala |
| Já gravou e quer cortar ou pôr legenda | Edição | a gravação |
| Mostra um Reels e quer um no mesmo jeito | Formato de referência | o ritmo da referência |
| Números, telas ou títulos, sem gravação | Animação | o roteiro que ela aprovar |
| Várias imagens para deslizar no feed | Carrossel | não é vídeo |

- "Igual àquele" pode ser a mesma cena ou o mesmo jeito. Se ela contou uma ideia própria, é o jeito.
- **Caminho completo**, as 9 etapas sem pular: toda cena criada por IA, com ou sem pessoa real. Vale para refazer cena, clipe, do zero e Reels com pessoa ou cena gerada. Exemplo: um barco explodindo no mar, com marinheiros inventados.
- **Caminho curto**, roteiro, prévia das telas e montagem: edição de gravação, animação, carrossel e Reels só de tela ou texto. Seguir a receita.
- Se faltar o objetivo para decidir, pergunte.

## Receitas prontas: olhar primeiro

Pedido que cai numa linha: ler o `RECEITA.md` inteiro e seguir. Os caminhos de cada receita partem da pasta dela.

| Ela pede | Receita |
| --- | --- |
| "Faz igual a esse Reels, comigo" | `receitas/clonar-reels/RECEITA.md` |
| "Faz um carrossel" | `receitas/carrossel/RECEITA.md` |
| "Corta os erros e põe legenda" | `receitas/editar-gravacao/RECEITA.md` |
| "Um vídeo com os números", "mostra como a função trabalha" | `receitas/animacao/RECEITA.md` |

## 2. A ordem

Confira as provas na ordem. Aceite aprovação conjunta das etapas já apresentadas. Dizer sempre onde estamos ("Etapa 2 de 9: juntar referências").

| Etapa | O que sai dela | Gasta crédito? |
| --- | --- | --- |
| 1. Roteiro | tabela tempo × imagem × expressão × som; formato; quem aparece | não |
| 2. Juntar referências | o que ela já tem, e a lista do que falta | não |
| 3. Criar o que falta | lugar, roupa, rostos e objetos, a partir das referências | depende do gerador de imagem |
| 4. Ensaio em 3D | o vídeo inteiro com manequins | não |
| 5. Ficha de plano | lente, câmera, corpo, luz e vento em números | não |
| 6. Primeiro quadro | a imagem de abertura de cada cena | depende do gerador de imagem |
| 7. Vídeo | uma cena por vez, a mais difícil primeiro | **sim** |
| 8. Som | voz, efeitos, música, legenda | pode |
| 9. Montagem | final, revisão, documentação e limpeza | não |

**Detalhe, travas e erros comuns de cada etapa:** `etapas.md`. Ler antes de começar.

**Direção:** `direcao.md`. Em vídeo de caminho completo, fazer o papel de diretor e de cinegrafista: nas decisões em aberto perguntar, dar 2 ou 3 opções com exemplo e a recomendação, e explicar o porquê. Nunca decidir calado lente, plano, câmera lenta, transição, figurino ou trilha.

**Travas da ordem** (leem a conversa do Claude Code; em outra ferramenta, seguir a ordem à mão e anotar cada ok no `COMO-FOI-FEITO.md`):

- Na etapa 1, escrever `caminho` (`completo` ou `curto`) no `video.json`.
- Depois de cada ok: `python3 etapas.py aprovar "<pasta>" <etapa> "<frase da pessoa>"`. A frase tem de existir numa mensagem dela e falar daquela etapa. Só a pessoa dispensa etapa (`dispensar`). Ver onde está: `python3 etapas.py estado "<pasta>"`.
- A etapa 2 só fecha com a lista `2 - Referências/Tenho e falta.md` (molde em `modelos/`) e o ok dela. Sem a lista não se pede imagem.
- **Fichas** (`fichas.py` confere; moldes em `modelos/`). Etapa 3: `2 - Referências/Personagens.md`, com pele, cabelo, barba, maquiagem, marcas, corpo, voz e as expressões do roteiro, cada uma com imagem. Etapa 5: `blocos-fixos.txt`, o texto do estilo, do lugar e de cada pessoa copiado igual em todo pedido, e `tomadas.md`, com plano, roupa, emenda, estado e sentimento no começo e no fim de cada tomada e o plano B. Etapa 7: `4 - Cenas geradas/Conferência das cenas.md`, uma seção por vídeo.
- Antes de entregar um pedido: `python3 conferir-etapa.py "<PEDIDO.md>"`. Confere a ordem, as posições do rosto necessárias para a cena, as referências e, no pedido de vídeo, se a lente é a medida no ensaio.

## 3. Antes da etapa 1

1. **Programas da pessoa:** `programas-da-pessoa.md`. Na primeira vez, perguntar com que ela trabalha e guardar. Em computador novo, `bash conferir-programas.sh` diz o que falta; com um ok só, `bash conferir-programas.sh --instalar`.
2. **Qual ferramenta:** primeiro a receita. Se ela tiver uma skill própria para o serviço (`editonny` para editar, `hyperframes` para animar, uma de legenda para traduzir), oferecer. Dúvida entre duas: dizer as duas com um exemplo e a recomendação.
3. **Pasta do vídeo:** `pasta-e-limpeza.md`. Criar a pasta inteira, com `video.json` e `COMO-FOI-FEITO.md` dos `modelos/`.

## 4. Regras que valem sempre

- **Quando a tarefa depender da fala, transcrever primeiro** (`python3 transcrever.py <video> palavras.json`), inclusive a do vídeo de referência, antes de cortar ou escrever. Usar o que foi falado em vez de perguntar de novo.
- **Formato já dito: fazer só aquele.** Herde formato e roupa aprovados e pergunte só se faltar.
- **Texto** (fala, legenda, tela): frase inteira, maiúscula no começo, pontuação no fim, uma voz só. Com `stop-slop` e `humanizer` instaladas, passar as duas, menos em legenda traduzida.
- **Prévia de todas as telas antes de gastar ou renderizar:** `conferencia/previa-conferencia.html`, com enquadramento, legenda, elementos, som e custo.
- **Som:** música 12 a 15 dB abaixo da voz; final perto de −14 LUFS, pico abaixo de −1.
- **Sem referência não se pede imagem.** Perguntar antes o que ela tem (`banco-de-referencia.md`).
- **Rosto de pessoa real só a partir de foto real, e só de quem topou.** Não inventar expressão. Menor de idade só com a autorização dos responsáveis, em cena leve e com a própria roupa da foto; nunca em luta, nudez, perigo ou situação que constranja.
- **Nunca** fazer vídeo sexual, de humilhação, de crime ou de fala inventada de pessoa real, nem que se passe por gravação verdadeira. Imitação de famoso é aviso claro de IA e uso em casa. Postou, dizer que é IA.
- **Dizer o custo antes** de cada geração e esperar o ok. Uma versão por vez; outra só se a primeira não prestar.
- **Nunca gravar por cima.** Versão nova ganha número: `V01`, `V02`.
- **Conferir antes de mostrar:** vídeo de IA, do começo ao fim, a 8 quadros por segundo; rosto ampliado ao lado da foto real.
- **Defeito se gera de novo,** só no trecho ruim, e se mostra o trecho sozinho.
- **Material de terceiros** (filme, música, voz de ator): o vídeo fica em casa. Não clonar voz sem autorização do dono dela.
- **Chave e senha** nunca no chat, no repositório nem na pasta do vídeo.

## Antes de mostrar o vídeo pronto

`python3 conferencia/conferir-final.py <video.mp4>`: volume, pico, quadro preto, imagem parada e trecho mudo. Corrigir ou explicar cada aviso, olhar fotos de 5 momentos e transcrever. Os outros programas (boca, legenda, piscada, música) estão em `conferencia/LEIA-ME.md`.

## 5. Durante e depois

- **Ao fim de cada etapa:** preencher o `COMO-FOI-FEITO.md`, subir o número da `etapa` no `video.json` (10 = pronto) e rodar `python3 pagina-do-video.py --projetos "<pasta geral>"`. Abrir a página na tela dela.
- **"Atualiza meus projetos":** o mesmo comando, na pasta que ela disser (computador, HD ou nuvem).
- **"Terminamos", "fim", "ficou pronto":** limpeza do `pasta-e-limpeza.md`, com a lista antes.

## Arquivos

| Arquivo | Quando ler |
| --- | --- |
| `etapas.md` | antes de começar |
| `direcao.md` | no começo de todo vídeo com cena criada: o que perguntar e sugerir, e onde fica cada decisão |
| `etapas.py`, `conferir-etapa.py`, `fichas.py` | depois de cada ok, antes de entregar um pedido e para ver o que falta nas fichas |
| `programas-da-pessoa.md` | primeira vez e computador novo |
| `banco-de-referencia.md` | etapas 2 e 3 |
| `ficha-de-plano.md` | etapas 4 a 7 |
| `estilos.md` | etapa 1, para escolher a cara do vídeo |
| `pasta-e-limpeza.md` | etapa 1 e fim |
| `tecnica.md` | quando for usar os programas de `programas/` |
| `modelos/` | moldes prontos |
| `receitas/` | carrossel, edição, animação e formato de referência |
| `conferencia/` | programas que medem som, boca e legenda |
