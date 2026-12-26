#!/usr/bin/env python3
"""Trava do pedido de vídeo de IA: recusa o pedido sem a ficha completa, antes de gastar crédito.

Uso:   python3 conferir-pedido.py <pedido.txt> [pasta das imagens]   (sai com 1 se faltar algo)
Teste: python3 conferir-pedido.py --testar
O molde e a origem de cada número: ficha-de-plano.md.
"""
import re
import sys
from pathlib import Path

GERAIS = {
    "STYLE AND LIGHT": "estilo, hora do dia, de onde vem a luz, cor",
    "IMAGES": "a função de cada imagem",
    "LOOK": "os traços fixos de cada pessoa (pele, cabelo, barba, maquiagem, marcas), copiados dos blocos fixos; ou que não há ninguém",
    "PLACE": "o lugar, copiado dos blocos fixos",
    "FEELING": "o que se sente, a força de 1 a 5, o que causa, o segundo em que muda e para onde a pessoa olha",
    "BODY": "postura, peso, respiração, o que se mexe primeiro",
    "WEATHER AND STATE": "chuva ou tempo seco, e o corpo: seco ou molhado, suado, sujo, ofegante",
    "WIND AND CLOTH": "força e direção do vento, roupa, capa, cabelo",
    "FX": "fogo, água, fumaça, explosão, poeira: tamanho, direção e duração; ou que não há",
    "SOUND": "o que se ouve, ou que não tem música nem fala",
    "LIMITS": "o que não pode aparecer",
}
POR_PLANO = {
    "LENS": "lente em mm, foco e fundo",
    "CAMERA": "altura, distância, ângulo, movimento e tremor",
    "FRAME": "tamanho e lugar da pessoa no começo e no fim",
    "ACTION": "o que acontece, segundo a segundo",
    "CUT": "como emenda na tomada anterior e na seguinte, e a direção na tela",
}
OLHAR = r"\b(eyes?|looks?|looking|gaze|stares?|glances?)\b"
DEFEITOS = r"double chin|thick neck|fat face|chubby|overweight|big belly|saggy"
SEGUNDOS = r"\d+(?:\.\d+)?\s*(?:s\s*)?(?:to|-|–)\s*\d+(?:\.\d+)?"


def campo(texto, nome):
    """Texto depois de `NOME:` ou `NOME,` até o próximo título em maiúsculas; None se não existe."""
    m = re.search(rf"^{nome}\b[^:\n]*:(.*?)(?=^[A-Z][A-Z ]+[^:\na-z]*(?:\d|:|,)|\Z)", texto, re.M | re.S)
    return m.group(1).strip() if m else None


def conferir(texto, imagens=None):
    faltas = []
    partes = re.split(r"(?m)^(?=SHOT \d+)", texto)
    planos = [p for p in partes if p.startswith("SHOT ")]
    geral = "\n".join(p for p in partes if not p.startswith("SHOT ")) + "\n" + (planos[-1] if planos else "")
    for nome, oque in GERAIS.items():
        valor = campo(geral, nome) or ""
        if len(valor) < 15:
            faltas.append(f"falta {nome}: {oque}")
        elif nome == "FEELING" and not re.search(r"\d", valor):
            faltas.append("FEELING sem o segundo em que o sentimento muda")
        elif nome == "FEELING" and not re.search(OLHAR, valor, re.I) and not re.search(r"\bno (person|people|one)\b", campo(geral, "LOOK") or "", re.I):
            faltas.append("FEELING sem dizer para onde a pessoa olha")
    for i, plano in enumerate(planos or [texto], 1):
        onde = plano.split("\n", 1)[0][:12].rstrip(",: ") if planos else "plano único"
        for nome, oque in POR_PLANO.items():
            valor = campo(plano, nome)
            if len(valor or "") < 8:
                faltas.append(f"{onde}: falta {nome}: {oque}")
            elif nome == "LENS" and not re.search(r"\b\d{2,3}\s?mm\b", valor):
                faltas.append(f"{onde}: LENS sem o número em mm")
            elif nome == "ACTION" and not re.search(SEGUNDOS, valor):
                faltas.append(f"{onde}: ACTION sem os segundos (ex.: 1.2 to 2.0)")
    if imagens is not None:
        # Lê "Image 4", "Images 5 to 17" e "Images 18, 19 and 20".
        grupos = re.findall(r"\bImages? (\d+(?:(?:\s*,\s*|\s*,?\s*(?:to|and|-)\s*)\d+)*)", texto)
        citadas = [int(n) for g in grupos for n in re.findall(r"\d+", g)]
        maior = max(citadas, default=0)
        if maior != imagens:
            faltas.append(f"o texto cita até a imagem {maior} e a pasta tem {imagens}: a ordem trocaria")
    if re.search(DEFEITOS, texto, re.I):
        faltas.append("o pedido descreve um defeito do rosto ou do corpo: a IA aumenta; tirar")
    return faltas


