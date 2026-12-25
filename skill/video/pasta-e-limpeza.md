# A pasta de cada vídeo e a limpeza no fim

As pastas são numeradas na ordem do trabalho e iguais em todo vídeo.

## A pasta

Uma pasta geral, separada por **tipo**, com uma pasta por vídeo e tudo dentro dela. Nada do filme fica solto em outro lugar.

```
Projetos Vídeos <Nome da pessoa>/
├── Ver meus vídeos.html               todos os vídeos, separados por tipo
├── Clipes/
├── Filmes/
├── Reels/
├── Testes/
└── <Tipo>/<Nome do vídeo>/
    ├── <Nome do vídeo> - Final.mp4
    ├── Abrir a página do vídeo.html
    ├── 1 - Roteiro e documentos/   roteiro, COMO-FOI-FEITO, ficha, PDF, video.json, a página
    ├── 2 - Referências/            original, pessoas, fundos, ambientes, objetos, primeiros quadros, catálogo, Pedidos/
    ├── 3 - Ensaio em 3D/
    ├── 4 - Cenas geradas/
    ├── 5 - Som e legenda/
    ├── 6 - Versões/                Filme inteiro/, Trechos e testes/, Comparações/, Conferências/, Montagem/
    ├── 7 - Divulgação/             só se for postar
    └── Chegando/                   o que os programas acabaram de entregar, um pedido por pasta
```

- **Tipo:** Clipes (a música manda), Filmes (cena refeita ou história do zero), Reels (vídeo curto para postar), Testes (experiência sem final). Tipo novo só se nenhum servir. Versões do mesmo vídeo ficam juntas: `Clipes/Aniversário/Praia/`, `.../Estúdio/`.
- **Nome da pasta:** curto, como a pessoa fala (`Aniversário`, `Luta dos amigos`), sem "versão real", "V2" nem data.
- **Versões nunca soltas:** cada arquivo entra numa das subpastas de `6 - Versões/`.
- **Criar na etapa 1,** inteira. Onde: perguntar uma vez e sugerir `~/Downloads/Projetos Vídeos/<Tipo>/<Nome>/`. Guardar a resposta (`programas-da-pessoa.md`).
- **O final fica na pasta do filme.** Se for para um HD, vai o projeto inteiro.
- **Só caminho relativo** entre os arquivos do filme: a pasta pode ir para outro disco ou nuvem e continua funcionando.
- **Nome de arquivo:** sem `: * ? " < > | \` e sem espaço no fim, que o OneDrive e o Windows recusam.
- Na frente, só o final e o atalho. As fotos reais das pessoas valem para vários vídeos: sugerir uma pasta `Pessoas/` na pasta geral, fora de qualquer repositório.
- **`Chegando/`:** como o pedido entra e como a imagem aprovada vai para o lugar certo, em `programas-da-pessoa.md`.

## Quem guarda por marca

Serve para quem faz vídeo, carrossel, logo e papel de parede para mais de uma marca. A pasta geral ganha um andar: a **marca primeiro, as gavetas dentro**.

```
Projetos <Nome da pessoa>/
├── Ver meus projetos.html
└── <Marca>/
    ├── Vídeos/<Assunto>/          as pastas numeradas de cima
    ├── Carrosséis/<Assunto>/      idem; na frente, só as telas aprovadas, numeradas
    ├── Papel de parede/  Artes e banners/  Logo e marca/  Ideias/
    ├── Materiais/                 o que se repete: final padrão, kit, sons
    └── Documentos/                guias e estratégia
