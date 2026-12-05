"""Ajusta o vídeo da pessoa falando (Higgsfield) ao ritmo da voz limpa (Keren), palavra por palavra.
A Higgsfield desenha a boca com o som DELA, que é a nossa voz esticada (e às vezes com palavra repetida ou pronúncia
estranha). Aqui: casa as palavras dos dois sons (transcrição com tempo), e estica/encolhe cada pedaço do vídeo entre
duas palavras casadas para caber no tempo da Keren. Saída: assets/video/v<n>_k.mp4 (começa no 0 da voz da Keren).
Uso: python3 alinhar_boca.py <n> <atraso>   (atraso = onde o som da Higgsfield começa dentro do vídeo)"""
import json, re, subprocess, sys, difflib, os
n, of = int(sys.argv[1]), float(sys.argv[2])
H = json.load(open('dados/palavras-higgsfield.json'))[n - 1]
K = json.load(open('dados/palavras-keren.json'))[n - 1]
norm = lambda s: re.sub(r'[^\wÀ-ú]', '', s).lower()
sm = difflib.SequenceMatcher(a=[norm(w['t']) for w in H], b=[norm(w['t']) for w in K], autojunk=False)
ancoras = [(0.0, 0.0)]
for blk in sm.get_matching_blocks():
    for i in range(blk.size):
        h, k = H[blk.a + i], K[blk.b + i]
        # âncoras com pelo menos 0,5 s entre si: menos saltos de velocidade (vídeo do Omni, 02/12/2026)
        if h['s'] > ancoras[-1][0] + 0.5 and k['s'] > ancoras[-1][1] + 0.5:
            ancoras.append((h['s'], k['s']))
fimH, fimK = H[-1]['e'] + 0.15, K[-1]['e'] + 0.15
ancoras.append((fimH, fimK))
partes, fc = [], []
for i, ((h0, k0), (h1, k1)) in enumerate(zip(ancoras, ancoras[1:])):
    f = (k1 - k0) / (h1 - h0)
    fc.append(f'[0:v]trim=start={of + h0:.3f}:end={of + h1:.3f},setpts=(PTS-STARTPTS)*{f:.4f}[p{i}]')
    partes.append(f'[p{i}]')
fc.append(''.join(partes) + f'concat=n={len(partes)}:v=1:a=0,fps=30[v]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'assets/video/v{n}.mp4', '-filter_complex', ';'.join(fc), '-map', '[v]',
                '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', f'assets/video/v{n}_k.mp4'], check=True)
fs = [(k1 - k0) / (h1 - h0) for (h0, k0), (h1, k1) in zip(ancoras, ancoras[1:])]
print(f'trecho {n}: {len(ancoras) - 2} palavras casadas, esticado entre {min(fs):.2f}× e {max(fs):.2f}×, fim {fimH:.2f}s → {fimK:.2f}s')
