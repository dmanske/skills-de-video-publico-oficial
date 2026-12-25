"""Página geral de quem guarda por marca: "<pasta geral>/<Marca>/<Gaveta>/<Assunto>". Chamado por pagina-do-video.py --projetos.

Gavetas: Vídeos, Carrosséis, Papel de parede, Artes e banners, Logo e marca, Ideias, Materiais, Documentos. Cada marca tem só as que usa.
Vídeo e carrossel com o mesmo nome de pasta viram um cartão só. "Guardado em outro lugar.json", na pasta geral, é opcional: lista de
{"nome", "marca", "tamanho", "caminho", "tem": ["linha", ...]} com o que existe só numa nuvem ou num HD.
"""
import json, os, re
from pathlib import Path
from urllib.parse import quote

GAVETAS = ["Vídeos", "Carrosséis", "Papel de parede", "Artes e banners", "Logo e marca", "Ideias"]
IMG = {".jpg", ".jpeg", ".png", ".webp"}
AQUI = Path(__file__).resolve().parent


def tem_marcas(raiz):
    return any((d / g).is_dir() for d in raiz.iterdir() if d.is_dir() for g in ("Vídeos", "Carrosséis", "Logo e marca"))


def subpastas(p):
    return sorted((x for x in p.iterdir() if x.is_dir() and not x.name.startswith(".")), key=lambda x: x.name.lower()) if p.is_dir() else []


def programa(p):
    """Pasta com um programa pronto: app de Mac, instalador, zip ou extensão do navegador."""
    return (p / "manifest.json").is_file() or any(x.suffix.lower() in {".app", ".pkg", ".dmg", ".zip", ".exe", ".msi"} for x in p.iterdir())


