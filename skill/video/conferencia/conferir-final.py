#!/usr/bin/env python3
"""Confere o vídeo pronto: duração, tamanho, volume, pico, quadros pretos, imagem parada e trechos mudos.

Uso: python3 conferir-final.py <video.mp4> [outro.mp4 ...]
Sai com erro se houver aviso. Aviso não é sempre defeito (um final parado pode ser de propósito): explique à pessoa.
"""
import json
import re
import subprocess
import sys


def filtrar(video, *args):
    return subprocess.run(["ffmpeg", "-nostdin", "-nostats", "-i", video, *args, "-f", "null", "-"],
                          capture_output=True, text=True, check=True).stderr


def conferir(video):
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
                                      "-of", "json", video], capture_output=True, text=True, check=True).stdout)
    fluxos = {s["codec_type"]: s for s in info["streams"]}
    v = fluxos["video"]
    print(f"{video}: {float(info['format']['duration']):.1f} s, {v['width']}x{v['height']}, {v['r_frame_rate']} quadros/s")
    avisos = []
    imagem = filtrar(video, "-an", "-vf", "blackdetect=d=0.03:pix_th=0.08,freezedetect=n=-60dB:d=3")
    avisos += [f"quadro preto em {float(x):.2f} s" for x in re.findall(r"black_start:([\d.]+)", imagem)]
    avisos += [f"imagem parada por 3 s ou mais a partir de {float(x):.2f} s" for x in re.findall(r"freeze_start: ([\d.]+)", imagem)]
    if "audio" not in fluxos:
        avisos.append("o vídeo não tem som")
    else:
        som = filtrar(video, "-vn", "-af", "silencedetect=noise=-50dB:d=1.5,ebur128=peak=true")
        resumo = som.split("Summary:")[-1]
        lufs = re.search(r"I:\s*(-?[\d.]+) LUFS", resumo)
        pico = re.search(r"Peak:\s*(-?[\d.]+|-inf) dBFS", resumo)
        if lufs and pico:
            i, tp = float(lufs.group(1)), float(pico.group(1))
            print(f"  volume {i:.1f} LUFS, pico {tp:.1f} dB")
            if abs(i + 14) > 1.5:
                avisos.append(f"volume em {i:.1f} LUFS (meta: perto de -14)")
            if tp > -1:
                avisos.append(f"pico em {tp:.1f} dB (meta: abaixo de -1)")
        avisos += [f"som mudo por 1,5 s ou mais a partir de {float(x):.2f} s" for x in re.findall(r"silence_start: (-?[\d.]+)", som)]
    for a in avisos:
        print("  AVISO", a)
    if not avisos:
        print("  sem aviso")
    return not avisos


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(0 if all([conferir(v) for v in sys.argv[1:]]) else 1)
