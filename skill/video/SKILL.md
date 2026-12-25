---
name: video
description: Faz vídeo com IA do começo ao fim - filme, clipe, cena refeita, história criada do zero ou Reels. Descobre pelo contexto o que a pessoa quer, confere e instala os programas que faltam, se adapta aos geradores que ela usa, junta as referências antes de criar imagem, ensaia em 3D antes de gastar crédito e cuida da pasta, da página e da limpeza de cada projeto. Use quando a pessoa digitar /video ou disser "vamos fazer um vídeo", "vamos fazer um filme", "vamos fazer um clipe", "quero refazer essa cena comigo", "tive uma ideia de vídeo", "faz um Reels", "atualiza meus projetos", "atualiza a página dos meus vídeos" ou "terminamos o vídeo".
---

# Vídeo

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

- "Igual àquele" pode ser a mesma cena ou o mesmo jeito. Se ela contou uma ideia própria, é o jeito.
- **Edição** não passa pelas 9 etapas: transcrever, propor os cortes, mostrar, cortar com ffmpeg, legendar, conferir.
- **Reels** usa as etapas 1, 2, 3, 7, 8 e 9; o ensaio em 3D só entra se houver câmera em movimento.

## 2. A ordem

Uma etapa por vez: mostrar, esperar o ok e só então abrir a próxima. Dizer sempre onde estamos ("Etapa 2 de 9: juntar referências").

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

## 3. Antes da etapa 1

1. **Programas da pessoa:** `programas-da-pessoa.md`. Na primeira vez, perguntar com que ela trabalha e guardar. Em computador novo, `bash conferir-programas.sh` diz o que falta; com um ok só, `bash conferir-programas.sh --instalar`.
2. **Pasta do vídeo:** `pasta-e-limpeza.md`. Criar a pasta inteira, com `video.json` e `COMO-FOI-FEITO.md` dos `modelos/`.

## 4. Regras que valem sempre

- **Sem referência não se pede imagem.** Perguntar antes o que ela tem (`banco-de-referencia.md`).
- **Rosto de pessoa real só a partir de foto real, e só de quem topou.** Não inventar expressão. Menor de idade só com a autorização dos responsáveis, em cena leve e com a própria roupa da foto; nunca em luta, nudez, perigo ou situação que constranja.
- **Nunca** fazer vídeo sexual, de humilhação, de crime ou de fala inventada de pessoa real, nem que se passe por gravação verdadeira. Imitação de famoso é aviso claro de IA e uso em casa. Postou, dizer que é IA.
- **Dizer o custo antes** de cada geração e esperar o ok. Uma versão por vez; outra só se a primeira não prestar.
- **Nunca gravar por cima.** Versão nova ganha número: `V01`, `V02`.
- **Conferir antes de mostrar:** vídeo de IA, do começo ao fim, a 8 quadros por segundo; rosto ampliado ao lado da foto real.
- **Defeito se gera de novo,** só no trecho ruim, e se mostra o trecho sozinho.
- **Material de terceiros** (filme, música, voz de ator): o vídeo fica em casa. Não clonar voz sem autorização do dono dela.
- **Chave e senha** nunca no chat, no repositório nem na pasta do vídeo.

## 5. Durante e depois

- **Ao fim de cada etapa:** preencher o `COMO-FOI-FEITO.md`, subir o número da `etapa` no `video.json` (10 = pronto) e rodar `python3 pagina-do-video.py --projetos "<pasta geral>"`. Abrir a página na tela dela.
- **"Atualiza meus projetos":** o mesmo comando, na pasta que ela disser (computador, HD ou nuvem).
- **"Terminamos", "fim", "ficou pronto":** limpeza do `pasta-e-limpeza.md`, com a lista antes.

## Arquivos

| Arquivo | Quando ler |
| --- | --- |
| `etapas.md` | antes de começar |
| `programas-da-pessoa.md` | primeira vez e computador novo |
| `banco-de-referencia.md` | etapas 2 e 3 |
| `ficha-de-plano.md` | etapas 4 a 7 |
| `estilos.md` | etapa 1, para escolher a cara do vídeo |
| `pasta-e-limpeza.md` | etapa 1 e fim |
| `tecnica.md` | quando for usar os programas de `programas/` |
| `modelos/` | moldes prontos |
