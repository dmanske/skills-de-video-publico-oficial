#!/usr/bin/env python3
"""Página de cada vídeo e a página geral, montadas a partir das pastas.

Uso:  python3 pagina-do-video.py --projetos "<pasta geral>"   acha todos os vídeos, atualiza cada página e refaz o "Ver meus vídeos.html",
            separado por tipo. Pasta guardada por marca (Padaria/Vídeos/..., Padaria/Carrosséis/...) ganha o "Ver meus projetos.html",
            de pagina_geral.py. Serve em qualquer lugar: a pasta do computador, um HD externo, uma nuvem.
      python3 pagina-do-video.py "<pasta do vídeo>"           só a página de um
      python3 pagina-do-video.py --nomes "<pasta>" [--arrumar]   acha nome com acento gravado do jeito que o HD exFAT não abre
Rodar ao fim de cada etapa. Só lê as pastas; escreve em pagina-do-video/, no atalho "Abrir a página do vídeo.html" e na página geral.
Ajustes em "1 - Roteiro e documentos/video.json" (molde em modelos/video.json). Precisa do ffmpeg.
"""
import hashlib, html, json, os, re, shutil, subprocess, sys, unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

ETAPAS = ["Roteiro", "Juntar referências", "Criar o que falta", "Ensaio em 3D", "Ficha de plano", "Primeiro quadro", "Vídeo", "Som", "Montagem"]
IMG, VID = {".jpg", ".jpeg", ".png", ".webp", ".heic"}, {".mp4", ".mov", ".m4v"}
FF = next((p for p in ("/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg", "/usr/local/opt/ffmpeg-full/bin/ffmpeg", shutil.which("ffmpeg") or "") if p and Path(p).exists()), None)
e = lambda s: html.escape(str(s), quote=True)
ordem = lambda p: [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", str(p))]
REPO = "github.com/dmanske/video-oficial-publica"
ATALHO = "Abrir a página do vídeo.html"
AQUI = Path(__file__).resolve().parent


def arquivos(pasta, tipos, fundo=True):
    if not pasta.is_dir():
        return []
    lista = pasta.rglob("*") if fundo else pasta.glob("*")
    return sorted((p for p in lista if p.suffix.lower() in tipos and p.is_file() and not p.name.startswith(".")), key=ordem)


def md(texto):
    """Markdown simples (título, lista, tabela, código, negrito) para HTML."""
    saida, linhas, i = [], texto.split("\n"), 0
    def linha(s):
        s = e(re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s))
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
        return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    if linhas and linhas[0].strip() == "---" and "---" in [x.strip() for x in linhas[1:]]:
        linhas = linhas[[x.strip() for x in linhas[1:]].index("---") + 2:]
    while i < len(linhas):
        s = linhas[i]
        if s.lstrip().startswith("```"):
            j = i + 1
            while j < len(linhas) and not linhas[j].lstrip().startswith("```"):
                j += 1
            saida.append("<pre>" + e("\n".join(linhas[i + 1:j])) + "</pre>"); i = j + 1; continue
        if s.startswith("|"):
            j = i
            while j < len(linhas) and linhas[j].startswith("|"):
                j += 1
            cel = [[c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", x.strip().strip("|"))] for x in linhas[i:j]]
            corpo = [c for c in cel[1:] if not all(re.fullmatch(r":?-+:?", x) for x in c)]
            saida.append("<div class=rola><table><tr>" + "".join(f"<th>{linha(c)}</th>" for c in cel[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{linha(c)}</td>" for c in r) + "</tr>" for r in corpo) + "</table></div>")
            i = j; continue
        t = re.match(r"(#+)\s+(.*)", s)
        l = re.match(r"\s*(?:[-*]|\d+\.)\s+(.*)", s)
        if t: saida.append(f"<h4>{linha(t[2])}</h4>")
        elif l: saida.append(f"<p class=item>{linha(l[1])}</p>")
        elif s.strip(): saida.append(f"<p>{linha(s.lstrip('> '))}</p>")
        i += 1
    return "\n".join(saida)


class Pagina:
    def __init__(self, filme):
        self.filme = Path(filme).expanduser().resolve()
        self.b = self.filme
        self.doc = self.b / "1 - Roteiro e documentos"
        if not self.doc.is_dir():
            sys.exit(f"não achei a pasta 1 - Roteiro e documentos em {self.filme}")
        self.saida = self.doc / "pagina-do-video"
        (self.saida / "mini").mkdir(parents=True, exist_ok=True)
        cfg = self.doc / "video.json"
        self.cfg = json.loads(cfg.read_text(encoding="utf-8")) if cfg.exists() else {}
        if not cfg.exists():  # projeto sem ficha: não inventar a etapa
            tem = any(self.filme.glob("*Final*.mp4"))
            self.cfg = {"etapa": 10 if tem else 0, "situacao": "Pronto" if tem else "Sem final aprovado"}
        self.fila, self.usadas, self.n = [], set(), 0
        self.legendas = {}

    def rel(self, p):
        return quote(os.path.relpath(p, self.saida))

    def mini(self, p):
        """Nome da miniatura; a chave muda quando o arquivo muda, e só o que mudou é refeito."""
        s = p.stat()
        nome = hashlib.sha1(f"{p.name}{s.st_size}{int(s.st_mtime)}".encode()).hexdigest()[:16] + ".jpg"
        if nome not in self.usadas:
            self.usadas.add(nome)
            if not (self.saida / "mini" / nome).exists():
                self.fila.append((p, self.saida / "mini" / nome))
        return "mini/" + nome

    def fazer_minis(self):
        def uma(par):
            p, d = par
            if p.suffix.lower() in VID:
                if FF:
                    dur = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
                    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", dur)
                    t = (int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])) * 0.4 if m else 0
                    subprocess.run([FF, "-v", "error", "-y", "-ss", str(t), "-i", str(p), "-frames:v", "1", "-vf", "scale='min(640,iw)':-2", "-q:v", "5", str(d)], capture_output=True)
            else:
                if shutil.which("sips"):
                    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "60", "-Z", "640", str(p), "--out", str(d)], capture_output=True)
                elif FF:
                    subprocess.run([FF, "-v", "error", "-y", "-i", str(p), "-frames:v", "1", "-vf", "scale='min(640,iw)':-2", "-q:v", "5", str(d)], capture_output=True)
            return None if d.exists() else p.name
        with ThreadPoolExecutor(6) as ex:
            falhas = [x for x in ex.map(uma, self.fila) if x]
        for velha in (self.saida / "mini").glob("*.jpg"):
            if velha.name not in self.usadas:
                velha.unlink()
        return falhas

    def cartao(self, p):
        nome = re.sub(r"[_]+", " ", p.stem)
        texto = self.legendas.get(p.name, "")
        tipo = "video" if p.suffix.lower() in VID else "foto"
        self.n += 1
        return (f'<button class="c {tipo}" data-cheio="{self.rel(p)}" data-busca="{e((nome + " " + texto).lower())}"><img loading="lazy" src="{self.mini(p)}" alt="">'
                f'<b>{e(nome)}</b>' + (f"<span>{e(texto)}</span>" if texto else "") + "</button>")

    def grade(self, lista):
        return '<div class="grade">' + "".join(map(self.cartao, lista)) + "</div>" if lista else ""

    def ler_catalogos(self, pastas):
        for pasta in pastas:
            for cat in pasta.rglob("Cat*logo*.md"):
                for l in cat.read_text(encoding="utf-8").split("\n"):
                    cel = [c.strip().replace("**", "") for c in l.strip().strip("|").split("|")]
                    if l.startswith("|") and len(cel) >= 3 and Path(cel[0]).suffix.lower() in IMG | VID:
                        self.legendas[cel[0]] = ". ".join(x for x in (cel[-1],) if x and x != "-")

    def referencias(self):
        pastas = [(self.doc / x).resolve() for x in self.cfg.get("referencias", [])] or [self.b / "2 - Referências"]
        self.ler_catalogos([p for p in pastas if p.is_dir()])
        out = []
        for raiz in pastas:
            todos = [p for p in arquivos(raiz, IMG | VID) if p.relative_to(raiz).parts[0] != "Pedidos"]
            grupos = {}
            for p in todos:
                r = p.relative_to(raiz)
                grupos.setdefault(" / ".join(r.parts[:-1]) or raiz.name, []).append(p)
            for g, l in sorted(grupos.items(), key=lambda x: ordem(x[0])):
                out.append(f"<h3>{e(re.sub(r'^[0-9]+ - ', '', g))} <small>{len(l)}</small></h3>" + self.grade(l))
        return "".join(out)

    def pedidos(self):
        base = self.b / "2 - Referências/Pedidos"
        out = []
        for d in sorted((x for x in base.iterdir() if x.is_dir()), key=lambda x: ordem(x.name)) if base.is_dir() else []:
            res = d / "Resultado"
            imgs = arquivos(res, IMG | VID) if res.is_dir() else arquivos(d, IMG | VID)
            texto = next((t for t in sorted(list(d.glob("*.md")) + list(d.glob("*.txt")), key=lambda t: (not t.name.upper().startswith("PEDIDO"), t.name))), None)
            nome = d.name
            quantas = "1 arquivo" if len(imgs) == 1 else f"{len(imgs)} arquivos"
            out.append(f'<details class="pedido"><summary>{e(nome)} <small>{quantas}</small></summary>' + self.grade(imgs)
                       + (f'<details class="texto"><summary>Ler o pedido</summary><div class="md">{md(texto.read_text(encoding="utf-8", errors="replace"))}</div></details>' if texto else "") + "</details>")
        return "".join(out)

    def ensaio(self):
        """O filme em 3D, com os bonecos: fica em 3 - Ensaio em 3D."""
        raiz = self.b / "3 - Ensaio em 3D"
        grupos = {}
        for p in arquivos(raiz, IMG | VID):
            grupos.setdefault(" / ".join(p.relative_to(raiz).parts[:-1]) or "O filme com os bonecos", []).append(p)
        return "".join(f"<h3>{e(g)} <small>{len(l)}</small></h3>" + self.grade(l) for g, l in sorted(grupos.items(), key=lambda x: (not any(p.suffix.lower() in VID for p in x[1]), ordem(x[0]))))

    def comparacao(self):
        """Folhas de comparar-final.py: original, ensaio em 3D e final de cada plano."""
        pasta = self.b / "6 - Versões/Comparação final"
        folhas = self.grade(arquivos(pasta, IMG)); completa = pasta / "Comparação completa.html"
        return (f'<p><a class="botao" href="{self.rel(completa)}">Ver a comparação completa</a></p>' if completa.exists() else "") + folhas

    def nao_usadas(self):
        """Cenas geradas que não entraram no final: ficam guardadas para outro vídeo."""
        return self.grade(arquivos(self.b / "4 - Cenas geradas/Não usadas", VID | IMG))

    def versoes(self):
        raiz, grupos = self.b / "6 - Versões", {}
        for p in arquivos(raiz, VID):
            partes = p.relative_to(raiz).parts
            if partes[0] not in ("Conferências", "Montagem", "Comparação final"):
                grupos.setdefault(partes[0] if len(partes) > 1 else "Outras", []).append(p)
        return "".join(f"<h3>{e(g)} <small>{len(l)}</small></h3>" + self.grade(l) for g, l in sorted(grupos.items(), key=lambda x: ["Filme inteiro", "Trechos e testes", "Comparações"].index(x[0]) if x[0] in ("Filme inteiro", "Trechos e testes", "Comparações") else 9))

    def documentos(self):
        out = []
        for t in sorted(self.doc.glob("*.md"), key=lambda t: ordem(t.name)):
            out.append(f'<details class="texto"><summary>{e(t.stem.replace("-", " ").capitalize())}</summary><div class="md">{md(t.read_text(encoding="utf-8", errors="replace"))}</div></details>')
        soltos = [(p, p.name) for p in sorted(self.doc.glob("*.pdf"))]
        soltos += [(p, "Página: " + p.parent.name.replace("-", " ")) for p in sorted(self.doc.glob("*/index.html")) if p.parent != self.saida]
        soltos += [((self.doc / x["caminho"]).resolve(), x["nome"]) for x in self.cfg.get("mais", [])]
        links = "".join(f'<li><a target="_blank" href="{self.rel(p)}">{e(n)}</a></li>' for p, n in soltos if p.exists())
        pastas = "".join(f'<li><a target="_blank" href="{self.rel(p)}/">{e(n)}</a></li>' for p, n in ((self.b / x, re.sub(r"^\d - ", "", x)) for x in ("2 - Referências", "4 - Cenas geradas", "5 - Som e legenda", "6 - Versões", "7 - Divulgação")) if p.is_dir())
        return "".join(out) + (f"<h3>Abrir</h3><ul class=links>{links}</ul>" if links else "") + (f"<h3>Pastas neste computador</h3><ul class=links>{pastas}</ul>" if pastas else "")

    def filme_leve(self):
        """Cópia pequena do final para tocar na página; o final de verdade vai para o HD."""
        caminho = self.cfg.get("final")
        final = (self.doc / caminho).resolve() if caminho else next(iter(sorted(self.filme.glob("*Final*.mp4"))), None)
        alvo = self.saida / "filme.mp4"
        marca = self.saida / "filme.origem"
        self.tocar = "filme.mp4"
        if final and final.exists() and not alvo.exists() and FF and final.suffix.lower() == ".mp4":
            if "Video: h264" in subprocess.run([FF, "-i", str(final)], capture_output=True, text=True).stderr:
                self.tocar = self.rel(final); self.final = final
                return True
        if final and final.exists() and FF:
            chave = f"{final.name} {final.stat().st_size}"
            if not alvo.exists() or not marca.exists() or marca.read_text(encoding="utf-8") != chave:
                r = subprocess.run([FF, "-v", "error", "-y", "-i", str(final), "-vf", "scale='if(gt(iw,ih),min(1280,iw),min(720,iw))':-2", "-c:v", "libx264", "-crf", "27", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(alvo)], capture_output=True, text=True)
                if r.returncode: print("aviso: não consegui copiar o filme:", r.stderr[-200:]); alvo.unlink(missing_ok=True)
                else: marca.write_text(chave, encoding="utf-8")
        return alvo.exists()

    def capa(self):
        """capa_segundo no video.json escolhe o quadro do filme; senão, a Capa do final.jpg."""
        s, filme, c = self.cfg.get("capa_segundo"), getattr(self, "final", self.saida / "filme.mp4"), self.doc / "Capa do final.jpg"
        if s is not None and filme.exists() and FF:
            nome = f"capa-{s}.jpg"
            if not (self.saida / "mini" / nome).exists():
                subprocess.run([FF, "-v", "error", "-y", "-ss", str(s), "-i", str(filme), "-frames:v", "1", "-vf", "scale='min(960,iw)':-2", "-q:v", "4", str(self.saida / "mini" / nome)], capture_output=True)
            self.usadas.add(nome)
            return "mini/" + nome
        return self.mini(c) if c.exists() else ""

    def montar(self):
        nome = self.cfg.get("nome", self.filme.name)
        etapa = int(self.cfg.get("etapa", 1)); pronto = etapa > 9
        tem_filme, capa = self.filme_leve(), self.capa()
        if tem_filme and not capa: capa = self.mini(getattr(self, "final", self.saida / "filme.mp4"))
        partes = [("Referências", self.referencias()), ("Pedidos de imagem", self.pedidos()), ("Ensaio em 3D", self.ensaio()), ("Original, 3D e final", self.comparacao()), ("Cenas não usadas", self.nao_usadas()), ("Versões", self.versoes()), ("Documentos", self.documentos())]
        vazio = {"Referências": "Nenhuma referência ainda. Elas entram na etapa 2: fotos, lugar, roupa, objetos, estilo e som.", "Pedidos de imagem": "Nenhum pedido ainda.", "Ensaio em 3D": "Nenhum ensaio ainda. Ele entra na etapa 4.", "Versões": "Nenhum vídeo ainda."}
        ids = {"Referências": "ref", "Pedidos de imagem": "ped", "Ensaio em 3D": "ens", "Original, 3D e final": "cmp", "Cenas não usadas": "nao", "Versões": "ver", "Documentos": "doc"}
        trilha = "".join(f'<li class="{"feito" if i < etapa else "agora" if i == etapa else ""}"><b>{i}</b>{e(n)}{"<em>agora</em>" if i == etapa else ""}</li>' for i, n in enumerate(ETAPAS, 1))
        topo = f'<video controls playsinline preload="metadata" src="{self.tocar}" poster="{capa}"></video>' if tem_filme else ""
        partes = [(t, h) for t, h in partes if h or t not in ("Original, 3D e final", "Cenas não usadas")]
        corpo = "".join(f'<section id="{ids[t]}"><h2>{t}</h2>{h or "<p>" + vazio.get(t, "Nada ainda.") + "</p>"}</section>' for t, h in partes)
        menu = "".join(f'<a href="#{ids[t]}">{t}</a>' for t, _ in partes)
        modelo = (AQUI / "modelos/pagina-do-video.html").read_text(encoding="utf-8")
        troca = {"NOME": e(nome), "RESUMO": e(self.cfg.get("resumo", "")), "SITUACAO": e(self.cfg.get("situacao", "Pronto" if pronto else f"Etapa {etapa} de 9: {ETAPAS[etapa - 1][0].lower() + ETAPAS[etapa - 1][1:]}")), "TRILHA": trilha, "VIDEO": topo, "SEMVIDEO": "" if topo else " sem", "MENU": menu, "CORPO": corpo}
        (self.saida / "index.html").write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: troca[m[1]], modelo), encoding="utf-8")
        if capa: self.usadas.add(Path(capa).name)
        alvo = quote(os.path.relpath(self.saida / "index.html", self.filme))
        (self.filme / ATALHO).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{e(nome)}</title><meta http-equiv="refresh" content="0;url={alvo}"><p><a href="{alvo}">Abrir a página do vídeo</a></p></html>\n', encoding="utf-8")
        falhas = self.fazer_minis()
        print(f"{nome}: {self.n} imagens e vídeos, {len(self.usadas) - len(falhas)} miniaturas" + (f"; sem miniatura: {', '.join(falhas[:5])}" if falhas else ""))
        print("  ", self.saida / "index.html")
        return {"nome": nome, "situacao": troca["SITUACAO"], "resumo": troca["RESUMO"], "pagina": self.saida / "index.html", "capa": self.saida / capa if capa else None}