```

- Só as gavetas que a marca usa. Ideia que não foi escolhida vai para `Ideias/`, não para o lixo.
- **O mesmo assunto tem o mesmo nome** em `Vídeos/` e `Carrosséis/`: na página vira um cartão com os dois botões.
- O `--projetos` percebe as marcas sozinho e faz o `Ver meus projetos.html` (`pagina_geral.py`), com filtro por marca e por tipo e busca.
- **Situação de cada peça** (em andamento, aprovado, publicado): campo `situacao` do `video.json`, no vídeo e no carrossel. Mudou, atualizar no mesmo dia.
- O que existe só numa nuvem ou num HD entra em `Guardado em outro lugar.json`, na pasta geral (formato no começo do `pagina_geral.py`).

## Guardar, juntar e atualizar

- **Guardar num HD ou numa nuvem:** arrastar a pasta do filme. Antes, `python3 pagina-do-video.py --nomes "<pasta>" --arrumar`: nome com acento gravado do jeito errado some em HD exFAT.
- **Juntar filmes de vários computadores:** pôr as pastas dos filmes na mesma pasta geral. Dois filmes com o mesmo nome: perguntar antes, nunca pôr um por cima do outro.
- **"Atualiza meus projetos", "atualiza a documentação dos meus projetos", "refaz a página dos filmes":** rodar `python3 pagina-do-video.py --projetos "<pasta geral>"` no lugar que a pessoa disser (sem dizer, a pasta geral deste computador). Ele acha todos os filmes, mesmo em subpastas, atualiza a página de cada um e refaz a página geral. Dizer quantos achou e quais ficaram sem ficha.
- Ao criar um filme e ao fim de cada etapa, rodar o `--projetos` na pasta geral em vez de só a página do filme.

## Original, 3D e final: uma comparação só, a definitiva

Todo vídeo que teve ensaio em 3D termina com ela: uma folha por plano, com o original (se houver), o boneco e o final lado a lado, no começo, no meio e no fim do plano. Mostra de onde a cena veio e como ficou.

1. **Durante o trabalho,** comparar à vontade; essas folhas vão para `6 - Versões/Comparações/`.
2. **Aprovado o final,** escrever `6 - Versões/Comparação final/comparacao.json` (um item por plano; os tempos do 3D vêm do ensaio, e os do final, da lista de cortes) e rodar `python3 comparar-final.py "<comparacao.json>" "<pasta Comparação final>"`.
3. **Olhar as folhas:** as três colunas têm de mostrar o mesmo momento. Fora do compasso, acertar o tempo e refazer.
4. **Na limpeza,** as comparações do caminho saem e fica **só a definitiva**. O final mudou depois: refazer.

O programa monta também a `Comparação completa.html`, com o vídeo inteiro de cima a baixo: escrever em `texto` o que acontece em cada plano. A página do vídeo mostra tudo em "Original, 3D e final". **Abrir a completa na tela da pessoa ao terminar.**

## Cenas geradas que não entraram

Custaram crédito e podem servir a outro vídeo: **não são lixo.** Na limpeza, mover para `4 - Cenas geradas/Não usadas/`, com o nome da cena e o pedido que a gerou (`<cena> - V01.mp4` e `<cena> - V01 - pedido.txt`). A página mostra em "Cenas não usadas". Ao começar um vídeo novo, olhar essas pastas antes de gerar. Cópia processada (boca refeita, emenda, guia do 3D) de cena que não entrou sai na limpeza.

## Quando o filme acaba

**Como saber:** "finalizado", "fim", "concluímos", "acabou", "tá pronto", "pode encerrar" ou parecido, sobre o **filme inteiro**. Se puder ser só a etapa ou a cena ("essa cena acabou"), perguntar em uma linha.

1. **Conferir o final:** existe, abre, tem a duração certa e som. Sem isso, não limpar nada.
2. **Fazer a comparação definitiva** e guardar as cenas não usadas (seções acima).
3. **Separar pelo uso, não pela data:** abrir a lista de cortes e anotar cada cena, som e imagem que entra no final.
4. **Mostrar a lista** do que sai, em grupos, com quantidade, tamanho e exemplo. O que der dúvida vai para "fica".
5. **Esperar o ok.** Só então mandar para a **Lixeira**, nunca apagar direto nem esvaziar a Lixeira.
6. **Arrumar:** nomes, pastas vazias, arquivos soltos no lugar certo.
7. **Provar que dá para remontar:** todo arquivo citado na lista de cortes ainda existe.
8. **Nomes prontos para HD:** rodar o `--nomes ... --arrumar` na pasta do filme.
9. **Registrar:** `Versões/O que foi para a Lixeira (<data>).md`, com nome e motivo; `etapa: 10` no `video.json`; rodar a página de novo e abrir na tela.
10. **Dizer** quanto vai liberar ao esvaziar a Lixeira.

| Fica sempre | Sai |
| --- | --- |
| o final e a página | versões antigas do filme inteiro e o que sobrou em `Chegando/` |
| referências, catálogo e pedidos | trechos de teste |
| cenas, sons e imagens usados no final | cópias repetidas e testes |
| cenas geradas que não entraram, em `Não usadas/` | cópias processadas delas e guias do 3D |
| a comparação definitiva: original, 3D e final | as comparações e folhas feitas no caminho |
| o último ensaio em 3D aprovado | os ensaios anteriores |
| lista de cortes, programas e ensaio em 3D | renders brutos, quadros soltos e temporários |
| documentação e conferências citadas nela | pasta vazia |

Só mexer na pasta do filme que acabou. Foto real, música e qualquer coisa que a pessoa mandou não saem sem ela dizer.
