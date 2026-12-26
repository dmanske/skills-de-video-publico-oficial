#!/usr/bin/env python3
"""Trava da entrega: confere um vídeo e o pedido dele contra as regras da skill, antes de o pedido ir para a pessoa.

Uso:   python3 conferir-etapa.py <PEDIDO.md ou pasta do vídeo>    (sai com 1 e a lista do que falta)
Teste: python3 conferir-etapa.py --testar
Serve para rodar à mão ou por um gancho de fim de resposta, que devolve o pedido quando falta algo.

A ordem das etapas e o ok da pessoa são do etapas.py; os blocos fixos e as tomadas, do fichas.py. No video.json: "personagens" é o começo do nome dos arquivos de cada pessoa ou roupa (ex.: ["1-casual", "2-paris"]; vazio
se não há gente); "posicoes_dispensadas" é {"costas": "motivo"} quando a câmera nunca vê aquela posição.
"""
import importlib.util
import json
import re
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etapas  # noqa: E402
import fichas  # noqa: E402

POSICOES = {
    "frente": r"frente",
    "três quartos esquerda": r"tres-quartos-(?:para-a-)?esquerda",
    "três quartos direita": r"tres-quartos-(?:para-a-)?direita",
    "perfil esquerdo": r"perfil-esquerd[ao]",
    "perfil direito": r"perfil-direit[ao]",
    "costas": r"costas",
    "para cima": r"para-cima",
    "para baixo": r"para-baixo|cabeca-baixa",
    "falando": r"falando",
    "sorrindo": r"sorri",
}
CAMINHO = re.compile(r"(/(?:Users|Volumes|home)/[^`\n]+?\.(?:png|jpe?g|webp|mp4|mov|wav|mp3))(?=[`\s,.;:)]|$)", re.I)


def simples(texto):
    s = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def pasta_do_video(caminho):
    for p in [caminho, *caminho.parents]:
        if (p / "1 - Roteiro e documentos").is_dir():
            return p
    return None


def saidas(texto):
    return [c for linha in texto.splitlines() if re.match(r"\s*salvar como", linha, re.I) for c in CAMINHO.findall(linha)]


def conferir_pedido(pedido):
    texto = pedido.read_text(encoding="utf-8")
    faltas, vai_sair = [], saidas(texto)
    if not vai_sair:
        faltas.append("nenhuma linha 'Salvar como' com o caminho completo da saída")
    if len(vai_sair) != len(set(vai_sair)):
        faltas.append("duas saídas com o mesmo nome")
    if "nunca salve por cima" not in texto.lower():
        faltas.append("falta a frase 'Nunca salve por cima de um arquivo que já existe'")
    for c in sorted(set(CAMINHO.findall(texto)) - set(vai_sair)):
        if not Path(c).exists() and Path(c).parent.name != "Resultado":
            faltas.append(f"referência que não existe: {c}")
    for parte in re.split(r"(?m)^## ", texto)[1:]:
        if parte.lower().startswith("lote") and len(saidas(parte)) > 4:
            faltas.append(f"{parte.splitlines()[0]}: mais de 4 imagens")
    video = pasta_do_video(pedido)
    if video and re.search(r"(?i)n[ãa]o tenho foto|deduz", texto) and not pode_deduzir(video):
        faltas.append("rosto em posição sem foto real: pedir a foto, ou o ok da pessoa com `etapas.py deduzir`")
    return faltas


def pode_deduzir(video):
    d = etapas.ler(video).get("deduzidas") or {}
    conversa = Path(d.get("conversa") or "")
    return bool(d.get("conversa")) and (not conversa.is_file() or bool(etapas.achar_frase(d.get("palavras", ""), so=conversa)))