def achar_filmes(raiz):
    """Vídeo é toda pasta com "1 - Roteiro e documentos" dentro. Um vídeo pode ter outro dentro (ex.: Primeira versão)."""
    achados = []
    for pasta, subs, _ in os.walk(raiz):
        if "1 - Roteiro e documentos" in subs:
            achados.append(Path(pasta))
        subs[:] = [s for s in subs if not s.startswith((".", "$")) and not re.match(r"\d - ", s) and s != "Chegando"]
    def chave(f):  # em andamento, prontos e, no fim, testes (etapa 0); em cada grupo, o mexido por último
        c = f / "1 - Roteiro e documentos/video.json"
        etapa = json.loads(c.read_text(encoding="utf-8")).get("etapa", 0) if c.exists() else 10
        return (2 if int(etapa) == 0 else int(etapa) > 9, -max(c.stat().st_mtime if c.exists() else 0, 0), f.name.lower())
    return sorted(achados, key=chave)


def nomes(raiz, arrumar):
    """Acento decomposto (a + til solto) some em HD exFAT. Regrava o nome com a letra acentuada inteira."""
    ruins = []
    for pasta, subs, arqs in os.walk(raiz, topdown=False):
        for n in subs + arqs:
            certo = unicodedata.normalize("NFC", n)
            if n != certo:
                ruins.append(os.path.relpath(os.path.join(pasta, n), raiz))
                if arrumar:
                    meio = os.path.join(pasta, f".trocando-{os.getpid()}")
                    os.rename(os.path.join(pasta, n), meio); os.rename(meio, os.path.join(pasta, certo))
    print(f"{len(ruins)} nomes para arrumar" + (", arrumados" if arrumar and ruins else ""))
    for r in ruins[:10]: print("  ", r)


