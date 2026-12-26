# Banco de referência

O conjunto de imagens que faz a pessoa, a roupa e o lugar saírem iguais em todas as cenas. No cinema, essa fase se chama **pré-produção**.

## 1. Perguntar o que ela já tem

Numa mensagem só, com exemplo em cada linha. O que já se sabe, não perguntar de novo.

| Peça | Pergunta | Serve |
| --- | --- | --- |
| Pessoas | Quem aparece? Todos toparam e são maiores de idade? Tem fotos? | foto real, nas posições necessárias e com as expressões do roteiro |
| Lugar | Existe, é de um exemplo, ou é para inventar? | foto, link, quadro de vídeo |
| Roupa | O que cada um veste? | foto da roupa, link de loja |
| Objetos | O que aparece de perto? | foto ou link |
| Estilo | Tem um vídeo com a cara que você quer? | link, ou um nome do `estilos.md` |
| Som | Tem música, voz ou narração? Que voz é de quem? | arquivo ou link |
| Traços | Barba, cabelo, cor da pele, marcas, maquiagem: como é cada um? | foto de perto, ou a descrição dela |
| Clima e estado | Chove, venta, que horas são? Alguém fica molhado, suado, sujo, correndo? | foto ou vídeo do clima |
| Efeitos | Tem fogo, água, fumaça, explosão? | vídeo de exemplo |

Quanto mais foto e mais detalhe, melhor: a lista do que pedir está em `direcao.md`, "Fotos e referências".

- **"Não tenho, inventa":** procurar duas ou três referências reais, mostrar e deixar ela escolher. Só então pedir a imagem.
- Expressão sem foto real não se inventa: a pessoa não se reconhece. Pedir a foto, dizendo a pose e a cena.
- Só quer brincar com um personagem que não existe? Dispensa foto, mas a folha de posições continua valendo.

**Fotos de cada pessoa:** celular em pé, câmera de trás, zoom 2x, a 2 metros, altura dos olhos, parede lisa, luz de frente, sem filtro. Frente, três quartos dos dois lados, dois perfis, costas, para cima, para baixo e as expressões que o roteiro pede. Selfie de perto deforma o rosto: serve só para a expressão.

## 2. A lista "tenho / falta"

| Cena | Pessoa e posição | Expressão | Lugar | Roupa | Objeto | Tenho? | Quem consegue |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1, encarada | Ana, perfil esquerdo | brava | ringue, lado da porta | calção azul | cadeado | falta a foto brava de lado | ela |

Salvar em `2 - Referências/Tenho e falta.md` (molde em `modelos/`), com as respostas dela em cima. Ela aprova a lista antes de qualquer pedido, e o ok se anota com `python3 etapas.py aprovar "<pasta>" 2 "<frase dela>"`. Depois do ok, o andamento vai no `Catálogo.md`.

## 3. As pastas, dentro de `2 - Referências/`

| Pasta | O que guarda |
| --- | --- |
| `1 - Original e exemplos/` | o original, a música, os links baixados |
| `2 - Pessoas/<Nome (personagem)>/` | roupa sem cabeça, rostos, objetos da pessoa |
| `3 - Fundos da cena/` | o lugar vazio, um por direção de câmera |
| `4 - Ambientes/` | outros lugares da história |
| `5 - Objetos/` | objetos de perto |
| `6 - Primeiros quadros/` | a abertura de cada cena (etapa 6) |
| `Pedidos/` | o texto de cada pedido, numerado |
| `Catálogo.md` | uma linha por imagem |

**Nome do arquivo** diz o que é: `Ana - Rosto 03 - Perfil direito.png`, `Fundo 02 - Parede atrás dele.png`.

## 4. Como pedir cada peça

Um pedido por pasta em `Chegando/`, só com o que ele usa (`programas-da-pessoa.md`), em lotes de até 4 imagens.

| Peça | Como | Por quê |
| --- | --- | --- |
| Lugar vazio | mandar a foto do lugar; "use só o lugar"; ninguém na imagem | o lugar inventado muda de uma cena para outra |
| Roupa sem cabeça | corpo inteiro em 5 posições, cortado na gola | a ficha com cabeça leva junto um rosto pior |
| Rosto | **editar uma foto real que já está naquela posição**; mudar só roupa e fundo | virar a cabeça a partir da foto de frente muda a pessoa |
| Objetos | uma folha com todos | o objeto não troca de forma |

Imagem feita por IA nunca serve de referência de rosto: é cópia da cópia.

## 5. Conferir e aprovar

1. Contar os arquivos: entrega pela metade é comum.
2. Pôr cada rosto ampliado ao lado da foto real da mesma posição.
3. Mostrar uma folha com **o que foi inventado circulado e numerado**. Ela responde pelo número.
4. Aprovadas para a pasta e o catálogo, com a data. Recusadas para a Lixeira, com o motivo escrito no pedido.

O banco está pronto quando toda linha da lista tem um arquivo aprovado.
