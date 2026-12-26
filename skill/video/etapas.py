#!/usr/bin/env python3
"""Ordem das etapas de um vídeo: o que já foi aprovado, com as palavras da pessoa, e o que ainda não pode abrir.

  python3 etapas.py estado    "<pasta do vídeo>"
  python3 etapas.py aprovar   "<pasta do vídeo>" <etapa> "<frase que a pessoa escreveu>"
  python3 etapas.py dispensar "<pasta do vídeo>" <etapa> "<frase que a pessoa escreveu>"
  python3 etapas.py deduzir   "<pasta do vídeo>" "<frase que a pessoa escreveu>"   rosto em posição sem foto real
  python3 etapas.py liberar   "<pasta do vídeo>" [imagem]     libera a geração por 30 minutos, se a ordem estiver em dia
  python3 etapas.py --testar

No video.json, "caminho":
  completo  toda cena criada por IA (filme, clipe, cena refeita ou do zero), com ou sem pessoa real: as 9 etapas, sem pular
  curto     receita pronta sem cena nova (Reels de função, carrossel, arte), animação em código, corte ou legenda de
            gravação: roteiro (1), prévia das telas (previa) e montagem
  rapido    amostra isolada, objetivo e custo em teste, conferência final sem 3D.
No completo, a etapa 2 só fecha com a lista "2 - Referências/Tenho e falta.md" e o ok da pessoa; sem ela não se
pede imagem. A frase tem de existir numa mensagem escrita pela pessoa, depois de a prova existir: aprovação não se
inventa. A frase tem de falar daquela etapa, ou responder a uma pergunta do Claude que fale dela. Só a pessoa dispensa etapa. As fichas (fichas.py) entram
na ordem: a etapa 3 só fecha com Personagens.md; a 5, com blocos-fixos.txt e tomadas.md; a 7, com a conferência de cada cena.
O ensaio é achado por "ensaio": {"nome": "...", "pasta": ".../ensaio", "ficha": "..."}.
"""
import json
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fichas  # noqa: E402

CONVERSAS = Path.home() / ".claude" / "projects"
LIBERADO = Path.home() / ".cache" / "video" / "liberado.json"
IMAGEM, VIDEO = {".png", ".jpg", ".jpeg", ".webp"}, {".mp4", ".mov"}
LISTA = "Tenho e falta.md"
NOMES = {"1": "roteiro", "2": "referências e lista", "3": "imagens que faltavam", "4": "ensaio em 3D", "5": "ficha de câmera",
         "6": "primeiros quadros", "7": "vídeos conferidos", "8": "som", "9": "montagem", "previa": "prévia das telas"}
NOMES.update({"teste": "objetivo e custo da amostra", "conferencia": "conferência da amostra"})
ORDEM = {"rapido": ["teste", "conferencia"], "completo": list("123456789"), "curto": ["1", "previa", "9"]}
SEM_OK = {"5", "teste", "conferencia"}  # vale pela prova; as outras precisam do ok
ASSUNTO = {"1": r"roteiro|historia", "2": r"referencia|foto|lista|tenho|falta", "3": r"image[mn]|roupa|rosto|personage|cenario|ficha", "4": r"\b3d\b|ensaio|boneco",
           "5": r"ficha|camera|lente", "6": r"quadro", "7": r"video|cena|tomada", "8": r"\bsom\b|voz|musica|narra|legenda",
           "9": r"montagem|final|versao", "previa": r"previa|tela", "deduzir": r"deduz|sem foto|que faltam?"}
SIM = r"\b(aprov\w*|pode|gost\w+|perfeit\w*|ok|certo|isso|segu\w+|bo[am]|otim\w*|fech\w*|sim|serve|show|manda|beleza|top|vamos)\b"
NAO = r"\bnao (gost\w+|aprov\w*|ficou|esta bom|ta bom|serve)\b"
PULAR = r"\b(pul\w+|dispens\w+|sem|nao precisa\w*|nao quero|deixa de lado)\b"
PECAS = {"ficha-de-roupa": r"ficha-de-roupa|character-sheet|model-sheet|sem-cabeca", "objetos": r"objeto|props", "lugar": r"fundo|background|ambiente|cenario|arena|lugar"}


