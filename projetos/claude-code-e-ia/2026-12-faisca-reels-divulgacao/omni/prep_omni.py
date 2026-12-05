# Prepara os trechos do Omni para o gerar.py: corta no fim da fala, acelera 1,2x,
# grava v<n>_k.mp4 (imagem), l<n>.mp3 (voz) e dados/palavras-keren.json (tempo das palavras, texto do roteiro).
import subprocess, json, re, os, sys, difflib, importlib.util
# Uso: python3 prep_omni.py <pasta de trabalho> <velocidade>
R = os.path.expanduser('~/Downloads/Estúdio/Claude Code e IA/2026-12 Reels faisca-reels')
W = os.path.abspath(sys.argv[1]); RAS = f'{R}/3 Terracota - voz dela/trechos'
VEL = float(sys.argv[2]); SOBRA = 0.45   # segundos de silêncio deixados depois da fala (antes de acelerar)
MODEL = os.path.expanduser('~/.cache/whisper/ggml-small.bin')
def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
def fim_fala(f):
    r = sh('ffmpeg', '-v', 'info', '-i', f, '-af', 'silencedetect=noise=-35dB:d=0.25', '-f', 'null', '-').stderr
    tot = float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout)
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    # só o silêncio que vai até o fim do arquivo conta como fim da fala
    if ini and (len(fim) < len(ini) or fim[-1] >= tot - 0.05): return ini[-1], tot
    return tot, tot
# falas do roteiro (as legendas), na mesma ordem do gerar.py
src = open(f'{W}/gerar.py').read()
legs = [re.findall(r"'((?:[^'\\]|\\.)*)'", m) for m in re.findall(r'legs=\[(.*?)\]', src)]
limpa = lambda s: re.sub(r'<[^>]+>', '', s)
norm = lambda s: re.sub(r'[^\wà-ú]', '', s.lower())
todas = []
for n in range(1, 8):
    f = [x for x in os.listdir(RAS) if x.startswith(f'T{n} ')][0]; F = f'{RAS}/{f}'
    ff, tot = fim_fala(F); corte = min(tot, ff + SOBRA)
    v = f'{W}/assets/video/v{n}_k.mp4'; a = f'{W}/assets/audio/l{n}.mp3'
    sh('ffmpeg', '-v', 'error', '-y', '-t', f'{corte:.3f}', '-i', F, '-filter_complex', f'[0:v]setpts=PTS/{VEL}[v];[0:a]atempo={VEL}[a]', '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-an', v)
    sh('ffmpeg', '-v', 'error', '-y', '-t', f'{corte:.3f}', '-i', F, '-af', f'atempo={VEL}', '-vn', '-c:a', 'libmp3lame', '-q:a', '2', a)
    wav = f'/tmp/omni_l{n}.wav'; sh('ffmpeg', '-v', 'error', '-y', '-i', a, '-ar', '16000', '-ac', '1', wav)
    out = sh('whisper-cli', '-m', MODEL, '-l', 'pt', '-ml', '1', '-sow', '-oj', '-of', f'/tmp/omni_l{n}', '-f', wav)
    js = json.load(open(f'/tmp/omni_l{n}.json'))
    ws = [dict(t=s['text'].strip(), s=s['offsets']['from'] / 1000, e=s['offsets']['to'] / 1000) for s in js['transcription'] if s['text'].strip()]
    rot = [w for lg in legs[n - 1] for w in limpa(lg).split()]
    a_ = [norm(w['t']) for w in ws]; b_ = [norm(w) for w in rot]
    sm = difflib.SequenceMatcher(None, a_, b_, autojunk=False)
    tempos = [None] * len(rot)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
            for k in range(j2 - j1): tempos[j1 + k] = (ws[i1 + k]['s'], ws[i1 + k]['e'])
        elif tag == 'replace' and i2 > i1:
            s0, e0 = ws[i1]['s'], ws[i2 - 1]['e']; q = j2 - j1
            for k in range(q): tempos[j1 + k] = (s0 + (e0 - s0) * k / q, s0 + (e0 - s0) * (k + 1) / q)
    for k in range(len(rot)):   # palavras sem tempo: interpolar entre vizinhas
        if tempos[k] is None:
            p = next((tempos[i] for i in range(k - 1, -1, -1) if tempos[i]), (0, 0))
            tempos[k] = (p[1], p[1])
    pal = [dict(t=w, s=round(s, 3), e=round(e, 3)) for w, (s, e) in zip(rot, tempos)]
    todas.append(pal)
    falta = sum(1 for o in sm.get_opcodes() if o[0] != 'equal')
    print(f'trecho {n}: fala acaba {ff:.2f}s, corte {corte:.2f}s -> {corte/VEL:.2f}s | whisper {len(ws)} palavras, roteiro {len(rot)}, diferenças {falta}')
    print('   whisper:', ' '.join(w['t'] for w in ws))
json.dump(todas, open(f'{W}/dados/palavras-keren.json', 'w'), ensure_ascii=False)
