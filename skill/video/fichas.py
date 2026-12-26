#!/usr/bin/env python3
"""Fichas que seguram o personagem, a emoção e a cena de um vídeo com cena criada por IA.

  python3 fichas.py "<pasta do vídeo>"     diz o que falta em cada ficha
  python3 fichas.py --testar

  2 - Referências/Personagens.md                 etapa 3  traços que nunca mudam, maquiagem, voz e expressões de cada pessoa
  1 - Roteiro e documentos/blocos-fixos.txt      etapa 5  o texto do estilo, de cada lugar e de cada pessoa, igual em todo pedido
  1 - Roteiro e documentos/tomadas.md            etapa 5  cada tomada: plano, roupa, emenda, estado e sentimento no começo e no fim, plano B
  4 - Cenas geradas/Conferência das cenas.md     etapa 7  cada vídeo gerado conferido contra as fichas
Moldes em modelos/. Quem chama: etapas.py (ordem) e conferir-etapa.py (pedido).
"""
import re
import sys
import tempfile
import unicodedata
from pathlib import Path

IMAGEM, VIDEO = {".png", ".jpg", ".jpeg", ".webp"}, {".mp4", ".mov"}
TRACOS = ["Pele", "Cabelo", "Barba e pelos", "Maquiagem", "Marcas", "Corpo e altura", "Voz", "Expressões do roteiro"]
COLUNAS = {"tomada": "Tomada", "cena": "Cena", "quem": "Quem", "plano": "Plano e câmera", "roupa": "Roupa", "emenda": "Emenda com a anterior",
           "estado-no-comeco": "Estado no começo", "estado-no-fim": "Estado no fim", "sentimento-no-comeco": "Sentimento no começo",
           "sentimento-no-fim": "Sentimento no fim", "risco": "Risco e plano B"}
TITULO = re.compile(r"(?m)^([A-Z][A-Z ]+(?:, [^:\n]+)?):")
PERSONAGENS, BLOCOS, TOMADAS, CONFERENCIA = "Personagens.md", "blocos-fixos.txt", "tomadas.md", "Conferência das cenas.md"


def slug(texto):
    s = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


junto = lambda s: " ".join(s.split())
vazio = lambda v: not v.strip() or v.strip().startswith("<")
docs = lambda video: video / "1 - Roteiro e documentos"


def ler(arquivo):
    return arquivo.read_text(encoding="utf-8") if arquivo.is_file() else None


def imagens(video):
    """Nome (com a pasta) de cada imagem de referência já entregue."""
    nomes = []
    for pasta in ("2 - Referências", "Chegando"):
        if (video / pasta).is_dir():
            nomes += [slug(a.relative_to(video)) for a in (video / pasta).rglob("*")
                      if a.suffix.lower() in IMAGEM and (pasta[0] == "2" or "Resultado" in a.parts)]
    return nomes


def pessoas(video):
    """{nome: {traço: valor}} de Personagens.md; None se o arquivo não existe."""
    texto = ler(video / "2 - Referências" / PERSONAGENS)
    if texto is None:
        return None
    saida, nome = {}, None
    for linha in texto.splitlines():
        if linha.startswith("## "):
            nome = linha[3:].strip()
            saida[nome] = {}
        m = re.match(r"\s*[-*]\s*\**([^:*]+?)\**\s*:\s*(.*)", linha)
        if nome and m:
            saida[nome][slug(m[1])] = m[2].strip()
    return {n: t for n, t in saida.items() if not vazio(n)}


def faltas_personagens(video):
    gente = pessoas(video)
    if gente is None:
        return [f"falta '2 - Referências/{PERSONAGENS}' (traços fixos, voz e expressões de cada pessoa)"]
    if not gente:
        return [f"{PERSONAGENS} sem nenhuma pessoa descrita"]
    faltas, nomes = [], imagens(video)
    for nome, tracos in gente.items():
        faltas += [f"{nome}: falta {t} em {PERSONAGENS}" for t in TRACOS if vazio(tracos.get(slug(t), ""))]
        for expressao in re.split(r"[,;]", tracos.get(slug(TRACOS[-1]), "")):
            e = slug(expressao)
            if e and e not in ("nenhuma", "nao-fala") and not vazio(expressao) and not any(
                    e in n and (len(gente) == 1 or slug(nome) in n) for n in nomes):
                faltas.append(f"{nome}: a expressão '{expressao.strip()}' está no roteiro e não tem imagem com esse nome")
    return faltas


