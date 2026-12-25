#!/usr/bin/env python3
"""Monta o vídeo a partir de uma lista só de cortes. Mudou um corte, muda uma linha.

Uso:  python3 montar.py "<pasta do vídeo>" "<V01 - nome.mp4>"
A lista fica em "<pasta do vídeo>/6 - Versões/Montagem/montagem.json" (molde: skill/video/modelos/montagem.json).
A saída vai para "6 - Versões/Filme inteiro/". Nunca grava por cima.
"""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def duracao(arq):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)], capture_output=True, text=True)
    return float(r.stdout or 0)


def conferir(pasta, m):
    erros = []
    for i, c in enumerate(m["cenas"], 1):
        arq = pasta / c["video"]
        if not arq.exists():
            erros.append(f"cena {i}: não achei {c['video']}")
        elif not 0 <= c["de"] < c["ate"] <= duracao(arq) + 0.05:
            erros.append(f"cena {i}: pede de {c['de']} a {c['ate']} s e o vídeo tem {duracao(arq):.2f} s")
        if not 0.92 <= c.get("velocidade", 1) <= 1.06 and not c.get("sem_boca"):
            erros.append(f"cena {i}: velocidade {c['velocidade']} aparece em quem fala (use de 0.92 a 1.06, ou \"sem_boca\": true)")
    if m.get("som") and not (pasta / m["som"]).exists():
        erros.append(f"não achei o som {m['som']}")
    return erros


def principal(pasta, nome):
    pasta = Path(pasta).expanduser()
    m = json.loads((pasta / "6 - Versões/Montagem/montagem.json").read_text(encoding="utf-8"))
    saida = pasta / "6 - Versões/Filme inteiro" / nome
    if saida.exists():
        sys.exit(f"já existe: {saida.name}. Use o próximo número.")
    erros = conferir(pasta, m)
    if erros:
        sys.exit("A lista de cortes tem problema:\n" + "\n".join("  - " + e for e in erros))
    l, a, fps = m.get("largura", 1920), m.get("altura", 1080), m.get("fps", 24)
    saida.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        def cena(ic):
            i, c = ic
            v, n = c.get("velocidade", 1), round((c["ate"] - c["de"]) / c.get("velocidade", 1) * fps)
            parte = Path(tmp) / f"{i:03d}.mkv"
            filtro = f"setpts=(PTS-STARTPTS)/{v},scale={l}:{a}:force_original_aspect_ratio=increase:flags=lanczos,crop={l}:{a},fps={fps},setsar=1,format=yuv420p"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(c["de"]), "-i", str(pasta / c["video"]), "-an", "-vf", filtro, "-frames:v", str(n), "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", str(parte)], check=True)
            return parte, n
        with ThreadPoolExecutor(4) as ex:
            partes = list(ex.map(cena, enumerate(m["cenas"])))
        total = sum(n for _, n in partes) / fps
        lista = Path(tmp) / "lista.txt"
        lista.write_text("".join(f"file '{p}'\n" for p, _ in partes), encoding="utf-8")
        som = ["-i", str(pasta / m["som"]), "-map", "0:v", "-map", "1:a", "-af", f"apad,atrim=0:{total},afade=t=out:st={max(0, total - 1)}:d=1,loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "256k", "-ar", "48000"] if m.get("som") else []
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-f", "concat", "-safe", "0", "-i", str(lista), *som, "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-t", str(total), "-movflags", "+faststart", str(saida)], check=True)
    print(f"pronto: {saida} ({total:.2f} s, {len(partes)} cenas)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    principal(*sys.argv[1:])
