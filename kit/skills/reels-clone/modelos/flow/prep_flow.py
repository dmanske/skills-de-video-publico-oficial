# Prepara os vídeos da apresentadora gerados no Google Flow (Omni) para a montagem final do esboco/gerar.py.
#
# Cada trecho do Flow já vem com a voz do próprio vídeo. Este script, para cada cena:
#   1. acha onde a fala termina (só o silêncio que vai até o fim do arquivo conta; pausa no meio da fala não é o fim)
#      e corta ali + SOBRA segundos;
#   2. acelera imagem e voz juntas (o Omni fala devagar; 1,2x a 1,3x deixa no ritmo de Reels);
#   3. grava assets/video/v<n>.mp4 (só imagem) e assets/audio/l<n>.mp3 (a voz), que o gerar.py já usa;
#   4. transcreve a voz com tempo por palavra (Whisper) e casa com as legendas do cenas.json, gravando
#      dados/palavras.json: cada frase da legenda entra no tempo da primeira palavra dela.
#
# Uso:  python3 prep_flow.py <pasta do esboço> <pasta com os trechos do Flow> [velocidade, padrão 1.2]
#   - os trechos devem se chamar T1….mp4, T2….mp4… na ordem das cenas do cenas.json (um por cena)
#   - precisa de ffmpeg, whisper-cli e o modelo ~/.cache/whisper/ggml-small.bin (vem com a skill editonny)
# Depois:  python3 gerar.py <formato> <tema> final   e   npx hyperframes render
import subprocess, json, re, os, sys, difflib, tempfile

if len(sys.argv) < 3:
    sys.exit(__doc__ or 'uso: python3 prep_flow.py <pasta do esboço> <pasta dos trechos> [velocidade]')
W = os.path.abspath(sys.argv[1]); TRECHOS = os.path.abspath(sys.argv[2])
VEL = float(sys.argv[3]) if len(sys.argv) > 3 else 1.2
SOBRA = 0.45   # segundos de silêncio deixados depois da fala (antes de acelerar)
MODELO = os.path.expanduser('~/.cache/whisper/ggml-small.bin')
TMP = tempfile.mkdtemp(prefix='prep_flow_')


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)


def duracao(f):
    return float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout)


def fim_da_fala(f):
    r = sh('ffmpeg', '-v', 'info', '-i', f, '-af', 'silencedetect=noise=-35dB:d=0.25', '-f', 'null', '-').stderr
    tot = duracao(f)
    ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    if ini and (len(fim) < len(ini) or fim[-1] >= tot - 0.05):
        return ini[-1], tot
    return tot, tot


cenas = json.load(open(f'{W}/cenas.json', encoding='utf-8'))
limpa = lambda s: re.sub(r'<[^>]+>', '', s)
norm = lambda s: re.sub(r'[^\wà-úÀ-Ú]', '', s.lower())
arquivos = sorted((x for x in os.listdir(TRECHOS) if re.match(r'T\d+\b', x) and x.lower().endswith('.mp4')),
                  key=lambda x: int(re.match(r'T(\d+)', x).group(1)))
if len(arquivos) != len(cenas):
    sys.exit(f'{len(arquivos)} trechos (T1…) para {len(cenas)} cenas no cenas.json: precisa ser um trecho por cena')
os.makedirs(f'{W}/assets/video', exist_ok=True); os.makedirs(f'{W}/assets/audio', exist_ok=True)
os.makedirs(f'{W}/dados', exist_ok=True)

todas = []
for n, (arq, cena) in enumerate(zip(arquivos, cenas), 1):
    F = f'{TRECHOS}/{arq}'
    ff, tot = fim_da_fala(F); corte = min(tot, ff + SOBRA)
    v = f'{W}/assets/video/v{n}.mp4'; a = f'{W}/assets/audio/l{n}.mp3'
    sh('ffmpeg', '-v', 'error', '-y', '-t', f'{corte:.3f}', '-i', F, '-filter_complex',
       f'[0:v]setpts=PTS/{VEL}[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', '18', '-an', v)
    sh('ffmpeg', '-v', 'error', '-y', '-t', f'{corte:.3f}', '-i', F, '-af', f'atempo={VEL}', '-vn',
       '-c:a', 'libmp3lame', '-q:a', '2', a)
    wav = f'{TMP}/l{n}.wav'; sh('ffmpeg', '-v', 'error', '-y', '-i', a, '-ar', '16000', '-ac', '1', wav)
    sh('whisper-cli', '-m', MODELO, '-l', 'pt', '-ml', '1', '-sow', '-oj', '-of', f'{TMP}/l{n}', '-f', wav)
    js = json.load(open(f'{TMP}/l{n}.json', encoding='utf-8'))
    ws = [dict(t=s['text'].strip(), s=s['offsets']['from'] / 1000, e=s['offsets']['to'] / 1000)
          for s in js['transcription'] if s['text'].strip()]
    rot = [w for lg in cena.get('legs', []) for w in limpa(lg).split()]
    sm = difflib.SequenceMatcher(None, [norm(w['t']) for w in ws], [norm(w) for w in rot], autojunk=False)
    tempos = [None] * len(rot)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
            for k in range(j2 - j1):
                tempos[j1 + k] = (ws[i1 + k]['s'], ws[i1 + k]['e'])
        elif tag == 'replace' and i2 > i1:   # trecho falado diferente: espalha as palavras do roteiro nele
            s0, e0 = ws[i1]['s'], ws[i2 - 1]['e']; q = j2 - j1
            for k in range(q):
                tempos[j1 + k] = (s0 + (e0 - s0) * k / q, s0 + (e0 - s0) * (k + 1) / q)
    for k in range(len(rot)):   # palavra sem tempo: herda o fim da anterior
        if tempos[k] is None:
            p = next((tempos[i] for i in range(k - 1, -1, -1) if tempos[i]), (0, 0))
            tempos[k] = (p[1], p[1])
    todas.append([dict(t=w, s=round(s, 3), e=round(e, 3)) for w, (s, e) in zip(rot, tempos)])
    dif = sum(1 for o in sm.get_opcodes() if o[0] != 'equal')
    print(f'cena {n} ({arq}): fala acaba em {ff:.2f} s, corte {corte:.2f} s -> {corte / VEL:.2f} s | '
          f'whisper {len(ws)} palavras, roteiro {len(rot)}, diferenças {dif}')
    print('   ouvido:', ' '.join(w['t'] for w in ws))
json.dump(todas, open(f'{W}/dados/palavras.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(f'pronto: {len(todas)} cenas em assets/ e dados/palavras.json (velocidade {VEL}x). '
      'Confira as linhas "ouvido": palavra trocada pela IA aparece ali.')
