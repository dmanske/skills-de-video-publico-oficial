# Com que programas esta pessoa trabalha

A ordem e as pastas são as mesmas para todo mundo; o programa de cada etapa é o que a pessoa tem.

## Na primeira vez

1. Ver se já existe `~/.config/video/programas.json`. Existe: usar e não perguntar de novo.
2. Rodar `bash conferir-programas.sh` para saber o que há no computador.
3. Perguntar, numa mensagem só, com exemplo, o que faltar saber:

| Precisa de | Pergunta | Exemplos | Sem nenhum |
| --- | --- | --- | --- |
| Imagem | Com que você gera imagens? | Muse, Flow, ChatGPT | parar na etapa 2 e ajudar a escolher um |
| Vídeo | Com que você gera vídeo? | Higgsfield, Kling, Flow | fazer até a etapa 6; o ensaio em 3D já mostra o filme |
| Voz | Precisa de voz? Com quê? | ElevenLabs, gravar no celular | legenda e música |
| Pasta | Onde guardar os filmes? | `~/Downloads/Projetos Vídeos/` | usar essa |

4. Guardar em `~/.config/video/programas.json`: `{"imagem": "", "video": "", "voz": "", "pasta": ""}`. Nunca chave, senha nem e-mail.

## Computador novo

A pessoa só diz "vamos fazer um vídeo". Antes da etapa 1, sem ela pedir:

1. Rodar `bash conferir-programas.sh`. Tudo certo: seguir sem comentar.
2. Falta algo: dizer numa linha o que é e para que serve, pedir **um ok só** e rodar `bash conferir-programas.sh --instalar`.
   Complementos (editonny, HyperFrames, Higgsfield, VoiceStudio) são opcionais: dizer o que cada um melhora no pedido dela e perguntar; com o ok, `--tudo`.
3. Entregar a lista curta do que só ela faz: entrar nas contas (GitHub, gerador de imagem, gerador de vídeo, voz) e instalar o que o comando não conseguiu.
4. Começar pelo roteiro e pelas referências enquanto o resto instala: as etapas 1 a 3 quase não dependem de programa.
5. **As fotos das pessoas não vêm com a skill.** Conferir se estão neste computador; se não, pedir que ela copie (HD, cabo, nuvem).

## Como o pedido se adapta

- **O programa abre arquivos do computador** (ex.: o app da Muse, no Mac): pasta do pedido com `PEDIDO.md` e caminho completo de cada saída; no chat, só o texto curto para colar.
- **Só funciona no navegador ou no celular:** entregar o texto de cada imagem num bloco e a lista de arquivos para anexar, na ordem. A pessoa baixa e põe na pasta `Resultado` do pedido.
- **Funciona por comando ou conector:** gerar direto, depois de dizer o custo e ter o ok.
- **Limite diferente** (menos referências, vídeo mais curto, sem primeiro quadro): ler a ajuda do programa antes de escrever o pedido e dividir a cena para caber. Nunca supor que é igual ao de outro vídeo.
- **Preço:** consultar o do programa dela na hora. Para estimar o vídeo inteiro, contar de 2 a 3 vezes os segundos do final: testes e correções entram na conta.
- A trava `conferir-pedido.py` e a ficha de plano valem para qualquer gerador de vídeo.

## A pasta Chegando

Tudo o que um programa entrega cai em `Chegando/<nº> - <assunto>/`, e nunca solto em Downloads:

```
Chegando/
└── 01 - Rostos do Fulano/
    ├── PEDIDO.md
    ├── (referências do pedido)
    └── Resultado/
```

Entrega conferida e aprovada pela pessoa:

1. **Mover** (não copiar) cada aprovada para o lugar dela em `2 - Referências/`, com o nome certo e a linha no `Catálogo.md`.
2. **Mover** o `PEDIDO.md` para `2 - Referências/Pedidos/<nº> - <assunto>.md`, com o que foi aprovado e recusado escrito no fim.
3. Recusadas e cópias das referências: para a Lixeira, depois de ver que o original de cada uma existe.
4. Pasta do pedido vazia: apagar.

`Chegando/` vazia quer dizer que nada está esperando. Se o programa salvou no lugar dele (ex.: a pasta Downloads), mover para cá antes de conferir. Só mexer no que é deste filme.
