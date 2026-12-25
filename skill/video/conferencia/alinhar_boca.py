#!/usr/bin/env python3
"""Acerta a boca de um vídeo de pessoa falando à voz limpa, palavra por palavra. Grava um vídeo novo.

Uso: python3 alinhar_boca.py <video gerado> <voz limpa> <novo.mp4> [--lingua pt]

O gerador costuma desenhar a boca com o som dele, que é a sua voz esticada. O programa transcreve os dois sons, casa as
palavras e estica ou encolhe cada pedaço do vídeo para caber no tempo da voz limpa, que vai junto no arquivo novo.
Depois, olhe o resultado: ele acerta o tempo, não o desenho da boca.
"""
import argparse
import difflib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), ".."))
from transcrever import transcrever  # noqa: E402


def limpa(s):
    return re.sub(r"[^\w]", "", s).lower()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("video")
    p.add_argument("voz")
    p.add_argument("saida")
    p.add_argument("--lingua", default="pt")
    a = p.parse_args()
    if os.path.exists(a.saida):
        sys.exit(f"Já existe: {a.saida}. Dê outro número de versão.")
    do_video, da_voz = transcrever(a.video, a.lingua), transcrever(a.voz, a.lingua)
    sm = difflib.SequenceMatcher(a=[limpa(w["t"]) for w in do_video], b=[limpa(w["t"]) for w in da_voz], autojunk=False)
    pares = [(do_video[b.a + i], da_voz[b.b + i]) for b in sm.get_matching_blocks() for i in range(b.size)]
    if len(pares) < max(2, len(da_voz) // 2):
        sys.exit(f"Só casei {len(pares)} de {len(da_voz)} palavras: o som do vídeo não bate com a voz. Gere o trecho de novo.")
    ancoras = [(max(0.0, pares[0][0]["s"] - pares[0][1]["s"]), 0.0)]
    def serve(h, k):
        # o tempo de uma palavra erra por décimos: só vale a âncora que não pede mudança brusca de velocidade
        dh, dk = h - ancoras[-1][0], k - ancoras[-1][1]
        return dh >= 0.4 and dk >= 0.4 and 0.75 <= dk / dh <= 1.35

    for h, k in pares:
        if serve(h["s"], k["s"]):
            ancoras.append((h["s"], k["s"]))
    fim = (pares[-1][0]["e"] + 0.15, pares[-1][1]["e"] + 0.15)
    if serve(*fim):
        ancoras.append(fim)
    if len(ancoras) < 2:
        sys.exit("A diferença é grande demais para acertar sem deformar o movimento. Gere o trecho de novo.")
    total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.voz],
                                 capture_output=True, text=True, check=True).stdout)
    if total - ancoras[-1][1] > 0.05:  # o que sobra depois da última âncora segue na velocidade original
        ancoras.append((ancoras[-1][0] + total - ancoras[-1][1], total))
    partes, taxas = [], []
    for i, ((h0, k0), (h1, k1)) in enumerate(zip(ancoras, ancoras[1:])):
        f = (k1 - k0) / (h1 - h0)
        taxas.append(f)
        partes.append(f"[0:v]trim=start={h0:.3f}:end={h1:.3f},setpts=(PTS-STARTPTS)*{f:.4f}[p{i}]")
    filtro = ";".join(partes) + ";" + "".join(f"[p{i}]" for i in range(len(partes))) + f"concat=n={len(partes)}:v=1:a=0,fps=30[v]"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", a.video, "-i", a.voz, "-filter_complex", filtro, "-map", "[v]", "-map", "1:a",
                    "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", a.saida], check=True)
    print(f"{len(pares)} palavras casadas, esticado entre {min(taxas):.2f} e {max(taxas):.2f} vezes, gravado {a.saida}")
    if min(taxas) < 0.75 or max(taxas) > 1.35:
        print("aviso: algum pedaço mudou muito de velocidade; olhe se o movimento ficou estranho")


if __name__ == "__main__":
    main()
