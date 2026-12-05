#!/bin/zsh
# uso: gerar.sh <n> <duração> — modelo falando (Wan 3.0, 480p, 9:16)
# MOLDE: troque a descrição da pessoa em FALA pela da sua modelo (cabelo, roupa, cenário).
# ids.txt (na mesma pasta) tem uma linha por arquivo enviado: <nome> <id do upload>. O Claude monta esse arquivo.
cd "${0:A:h}"
id(){ grep "^$1 " ids.txt | awk '{print $2}'; }
FALA="The woman from the reference image talks directly to the camera like an Instagram creator explaining a tutorial, lip-synced exactly to the reference audio (Brazilian Portuguese). Keep her appearance identical to the reference: same face, long straight black hair, makeup, small gold necklace, plain t-shirt (same color as the reference), sitting in the black gaming chair. Natural relaxed delivery, mouth moving clearly with each word, small head nods and expressions, occasional small natural hand gesture near the chest. Static camera, same chest-up framing and same background as the reference image, realistic, no text."
higgsfield generate create wan3_0 --image $(id ${3:-base.jpg}) --audio $(id a$1.mp3) --duration $2 --prompt "$FALA" --resolution 480p --aspect_ratio 9:16 --wait --wait-timeout 30m > log-v$1.txt 2>&1
u=$(grep -oE 'https://[^ ]+[.]mp4' log-v$1.txt | head -1)
if [ -n "$u" ]; then curl -s -o v$1.mp4 "$u"; echo "v$1 ok"; else echo "v$1 FALHOU: $(tail -2 log-v$1.txt)"; fi