def conferir_video(video):
    docs, faltas = video / "1 - Roteiro e documentos", []
    if etapas.ler(video).get("caminho") == "rapido":
        return etapas.para_gerar(video, "imagem")
    for nome in ("roteiro.md", "COMO-FOI-FEITO.md", "video.json"):
        if not (docs / nome).exists():
            faltas.append(f"falta {nome} em '1 - Roteiro e documentos'")
    try:
        ficha = json.loads((docs / "video.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return faltas
    if "personagens" not in ficha:
        return faltas + ["video.json sem 'personagens' (lista vazia se não há gente)"]
    dispensa = {k: v for k, v in (ficha.get("posicoes_dispensadas") or {}).items() if len(str(v)) >= 15}
    nomes = []
    for p in [*video.glob("Chegando/**/PEDIDO.md"), *video.glob("2 - Referências/**/*.md")]:
        nomes += [Path(c).stem for c in saidas(p.read_text(encoding="utf-8"))]
    nomes += [p.stem for p in video.glob("2 - Referências/**/*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")]
    nomes = [simples(n) for n in nomes]
    for quem in ficha["personagens"]:
        dele = [n for n in nomes if n.startswith(simples(quem))]
        falta = [pos for pos, r in POSICOES.items() if pos not in dispensa and not any(re.search(r, n) for n in dele)]
        if falta:
            faltas.append(f"{quem}: sem as posições {', '.join(falta)}")
    return faltas


def carregar_trava_do_texto():
    spec = importlib.util.spec_from_file_location("conferir_pedido", Path(__file__).resolve().with_name("conferir-pedido.py"))
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def lentes_do_3d(ficha):
    """Lentes medidas no ensaio. O 3D conta pela largura do quadro; em pé, a mesma lente de celular é 9/16 disso."""
    arq = Path((ficha.get("ensaio") or {}).get("ficha", "")).expanduser()
    if not arq.is_file():
        return []
    fator = 9 / 16 if (ficha.get("ensaio") or {}).get("formato") == "9:16" else 1
    tabela = "\n".join(l for l in arq.read_text(encoding="utf-8").splitlines() if l.startswith("|"))
    return [int(n) * fator for n in re.findall(r"\b(\d{2,3}) mm\b", tabela)]


def conferir_texto_do_video(pedido, video):
    """O pedido.txt segue o molde da ficha de plano, e a lente dele é a do 3D."""
    ficha = etapas.ler(video)
    if ficha.get("caminho") in ("curto", "rapido"):
        return []
    textos = sorted(pedido.parent.rglob("pedido*.txt"))
    if not textos:
        return ["pedido de vídeo sem o pedido.txt no molde da ficha de plano"]
    faltas, medidas = [], lentes_do_3d(ficha)
    for t in textos:
        texto = t.read_text(encoding="utf-8")
        faltas += [f"{t.name}: {f}" for f in carregar_trava_do_texto().conferir(texto) + fichas.faltas_no_pedido(video, texto, t.parent / "Imagens")]
        for mm in re.findall(r"(?m)^LENS\b[^:\n]*:.*?\b(\d{2,3})\s?mm", texto):
            if medidas and min(abs(int(mm) - m) for m in medidas) > 3:
                faltas.append(f"{t.name}: lente de {mm} mm, e o 3D mediu {', '.join(sorted({f'{m:.0f}' for m in medidas}))} mm")
    return faltas


def conferir_ordem(pedido, video):
    sai = {Path(c).suffix.lower() for c in saidas(pedido.read_text(encoding="utf-8"))}
    if sai & etapas.VIDEO:
        return etapas.para_gerar(video, "video") + conferir_texto_do_video(pedido, video)
    if sai & etapas.IMAGEM:
        quadro = "quadro" in simples(pedido.parent.name)
        faltas, texto = etapas.para_gerar(video, "quadro" if quadro else "imagem"), simples(pedido.read_text(encoding="utf-8"))
        if quadro and etapas.ler(video).get("caminho") not in ("curto", "rapido"):
            if not re.search(r"sentimento|express", texto):
                faltas.append("o pedido do primeiro quadro não diz a expressão e o sentimento de cada pessoa")
            if not re.search(r"clima|molhad|sec[oa]|suad", texto):
                faltas.append("o pedido do primeiro quadro não diz o clima e o estado do corpo (seco, molhado, suado)")
        return faltas
    return []


def conferir(caminho):
    caminho = Path(caminho).expanduser()
    video = pasta_do_video(caminho)
    faltas = conferir_pedido(caminho) if caminho.is_file() else []
    if not video:
        return faltas + ["o pedido não está dentro da pasta de um vídeo"]
    return faltas + conferir_video(video) + (conferir_ordem(caminho, video) if caminho.is_file() else [])


def testar():
    erros = []
    def certo(nome, passou):
        if not passou:
            erros.append(nome)
    with tempfile.TemporaryDirectory(dir=Path.home()) as t:
        v = Path(t) / "Vídeo"
        docs, ped = v / "1 - Roteiro e documentos", v / "Chegando/01 - Rosto"
        docs.mkdir(parents=True); ped.mkdir(parents=True)
        (docs / "roteiro.md").write_text("x"); (docs / "COMO-FOI-FEITO.md").write_text("x")
        # Dispensa sem conversa gravada: aqui se testa o pedido; a ordem tem os testes dela no etapas.py.
        feito = {"palavras": "ok", "momento": 9e12, "conversa": "/de/outro/computador.jsonl"}
        (v / "2 - Referências").mkdir(); (v / "2 - Referências" / etapas.LISTA).write_text("x")
        ficha = {"caminho": "completo", "aprovacoes": {"1": feito, "2": feito}, "personagens": ["1-casual"], "posicoes_dispensadas": {"costas": "sentado e encostado na poltrona"}}
        grava = lambda: (docs / "video.json").write_text(json.dumps(ficha))
        grava(); (ped / "foto.jpg").write_text("x")
        todas = ["frente-sorrindo", "tres-quartos-esquerda-falando", "tres-quartos-direita", "perfil-esquerda", "perfil-direita", "para-cima", "para-baixo"]
        def pedido(pos, extra="Nunca salve por cima de um arquivo que já existe."):
            linhas = [f"## Lote {i // 4 + 1}\n" * (i % 4 == 0) + f"1. Editar `{ped}/foto.jpg`\n   Salvar como `{ped}/Resultado/1-casual-{p}-V01.png`" for i, p in enumerate(pos)]
            (ped / "PEDIDO.md").write_text("\n".join(linhas) + "\n" + extra)
            return conferir(ped / "PEDIDO.md")
        certo("completo passa", pedido(todas) == [])
        ficha["aprovacoes"].pop("2"); grava()
        certo("pedido de imagem sem o ok da lista barra", any("etapa 2" in f for f in pedido(todas)))
        ficha["aprovacoes"]["2"] = feito; grava()
        certo("só de frente barra", any("perfil" in f for f in pedido(["frente-sorrindo"])))
        certo("sem 'nunca salve' barra", bool(pedido(todas, "")))
        deduz = "Não tenho foto dele nessa posição.\nNunca salve por cima de um arquivo que já existe."
        certo("posição sem foto real barra", any("sem foto real" in f for f in pedido(todas, deduz)))
        ficha["deduzidas"] = feito; grava()
        certo("posição sem foto real, com o ok, passa", pedido(todas, deduz) == [])
        ficha.pop("deduzidas"); grava()
        ficha["posicoes_dispensadas"] = {"costas": ""}; grava()
        certo("dispensa sem motivo barra", any("costas" in f for f in pedido(todas)))
        ficha["posicoes_dispensadas"] = {"costas": "sentado e encostado na poltrona"}; grava()
        (ped / "foto.jpg").unlink()
        certo("referência que não existe barra", any("não existe" in f for f in pedido(todas)))
        (ped / "foto.jpg").write_text("x")
        def video_novo(mm):
            (ped / "pedido.txt").write_text(carregar_trava_do_texto().COMPLETO.replace("85 mm", f"{mm} mm"))
            pedido(todas, f"2. Vídeo\n   Salvar como `{ped}/Resultado/v-V01.mp4`\nNunca salve por cima")
            return conferir(ped / "PEDIDO.md")
        certo("vídeo sem 3D barra", any("ensaio em 3D" in f for f in video_novo(26)))
        medida = Path(t) / "ficha.md"; medida.write_text("| plano | 46 mm |")
        ficha["dispensas"] = {e: feito for e in "23456"}
        ficha["ensaio"] = {"nome": "x", "pasta": t, "ficha": str(medida), "formato": "9:16"}; grava()
        certo("lente igual à do 3D passa", video_novo(26) == [])
        certo("lente diferente do 3D barra", any("o 3D mediu" in f for f in video_novo(45)))
        (docs / fichas.BLOCOS).write_text("STYLE AND LIGHT: another film, cold blue morning light from the left.\nPLACE, cliff: a grassy cliff above the sea, no buildings.\n")
        certo("pedido com o estilo diferente dos blocos fixos barra", any("STYLE AND LIGHT" in f for f in video_novo(26)))
        (docs / fichas.BLOCOS).unlink()
        quadros = v / "Chegando/02 - Primeiros quadros"; quadros.mkdir()
        (quadros / "PEDIDO.md").write_text(f"1. Quadro\n   Salvar como `{quadros}/Resultado/q1-V01.png`\nNunca salve por cima")
        certo("primeiro quadro sem sentimento e clima barra", sum("primeiro quadro" in f for f in conferir(quadros / "PEDIDO.md")) == 2)
        (quadros / "PEDIDO.md").write_text(f"1. Quadro. Sentimento: com medo. Clima: chuva, roupa molhada.\n   Salvar como `{quadros}/Resultado/q1-V01.png`\nNunca salve por cima")
        certo("primeiro quadro com sentimento e clima passa", not any("primeiro quadro" in f for f in conferir(quadros / "PEDIDO.md")))
        (ped / "pedido.txt").unlink()
        ficha.pop("personagens"); grava()
        certo("sem personagens barra", any("personagens" in f for f in pedido(todas)))
    print("ok" if not erros else "FALHOU: " + "; ".join(erros))
    return bool(erros)


if __name__ == "__main__":
    if "--testar" in sys.argv:
        sys.exit(testar())
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    lista = conferir(sys.argv[1])
    print("\n".join(f"FALTA: {f}" for f in lista) or "Tudo certo: o pedido segue as regras.")
    sys.exit(bool(lista))
