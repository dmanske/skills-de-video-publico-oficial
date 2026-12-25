#!/usr/bin/env python3
"""Mede quanto o som de um vídeo gerado está atrasado em relação à voz enviada. Passou de 0,1 s: corrigir.

Uso: python3 conferir-atraso.py <video.mp4> <voz.wav>
Mede só o som do vídeo: não prova que a boca está certa (para isso, olhar os quadros).
"""
import math
import struct
import subprocess
import sys


def envelope(arq):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", arq, "-map", "0:a", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                       capture_output=True, check=True).stdout
    n, w = len(b) // 2, 80
    s = struct.unpack("<%dh" % n, b[:n * 2])
    return [math.sqrt(sum(x * x for x in s[i:i + w]) / w) for i in range(0, n - w, w)]


def atraso(video, voz):
    v, a = envelope(video), envelope(voz)
    mv, ma = sum(v) / len(v), sum(a) / len(a)
    v, a = [y - mv for y in v], [y - ma for y in a]
    return max((sum(a[i] * v[i + d] for i in range(len(a)) if 0 <= i + d < len(v)), d) for d in range(-80, 81))[1] / 100


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    d = atraso(sys.argv[1], sys.argv[2])
    print(f"{sys.argv[1]} atraso: {d:+.2f} s {'OK' if abs(d) <= 0.1 else 'CORRIGIR'}")
    sys.exit(0 if abs(d) <= 0.1 else 1)
