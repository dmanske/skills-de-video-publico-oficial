# v8: passa os tempos do v7 (voz da Carla) para a voz do Neto, palavra por palavra
import json, re, sys, os
P = sys.argv[1]
c = json.load(open(P + '/dados/palavras-carla-v2.json'))['words']
n = json.load(open(P + '/dados/palavras-neto.json'))['words']
# Neto diz "Bora para o Maracanã": uma palavra a mais na posição 2
pares = [(0.0, 0.0)] + [(c[i]['start'], n[i if i < 2 else i + 1]['start']) for i in range(len(c))] + [(29.5, 29.5)]
def f(t):
    for (a, b), (a2, b2) in zip(pares, pares[1:]):
        if a <= t <= a2:
            return b if a2 == a else b + (t - a) * (b2 - b) / (a2 - a)
    return t
VELHO = {'s1-abertura': 0, 's2-jogo': 1.45, 's3-porta': 5.4, 'mapa': 8.1, 's5-gavea': 14.7, 's6-drone': 17.4, 's7-festa': 19.33, 's8-final': 21.99}
NOVO = {'s1-abertura': 0, 's2-jogo': 1.42, 's3-porta': 6.01, 'mapa': 8.91, 's5-gavea': 15.83, 's6-drone': 18.80, 's7-festa': 20.65, 's8-final': 22.54}
ordem = list(NOVO); FIM = 29.5
dur = {k: round((NOVO[ordem[i + 1]] if i + 1 < len(ordem) else FIM) - NOVO[k], 3) for i, k in enumerate(ordem)}
def rel(cena, x):  # tempo relativo na cena
    return max(0.0, round(f(VELHO[cena] + x) - NOVO[cena], 3))
# 1) cenas: posição das animações e duração dos vídeos
for cena in ordem:
    arq = f'{P}/compositions/{cena}.html'; s = open(arq).read()
    s = re.sub(r'(tl\.(?:fromTo|to)\((?:(?!\n).)*\}, )([0-9.]+)(\);)', lambda m: m.group(1) + str(rel(cena, float(m.group(2)))) + m.group(3), s)
    s = re.sub(r'(<video id="(?:s\d-v)"[^>]*data-duration=")[0-9.]+', lambda m: m.group(1) + str(dur[cena]), s)
    s = s.replace('data-media-start="0.46" ', '').replace('data-media-start="0.05" ', '')
    if cena == 's1-abertura': s = s.replace('duration: 1.45,', f'duration: {dur[cena]},')
    if cena == 'mapa':
        def troca_lista(nome, s):
            ini = s.index(f'const {nome} = ['); fim = s.index('];', ini)
            bloco = re.sub(r'\[([0-9.]+),', lambda m: '[' + str(rel('mapa', float(m.group(1)))) + ',', s[ini:fim])
            return s[:ini] + bloco + s[fim:]
        s = troca_lista('CAM', s); s = troca_lista('ROTA', s)
        ini = s.index('const T = {'); fim = s.index('};', ini)
        s = s[:ini] + re.sub(r'": ([0-9.]+)', lambda m: '": ' + str(rel('mapa', float(m.group(1)))), s[ini:fim]) + s[fim:]
        s = s.replace('{ t: 6.6, duration: 6.6,', f'{{ t: {dur["mapa"]}, duration: {dur["mapa"]},')
        # a câmera termina no fim da cena
        s = re.sub(r'\[[0-9.]+, 712, 470, 1\.2\]', f'[{dur["mapa"]}, 712, 470, 1.2]', s)
    open(arq, 'w').write(s)
# 2) index: cenas, Neto no mapa, voz e efeitos
arq = P + '/index.html'; s = open(arq).read()
for cena in ordem:
    s = re.sub(rf'(id="{cena}"[^>]*data-start=")[0-9.]+(" data-duration=")[0-9.]+', lambda m: f'{m.group(1)}{NOVO[cena]}{m.group(2)}{dur[cena]}', s)
s = re.sub(r'(id="ela-mapa"[^>]*?)src="[^"]+"([^>]*?)data-start="[0-9.]+" data-duration="[0-9.]+"', lambda m: f'{m.group(1)}src="assets/video/v4-mapa-recorte.webm"{m.group(2)}data-start="{NOVO["mapa"]}" data-duration="{dur["mapa"]}"', s)
s = s.replace('assets/audio/voz-carla-v2.mp3', 'assets/audio/voz-neto.mp3')
s = re.sub(r'(id="sfx-[^"]+"[^>]*data-start=")([0-9.]+)', lambda m: m.group(1) + str(round(f(float(m.group(2))), 3)), s)
open(arq, 'w').write(s)
print('durações', dur)
