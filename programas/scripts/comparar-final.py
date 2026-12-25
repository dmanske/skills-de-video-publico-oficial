#!/usr/bin/env python3
"""Folha de comparação de cada plano: original, ensaio em 3D e final, lado a lado, no começo, no meio e no fim.

Uso:  python3 comparar-final.py "<comparacao.json>" "<pasta de saída>"
A lista:  {"pasta": "<pasta do vídeo>", "planos": [{"nome": "05 - Rosto no sol", "colunas": [
             {"titulo": "Original", "video": "2 - Referências/x.mp4", "de": 181.1, "ate": 190.4, "corte": "crop=1280:536:0:92"},
             {"titulo": "3D", ...}, {"titulo": "Final", ...}]}]}
Coluna sem "video" sai escura. "titulo" no alto da lista e "texto" em cada plano (o que acontece) são opcionais.
Faz uma imagem por plano, sem gravar por cima, e a página "Comparação completa.html", com o vídeo inteiro de cima a baixo.
"""
import html, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote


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
    completa(m, saida, L, A)
    print(f"{len(m['planos']) - len(erros)} de {len(m['planos'])} planos em {saida}")
    for x in erros: print("ERRO", x)


ESTILO = """*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#0f2f33;color:#f6ecd4;font:17px/1.45 Avenir Next,Avenir,Segoe UI,sans-serif;overflow-wrap:anywhere}main{max-width:1800px;margin:auto;padding:22px clamp(16px,4vw,56px) 60px}a{color:inherit;text-decoration:none}
h1,h2,.t b{font-family:Didot,"Bodoni 72",Georgia,serif;font-weight:400;line-height:1.1;margin:0}header{display:flex;flex-wrap:wrap;gap:4px 28px;align-items:baseline;margin-bottom:16px}h1{font-size:clamp(2.1rem,4vw,3.2rem)}header p{margin:0;color:#b9c6bd}
.faixa{display:block;width:100%;aspect-ratio:var(--w)/var(--a);object-fit:cover;border-radius:3px}
.todas{display:grid;grid-template-columns:repeat(var(--col),minmax(0,1fr));gap:12px 14px}.todas a{display:block;font-size:.86rem;line-height:1.25}.todas b{color:#e9c37a;font-weight:600}.todas .faixa{margin-bottom:4px}.todas a:hover .faixa{outline:2px solid #e9c37a}
.cena{margin-top:34px;border-top:1px solid #45615f;padding-top:20px;scroll-margin-top:0}.t{display:flex;flex-wrap:wrap;gap:2px 14px;align-items:baseline}.t b{font-size:1.9rem;color:#e9c37a}h2{font-size:clamp(1.4rem,2.4vw,2rem)}.t span{font-variant-numeric:tabular-nums;color:#b9c6bd;white-space:nowrap}.cena p{margin:.5em 0 0;max-width:62ch}em{display:block;font-style:normal;color:#b9c6bd;margin-top:.4em}.volta{display:inline-block;color:#e9c37a;margin-top:.7em}
.folha{all:unset;display:grid;gap:6px;cursor:zoom-in;width:100%;margin-top:14px}.folha small{display:none;font-size:.85rem;color:#b9c6bd}.cab{display:grid;gap:6px;grid-template-columns:repeat(var(--k),1fr);font-weight:600;color:#e9c37a}.folha .outra{display:none}.folha:focus-visible,a:focus-visible{outline:3px solid #e9c37a;outline-offset:3px}
@media(min-width:900px){.deitado .cena{display:grid;grid-template-columns:minmax(0,1fr) min(78%,calc((100svh - 96px)*var(--r)));gap:32px}.deitado .folha{margin:0}.em-pe .folha{grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;max-width:calc((100svh - 230px)*3*var(--w)/var(--a) + 36px)}.em-pe .folha small{display:block}.em-pe .folha .cab{display:grid!important}
.cena .folha.grande{grid-column:1/-1;grid-template-columns:minmax(0,1fr);max-width:none;cursor:zoom-out}}
@media(max-width:899px){.todas{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}@media print{.cena{break-inside:avoid}}"""


def completa(m, saida, L, A):
    """Página com o vídeo inteiro: no alto, todas as cenas; embaixo, cada folha do tamanho da tela. A folha é cortada em três faixas pela página."""
    e = lambda s: html.escape(str(s), quote=True); relogio = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    k = max(len(p["colunas"]) for p in m["planos"]); W = k * L + 6 * (k - 1); titulo = m.get("titulo", Path(m["pasta"]).name)
    todas = cenas = ""
    for p in m["planos"]:
        n, _, nome = p["nome"].partition(" - "); nome = nome or p["nome"]; f = next(c for c in p["colunas"] if c["titulo"] == "Final")
        faixa = lambda onde, alt: f'<img class="faixa" loading="lazy" src="{quote(p["nome"])}.jpg" style="object-position:50% {onde}%" alt="{alt}">'
        cab = '<div class="cab">' + "".join(f"<span>{e(c['titulo'])}</span>" for c in p["colunas"]) + "</div>"
        aviso = "" if all(c.get("video") for c in p["colunas"]) else "<em>O quadro escuro é o que não existe no original: foi criado para este vídeo.</em>"
        todas += f'<a href="#c{e(n)}">{faixa(50, "")}<b>{e(n)}</b> {e(nome)}</a>'
        cenas += (f'<section class="cena" id="c{e(n)}"><div><div class="t"><b>{e(n)}</b><h2>{e(nome)}</h2><span>{relogio(f["de"])} a {relogio(f["ate"])}</span></div>'
                  + (f'<p>{e(p["texto"])}</p>' if p.get("texto") else "") + aviso + '<a class="volta" href="#todas">↑ Todas as cenas</a></div><button class="folha" aria-label="Aumentar ou diminuir a cena">'
                  + "".join(f'<div><small>{q}</small>{cab if i == 0 else cab.replace(chr(34) + "cab", chr(34) + "cab outra")}{faixa(i * 50, e(nome) + ", " + q.lower())}</div>' for i, q in enumerate(("Começo", "Meio", "Fim"))) + "</button></section>")
    colunas = " | ".join(e(c["titulo"]) for c in max(m["planos"], key=lambda p: len(p["colunas"]))["colunas"])
    (saida / "Comparação completa.html").write_text(
        f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(titulo)}: do ensaio ao final</title><style>{ESTILO}</style>'
        f'<body class="{"deitado" if L > A else "em-pe"}" style="--w:{W};--a:{A};--k:{k};--r:{W / (3 * A + 12):.4f};--col:{7 if W / A < 1.3 else 5}"><main><header id="todas"><h1>{e(titulo)}</h1><p>{len(m["planos"])} cenas. Em cada uma: {colunas}. Toque numa cena para ir até ela.</p></header>'
        f'<div class="todas">{todas}</div>{cenas}</main><script>document.querySelectorAll(".folha").forEach(f=>f.onclick=()=>f.classList.toggle("grande"))</script></body></html>', encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    principal(*sys.argv[1:])
