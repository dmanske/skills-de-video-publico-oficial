# Como usar

Este guia mostra como fazer um vídeo, passo a passo. Leia uma vez inteiro e depois use como consulta.

## 1. Abrir o Claude na pasta certa

1. Abra o Terminal (Mac) ou o PowerShell (Windows). Se não lembra como, veja o arquivo de instalar do seu computador.
2. Entre na pasta de trabalho. Copie, cole e aperte Enter:

   ```
   cd ~/Documents/skills-de-video-publico-oficial
   ```

   No Windows, use `cd $HOME\Documents\skills-de-video-publico-oficial`.
3. Digite `claude` e aperte Enter.
4. Espere aparecer uma caixa para você escrever. Agora é só conversar, como numa mensagem de WhatsApp.

Para sair, digite `/exit`. Para começar uma conversa nova, digite `/clear`.

## 2. Frases prontas

Copie e cole, trocando o que está entre `< >`.

| O que você quer | O que escrever |
| --- | --- |
| Clonar um Reels | `Quero um Reels igual a este: <link ou arquivo>, trocando a pessoa por uma modelo de IA.` |
| Ver antes de gastar | `Faz a prévia antes de gastar crédito.` |
| Saber o preço | `Mostra quanto vai custar.` |
| Escolher uma opção | `Gostei da opção B.` |
| Pedir mudança | `Deixa a legenda mais embaixo.` ou `Troca a cor para azul.` |
| Tirar a música | `Tira a música.` |
| Abaixar a música | `Abaixa a música.` |
| Fechar o vídeo | `Renderiza a versão final.` |
| Entender o que ele fez | `Me explica o que você fez, em palavras simples.` |
| Voltar atrás | `Volta para a versão anterior.` |

Você pode escrever do seu jeito. Se o Claude não entender, ele pergunta.

## 3. Como baixar um Reels de referência

O Claude não baixa vídeo do Instagram sozinho. Você baixa e diz onde salvou.

1. Abra o Reels no Instagram pelo computador (instagram.com).
2. Use um programa ou extensão de baixar vídeos do Instagram que você confie. Salve o arquivo na pasta
   `Downloads/Instagram/<nome do perfil>/`.
3. No Claude, escreva: `Quero um Reels igual a este: ~/Downloads/Instagram/<perfil>/<arquivo>.mp4`.
4. Guarde também o texto da legenda do post, se quiser. Ajuda o Claude a entender o assunto.

Baixar para estudar e refazer com a sua modelo é uma coisa. Postar o vídeo dos outros é outra: não faça.

## 4. O que acontece em cada etapa

1. **Você pede.** Escreve o que quer e manda a referência.
2. **O Claude escuta o vídeo.** Ele transcreve a fala inteira e olha o vídeo quadro a quadro. Isso não gasta crédito.
3. **Ele mostra o que entendeu.** Roteiro, visual e perguntas (por exemplo: qual modelo, qual voz). Responda.
4. **Prévia no navegador.** Ele abre uma página com abas: **Enquadramento**, **Legenda**, **Elementos**, **Som** e
   **Custo**. Nada foi gerado ainda, é só um desenho de como vai ficar.
5. **Você aprova aba por aba.** Se algo não agradar, diga qual aba e o que mudar. Só depois do seu "ok" em todas as
   abas ele segue.
6. **Custo.** Ele diz quantos créditos da Higgsfield e quantos caracteres da ElevenLabs vai gastar. Diga "ok" só se
   estiver de acordo.
7. **Geração.** Ele cria a foto da modelo (você aprova uma primeiro), a voz (você ouve), e depois a modelo falando na
   Higgsfield. Pode demorar vários minutos.
8. **Montagem.** Ele junta tudo: modelo, voz, música, telas animadas e legenda.
9. **Conferência.** Ele mede o som, tira fotos de 5 momentos e confere se a boca está sincronizada.
10. **Vídeo final.** Ele salva em `Downloads/Estúdio/<Tema>/<Ano-mês Nome do vídeo>/` e abre para você ver.
    Se aprovar, ele guarda como `..._FINAL.mp4` na pasta `final`.

Quem publica é você. O Claude nunca posta nada.

## 5. Quanto custa um vídeo típico

