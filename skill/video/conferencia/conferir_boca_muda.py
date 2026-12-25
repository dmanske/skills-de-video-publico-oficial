#!/usr/bin/env python3
"""Falha se a cena da pessoa falando continua mais de 0,2 s depois do fim da voz: no silêncio a IA inventa boca mexendo.

Uso:  python3 conferir_boca_muda.py <voz.wav> <segundos que a cena fica na tela>
      python3 conferir_boca_muda.py <index.html>      projeto HyperFrames com <video id="s1v"> e <audio id="a1">
"""
import os
import re
import subprocess
import sys


def fim_da_voz(arq):
    # só conta o silêncio que vai até o fim do arquivo: uma pausa no meio da fala não é o fim
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", arq, "-af", "silencedetect=noise=-40dB:d=0.12", "-f", "null", "-"],
                       capture_output=True, text=True, check=True).stderr
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq],
                               capture_output=True, text=True, check=True).stdout)
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    if ini and (len(fim) < len(ini) or fim[-1] >= dur - 0.05):
        return ini[-1]
    return dur


def julgar(nome, voz_ate, cena_ate):
    sobra = cena_ate - voz_ate
    ok = sobra <= 0.2
    print(f"{nome}: voz termina em {voz_ate:.2f} s, cena vai até {cena_ate:.2f} s, boca sem voz por {max(sobra, 0):.2f} s {'OK' if ok else 'ERRO'}")
    return ok


def main():
    if len(sys.argv) == 3:
        return julgar(sys.argv[1], fim_da_voz(sys.argv[1]), float(sys.argv[2]))
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        html = f.read()
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    oks = []
    for m in re.finditer(r'<video id="s(\d+)v"[^>]*data-start="([\d.]+)"[^>]*data-duration="([\d.]+)"', html):
        n, ini, d = m.group(1), float(m.group(2)), float(m.group(3))
        a = re.search(rf'<audio id="a{n}"[^>]*src="([^"]+)"[^>]*data-start="([\d.]+)"', html)
        if not a:
            sys.exit(f'Não achei o <audio id="a{n}"> do trecho {n}.')
        oks.append(julgar(f"trecho {n}", float(a.group(2)) + fim_da_voz(os.path.join(base, a.group(1))), ini + d))
    if not oks:
        sys.exit('Não achei nenhum <video id="sNv">: nada foi conferido.')
    return all(oks)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
