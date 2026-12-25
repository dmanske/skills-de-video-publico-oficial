#!/usr/bin/env python3
"""Corta pausas e erros de uma gravação, sem mexer no original.

  python3 cortar.py propor  <video> <cortes.json> [--ruido -35] [--pausa 0.6] [--folga 0.12]
  python3 cortar.py aplicar <video> <cortes.json> <novo.mp4>

"propor" acha os silêncios e grava a lista "manter" (os trechos que ficam). Para tirar um erro, acrescente em "tirar"
o começo e o fim em segundos, ex.: "tirar": [[12.4, 15.0]]. Mostre a lista à pessoa antes de aplicar.
"""
import argparse
import json
import os
import re
import subprocess
import sys


def duracao(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                       capture_output=True, text=True, check=True)
    return float(r.stdout)


def silencios(video, ruido, pausa):
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", video, "-vn", "-af", f"silencedetect=noise={ruido}dB:d={pausa}", "-f", "null", "-"],
                       capture_output=True, text=True, check=True).stderr
    ini = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return [(a, fim[i] if i < len(fim) else duracao(video)) for i, a in enumerate(ini)]


def subtrair(manter, tirar):
    for a, b in sorted(tirar):
        novo = []
        for x, y in manter:
            if b <= x or a >= y:
                novo.append([x, y])
                continue
            if a > x:
                novo.append([x, a])
            if b < y:
                novo.append([b, y])
        manter = novo
    return [[x, y] for x, y in manter if y - x >= 0.1]


def propor(a):
    total = duracao(a.video)
    manter, pos = [], 0.0
    for ini, fim in silencios(a.video, a.ruido, a.pausa):
        ate = ini + a.folga if ini > 0.05 else 0.0
        if ate - pos >= 0.1:
            manter.append([round(pos, 3), round(min(ate, total), 3)])
        pos = max(pos, fim - a.folga)
    if total - pos >= 0.1 + a.folga:
        manter.append([round(pos, 3), round(total, 3)])
    if not manter:
        sys.exit("Só achei silêncio. Tente --ruido -45.")
    with open(a.cortes, "x", encoding="utf-8") as f:
        json.dump({"manter": manter, "tirar": []}, f, indent=1)
    fica = sum(y - x for x, y in manter)
    print(f"original {total:.1f} s, fica {fica:.1f} s em {len(manter)} trechos (saem {total - fica:.1f} s)")
    for x, y in manter:
        print(f"  fica de {x:7.2f} a {y:7.2f}")


def aplicar(a):
    if os.path.exists(a.saida):
        sys.exit(f"Já existe: {a.saida}. Dê outro número de versão.")
    with open(a.cortes, encoding="utf-8") as f:
        lista = json.load(f)
    trechos = subtrair(lista["manter"], lista.get("tirar", []))
    if not trechos:
        sys.exit("A lista não deixa nada no vídeo.")
    partes = []
    for i, (x, y) in enumerate(trechos):
        d = y - x
        partes.append(f"[0:v]trim={x}:{y},setpts=PTS-STARTPTS[v{i}];"
                      f"[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, d - 0.01):.3f}:d=0.01[a{i}]")
    filtro = ";".join(partes) + ";" + "".join(f"[v{i}][a{i}]" for i in range(len(trechos))) + f"concat=n={len(trechos)}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", a.video, "-filter_complex", filtro, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", a.saida], check=True)
    print(f"gravado {a.saida}: {duracao(a.saida):.1f} s")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("propor")
    x.add_argument("video")
    x.add_argument("cortes")
    x.add_argument("--ruido", type=float, default=-35)
    x.add_argument("--pausa", type=float, default=0.6)
    x.add_argument("--folga", type=float, default=0.12)
    x = s.add_parser("aplicar")
    x.add_argument("video")
    x.add_argument("cortes")
    x.add_argument("saida")
    a = p.parse_args()
    if a.cmd == "propor" and os.path.exists(a.cortes):
        sys.exit(f"Já existe: {a.cortes}. Dê outro nome.")
    propor(a) if a.cmd == "propor" else aplicar(a)


if __name__ == "__main__":
    main()