def blocos(video):
    """{título: texto} de blocos-fixos.txt; None se o arquivo não existe."""
    texto = ler(docs(video) / BLOCOS)
    if texto is None:
        return None
    marcas = list(TITULO.finditer(texto))
    return {m[1]: junto(texto[m.end():marcas[i + 1].start() if i + 1 < len(marcas) else len(texto)]) for i, m in enumerate(marcas)}


def faltas_blocos(video):
    b = blocos(video)
    if b is None:
        return [f"falta '1 - Roteiro e documentos/{BLOCOS}' (o texto do estilo, do lugar e de cada pessoa, igual em todo pedido)"]
    faltas = []
    if len(b.get("STYLE AND LIGHT", "")) < 30:
        faltas.append(f"{BLOCOS}: falta o bloco STYLE AND LIGHT")
    if not any(k.startswith("PLACE") and len(v) >= 30 for k, v in b.items()):
        faltas.append(f"{BLOCOS}: falta um bloco PLACE, <lugar>")
    tem = {slug(k.split(",", 1)[1]) for k, v in b.items() if k.startswith("LOOK,") and len(v) >= 40}
    faltas += [f"{BLOCOS}: falta o bloco LOOK, {n}" for n in (pessoas(video) or {}) if slug(n) not in tem]
    return faltas


def faltas_no_pedido(video, texto, pasta_das_imagens=None):
    """O pedido de vídeo copia os blocos fixos sem mudar nada; quem continua de outra tomada leva o último quadro dela."""
    b = blocos(video)
    if b is None:
        return []
    inteiro, faltas = junto(texto), []
    usa = lambda titulo: bool(re.search(rf"(?m)^{re.escape(titulo)}\s*:", texto))
    for titulo, corpo in b.items():
        if (titulo == "STYLE AND LIGHT" or usa(titulo)) and corpo not in inteiro:
            faltas.append(f"o bloco fixo '{titulo}' não está igual ao de {BLOCOS}")
    if not any(k.startswith("PLACE") and usa(k) for k in b):
        faltas.append(f"o pedido não usa nenhum PLACE de {BLOCOS}")
    faltas += [f"'{m[1]}' não existe em {BLOCOS}" for m in re.finditer(r"(?m)^((?:LOOK|PLACE), [^:\n]+):", texto) if m[1] not in b]
    if re.search(r"(?m)^CUT\b[^\n]*(?:starts|continues)[^\n]*last frame", texto) and pasta_das_imagens is not None:
        nomes = [slug(a.name) for a in pasta_das_imagens.iterdir()] if pasta_das_imagens.is_dir() else []
        if not any("ultimo-quadro" in n for n in nomes):
            faltas.append("a tomada continua da anterior e a pasta Imagens não tem o 'ultimo-quadro' dela")
    return faltas


def tabela(texto, primeira):
    """Linhas de uma tabela em Markdown, como dicionários; `primeira` é o título da primeira coluna."""
    cabecalho, saida = None, []
    for linha in texto.splitlines():
        if not linha.strip().startswith("|"):
            continue
        celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
        if cabecalho is None:
            if slug(celulas[0]).startswith(slug(primeira)):
                cabecalho = [slug(c) for c in celulas]
        elif not set("".join(celulas)) <= set("-: "):
            saida.append(dict(zip(cabecalho, celulas)))
    return saida


