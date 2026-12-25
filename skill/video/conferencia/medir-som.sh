#!/bin/bash
# Mede voz, música e (opcional) o vídeo pronto, e diz se a música está na altura certa.
# Uso: bash medir-som.sh <narracao> <trilha> <volume-da-trilha-no-projeto> [video-pronto.mp4]
# Meta: música 12 a 15 dB abaixo da voz (inclusive nas falas baixas); vídeo final perto de -14 LUFS.
set -e
VOZ=$1; MUS=$2; VOL=${3:-1}; VID=$4
TMP=$(mktemp -d)
ffmpeg -nostats -i "$VOZ" -af ebur128 -f null - 2> $TMP/voz.log
ffmpeg -nostats -i "$MUS" -af "volume=$VOL,ebur128" -f null - 2> $TMP/mus.log
python3 - $TMP/voz.log $TMP/mus.log "$VOL" <<'EOF'
import re, sys, math
def ler(p):
    t = open(p).read()
    i = float(re.findall(r'I:\s*(-?[\d.]+) LUFS', t)[-1])
    s = [float(x) for x in re.findall(r' S:\s*(-?[\d.]+)', t)]
    s = [x for x in s if x > -60]
    return i, sum(s)/len(s), min(s), max(s)
vi, vm, vmin, vmax = ler(sys.argv[1]); mi, mm, mmin, mmax = ler(sys.argv[2]); vol = float(sys.argv[3])
print(f'voz:    total {vi:.1f} LUFS | trechos de 3 s: média {vm:.1f}, mais baixo {vmin:.1f}, mais alto {vmax:.1f}')
print(f'música: total {mi:.1f} LUFS | trechos de 3 s: média {mm:.1f}, mais alto {mmax:.1f}  (volume {vol})')
dif = vi - mi
print(f'diferença: {dif:.1f} dB no total; na fala mais baixa a voz fica {vmin - mmax:.1f} dB acima da música mais alta')
if dif < 12:
    alvo = vol * 10 ** ((dif - 14) / 20)
    print(f'=> música ALTA. Para ficar 14 dB abaixo da voz: volume {alvo:.3f}')
elif dif > 18:
    alvo = vol * 10 ** ((dif - 14) / 20)
    print(f'=> música baixa demais (quase some). Para 14 dB abaixo: volume {alvo:.3f}')
else:
    print('=> música na altura certa (12 a 18 dB abaixo da voz)')
EOF
if [ -n "$VID" ]; then
  ffmpeg -nostats -i "$VID" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' '
  echo " <- vídeo pronto (meta: I perto de -14 LUFS, pico abaixo de -1)"
fi
rm -rf $TMP