class Geral:
    def __init__(self, raiz, base):
        self.raiz, self.base = raiz, base  # base: o módulo pagina-do-video
        self.e, self.erros, self.marcas, self.n = base.e, [], [], {}
        self.m = object.__new__(base.Pagina)  # só para as miniaturas das capas
        self.m.saida, self.m.fila, self.m.usadas = raiz / ".pagina-geral", [], set()
        (self.m.saida / "mini").mkdir(parents=True, exist_ok=True)

    def liga(self, p, barra=""):
        return quote(os.path.relpath(p, self.raiz)) + barra

    def fotos(self, pasta, fundo=False):
        l = [p for p in self.base.arquivos(pasta, IMG, fundo) if not re.search(r"/\.", str(p.relative_to(pasta.parent)))]
        capa = [p for p in l if re.search(r"- Capa$", p.stem)]
        return capa + [p for p in l if p not in capa]

    def imagens_do_trabalho(self, pasta):
        """O que está na frente é o aprovado; sem nada na frente, as versões, para dar para ver."""
        frente = self.fotos(pasta)
        if frente: return frente, "Pronto"
        for onde in ("6 - Versões", "6 - Versões/Conferências"):
            l = self.fotos(pasta / onde, onde.endswith("Conferências"))
            if l: return l, "Sem final aprovado"
        return self.fotos(pasta, True), ""

    def cartao(self, tipos, nome, marca, capa, situacao="", resumo="", botoes="", fotos=(), pagina=None):
        for t in tipos: self.n[t] = self.n.get(t, 0) + 1
        img = f'<img loading="lazy" src="{capa}" alt="">' if capa else "<i>Ainda sem imagem</i>"
        dados = self.e(json.dumps([self.liga(p) for p in fotos[:300]], ensure_ascii=False)) if fotos else ""
        abre = f'<a class="capa" href="{pagina}">{img}</a>' if pagina else f'<button class="capa ver" aria-label="Ver {self.e(nome)}">{img}</button>' if fotos else f'<div class="capa">{img}</div>'
        return (f'<article class="c" data-t="{"|".join(tipos)}" data-b="{self.e((nome + " " + marca + " " + resumo).lower())}"' + (f' data-f="{dados}"' if dados else "") + f'>{abre}<h3>{self.e(nome)}</h3>'
                + (f'<span class="s">{situacao}</span>' if situacao else "") + (f"<p>{resumo}</p>" if resumo else "") + f'<div class="bt">{botoes}</div></article>')

    def icone(self, nome):
        """Ícone de um app: a imagem de "Logo e marca" do projeto de mesmo nome."""
        l = [f for d in self.raiz.glob(f"*/{nome}/Logo e marca") for f in self.fotos(d)]
        if not l:  # extensão: o maior ícone que vem dentro dela
            l = sorted((f for d in self.raiz.glob(f"*/{nome}/ico*") if d.is_dir() for f in self.fotos(d)), key=lambda f: -f.stat().st_size)
        return self.mini(l[0]) if l else ""

    def mini(self, p):
        return ".pagina-geral/" + self.m.mini(p)

    def capa_reserva(self, f):
        """Vídeo ainda sem final: a capa sai do que houver, das versões às referências."""
        for onde in ("6 - Versões", "3 - Ensaio em 3D", "4 - Cenas geradas", "2 - Referências", "1 - Roteiro e documentos"):
            l = [p for p in self.base.arquivos(f / onde, IMG | self.base.VID) if "/node_modules/" not in str(p) and "pagina-do-video" not in p.parts and p.stat().st_size > 20000]
            l.sort(key=lambda p: ("Montagem" in p.parts, len(p.parts)))
            if l: return self.mini(l[0])
        return ""

    def pasta_botao(self, p):
        return f'<a target="_blank" href="{self.liga(p, "/")}">Pasta</a>'

    def videos_e_carrosseis(self, marca):
        carros = {p.name: p for p in subpastas(marca / "Carrosséis")}; out = []
        for f in self.base.achar_filmes(marca / "Vídeos") if (marca / "Vídeos").is_dir() else []:
            try: x = self.base.Pagina(f).montar()
            except Exception as erro: self.erros.append(f"{f}: {erro}"); continue
            c = carros.pop(f.name, None); tipos = ["Vídeos"]; fotos = []
            bt = f'<a class="p" href="{self.liga(x["pagina"])}">Vídeo</a>'
            if c: tipos.append("Carrosséis"); fotos, _ = self.imagens_do_trabalho(c); bt += '<button class="ver">Carrossel</button>' if fotos else ""
            out.append(self.cartao(tipos, re.sub("&amp;", "&", x["nome"]), marca.name, self.liga(x["capa"]) if x["capa"] else self.capa_reserva(f), x["situacao"], x["resumo"], bt + self.pasta_botao(f), fotos, self.liga(x["pagina"])))
        for nome, c in carros.items():
            fotos, sit = self.imagens_do_trabalho(c)
            out.append(self.cartao(["Carrosséis"], nome, marca.name, self.mini(fotos[0]) if fotos else "", sit, "", ('<button class="p ver">Carrossel</button>' if fotos else "") + self.pasta_botao(c), fotos))
        return out

    def imagens(self, marca, gaveta, tipo):
        out, g = [], marca / gaveta if gaveta else marca
        if not g.is_dir(): return out
        soltas = self.fotos(g)
        if soltas: out.append(self.cartao([tipo], gaveta or marca.name, marca.name, self.mini(soltas[0]), "", "", f'<button class="p ver">Ver {len(soltas)}</button>' + self.pasta_botao(g), soltas))
        for p in subpastas(g):
            if re.match(r"\d - ", p.name): continue
            fotos, _ = self.imagens_do_trabalho(p)
            out.append(self.cartao([tipo], p.name, marca.name, self.mini(fotos[0]) if fotos else "", "", "", (f'<button class="p ver">Ver {len(fotos)}</button>' if fotos else "") + self.pasta_botao(p), fotos))
        return out

    def fora(self):
        arq = self.raiz / "Guardado em outro lugar.json"
        if not arq.exists(): return ""
        e, out = self.e, []
        for x in json.loads(arq.read_text(encoding="utf-8")):
            out.append(f'<details class="f"><summary><b>{e(x["nome"])}</b><span>{e(x.get("marca", ""))}</span><em>{e(x["tamanho"])}</em></summary><ul>' + "".join(f"<li>{e(t)}</li>" for t in x.get("tem", []))
                       + f'</ul><code>{e(x["caminho"])}</code><div class="bt"><button class="copiar" data-c="{e(x["caminho"])}">Copiar o caminho</button><a target="_blank" href="{quote("file://" + x["caminho"] + "/", safe=":/~")}">Abrir a pasta</a></div></details>')
        return f'<section id="fora"><h2>Guardado em outro lugar <small>{len(out)}</small></h2><p class="nota">Estes arquivos não estão nesta pasta. Só o endereço está aqui, para você decidir o que fazer com cada um.</p>{"".join(out)}</section>'

    def montar(self):
        secoes = []
        marcas = [d for d in subpastas(self.raiz)]
        for marca in marcas:
            c = self.videos_e_carrosseis(marca)
            for g in GAVETAS[2:]: c += self.imagens(marca, g, g)
            if not any((marca / g).is_dir() for g in GAVETAS):  # sem gavetas próprias
                for p in subpastas(marca):
                    if programa(p): c.append(self.cartao(["Aplicativos"], p.name, marca.name, self.icone(p.name), "", "", self.pasta_botao(p)))
                    elif any((p / g).is_dir() for g in GAVETAS + ["Documentos", "Materiais"]):  # um projeto dentro de outro (ex.: Projetos de Apps/FavX)
                        fotos = self.fotos(p, True)
                        c.append(self.cartao(["Projetos"], p.name, marca.name, self.icone(p.name) or (self.mini(fotos[0]) if fotos else ""), "", "", (f'<button class="p ver">Ver {len(fotos)}</button>' if fotos else "") + self.pasta_botao(p), fotos))
                        papel = p / "Papel de parede"; l = self.fotos(papel) if papel.is_dir() else []  # também na aba Papel de parede, onde se procura
                        if l: c.append(self.cartao(["Papel de parede"], f"{p.name}: papel de parede", marca.name, self.mini(l[0]), "", "", f'<button class="p ver">Ver {len(l)}</button>' + self.pasta_botao(papel), l))
                    else: c += self.imagens(marca, p.name, "Outros")  # ex.: fotos de pessoas, uma pasta por cartão
            pastas = "".join(f'<a target="_blank" href="{self.liga(p, "/")}">{self.e(p.name)}</a>' for p in subpastas(marca))
            k = len(secoes)
            secoes.append((-len(c), marca.name, f'<section class="m" id="m{k}"><h2>{self.e(marca.name)} <small>{len(c)}</small></h2><div class="pastas">{pastas}</div><div class="lista">{"".join(c)}</div></section>', f'<a href="#m{k}">{self.e(marca.name)}</a>'))
        secoes.sort(key=lambda x: x[:2])  # quem tem mais coisa vem primeiro
        menu = [x[3] for x in secoes]
        falhas = self.m.fazer_minis(); fora = self.fora()
        if fora: menu.append('<a href="#fora">Guardado em outro lugar</a>')
        tipos = [t for t in GAVETAS + ["Aplicativos", "Projetos", "Outros"] if self.n.get(t)]
        chips = '<button data-t="" aria-pressed="true">Tudo</button>' + "".join(f'<button data-t="{t}" aria-pressed="false">{t} <small>{self.n[t]}</small></button>' for t in tipos)
        alvo = self.raiz / "Ver meus projetos.html"
        troca = {"REPO": self.base.REPO, "MENU": "".join(menu), "TIPOS": chips, "CORPO": "".join(x[2] for x in secoes) + fora}
        alvo.write_text(re.sub(r"\{\{(\w+)\}\}", lambda m: troca[m[1]], (AQUI / "modelos/meus-projetos.html").read_text(encoding="utf-8")), encoding="utf-8")
        print(f"{len(marcas)} marcas, " + ", ".join(f"{t}: {self.n[t]}" for t in tipos) + f"\n{alvo}")
        if falhas: print("sem miniatura:", ", ".join(falhas[:8]))
        for x in self.erros: print("ERRO, ficou de fora:", x)
