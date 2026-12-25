# Editar uma gravação: cortar pausa e erro, legendar e conferir

**Quando usar:** a pessoa já gravou e pede para cortar, tirar os erros ou pôr legenda. Ex.: um vídeo de 3 minutos
falando para a câmera, com duas frases repetidas e várias pausas.

**Se ela tiver a skill `editonny` instalada,** ofereça como primeiro caminho e siga as instruções dela. Sem ela, vale o
que está aqui, com ffmpeg, Whisper, Node e Chrome. Tudo roda no computador, sem custo.

Nos comandos, `<skill>` é a pasta da skill (`~/.claude/skills/video`). O original nunca é alterado: cada passo grava um
arquivo novo, e os programas se recusam a gravar por cima.

## Passo a passo

1. **Transcrever a gravação inteira** antes de propor qualquer corte:
   `python3 <skill>/transcrever.py gravacao.mp4 palavras-original.json`
2. **Propor os cortes:** `python3 <skill>/receitas/editar-gravacao/cortar.py propor gravacao.mp4 cortes.json`
   Pausas maiores que 0,6 s saem; sobra 0,12 s de respiro de cada lado. Cortou palavra: `--folga 0.2` ou `--ruido -45`.
3. **Marcar os erros** lendo a transcrição (frase repetida, "não, peraí", começo falso). Acrescentar em `tirar`, no
   `cortes.json`. Mostrar a lista com a frase de cada corte e **esperar o ok**.
4. **Cortar:** `python3 <skill>/receitas/editar-gravacao/cortar.py aplicar gravacao.mp4 cortes.json "V01 - cortado.mp4"`
5. **Transcrever o vídeo cortado** (os tempos mudaram): `python3 <skill>/transcrever.py "V01 - cortado.mp4" palavras.json`
6. **Legenda:** `python3 <skill>/receitas/editar-gravacao/legendar.py srt palavras.json legenda.srt`
   É uma frase por legenda; só a frase com mais de 70 letras é partida, de preferência na vírgula (`--letras` muda o limite).
   Corrigir nomes próprios, pontuação e maiúsculas no `.srt`.
7. **Queimar:** `python3 <skill>/receitas/editar-gravacao/legendar.py queimar "V01 - cortado.mp4" legenda.srt "V02 - legendado.mp4"`
   `--altura 72` é onde fica o pé da legenda (em % de cima para baixo). Conferir que não cobre o rosto.
8. **Som:** `bash <skill>/conferencia/nivelar-som.sh "V02 - legendado.mp4" "V03 - final.mp4"`, só se a pessoa quiser mexer no volume.
9. **Conferir:** `python3 <skill>/conferencia/conferir-final.py "V03 - final.mp4"`, olhar uma folha de quadros e
   dizer o que foi conferido. O som é medido, não ouvido: o tom é com a pessoa.

**No Windows:** use `python` no lugar de `python3` e rode os `.sh` pelo WSL ou pelo Git Bash (sem teste).
