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

## Guardar, juntar e atualizar

- **Guardar num HD ou numa nuvem:** arrastar a pasta do filme. Antes, `python3 pagina-do-video.py --nomes "<pasta>" --arrumar`: nome com acento gravado do jeito errado some em HD exFAT.
- **Juntar filmes de vários computadores:** pôr as pastas dos filmes na mesma pasta geral. Dois filmes com o mesmo nome: perguntar antes, nunca pôr um por cima do outro.
- **"Atualiza meus projetos", "atualiza a documentação dos meus projetos", "refaz a página dos filmes":** rodar `python3 pagina-do-video.py --projetos "<pasta geral>"` no lugar que a pessoa disser (sem dizer, a pasta geral deste computador). Ele acha todos os filmes, mesmo em subpastas, atualiza a página de cada um e refaz o `Ver meus vídeos.html`. Dizer quantos achou e quais ficaram sem ficha.
- Ao criar um filme e ao fim de cada etapa, rodar o `--projetos` na pasta geral em vez de só a página do filme.

## Quando o filme acaba

**Como saber:** "finalizado", "fim", "concluímos", "acabou", "tá pronto", "pode encerrar" ou parecido, sobre o **filme inteiro**. Se puder ser só a etapa ou a cena ("essa cena acabou"), perguntar em uma linha.

1. **Conferir o final:** existe, abre, tem a duração certa e som. Sem isso, não limpar nada.
2. **Separar pelo uso, não pela data:** abrir a lista de cortes e anotar cada cena, som e imagem que entra no final.
3. **Mostrar a lista** do que sai, em grupos, com quantidade, tamanho e exemplo. O que der dúvida vai para "fica".
4. **Esperar o ok.** Só então mandar para a **Lixeira**, nunca apagar direto nem esvaziar a Lixeira.
5. **Arrumar:** nomes, pastas vazias, arquivos soltos no lugar certo.
6. **Provar que dá para remontar:** todo arquivo citado na lista de cortes ainda existe.
7. **Nomes prontos para HD:** rodar o `--nomes ... --arrumar` na pasta do filme.
8. **Registrar:** `Versões/O que foi para a Lixeira (<data>).md`, com nome e motivo; `etapa: 10` no `video.json`; rodar a página de novo e abrir na tela.
9. **Dizer** quanto vai liberar ao esvaziar a Lixeira.

| Fica sempre | Sai |
| --- | --- |
| o final e a página | versões antigas do filme inteiro e o que sobrou em `Chegando/` |
| referências, catálogo e pedidos | cenas geradas que não entraram |
| cenas, sons e imagens usados no final | cópias repetidas e testes |
| lista de cortes, programas e ensaio em 3D | renders brutos, quadros soltos e temporários |
| documentação e conferências citadas nela | pasta vazia |

Só mexer na pasta do filme que acabou. Foto real, música e qualquer coisa que a pessoa mandou não saem sem ela dizer.
