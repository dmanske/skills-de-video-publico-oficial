#!/usr/bin/env python3
"""Lista as legendas mais compridas e o segundo em que cada uma está na tela, para fotografar o pior caso.

Uso: python3 frases-longas.py <legenda.srt ou legendas.html> [quantas=6]
O .html é o formato do HyperFrames com <div class="lg clip" data-start data-duration> e <span class="lp">palavra</span>.
"""
import re
import sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
with open(sys.argv[1], encoding="utf-8-sig") as f:
    texto_todo = f.read().replace("\r\n", "\n")
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
linhas = []
if sys.argv[1].lower().endswith(".srt"):
    def seg(t):
        h, m, s = t.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    for m in re.finditer(r"([\d:,.]+) --> ([\d:,.]+)[^\n]*\n(.*?)(?:\n\s*\n|\Z)", texto_todo, re.S):
        texto = " ".join(m.group(3).split())
        linhas.append((len(texto), round((seg(m.group(1)) + seg(m.group(2))) / 2, 2), texto))
else:
    for m in re.finditer(r'<div class="lg clip"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)".*?</div></div>', texto_todo, re.S):
        texto = " ".join(re.findall(r'class="lp"[^>]*>([^<]*)<', m.group(0)))
        linhas.append((len(texto), round(float(m.group(1)) + float(m.group(2)) / 2, 2), texto))
if not linhas:
    sys.exit("Não achei legenda nesse arquivo.")
maiores = sorted(linhas, reverse=True)[:n]
for tam, t, texto in maiores:
    print(f"{t:>7} s  {tam:>3} letras  {texto}")
print("segundos: " + ",".join(str(t) for _, t, _ in maiores))
