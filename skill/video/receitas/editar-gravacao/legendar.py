#!/usr/bin/env python3
"""Faz a legenda a partir das palavras transcritas e põe no vídeo.

  python3 legendar.py srt     <palavras.json> <legenda.srt> [--letras 70]
  python3 legendar.py queimar <video> <legenda.srt> <novo.mp4> [--altura 72]

"srt" junta as palavras, uma frase por legenda; só parte a frase que passa de --letras. Corrija o texto no .srt antes de queimar (nomes próprios, pontuação).
"queimar" desenha cada legenda no Chrome e põe por cima do vídeo; funciona em ffmpeg sem libass.
--altura é a posição do pé da legenda, em % da tela, contando de cima.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.realpath(__file__))


def marca(s):
    ms = round(s * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def segundos(t):
    h, m, s = t.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def texto_de(grupo):
    return " ".join(x["t"] for x in grupo)


def partir(frase, letras):
    """frase comprida: corta na vírgula mais perto do meio; sem vírgula, no meio"""
    if len(frase) < 2 or len(texto_de(frase)) <= letras:
        return [frase]
    meio = len(texto_de(frase)) / 2
    pontos = [i for i in range(1, len(frase)) if frase[i - 1]["t"].endswith((",", ";", ":"))
              and 0.25 < len(texto_de(frase[:i])) / (2 * meio) < 0.75]
    i = min(pontos or range(1, len(frase)), key=lambda i: abs(len(texto_de(frase[:i])) - meio))
    return partir(frase[:i], letras) + partir(frase[i:], letras)


def agrupar(palavras, letras):
    frases, atual = [], []
    for p in palavras:
        if atual and (p["s"] - atual[-1]["e"] > 0.6 or atual[-1]["t"].endswith((".", "?", "!"))):
            frases.append(atual)
            atual = []
        atual.append(p)
    return [g for f in frases + ([atual] if atual else []) for g in partir(f, letras)]


def ler_srt(arq):
    with open(arq, encoding="utf-8-sig") as f:
        blocos = re.split(r"\n\s*\n", f.read().replace("\r\n", "\n").strip())
    saida = []
    for b in blocos:
        linhas = b.split("\n")
        i = next((i for i, l in enumerate(linhas) if "-->" in l), None)
        if i is None:
            continue
        ini, fim = (segundos(x.strip()) for x in linhas[i].split("-->"))
        saida.append({"s": ini, "e": fim, "texto": "\n".join(linhas[i + 1:]).strip()})
    return saida


def srt(a):
    with open(a.palavras, encoding="utf-8") as f:
        grupos = agrupar(json.load(f), a.letras)
    if not grupos:
        sys.exit("Sem palavras: confira a transcrição.")
    with open(a.saida, "x", encoding="utf-8") as f:
        for i, g in enumerate(grupos):
            fim = g[-1]["e"] + 0.15
            if i + 1 < len(grupos):
                fim = min(fim, grupos[i + 1][0]["s"])
            texto = texto_de(g)
            if i == 0 or texto_de(grupos[i - 1]).endswith((".", "?", "!")):
                texto = texto[:1].upper() + texto[1:]
            f.write(f"{i + 1}\n{marca(g[0]['s'])} --> {marca(fim)}\n{texto}\n\n")
    print(f"{len(grupos)} legendas em {a.saida}")


def queimar(a):
    if os.path.exists(a.saida):
        sys.exit(f"Já existe: {a.saida}. Dê outro número de versão.")
    legendas = ler_srt(a.legenda)
    if not legendas:
        sys.exit("A legenda está vazia.")
    with tempfile.TemporaryDirectory() as tmp:
        quadro = os.path.join(tmp, "quadro.png")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", a.video, "-frames:v", "1", quadro], check=True)
        tam = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", quadro],
                             capture_output=True, text=True, check=True).stdout.strip().split(",")
        pedido = os.path.join(tmp, "pedido.json")
        with open(pedido, "w", encoding="utf-8") as f:
            json.dump({"largura": int(tam[0]), "altura": int(tam[1]), "pe": a.altura, "textos": [l["texto"] for l in legendas]}, f)
        subprocess.run(["node", os.path.join(AQUI, "desenhar-legendas.mjs"), pedido, tmp], check=True)
        lista, pos = [], 0.0
        for i, l in enumerate(legendas):
            ini, fim = max(l["s"], pos), l["e"]
            if fim <= ini:
                continue
            if ini - pos > 0.001:
                lista.append(("vazio.png", ini - pos))
            lista.append((f"{i}.png", fim - ini))
            pos = fim
        lista.append(("vazio.png", 0.1))
        with open(os.path.join(tmp, "lista.txt"), "w") as f:
            f.write("".join(f"file '{n}'\nduration {d:.3f}\n" for n, d in lista) + "file 'vazio.png'\n")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-n", "-i", a.video, "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "lista.txt"),
                        "-filter_complex", "[1:v]fps=30,format=rgba[l];[0:v][l]overlay=eof_action=pass,format=yuv420p[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", a.saida], check=True)
    print(f"gravado {a.saida} com {len(legendas)} legendas")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("srt")
    x.add_argument("palavras")
    x.add_argument("saida")
    x.add_argument("--letras", type=int, default=70)
    x = s.add_parser("queimar")
    x.add_argument("video")
    x.add_argument("legenda")
    x.add_argument("saida")
    x.add_argument("--altura", type=float, default=72)
    a = p.parse_args()
    if a.cmd == "srt" and os.path.exists(a.saida):
        sys.exit(f"Já existe: {a.saida}. Dê outro nome.")
    srt(a) if a.cmd == "srt" else queimar(a)


if __name__ == "__main__":
    main()