def todos(raiz):
    """A página geral: um cartão por vídeo, separados por tipo (a primeira pasta: Clipes, Filmes, Reels, Testes...)."""
    grupos, erros, n = {}, [], 0
    for f in achar_filmes(raiz):
        try: x = Pagina(f).montar()
        except Exception as erro: erros.append(f"{f}: {erro}"); continue
        liga = lambda p: quote(os.path.relpath(p, raiz)); partes = f.relative_to(raiz).parts; n += 1
        grupos.setdefault(partes[0] if len(partes) > 1 else "Outros", []).append(f'<a class="filme" href="{liga(x["pagina"])}">' + (f'<img src="{liga(x["capa"])}" alt="">' if x["capa"] else '<i>Ainda sem imagem</i>') + f'<b>{x["nome"]}</b><span>{x["situacao"]}</span><p>{x["resumo"]}</p></a>')
    fixa = ["Filmes", "Clipes", "Reels"]
    ordem_tipo = lambda g: (fixa.index(g) if g in fixa else 9 if g != "Testes" else 99, g)
    corpo = "".join(f'<section><h2>{e(g)} <small>{len(grupos[g])}</small></h2><div class="lista">{"".join(grupos[g])}</div></section>' for g in sorted(grupos, key=ordem_tipo))
    modelo = (AQUI / "modelos/meus-videos.html").read_text(encoding="utf-8")
    (raiz / "Ver meus vídeos.html").write_text(modelo.replace("{{REPO}}", REPO).replace("{{CARTOES}}", corpo or "<p>Nenhum vídeo nesta pasta ainda.</p>"), encoding="utf-8")
    print(f"{n} vídeos em", raiz / "Ver meus vídeos.html")
    for x in erros: print("ERRO, ficou de fora:", x)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--projetos":
        if not Path(a[1]).expanduser().is_dir(): sys.exit(f"não achei a pasta {a[1]}")
        import pagina_geral
        raiz = Path(a[1]).expanduser().resolve()
        if pagina_geral.tem_marcas(raiz): pagina_geral.Geral(raiz, sys.modules[__name__]).montar()
        else: todos(raiz)
    elif len(a) in (2, 3) and a[0] == "--nomes": nomes(Path(a[1]).expanduser(), "--arrumar" in a)
    elif len(a) == 1 and not a[0].startswith("-"): Pagina(a[0]).montar()
    else: sys.exit(__doc__)