Exemplo real: um Reels de **80 segundos** com uma modelo de IA falando.

- Higgsfield: **uns 60 créditos** no padrão 480p (0,75 crédito por segundo de fala). A foto da modelo custa uns
  2 créditos cada.
- ElevenLabs: os caracteres do texto falado (um texto de 80 segundos tem algo como 1.000 a 1.500 caracteres), mais a
  música, se ela for gerada lá.
- Tudo o mais (transcrever, conferir, montar, legendar) é feito no seu computador e **não custa nada**.

Se errar uma parte, refazer só aquele trecho custa bem menos que o vídeo todo. Por isso a prévia vem antes.
Preços e créditos mudam: confira no site da Higgsfield e da ElevenLabs.

Para ver quantos créditos você tem: peça `Quantos créditos eu tenho na Higgsfield?`.

## 6. Pastas

- Vídeos prontos: `Downloads/Estúdio/<Tema>/<Ano-mês Nome do vídeo>/final/`
- Versões de teste: na pasta `rascunhos/` do mesmo vídeo.
- Fotos de modelos de IA, pessoas e mascotes que você quer reaproveitar: `Downloads/Estúdio/_Acervo/`
- Projetos de trabalho (arquivos grandes): `Downloads/editonny/`

## 7. Atualizar o kit (opcional)

Quando houver novidade, você pode baixar o ZIP de novo (veja o `LEIA-PRIMEIRO.md`). Ou, de uma vez por todas:

```
gh auth login
gh repo clone dmanske/skills-de-video-publico-oficial ~/Documents/skills-de-video-publico-oficial-git
```

Depois, para pegar novidades: `cd ~/Documents/skills-de-video-publico-oficial-git && git pull`, e rode o instalador de novo
(`bash kit/instalar-mac.sh` no Mac).

## 8. Problemas comuns

**Acabou o crédito (Higgsfield ou ElevenLabs).**
Aparece uma mensagem de "créditos insuficientes". Entre no site do serviço, veja o saldo e compre mais créditos ou
mude de plano. Depois diga ao Claude: `Continua de onde parou.` Ele não refaz o que já está pronto.

**Erro de login ("session expired", "not authenticated").**
O login venceu. Higgsfield: digite `higgsfield auth login` no Terminal. Claude: digite `claude` e entre de novo.
ElevenLabs: crie uma chave nova no site e rode `bash kit/guardar-chave-elevenlabs.sh`.

**"Comando não encontrado".**
Feche o Terminal e abra de novo. Se continuar, rode o instalador outra vez.

**O vídeo está com a boca atrasada (a voz sai antes ou depois do movimento).**
Escreva: `A boca está fora de sincronia, confere o atraso e corrige.` O Claude mede o atraso (o normal é de 0 a 0,05
segundo) e refaz só o trecho que estiver errado.

**A música está alta e atrapalha a voz.**
Escreva: `A música está alta, deixa 14 dB abaixo da voz e mede de novo.` O certo é a música de 12 a 15 dB abaixo da
voz. O Claude mede e ajusta.

**A roupa mudou de um trecho para outro.**
Escreva: `Refaz os trechos com a mesma foto, a mesma roupa.` O Claude sempre deve usar a mesma foto. Se aconteceu, peça
o custo do conserto antes.

**A legenda está em cima do rosto.**
Escreva: `Sobe a legenda para o painel acima do vídeo, longe do rosto.`

**O vídeo ficou baixo no celular.**
Escreva: `Sobe o volume do vídeo final para perto de menos 14 LUFS, com o pico abaixo de menos 1.`

**A conversa ficou lenta ou confusa.**
Digite `/clear` para começar uma conversa nova. Diga qual é o vídeo (a pasta), e o Claude continua do arquivo
`LEIA-ME.md` que está nela.

**Não sei o que pedir.**
Escreva: `Quero fazer um vídeo e não sei por onde começar. Me faz perguntas, uma de cada vez.`

## 9. Combinados que o Claude segue (para você saber)

- Mostra o custo antes de gastar.
- Faz a prévia antes de gerar.
- Usa a mesma roupa do começo ao fim.
- Nunca publica sozinho.
- Nunca mostra as suas chaves.
- Fala em português simples.