def docs(video):
    return video / "1 - Roteiro e documentos"


def ler(video):
    try:
        return json.loads((docs(video) / "video.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def arquivos(pasta, tipos):
    return [p for p in pasta.rglob("*") if p.suffix.lower() in tipos] if pasta.is_dir() else []


def carimbo_em_dia(ficha):
    """A ficha saiu do 3D de hoje? Devolve o que está errado, ou None."""
    e = ficha.get("ensaio") or {}
    if not all(e.get(k) for k in ("nome", "pasta", "ficha")):
        return "video.json sem 'ensaio' (nome, pasta e ficha)"
    pasta, arq = Path(e["pasta"]).expanduser(), Path(e["ficha"]).expanduser()
    if not arq.is_file():
        return "a ficha tirada do 3D não existe"
    r = subprocess.run(["node", str(pasta / "scripts" / "carimbo.mjs"), e["nome"], str(arq)], capture_output=True, text=True)
    return None if r.returncode == 0 else "o 3D mudou depois da ficha: medir de novo"


def prova(video, etapa, ficha):
    """(o que falta ou None, momento da prova mais nova)."""
    momento = lambda l: max((p.stat().st_mtime for p in l), default=0)
    if etapa == "teste":
        teste = ficha.get("teste")
        if not isinstance(teste, dict) or not str(teste.get("objetivo") or "").strip():
            return "descreva o objetivo do teste", 0
        if teste.get("custo") != 0 or type(teste.get("custo")) not in (float, int):
            return "confira o custo: para gasto, use o caminho de produção e obtenha autorização", 0
        return None, 0
    if etapa == "conferencia":
        amostras = arquivos(video / "6 - Versões", VIDEO | IMAGEM | {".wav", ".mp3", ".m4a", ".html"})
        nota = docs(video) / "conferencia.md"
        if not amostras or not nota.is_file() or not nota.read_text(encoding="utf-8").strip():
            return "falta a amostra ou o registro da conferência", 0
        if nota.stat().st_mtime < momento(amostras):
            return "confira a nova amostra", 0
        return None, nota.stat().st_mtime
    if etapa == "1":
        return (None if (docs(video) / "roteiro.md").is_file() else "falta o roteiro.md"), 0
    if etapa == "2":
        l = arquivos(video / "2 - Referências", IMAGEM | VIDEO) + [p for p in arquivos(video / "Chegando", IMAGEM | VIDEO) if "Resultado" not in p.parts]
        lista = video / "2 - Referências" / LISTA
        if not lista.is_file():
            return f"falta a lista '{LISTA}' em '2 - Referências' (o que a pessoa tem e o que falta)", 0
        return (None if l else "nenhuma referência na pasta"), lista.stat().st_mtime
    if etapa == "3":
        l = [p for p in arquivos(video / "Chegando", IMAGEM) if "Resultado" in p.parts] or arquivos(video / "2 - Referências", IMAGEM)
        return (None if l else "nenhuma imagem"), momento(l)
    if etapa == "4":
        l = arquivos(video / "3 - Ensaio em 3D", VIDEO)
        return (None if l else "falta o vídeo do ensaio em '3 - Ensaio em 3D'"), momento(l)
    if etapa == "5":
        return (carimbo_em_dia(ficha) or next(iter(fichas.faltas_blocos(video) + fichas.faltas_tomadas(video)), None)), 0
    if etapa == "6":
        l = arquivos(video / "2 - Referências" / "6 - Primeiros quadros", IMAGEM)
        return (None if l else "falta imagem em '6 - Primeiros quadros'"), momento(l)
    if etapa == "7":
        l = arquivos(video / "4 - Cenas geradas", VIDEO)
        return (None if l else "nenhum vídeo em '4 - Cenas geradas'"), momento(l)
    if etapa == "8":
        return (None if any((video / "5 - Som e legenda").rglob("*.*")) else "nada em '5 - Som e legenda'"), 0
    l = [p for p in (video / "6 - Versões").rglob("*") if p.suffix.lower() in VIDEO | IMAGEM | {".html"}] if (video / "6 - Versões").is_dir() else []
    if etapa == "previa":
        l = [p for p in l if re.search(r"previa|telas", simples(p.name))]
    return (None if l else f"falta o arquivo da {NOMES[etapa]} em '6 - Versões'"), momento(l)


def simples(t):
    return " ".join(unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower().split())


def mensagens(arquivo):
    """(momento, texto) do que a pessoa escreveu. Resultado de ferramenta, aviso automático e texto do Claude ficam de fora."""
    with open(arquivo, encoding="utf-8", errors="replace") as f:
        for linha in f:
            if '"human"' not in linha and '"queued_command"' not in linha:
                continue
            try:
                d = json.loads(linha)
            except ValueError:
                continue
            if d.get("isSidechain"):
                continue
            if d.get("type") == "user" and (d.get("origin") or {}).get("kind") == "human":
                c = (d.get("message") or {}).get("content")
            elif d.get("type") == "attachment" and (d.get("attachment") or {}).get("type") == "queued_command":
                c = d["attachment"].get("prompt")
            else:
                continue
            partes = [c] if isinstance(c, str) else [b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text"]
            texto = "\n".join(p for p in partes if not p.lstrip().startswith(("<", "[SYSTEM", "[Image")))
            if texto.strip():
                yield datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")).timestamp(), texto


def achar_frase(frase, depois_de=0, so=None):
    """A mensagem mais nova da pessoa com a frase, escrita depois da prova."""
    alvo, achada = simples(frase), None
    if not alvo:
        return None
    limite = time.time() - 15 * 86400
    for a in ([so] if so else [p for p in CONVERSAS.glob("*/*.jsonl") if p.stat().st_mtime > limite]):
        for quando, texto in mensagens(a):
            if re.search(rf"(?<!\w){re.escape(alvo)}(?!\w)", simples(texto)) and quando > depois_de and (not achada or quando > achada[0]):
                achada = (quando, str(a), texto)
    return achada


def pergunta_antes(arquivo, momento):
    """As linhas com pergunta da última mensagem do Claude antes do ok."""
    ultima = (0, "")
    with open(arquivo, encoding="utf-8", errors="replace") as f:
        for linha in f:
            if '"assistant"' not in linha:
                continue
            try:
                d = json.loads(linha)
                quando = datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")).timestamp()
            except (ValueError, KeyError):
                continue
            c = (d.get("message") or {}).get("content")
            if d.get("type") != "assistant" or d.get("isSidechain") or not isinstance(c, list) or not ultima[0] <= quando < momento:
                continue
            texto = "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text")
            if texto.strip():
                ultima = (quando, texto)
    return simples("\n".join(l for l in ultima[1].splitlines() if "?" in l))


def sentido_errado(etapa, frase, onde, achada):
    """Por que a frase não serve, ou None. Existir não basta: ela tem de dizer aquilo, daquela etapa."""
    f, nome = simples(frase), "deduzir a posição" if etapa == "deduzir" else NOMES[etapa]
    if onde == "dispensas":
        return None if re.search(PULAR, f) and re.search(ASSUNTO[etapa], f) else f"a frase não diz para pular: {nome}. Perguntar à pessoa"
    if re.search(NAO, simples(achada[2])):
        return "a mensagem recusa, não aprova"
    if not re.search(SIM, f) and etapa != "deduzir":
        return "a frase não é um ok"
    if not re.search(ASSUNTO[etapa], f) and not re.search(ASSUNTO[etapa], pergunta_antes(achada[1], achada[0])):
        return f"nem a frase nem a pergunta antes dela falam de: {nome}. Perguntar à pessoa"
    return None


def pecas_que_faltam(video, ficha):
    """Antes de fechar as imagens: ficha de roupa de cada pessoa, objetos e lugar."""
    if ficha.get("caminho") != "completo" or not ficha.get("personagens"):
        return []
    livres = {k for k, v in (ficha.get("pecas_dispensadas") or {}).items() if len(str(v)) >= 15}
    nome = lambda p: re.sub(r"[^a-z0-9]+", "-", simples(str(p.relative_to(video))))
    nomes = [nome(p) for d in ("2 - Referências", "Chegando") for p in arquivos(video / d, IMAGEM) if d[0] == "2" or "Resultado" in p.parts]
    faltas = [f"falta: {p}" for p in ("objetos", "lugar") if p not in livres and not any(re.search(PECAS[p], n) for n in nomes)]
    if "ficha-de-roupa" not in livres:
        faltas += [f"falta: ficha de roupa de {q}" for q in ficha["personagens"]
                   if not any(re.sub(r"[^a-z0-9]+", "-", simples(q)) in n and re.search(PECAS["ficha-de-roupa"], n) for n in nomes)]
    return faltas


def falta_na_etapa(video, etapa, ficha):
    if etapa in ("teste", "conferencia"):
        return prova(video, etapa, ficha)[0]
    d = (ficha.get("dispensas") or {}).get(etapa)
    a = (ficha.get("aprovacoes") or {}).get(etapa)
    registro = d or a
    if registro:
        if not registro.get("conversa"):
            return "ok escrito à mão no video.json: anotar com o etapas.py"
        conversa = Path(registro["conversa"])
        if conversa.is_file() and not achar_frase(registro.get("palavras", ""), so=conversa):
            return "o ok anotado não existe na conversa"
        if d and conversa.is_file() and sentido_errado(etapa, d["palavras"], "dispensas", None):
            return "a dispensa anotada não diz para pular esta etapa"
    if d:
        return None
    falta, quando = prova(video, etapa, ficha)
    if falta or etapa in SEM_OK:
        return falta
    if not a:
        return "falta o ok da pessoa"
    # A lista da etapa 2 é viva (ganha marcas conforme as imagens chegam): depois do ok, mudar nela não reabre a etapa.
    return "mudou depois do ok: mostrar de novo" if etapa != "2" and quando > a.get("momento", 0) + 1 else None


def pendentes(video, ate=None, antes_de=None):
    """O que falta até a etapa `ate` (inclusive) ou antes da `antes_de`. Lista vazia: pode seguir."""
    ficha = ler(video)
    ordem = ORDEM.get(ficha.get("caminho"))
    if not ordem:
        return ["video.json sem 'caminho' (rapido, curto ou completo)"]
    fim = ordem.index(antes_de) if antes_de else ordem.index(ate) + 1
    lista = [(e, falta_na_etapa(video, e, ficha)) for e in ordem[:fim]]
    return [f"etapa {e} ({NOMES[e]}): {f}" for e, f in lista if f]


def para_gerar(video, tipo):
    """O que falta para pedir `tipo`: imagem, quadro (primeiro quadro) ou video."""
    caminho = ler(video).get("caminho")
    if caminho == "rapido":
        return pendentes(video, ate="teste")
    curto = caminho == "curto"
    return pendentes(video, ate={"imagem": "1" if curto else "2", "quadro": "1" if curto else "5", "video": "previa" if curto else "6"}[tipo])


def registrar(video, etapa, frase, onde):
    ficha = ler(video)
    ordem = ORDEM.get(ficha.get("caminho"))
    if onde == "deduzidas":
        achada = achar_frase(frase)
        ruim = sentido_errado("deduzir", frase, onde, achada) if achada else "não achei essa frase numa mensagem da pessoa"
        if ruim:
            return [ruim]
        ficha[onde] = {"palavras": frase, "momento": achada[0], "conversa": achada[1]}
        (docs(video) / "video.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return []
    if not ordem or etapa not in ordem:
        return [f"a etapa {etapa} não existe no caminho '{ficha.get('caminho')}'"]
    if etapa in ("teste", "conferencia"):
        return ["no teste rápido, registre a prova e use estado"]
    antes = pendentes(video, antes_de=etapa)
    if antes:
        return ["antes dela falta: " + "; ".join(antes)]
    falta, quando = (None, 0) if onde == "dispensas" else prova(video, etapa, ficha)
    if falta:
        return [falta]
    achada = achar_frase(frase, quando)
    if not achada:
        return ["não achei essa frase numa mensagem da pessoa escrita depois de a prova existir"]
    ruim = sentido_errado(etapa, frase, onde, achada)
    pecas = []
    if onde == "aprovacoes" and etapa == "3":
        pecas = pecas_que_faltam(video, ficha) + (fichas.faltas_personagens(video) if ficha.get("personagens") else [])
    if onde == "aprovacoes" and etapa == "7":
        pecas = fichas.faltas_conferencia(video)
    if ruim or pecas:
        return [ruim] if ruim else pecas
    ficha.setdefault(onde, {})[etapa] = {"palavras": frase, "data": datetime.fromtimestamp(achada[0]).strftime("%d/%m/%Y %H:%M"),
                                         "momento": achada[0], "conversa": achada[1]}
    if etapa.isdigit():
        ficha["etapa"] = max(int(ficha.get("etapa") or 0), int(etapa) + 1)
    (docs(video) / "video.json").write_text(json.dumps(ficha, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return []


def testar():
    global CONVERSAS
    erros = []
    certo = lambda nome, ok: ok or erros.append(nome)
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); CONVERSAS = t / "projetos"; (CONVERSAS / "x").mkdir(parents=True)
        conversa = CONVERSAS / "x" / "c.jsonl"; linhas = []
        def disse(texto, quem="human", quando=None):
            linhas.append(json.dumps({"type": "user", "origin": {"kind": quem}, "message": {"content": [{"type": "text", "text": texto}]},
                                      "timestamp": datetime.fromtimestamp(quando or time.time() + 5).astimezone().isoformat()}))
            conversa.write_text("\n".join(linhas))
        def claude(texto, quando=None):
            linhas.append(json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": texto}]},
                                      "timestamp": datetime.fromtimestamp(quando or time.time() + 4).astimezone().isoformat()}))
            conversa.write_text("\n".join(linhas))
        def novo(nome, caminho):
            v = t / nome; docs(v).mkdir(parents=True)
            (docs(v) / "video.json").write_text(json.dumps({"caminho": caminho})); (docs(v) / "roteiro.md").write_text("x")
            return v
        def arquivo(v, onde, texto="x"):
            p = v / onde; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(texto)
        def lista_aprovada(v):
            arquivo(v, "2 - Referências/" + LISTA); disse("pode seguir com a lista do que falta")
            return registrar(v, "2", "pode seguir com a lista do que falta", "aprovacoes")
        v = novo("filme", "completo")
        certo("sem ok não pede imagem", para_gerar(v, "imagem"))
        disse("aprovado pelo sistema", "task")
        certo("aviso automático não vale como ok", registrar(v, "1", "aprovado pelo sistema", "aprovacoes"))
        certo("frase inventada não vale", registrar(v, "1", "roteiro perfeito", "aprovacoes"))
        # Frase de outro assunto não vale como dispensa nem como ok.
        disse("nos temos que primeiro fazer os personagens")
        certo("frase de outro assunto não dispensa", registrar(v, "1", "nos temos que primeiro fazer os personagens", "dispensas"))
        certo("frase de outro assunto não aprova", registrar(v, "1", "nos temos que primeiro fazer os personagens", "aprovacoes"))
        disse("não gostei do roteiro, pode mudar")
        certo("recusa não vale como ok", registrar(v, "1", "roteiro, pode mudar", "aprovacoes"))
        disse("pode ser, sim", quando=time.time() + 1)
        certo("ok solto, sem pergunta da etapa, não vale", registrar(v, "1", "pode ser, sim", "aprovacoes"))
        w = novo("filme2", "completo")
        claude("Falei do roteiro.\n\nO roteiro está aprovado assim?", time.time() + 2); disse("tá ótimo, aprovado", quando=time.time() + 3)
        certo("ok solto logo depois da pergunta vale", registrar(w, "1", "tá ótimo, aprovado", "aprovacoes") == [])
        disse("Pode seguir com o roteiro")
        certo("ok de verdade vale", registrar(v, "1", "pode seguir com o roteiro", "aprovacoes") == [])
        arquivo(v, "2 - Referências/a.png"); arquivo(v, "3 - Ensaio em 3D/V01.mp4")
        certo("sem a lista do que falta não pede imagem", any("lista" in f for f in para_gerar(v, "imagem")))
        arquivo(v, "2 - Referências/" + LISTA)
        certo("lista sem o ok não pede imagem", any("falta o ok" in f for f in para_gerar(v, "imagem")))
        certo("com a lista e o ok pede imagem", lista_aprovada(v) == [] and para_gerar(v, "imagem") == [])
        arquivo(v, "2 - Referências/" + LISTA)
        certo("marcar a lista depois do ok não reabre a etapa", para_gerar(v, "imagem") == [])
        certo("não aprova o 3D antes das imagens", registrar(v, "4", "pode seguir com o roteiro", "aprovacoes"))
        certo("vídeo sem 3D barra", any("3D" in f for f in para_gerar(v, "video")))
        disse("imagens boas", quando=time.time() - 9999)
        certo("ok mais velho que a prova não vale", registrar(v, "3", "imagens boas", "aprovacoes"))
        disse("gostei das imagens")
        certo("aprova as imagens", registrar(v, "3", "gostei das imagens", "aprovacoes") == [])
        disse("pode pular essa parte aí")
        certo("dispensa sem dizer a etapa não vale", registrar(v, "4", "pode pular essa parte aí", "dispensas"))
        disse("nesse aqui pode pular o 3D")
        certo("só a pessoa dispensa", registrar(v, "4", "não precisa de 3D", "dispensas") and registrar(v, "4", "pode pular o 3D", "dispensas") == [])
        rapido = novo("amostra", "rapido")
        certo("rápido sem objetivo barra", para_gerar(rapido, "video"))
        teste = {"objetivo": "avaliar movimento", "custo": 1}
        ficha = {"caminho": "rapido", "teste": teste}
        arquivo(rapido, "1 - Roteiro e documentos/video.json", json.dumps(ficha))
        certo("rápido pago barra", para_gerar(rapido, "imagem"))
        teste["custo"] = 0
        arquivo(rapido, "1 - Roteiro e documentos/video.json", json.dumps(ficha))
        certo("rápido local sem roteiro passa", not para_gerar(rapido, "video"))
        certo("rápido exige conferência", pendentes(rapido, ate="conferencia"))
        arquivo(rapido, "6 - Versões/teste.wav")
        arquivo(rapido, "1 - Roteiro e documentos/conferencia.md", "pronúncia conferida")
        certo("rápido conferido", not pendentes(rapido, ate="conferencia"))
        c = novo("reels", "curto")
        registrar(c, "1", "pode seguir com o roteiro", "aprovacoes")
        certo("curto sem prévia barra", para_gerar(c, "video"))
        arquivo(c, "6 - Versões/Prévia das telas.html"); disse("a prévia ficou boa")
        ficha = ler(c); ficha["aprovacoes"]["previa"] = {"palavras": "ok", "momento": 9e12}
        (docs(c) / "video.json").write_text(json.dumps(ficha))
        certo("ok escrito à mão não vale", para_gerar(c, "video"))
        certo("curto passa sem 3D", registrar(c, "previa", "a prévia ficou boa", "aprovacoes") == [] and para_gerar(c, "video") == [])
        certo("sem caminho barra", para_gerar(novo("z", ""), "video"))
        f = novo("pecas", "completo"); ficha = ler(f); ficha["personagens"] = ["ana"]; ficha["dispensas"] = {}
        (docs(f) / "video.json").write_text(json.dumps(ficha)); disse("roteiro aprovado"); registrar(f, "1", "roteiro aprovado", "aprovacoes")
        arquivo(f, "2 - Referências/ana-frente.png"); lista_aprovada(f); disse("imagens aprovadas", quando=time.time() + 60)
        certo("sem ficha de roupa, objetos, lugar e Personagens.md não fecha as imagens", len(registrar(f, "3", "imagens aprovadas", "aprovacoes")) == 4)
        for n in ("ana-ficha-de-roupa.png", "objetos.png", "3 - Fundos da cena/a.png"):
            arquivo(f, "2 - Referências/" + n)
        certo("sem os traços fixos da pessoa não fecha as imagens", any("Personagens" in x for x in registrar(f, "3", "imagens aprovadas", "aprovacoes")))
        arquivo(f, "2 - Referências/" + fichas.PERSONAGENS, "## Ana\n" + "".join(f"- {x}: como na foto\n" for x in fichas.TRACOS[:-1]) + f"- {fichas.TRACOS[-1]}: nenhuma\n")
        certo("com as três peças fecha", registrar(f, "3", "imagens aprovadas", "aprovacoes") == [])
        certo("rosto deduzido exige frase que diga isso", registrar(f, "deduzir", "imagens aprovadas", "deduzidas"))
        disse("pode deduzir as posições que faltam")
        certo("rosto deduzido com o ok vale", registrar(f, "deduzir", "pode deduzir as posições que faltam", "deduzidas") == [])
    print("ok" if not erros else "FALHOU: " + "; ".join(erros))
    return bool(erros)


def main(args):
    if "--testar" in args:
        return testar()
    if len(args) < 2 or args[0] not in ("estado", "aprovar", "dispensar", "deduzir", "liberar"):
        sys.exit(__doc__)
    video = Path(args[1]).expanduser().resolve()
    if args[0] in ("aprovar", "dispensar"):
        faltas = registrar(video, args[2], args[3], "aprovacoes" if args[0] == "aprovar" else "dispensas")
        print("\n".join(f"NÃO: {f}" for f in faltas) or f"Anotado: etapa {args[2]} ({NOMES[args[2]]}).")
    elif args[0] == "deduzir":
        faltas = registrar(video, "deduzir", args[2], "deduzidas")
        print("\n".join(f"NÃO: {f}" for f in faltas) or "Anotado: posição sem foto real pode ser deduzida.")
    elif args[0] == "liberar":
        tipo = "imagem" if args[2:] == ["imagem"] else "video"
        faltas = para_gerar(video, tipo)
        if not faltas:
            LIBERADO.parent.mkdir(parents=True, exist_ok=True)
            LIBERADO.write_text(json.dumps({"pasta": str(video), "tipo": tipo, "ate": time.time() + 1800}))
        print("\n".join(f"NÃO: {f}" for f in faltas) or "Liberado por 30 minutos.")
    else:
        ficha, faltas = ler(video), []
        for e in ORDEM.get(ficha.get("caminho"), []):
            f = falta_na_etapa(video, e, ficha)
            r = (ficha.get("dispensas") or {}).get(e) or (ficha.get("aprovacoes") or {}).get(e) or {}
            print(f"{e:>6} {NOMES[e]:22s} {'FALTA: ' + f if f else 'ok ' + (r.get('data', '') + ' “' + r['palavras'] + '”' if r else '(prova conferida)')}")
        if ficha.get("caminho") not in ORDEM:
            print("video.json sem 'caminho'"); faltas = [1]
    return bool(faltas)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