def faltas_tomadas(video):
    texto = ler(docs(video) / TOMADAS)
    if texto is None:
        return [f"falta '1 - Roteiro e documentos/{TOMADAS}' (cada tomada, a emenda, o estado e o sentimento no começo e no fim)"]
    linhas = tabela(texto, "Tomada")
    if not linhas:
        return [f"{TOMADAS} sem nenhuma tomada na tabela"]
    faltas, ultima = [], {}
    for linha in linhas:
        v = {k: next((valor for coluna, valor in linha.items() if coluna.startswith(k)), "") for k in COLUNAS}
        onde = f"tomada {v['tomada']}, {v['quem']}"
        faltas += [f"{onde}: falta {COLUNAS[k]}" for k in COLUNAS if vazio(v[k])]
        antes = ultima.get(slug(v["quem"]))
        if antes and not re.search(r"tempo|proposito", slug(v["emenda"])):
            for fim, comeco, nome in (("estado-no-fim", "estado-no-comeco", "estado"), ("sentimento-no-fim", "sentimento-no-comeco", "sentimento")):
                if slug(antes[fim]) != slug(v[comeco]):
                    faltas.append(f"{onde}: começa com {nome} '{v[comeco]}' e a anterior termina com '{antes[fim]}'. "
                                  "Igualar, ou escrever na emenda que é passagem de tempo ou salto de propósito")
        ultima[slug(v["quem"])] = v
    return faltas


def faltas_conferencia(video):
    pasta = video / "4 - Cenas geradas"
    videos = [a for a in pasta.rglob("*") if a.suffix.lower() in VIDEO and "Não usadas" not in a.parts] if pasta.is_dir() else []
    texto = ler(pasta / CONFERENCIA)
    if texto is None:
        return [f"falta '4 - Cenas geradas/{CONFERENCIA}' (cada vídeo conferido contra as fichas)"]
    secoes = slug(" ".join(l for l in texto.splitlines() if l.startswith("## ")))
    return [f"{CONFERENCIA}: falta a seção de {a.name}" for a in videos if slug(a.stem) not in secoes]


def tudo(video):
    return faltas_personagens(video) + faltas_blocos(video) + faltas_tomadas(video) + faltas_conferencia(video)


