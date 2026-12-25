#!/usr/bin/env python3
"""Transcreve a fala de um vídeo ou áudio com o tempo de cada palavra, no próprio computador.

Uso:  python3 transcrever.py <video ou audio> <palavras.json> [--lingua pt] [--modelo <arquivo ou nome>]
Saída: [{"t": "palavra", "s": início em segundos, "e": fim}, ...]

Usa o whisper.cpp (whisper-cli, com um modelo ggml em ~/.cache/whisper/ ou em WHISPER_MODELO) ou, se ele não estiver
pronto, o Whisper da OpenAI (comando whisper; na primeira vez ele baixa o modelo).
Nunca grava por cima. Confira os nomes próprios: a transcrição erra.
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile


def modelo_cpp(pedido):
    escolha = pedido or os.environ.get("WHISPER_MODELO")
    if escolha:
        return escolha if os.path.isfile(escolha) else None
    achados = [a for a in glob.glob(os.path.expanduser("~/.cache/whisper/ggml-*.bin")) if "silero" not in a]
    ordem = ["large", "medium", "small", "base", "tiny"]
    return min(achados, key=lambda a: next((i for i, n in enumerate(ordem) if n in a), 9), default=None)


def transcrever(entrada, lingua="pt", modelo=None):
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "som.wav")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(entrada), "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
        cpp = modelo_cpp(modelo)
        if shutil.which("whisper-cli") and cpp:
            base = os.path.join(tmp, "saida")
            subprocess.run(["whisper-cli", "-m", cpp, "-l", lingua, "-ml", "1", "-sow", "-oj", "-of", base, "-f", wav],
                           check=True, capture_output=True)
            with open(base + ".json", encoding="utf-8", errors="replace") as f:
                trechos = json.load(f)["transcription"]
            palavras = [{"t": x["text"].strip(), "s": x["offsets"]["from"] / 1000, "e": x["offsets"]["to"] / 1000} for x in trechos]
        elif shutil.which("whisper"):
            subprocess.run(["whisper", wav, "--language", lingua, "--model", modelo or "small", "--word_timestamps", "True",
                            "--output_format", "json", "--output_dir", tmp], check=True, capture_output=True)
            with open(os.path.join(tmp, "som.json"), encoding="utf-8") as f:
                trechos = json.load(f)["segments"]
            palavras = [{"t": w["word"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3)} for s in trechos for w in s["words"]]
        else:
            sys.exit("Falta o Whisper: whisper-cli com um modelo ggml (whisper.cpp) ou o comando whisper. Veja conferir-programas.sh.")
    return [p for p in palavras if p["t"] and not p["t"].startswith("[")]


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("entrada")
    a.add_argument("saida")
    a.add_argument("--lingua", default="pt")
    a.add_argument("--modelo")
    a = a.parse_args()
    if os.path.exists(a.saida):
        sys.exit(f"Já existe: {a.saida}. Dê outro nome.")
    palavras = transcrever(a.entrada, a.lingua, a.modelo)
    with open(a.saida, "w", encoding="utf-8") as f:
        json.dump(palavras, f, ensure_ascii=False, indent=1)
    print(f"{len(palavras)} palavras em {a.saida}")
    print(" ".join(p["t"] for p in palavras))


if __name__ == "__main__":
    main()
