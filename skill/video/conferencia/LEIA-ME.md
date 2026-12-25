# Programas de conferência

Servem para qualquer vídeo: medem o som, a boca e a legenda antes de mostrar. Precisam de ffmpeg e Python 3; os que
transcrevem (`alinhar_boca.py`) precisam também do Whisper. Nada gasta crédito.

Os comandos abaixo partem desta pasta.

| Programa | O que confere | Quando usar | Comando |
| --- | --- | --- | --- |
| `conferir-final.py` | Volume, pico, quadro preto, imagem parada e trecho mudo | Todo vídeo, antes de mostrar | `python3 conferir-final.py final.mp4` |
| `nivelar-som.sh` | Acerta o volume em -14 LUFS num arquivo novo | Quando o volume estiver fora | `bash nivelar-som.sh video.mp4 novo.mp4` |
| `medir-som.sh` | Se a música está 12 a 15 dB abaixo da voz | Antes de montar e no vídeo pronto | `bash medir-som.sh voz.mp3 trilha.mp3 0.18 video.mp4` |
| `medir_pulsacao.py` | Piscada de compressão do vídeo de IA, que a folha de quadros não mostra. Só mede | Em cada cena gerada | `python3 -I medir_pulsacao.py cena1.mp4 cena2.mp4` |
| `frases-longas.py` | As legendas mais compridas e o segundo de cada uma | Antes de aprovar a legenda | `python3 frases-longas.py legenda.srt` |
| `conferir-atraso.py` | Som do vídeo gerado atrasado em relação à voz (mais de 0,1 s) | Em cada trecho falado | `python3 conferir-atraso.py video.mp4 trecho.wav` |
| `conferir_boca_muda.py` | Cena que continua depois que a voz acabou (mais de 0,2 s) | Vídeo com pessoa falando | `python3 conferir_boca_muda.py trecho.wav 4.2` |
| `alinhar_boca.py` | Acerta a boca à voz limpa, palavra por palavra (grava um vídeo novo) | Boca fora da voz | `python3 alinhar_boca.py video.mp4 voz.wav novo.mp4` |
| `previa-conferencia.html` | Página com abas de enquadramento, legenda, elementos, som e custo | Antes de gastar crédito ou montar | copiar para a pasta do vídeo e preencher `ABAS` |

Os programas medem. Quem olha os quadros e ouve o som é a pessoa: diga o que foi conferido e o que não foi.
No Windows, `python` no lugar de `python3`, e os `.sh` pelo WSL ou Git Bash (sem teste).