def testar():
    erros = []
    certo = lambda nome, ok: ok or erros.append(nome)
    with tempfile.TemporaryDirectory() as t:
        v = Path(t)
        def escrever(onde, texto="x"):
            a = v / onde
            a.parent.mkdir(parents=True, exist_ok=True)
            a.write_text(texto, encoding="utf-8")
        ficha = lambda expressoes: "## Ana\n" + "".join(f"- {x}: pele morena, natural\n" for x in TRACOS[:-1]) + f"- {TRACOS[-1]}: {expressoes}\n"
        certo("sem Personagens.md barra", faltas_personagens(v))
        escrever("2 - Referências/" + PERSONAGENS, "## Ana\n- Pele: morena\n")
        certo("traço que falta barra", any("Barba" in f for f in faltas_personagens(v)))
        escrever("2 - Referências/" + PERSONAGENS, ficha("medo, riso"))
        certo("expressão sem imagem barra", len(faltas_personagens(v)) == 2)
        escrever("2 - Referências/2 - Pessoas/Ana/Ana - Rosto 09 - Medo.png"); escrever("Chegando/01/Resultado/ana-riso-V01.png")
        certo("expressão com imagem passa", faltas_personagens(v) == [])
        certo("sem blocos barra", faltas_blocos(v))
        estilo, lugar, ana = "realistic film, late afternoon, warm low sun from the right.", "a small wooden fishing boat on a grey open sea.", "a woman of 30, brown skin with natural texture, short black hair."
        escrever("1 - Roteiro e documentos/" + BLOCOS, f"STYLE AND LIGHT: {estilo}\nPLACE, barco: {lugar}\n")
        certo("bloco da pessoa que falta barra", faltas_blocos(v) == [f"{BLOCOS}: falta o bloco LOOK, Ana"])
        escrever("1 - Roteiro e documentos/" + BLOCOS, f"STYLE AND LIGHT: {estilo}\nPLACE, barco: {lugar}\nLOOK, Ana: {ana}\n")
        certo("blocos completos passam", faltas_blocos(v) == [])
        pedido = f"STYLE AND LIGHT: {estilo} 8 seconds.\nPLACE, barco: {lugar}\nLOOK, Ana: {ana}\nCUT: hard cut.\n"
        certo("pedido com os blocos iguais passa", faltas_no_pedido(v, pedido) == [])
        certo("bloco mudado barra", any("LOOK, Ana" in f for f in faltas_no_pedido(v, pedido.replace("short black hair", "long hair"))))
        certo("pessoa fora dos blocos barra", any("LOOK, Bia" in f for f in faltas_no_pedido(v, pedido + "LOOK, Bia: a tall woman.\n")))
        certo("sem lugar barra", any("PLACE" in f for f in faltas_no_pedido(v, pedido.replace("PLACE, barco:", "WHERE:"))))
        continua = pedido.replace("hard cut.", "starts on the last frame of take 2.")
        escrever("Chegando/03/Imagens/01-primeiro-quadro.png")
        certo("continuar sem o último quadro barra", any("ultimo-quadro" in f for f in faltas_no_pedido(v, continua, v / "Chegando/03/Imagens")))
        escrever("Chegando/03/Imagens/01-ultimo-quadro-da-tomada-2.png")
        certo("continuar com o último quadro passa", faltas_no_pedido(v, continua, v / "Chegando/03/Imagens") == [])
        cab = "| " + " | ".join(COLUNAS.values()) + " |\n|" + " --- |" * len(COLUNAS) + "\n"
        linha = lambda n, emenda, e0, e1, s0, s1: f"| {n} | 1 | Ana | médio, parada | capa de chuva | {emenda} | {e0} | {e1} | {s0} | {s1} | nenhum |\n"
        certo("sem tomadas.md barra", faltas_tomadas(v))
        escrever("1 - Roteiro e documentos/" + TOMADAS, cab + linha(1, "primeira", "seca", "molhada", "calma", "com medo") + linha(2, "continua do último quadro", "seca", "molhada", "rindo", "rindo"))
        certo("estado e sentimento que pulam barram", len(faltas_tomadas(v)) == 2)
        escrever("1 - Roteiro e documentos/" + TOMADAS, cab + linha(1, "primeira", "seca", "molhada", "calma", "com medo") + linha(2, "continua do último quadro", "molhada", "molhada", "com medo", "aliviada"))
        certo("tomadas que encaixam passam", faltas_tomadas(v) == [])
        escrever("1 - Roteiro e documentos/" + TOMADAS, cab + linha(1, "primeira", "seca", "molhada", "calma", "com medo") + linha(2, "corte, passagem de tempo", "seca", "seca", "calma", "calma"))
        certo("passagem de tempo declarada passa", faltas_tomadas(v) == [])
        escrever("1 - Roteiro e documentos/" + TOMADAS, cab + linha(1, "primeira", "seca", "molhada", "calma", "com medo").replace("nenhum", ""))
        certo("sem plano B barra", any("plano B" in f for f in faltas_tomadas(v)))
        escrever("4 - Cenas geradas/cena-1-V01.mp4")
        certo("sem conferência barra", faltas_conferencia(v))
        escrever("4 - Cenas geradas/" + CONFERENCIA, "## outra cena\n")
        certo("vídeo sem seção barra", faltas_conferencia(v))
        escrever("4 - Cenas geradas/" + CONFERENCIA, "## cena-1-V01.mp4\n")
        certo("vídeo conferido passa", faltas_conferencia(v) == [])
    print("ok" if not erros else "FALHOU: " + "; ".join(erros))
    return bool(erros)


if __name__ == "__main__":
    if "--testar" in sys.argv:
        sys.exit(testar())
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    lista = tudo(Path(sys.argv[1]).expanduser())
    print("\n".join(f"FALTA: {f}" for f in lista) or "Fichas completas.")
    sys.exit(bool(lista))