COMPLETO = """STYLE AND LIGHT: photorealistic live-action film, late afternoon, warm low sun from the right.
IMAGES: Image 1 is the opening frame. Images 2 to 9 are his real face.
LOOK, hero: a man of 40, light skin with natural texture, short dark hair, clean shaven.
PLACE, cliff: a grassy cliff above the sea, no buildings.
FEELING: calm, 2 of 5, at first; decision at 3.0 s, when he hears the call. His eyes go from the sun to the horizon.
BODY: he breathes in, the chest rises before the chin.
WEATHER AND STATE: dry afternoon, no rain. Skin dry, clean, rested.
WIND AND CLOTH: light wind from the left, the cape lifts once.
FX: none in this shot.
SHOT 1, 0 to 4 s
LENS: 85 mm, shallow focus, background soft.
CAMERA: eye level, 2.2 m away, handheld, breathing.
FRAME: head and shoulders, face at the left third.
ACTION: 0 to 1.6 he looks at the sun. 1.6 to 2.1 the eyes close.
CUT: first take, opens on a hard cut; ends still, facing right, ready for a hard cut.
SOUND: only wind, no music, no voice.
LIMITS: no text, no logos, one man only.
"""


def testar():
    dois = COMPLETO.replace("SOUND:", "SHOT 2, 4 to 8 s\nLENS: 24 mm, everything sharp.\nCAMERA: ground level, locked off.\nFRAME: full body, small.\nACTION: 4.0 to 5.0 he jumps.\nCUT: starts on the last frame of shot 1, leaves the frame upward.\nSOUND:")
    casos = [
        ("completo", COMPLETO, 0),
        ("dois planos completos", dois, 0),
        ("sem lente", re.sub(r"LENS:.*\n", "", COMPLETO), 1),
        ("lente sem número", COMPLETO.replace("85 mm", "telephoto lens"), 1),
        ("segundo plano sem lente", dois.replace("LENS: 24 mm, everything sharp.\n", ""), 1),
        ("ação sem segundos", COMPLETO.replace("0 to 1.6 he", "he").replace("1.6 to 2.1 the", "the"), 1),
        ("sem vento", re.sub(r"WIND AND CLOTH:.*\n", "", COMPLETO), 1),
        ("sem sentimento", re.sub(r"FEELING:.*\n", "", COMPLETO), 1),
        ("sentimento sem segundo", COMPLETO.replace("2 of 5, at first; decision at 3.0 s", "at first; then decision"), 1),
        ("sentimento sem olhar", COMPLETO.replace(" His eyes go from the sun to the horizon.", ""), 1),
        ("cena sem gente não pede olhar", re.sub(r"LOOK, hero:.*\n", "LOOK: no person in this shot.\n", COMPLETO).replace(" His eyes go from the sun to the horizon.", ""), 0),
        ("sem aparência", re.sub(r"LOOK, hero:.*\n", "", COMPLETO), 1),
        ("sem lugar", re.sub(r"PLACE, cliff:.*\n", "", COMPLETO), 1),
        ("sem clima e estado", re.sub(r"WEATHER AND STATE:.*\n", "", COMPLETO), 1),
        ("sem efeitos", re.sub(r"FX:.*\n", "", COMPLETO), 1),
        ("sem emenda", re.sub(r"CUT:.*\n", "", COMPLETO), 1),
        ("com defeito escrito", COMPLETO + "no double chin\n", 1),
        ("texto solto", "A man flies over the sea, cinematic.", 16),
    ]
    erros = 0
    for nome, texto, esperado in casos:
        achou = conferir(texto)
        ok = len(achou) == esperado
        erros += not ok
        print("ok    " if ok else "ERRO  ", nome, "" if ok else f"esperava {esperado}, veio {achou}")
    for nome, quantas, esperado in [("imagens certas", 9, 0), ("imagem faltando", 8, 1), ("lista com vírgula", 12, 0)]:
        texto = COMPLETO.replace("his real face.", "his real face. Images 10, 11 and 12 are the suit.") if quantas == 12 else COMPLETO
        ok = len(conferir(texto, quantas)) == esperado
        erros += not ok
        casos.append(nome)
        print("ok    " if ok else "ERRO  ", nome)
    print(f"{len(casos) - erros} de {len(casos)}")
    return erros


if __name__ == "__main__":
    if sys.argv[1:] == ["--testar"]:
        sys.exit(1 if testar() else 0)
    if len(sys.argv) not in (2, 3):
        sys.exit("uso: conferir-pedido.py <pedido.txt> [pasta das imagens] | --testar")
    quantas = None
    if len(sys.argv) == 3:
        quantas = sum(a.suffix.lower() in (".jpg", ".png") for a in Path(sys.argv[2]).iterdir())
    faltas = conferir(Path(sys.argv[1]).read_text(encoding="utf-8"), quantas)
    if faltas:
        print("PEDIDO INCOMPLETO, não gerar:")
        print("\n".join(f"  - {f}" for f in faltas))
        sys.exit(1)
    print("pedido completo")
