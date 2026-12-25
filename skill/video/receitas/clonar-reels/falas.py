#!/usr/bin/env python3
"""Prepara a voz para um gerador de pessoa falando e monta os trechos que voltam.

  python3 falas.py partir <narracao> <pasta> [--max 15]
  python3 falas.py juntar <pasta> <novo.mp4> [--formato 1080x1920]

"partir" corta a narração nas pausas em trechos de até --max segundos, completados com silêncio até segundo inteiro:
a01.wav, a02.wav... e falas.json. Envie cada áudio ao gerador e salve o vídeo como v01.mp4, v02.mp4... na mesma pasta.
"juntar" corta cada vídeo 0,15 s depois do fim da voz (no silêncio a IA inventa boca mexendo), troca o som pela voz
limpa e emenda tudo na ordem.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "..", "conferencia"))
from conferir_boca_muda import fim_da_voz  # noqa: E402

FOLGA = 0.15


def duracao(arq):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", arq],
                       capture_output=True, text=True, check=True)
    return float(r.stdout)


def pausas(arq):
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", arq, "-af", "silencedetect=noise=-40dB:d=0.18", "-f", "null", "-"],
                       capture_output=True, text=True, check=True).stderr
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return [(a + b) / 2 for a, b in zip(ini, fim)]


def partir(a):
    total, meios = duracao(a.narracao), pausas(a.narracao)
    cortes = [0.0]
    while total - cortes[-1] > a.max:
        limite = cortes[-1] + a.max
        cabem = [m for m in meios if cortes[-1] + 1 < m <= limite]
        if not cabem:
            sys.exit(f"Sem pausa entre {cortes[-1]:.1f} e {limite:.1f} s. Grave com uma pausa ali ou aumente --max.")
        cortes.append(cabem[-1])
    cortes.append(total)
    os.makedirs(a.pasta, exist_ok=True)
    if os.path.exists(os.path.join(a.pasta, "falas.json")):
        sys.exit(f"Já existe falas.json em {a.pasta}. Use outra pasta.")
    falas = []
    for i, (x, y) in enumerate(zip(cortes, cortes[1:]), 1):
        inteiro = math.ceil(y - x - 0.01)
        nome = f"a{i:02d}.wav"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", a.narracao, "-af",
                        f"atrim={x}:{y},asetpts=PTS-STARTPTS,apad", "-t", str(inteiro), "-ar", "44100", os.path.join(a.pasta, nome)], check=True)
        falas.append({"audio": nome, "video": f"v{i:02d}.mp4", "voz": round(y - x, 3), "enviar": inteiro})
        print(f"{nome}: fala de {y - x:.2f} s, arquivo de {inteiro} s")
    with open(os.path.join(a.pasta, "falas.json"), "w", encoding="utf-8") as f:
        json.dump(falas, f, indent=1)


def juntar(a):
    if os.path.exists(a.saida):
        sys.exit(f"Já existe: {a.saida}. Dê outro número de versão.")
    with open(os.path.join(a.pasta, "falas.json"), encoding="utf-8") as f:
        falas = json.load(f)
    faltam = [x["video"] for x in falas if not os.path.isfile(os.path.join(a.pasta, x["video"]))]
    if faltam:
        sys.exit("Faltam os vídeos: " + ", ".join(faltam))
    larg, alt = a.formato.split("x")
    with tempfile.TemporaryDirectory() as tmp:
        for i, x in enumerate(falas):
            video = os.path.join(a.pasta, x["video"])
            d = min(fim_da_voz(os.path.join(a.pasta, x["audio"])) + FOLGA, x["enviar"])
            if duracao(video) < d - 0.1:
                print(f"aviso: {x['video']} é mais curto que a fala; o último quadro fica parado")
            vf = (f"scale={larg}:{alt}:force_original_aspect_ratio=increase,crop={larg}:{alt},fps=30,"
                  "tpad=stop_mode=clone:stop_duration=30")
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", video, "-i", os.path.join(a.pasta, x["audio"]), "-map", "0:v", "-map", "1:a",
                            "-vf", vf, "-t", f"{d:.3f}", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le",
                            "-ar", "44100", "-ac", "2", os.path.join(tmp, f"{i:03d}.mov")], check=True)
        with open(os.path.join(tmp, "lista.txt"), "w") as f:
            f.write("".join(f"file '{i:03d}.mov'\n" for i in range(len(falas))))
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "lista.txt"),
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.saida], check=True)
    print(f"gravado {a.saida}: {duracao(a.saida):.1f} s, {len(falas)} trechos")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("partir")
    x.add_argument("narracao")
    x.add_argument("pasta")
    x.add_argument("--max", type=float, default=15)
    x = s.add_parser("juntar")
    x.add_argument("pasta")
    x.add_argument("saida")
    x.add_argument("--formato", default="1080x1920")
    a = p.parse_args()
    partir(a) if a.cmd == "partir" else juntar(a)


if __name__ == "__main__":
    main()
