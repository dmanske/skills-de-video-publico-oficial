#!/usr/bin/env python3
"""Lista as frases mais compridas da legenda e o segundo em que cada uma está na tela.

Uso: python3 frases-longas.py compositions/legendas.html [quantas=6]
Serve para fotografar a legenda nos piores casos (snapshot --at <segundos>) e ver se ela encosta
no mascote, no cartão ou no rosto. Funciona com a legenda do HyperFrames no formato da skill
(<div class="lg clip" data-start data-duration> com <span class="lp">palavra</span>).
"""
import re
import sys

html = open(sys.argv[1]).read()
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
linhas = []
for m in re.finditer(r'<div class="lg clip"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)".*?</div></div>', html, re.S):
    texto = ' '.join(re.findall(r'class="lp"[^>]*>([^<]*)<', m.group(0)))
    meio = float(m.group(1)) + float(m.group(2)) / 2
    linhas.append((len(texto), round(meio, 2), texto))
for tam, t, texto in sorted(linhas, reverse=True)[:n]:
    print(f'{t:>7} s  {tam:>3} letras  {texto}')
print('--at ' + ','.join(str(t) for _, t, _ in sorted(linhas, reverse=True)[:n]))
