"""Falha se alguma cena em que a pessoa aparece falando continua mais de 0,2 s depois do fim da voz daquele trecho.
Motivo: a Higgsfield recebe a fala completada com silêncio até segundo inteiro e, nesse silêncio, inventa movimento
de boca ("boca falando sem voz"). Uso: python3 conferir_boca_muda.py index.html  (código de saída 1 = erro)"""
import re, subprocess, sys
html = open(sys.argv[1]).read()
def fim_da_voz(mp3):
    # só conta o silêncio que vai até o fim do arquivo: uma pausa no meio da fala não é o fim
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', mp3, '-af', 'silencedetect=noise=-40dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3], capture_output=True, text=True).stdout)
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    if ini and (len(fim) < len(ini) or fim[-1] >= dur - 0.05):
        return ini[-1]
    return dur
erros = 0
for m in re.finditer(r'<video id="s(\d)v"[^>]*data-start="([\d.]+)"[^>]*data-duration="([\d.]+)"', html):
    n, ini, D = int(m.group(1)), float(m.group(2)), float(m.group(3))
    a = re.search(rf'<audio id="a{n}"[^>]*src="([^"]+)"[^>]*data-start="([\d.]+)"', html)
    fim_voz = float(a.group(2)) + fim_da_voz(a.group(1))
    sobra = ini + D - fim_voz
    ok = sobra <= 0.2
    erros += not ok
    print(f'trecho {n}: voz termina em {fim_voz:5.2f} s, cena dela vai até {ini + D:5.2f} s -> boca sem voz por {max(sobra, 0):.2f} s {"OK" if ok else "ERRO"}')
sys.exit(1 if erros else 0)
