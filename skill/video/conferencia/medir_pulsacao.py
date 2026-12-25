#!/usr/bin/env python3
"""Mede a "pulsação" de vídeo de IA (Flow/Veo): brilho e detalhe que piscam em intervalo fixo.

Uso:  python3 -I medir_pulsacao.py cena1.mp4 [cena2.mp4 ...]

Por que existe: vídeo de IA muito comprimido às vezes "respira" a cada poucos quadros e pisca várias vezes por
segundo. A folha a 8 quadros por segundo pula quadros e não mostra; esta medida olha todos.

Como ler:
- "quedas": quadros mais escuros que os dois vizinhos (mais de 0,3 em 255).
- "intervalo": o espaço mais comum entre as quedas. Repetido muitas vezes (ex.: 4 quadros, 20x) = pulsação.
- "detalhe": quanto o detalhe (bordas) varia de um quadro para o outro, em %. Acima de ~0,5% em cena
  parada ou lenta costuma aparecer na tela.

O programa só mede e aponta. Uma correção possível, a mostrar antes à pessoa (só na cena com o problema):
  ffmpeg -i cena.mp4 -vf "hqdn3d=0:0:10:10" -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p cena_suave.mp4
O filtro deflicker não resolve (é só brilho).
"""
import os
import subprocess
import sys
from collections import Counter


def serie_brilho(caminho):
    bruto = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", caminho, "-vf", "scale=64:36,format=gray", "-f", "rawvideo", "-"],
        capture_output=True, check=True).stdout
    n_px = 64 * 36
    return [sum(bruto[i * n_px:(i + 1) * n_px]) / n_px for i in range(len(bruto) // n_px)]


def serie_detalhe(caminho):
    saida = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", caminho, "-vf",
         "scale=640:-2,format=gray,edgedetect=low=0.05:high=0.15,signalstats,"
         "metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"],
        capture_output=True, text=True, check=True).stdout
    return [float(l.split("=")[1]) for l in saida.splitlines() if "YAVG=" in l]


def segunda_diferenca(y):
    return [y[i] - (y[i - 1] + y[i + 1]) / 2 for i in range(1, len(y) - 1)]


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    for caminho in sys.argv[1:]:
        brilho = segunda_diferenca(serie_brilho(caminho))
        quedas = [i + 1 for i, v in enumerate(brilho) if v < -0.3]
        intervalos = Counter(b - a for a, b in zip(quedas, quedas[1:]))
        intervalo, vezes = intervalos.most_common(1)[0] if intervalos else (0, 0)
        det = serie_detalhe(caminho)
        media = sum(det) / len(det) if det else 1
        d2 = segunda_diferenca(det)
        pulsacao = 100 * sum(abs(v) for v in d2) / len(d2) / media if d2 else 0
        alerta = "  <- CONFERIR" if (vezes >= 8 and intervalo <= 8) or pulsacao > 0.5 else ""
        print(f"{os.path.basename(caminho)}: quedas {len(quedas)}, intervalo {intervalo} quadros ({vezes}x), "
              f"detalhe {pulsacao:.2f}%{alerta}")


if __name__ == "__main__":
    main()
