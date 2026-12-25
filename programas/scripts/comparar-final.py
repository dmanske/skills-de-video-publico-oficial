#!/usr/bin/env python3
"""Folha de comparação de cada plano: original, ensaio em 3D e final, lado a lado, no começo, no meio e no fim.

Uso:  python3 comparar-final.py "<comparacao.json>" "<pasta de saída>"
A lista:  {"pasta": "<pasta do vídeo>", "planos": [{"nome": "05 - Rosto no sol", "colunas": [
             {"titulo": "Original", "video": "2 - Referências/x.mp4", "de": 181.1, "ate": 190.4, "corte": "crop=1280:536:0:92"},
             {"titulo": "3D", ...}, {"titulo": "Final", ...}]}]}
Coluna sem "video" sai com o aviso no lugar da imagem. Faz uma imagem por plano; não grava por cima.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def tamanho(arq, corte):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x", str(arq)], capture_output=True, text=True).stdout.strip().split("x")
    return int(r[0]), int(r[1])


def principal(lista, saida):
    m = json.loads(Path(lista).read_text(encoding="utf-8")); base = Path(m["pasta"]).expanduser(); saida = Path(saida).expanduser(); saida.mkdir(parents=True, exist_ok=True)
    final = next(c for p in m["planos"] for c in p["colunas"] if c["titulo"] == "Final")
    l, a = tamanho(base / final["video"], None); L = 640 if l > a else 360; A = round(L * a / l / 2) * 2

    def plano(p):
        alvo = saida / f"{p['nome']}.jpg"
        if alvo.exists():
            return None
        entradas, filtros, celas, n = [], [], [], 0
        for f in (0.08, 0.5, 0.92):
            for c in p["colunas"]:
                if c.get("video"):
                    t = c["de"] + (c["ate"] - c["de"]) * f
                    entradas += ["-ss", f"{t:.3f}", "-i", str(base / c["video"])]
                    corte = c["corte"] + "," if c.get("corte") else ""
                    filtros.append(f"[{n}:v]trim=end_frame=1,{corte}scale={L}:{A}:force_original_aspect_ratio=decrease,pad={L}:{A}:(ow-iw)/2:(oh-ih)/2:color=0x10181b,setsar=1,format=yuv420p[c{n}]")
                else:
                    entradas += ["-f", "lavfi", "-i", f"color=0x10181b:s={L}x{A}:d=1"]
                    filtros.append(f"[{n}:v]trim=end_frame=1,format=yuv420p,setsar=1[c{n}]")
                celas.append(f"[c{n}]"); n += 1
        k = len(p["colunas"])
        pos = "|".join(f"{(i % k) * (L + 6)}_{(i // k) * (A + 6)}" for i in range(n))
        filtros.append("".join(celas) + f"xstack=inputs={n}:layout={pos}:fill=0xe9c37a[s]")
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", *entradas, "-filter_complex", ";".join(filtros), "-map", "[s]", "-frames:v", "1", "-q:v", "3", str(alvo)], capture_output=True, text=True)
        return None if r.returncode == 0 else f"{p['nome']}: {r.stderr[-200:]}"

    with ThreadPoolExecutor(5) as ex:
        erros = [x for x in ex.map(plano, m["planos"]) if x]
    print(f"{len(m['planos']) - len(erros)} de {len(m['planos'])} planos em {saida}")
    for x in erros: print("ERRO", x)


if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    principal(*sys.argv[1:])
