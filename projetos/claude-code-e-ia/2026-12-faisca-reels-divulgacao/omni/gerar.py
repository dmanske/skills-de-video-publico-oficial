# Gera o esboço do Reels de divulgação da faisca-reels (sem crédito: foto parada + voz do Mac).
# Uso: python3 gerar.py <formato: misto|falando> <tema: A|B|C>   (escreve index.html)
import subprocess, os, sys

FORMATO = sys.argv[1] if len(sys.argv) > 1 else 'misto'
FINAL = len(sys.argv) > 3 and sys.argv[3] == 'final'   # troca a foto parada pelos vídeos dela falando (assets/video/v<n>.mp4)
VIDEOS = []
ATRASO = {1: 0.05, 2: 0.05, 4: 0.03, 5: 0.05, 7: 0.28}   # atraso medido da boca em cada trecho (Higgsfield)
TEMA = sys.argv[2] if len(sys.argv) > 2 else 'A'
AQUI = os.path.dirname(os.path.abspath(__file__))
GAP = 0.35

TEMAS = {
    # A: o do Reels pronto (bege, terracota, serifa)
    'A': dict(nome='Bege Claude', fundo='#f4efe6', tinta='#1f1e1d', destaque='#c15f3c', tit_fonte='"EB Garamond",Georgia,serif',
              tit_peso=400, janela='#1f1e1d', leg_fundo='#1f1e1d', leg_cor='#fff', card='rgba(120,55,30,.94)',
              entrada='{y: 60, opacity: 0, duration: 0.45, ease: "power3.out"}', cena='{opacity: 0, duration: 0.25}'),
    # B: noite, brilho laranja, letras grossas, entrada com desfoque
    'B': dict(nome='Noite neon', fundo='radial-gradient(circle at 50% 20%,#2a1a3a 0,#0d0c12 70%)', tinta='#f5f2ff', destaque='#ff8a4c',
              tit_fonte='"Inter",sans-serif', tit_peso=900, janela='#16141d', leg_fundo='#ff8a4c', leg_cor='#160d08',
              card='rgba(20,16,30,.88)', entrada='{scale: 0.9, filter: "blur(18px)", opacity: 0, duration: 0.5, ease: "power2.out"}',
              cena='{filter: "blur(24px)", opacity: 0, duration: 0.3}'),
    # C: pop colorido, figurinha, entrada com pulo
    'C': dict(nome='Pop colorido', fundo='#ffe45c', tinta='#1b1b1b', destaque='#ff3d7f', tit_fonte='"Inter",sans-serif',
              tit_peso=900, janela='#1b1b1b', leg_fundo='#fff', leg_cor='#1b1b1b', card='rgba(255,61,127,.95)',
              entrada='{scale: 0.6, rotation: -6, opacity: 0, duration: 0.5, ease: "back.out(2.2)"}',
              cena='{xPercent: 100, duration: 0.3, ease: "power3.out"}'),
}
T = TEMAS[TEMA]

def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True, cwd=AQUI).stdout)

CENAS = [
    dict(tipo='pessoa', card='Viu um Reels que bombou?<br>Copia o <u>formato</u> 👀', legs=['Viu um Reels que <b>bombou</b>?', 'Não <b>copia</b> o vídeo.', 'Copia o <b>formato</b>.']),
    dict(tipo='pessoa', card='', chip='A IDEIA', tit='O formato é <em>seu</em>', linhas=['✗ Copiar a fala de alguém', '<s>✓</s> Ritmo, cortes e telas', '<s>✓</s> Roteiro sobre o <b>seu</b> assunto'],
         legs=['Copiar o vídeo dos outros <b>pega mal</b>.', 'Mas o <b>ritmo</b>, os cortes e as telas…', 'Isso você <b>pode usar</b>.', 'E o <b>Claude</b> faz pra você.']),
    dict(tipo='tela', chip='PASSO 1', tit='Entregue a <em>referência</em>', pedido='Faz um Reels nesse formato, sobre a minha confeitaria. 📎 referencia.mp4', linhas=['<s>✓</s> Recebi o vídeo de referência (62 s).', 'Vou desmontar ele em cenas.'], legs=['Primeiro: baixa o Reels de <b>referência</b>.', 'Entrega pro <b>Claude</b> Code.']),
    dict(tipo='tela', chip='PASSO 2', tit='Ele <em>desmonta</em> o vídeo', pedido='', linhas=['<s>✓</s> Analisei a referência: 8 cenas.', '<s>✓</s> Um corte a cada 3 segundos.', '<s>✓</s> Legenda palavra por palavra.', 'Agora vou escrever o roteiro da confeitaria.'], legs=['Ele <b>desmonta</b> o vídeo.', 'Cada cena, o tempo de cada <b>corte</b>, as legendas.', 'E escreve um roteiro <b>novo</b>,', 'Sobre o <b>seu</b> assunto.']),
    dict(tipo='tela', chip='PASSO 3', tit='Você <em>aprova</em> antes', pedido='', linhas=['Abri a prévia no seu navegador.', '<s>✓</s> Enquadramento', '<s>✓</s> Legenda', '<s>✓</s> Som', 'Custo: <b>11 créditos</b>. Posso gerar?'], legs=['Antes de gastar um <b>crédito</b>,', 'Ele te mostra a <b>prévia</b> de cada tela.', 'Você <b>aprova</b> o enquadramento,', 'A legenda e o <b>som</b>.']),
    dict(tipo='tela', chip='PASSO 4', tit='Pronto pra <em>postar</em>', pedido='Pode gerar.', linhas=['<s>✓</s> Apresentadora falando', '<s>✓</s> Legenda palavra por palavra', '<s>✓</s> Som conferido', 'Pronto: o <b>final.mp4</b> está na pasta.'], legs=['Aprovou?', 'Ele gera a <b>apresentadora</b> falando.', 'Monta <b>tudo</b> e confere o som.', 'E te entrega <b>pronto</b> pra postar.']),
    dict(tipo='pessoa', card='A skill é <u>grátis</u> 🎁<br><small>/faisca-reels</small>', legs=['A skill se chama <b>Faísca Reels</b>.', 'E é <b>grátis</b>.', 'Comenta <b>SKILL</b>,', 'Que eu te mando o <b>link</b>.']),
]

def eh_painel(c):
    # No formato "falando", as telas do meio e a cena 2 viram painel em cima + ela embaixo.
    if FORMATO == 'falando':
        return 'linhas' in c
    return c['tipo'] == 'tela'

import re as _re
def fim_da_voz(mp3):
    # onde a voz de fato termina (sem o silêncio do fim do arquivo)
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', mp3, '-af', 'silencedetect=noise=-40dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True, cwd=AQUI).stderr
    total = dur(mp3)
    # só conta o silêncio que vai até o fim do arquivo: uma pausa no meio da fala não é o fim (trecho 6 do Omni, 02/12/2026)
    ini = [float(x) for x in _re.findall(r'silence_start: ([\d.]+)', r)]
    fim = [float(x) for x in _re.findall(r'silence_end: ([\d.]+)', r)]
    if ini and (len(fim) < len(ini) or fim[-1] >= total - 0.05):
        return ini[-1]
    return total
FOLGA = 0.15   # a cena acaba logo depois da voz: no silêncio a IA inventa boca mexendo (02/12/2026)
CONGELA = []
t = 0.0; html, tl, sons = [], [], []   # começa direto na 1ª cena: com 0,2 s o vídeo abria com quadros pretos (02/12/2026)
for n, c in enumerate(CENAS, 1):
    d = dur(f'assets/audio/l{n}.mp3'); fv = fim_da_voz(f'assets/audio/l{n}.mp3'); ini = t
    fim = t + fv + FOLGA + (1.0 if n == len(CENAS) else 0)
    D = fim - ini; sid = f's{n}'; painel = eh_painel(c)
    # voz limpa da Keren; o vídeo da boca foi ajustado ao ritmo dela por alinhar_boca.py (v<n>_k.mp4)
    sons.append(f'<audio id="a{n}" class="clip" src="assets/audio/l{n}.mp3" data-start="{ini:.2f}" data-duration="{d:.2f}" data-track-index="4" data-volume="1"></audio>')
    if n > 1:
        sons.append(f'<audio id="w{n}" class="clip" src="assets/audio/whoosh{1 + n % 2}.mp3" data-start="{ini - 0.06:.2f}" data-duration="0.8" data-track-index="5" data-volume="0.25"></audio>')
    if painel:
        linhas = ''.join(f'<div class="ln" id="{sid}l{k}">{l}</div>' for k, l in enumerate(c['linhas']))
        balao = f'<div class="balao" id="{sid}b">{c["pedido"]}</div>' if c.get('pedido') else ''
        meia = ' meia' if FORMATO == 'falando' else ''
        foto = f'<div class="foto baixo" id="{sid}f"></div>' if FORMATO == 'falando' and not FINAL else ''
        if FORMATO == 'falando' and FINAL:
            VIDEOS.append(f'<video id="{sid}v" class="clip falando baixo" src="assets/video/v{n}_k.mp4" muted playsinline data-start="{ini:.2f}" data-media-start="0" data-duration="{min(D, fv + FOLGA):.2f}" data-track-index="2"></video>')
            if D > fv + FOLGA + 0.05:
                quadro = min(fv + FOLGA - 0.04, dur(f'assets/video/v{n}_k.mp4') - 0.12)
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{quadro:.2f}', '-i', f'assets/video/v{n}_k.mp4', '-frames:v', '1', f'assets/img/congela{n}.png'], cwd=AQUI)
                VIDEOS.append(f'<img id="{sid}q" class="clip falando baixo" src="assets/img/congela{n}.png" data-start="{ini + fv + FOLGA:.2f}" data-duration="{D - fv - FOLGA:.2f}" data-track-index="8">')
        html.append(f'''<div class="clip cena tela{meia}" id="{sid}" data-start="{ini:.2f}" data-duration="{D:.2f}" data-track-index="1">
  <div class="topo"><span class="chip"><b>{c["chip"]}</b></span><div class="tit">{c["tit"]}</div></div>
  <div class="janela"><div class="barra"><i>✻</i><span>Claude</span></div><div class="corpo">{balao}{linhas}</div><div class="digitar">Responder ao Claude…</div></div>
  {foto}<img class="faisca" id="{sid}m" src="assets/img/faisca.svg"></div>''')
        tl.append(f'tl.from("#{sid}", {T["cena"]}, {ini:.2f});')
        tl.append(f'tl.from("#{sid} .topo", {T["entrada"]}, {ini + 0.05:.2f});')
        tl.append(f'tl.from("#{sid} .janela", {T["entrada"]}, {ini + 0.15:.2f});')
        if c.get('pedido'): tl.append(f'tl.from("#{sid}b", {{scale: 0.7, opacity: 0, transformOrigin: "100% 50%", duration: 0.35, ease: "back.out(1.8)"}}, {ini + 0.35:.2f});')
        tl.append(f'tl.fromTo("#{sid}m", {{y: 0}}, {{y: -16, duration: 0.45, yoyo: true, repeat: {max(1, int(D / 0.45) - 1)}, ease: "sine.inOut"}}, {ini:.2f});')
        passo = (d - 0.6) / len(c['linhas'])
        for k, l in enumerate(c['linhas']):
            tk = ini + 0.6 + k * passo
            tl.append(f'tl.from("#{sid}l{k}", {{clipPath: "inset(0 100% 0 0)", duration: {min(0.5, passo * 0.8):.2f}, ease: "steps(14)"}}, {tk:.2f});')
            if '✓' in l:
                sons.append(f'<audio id="p{n}{k}" class="clip" src="assets/audio/pin{1 + k % 2}.mp3" data-start="{tk:.2f}" data-duration="0.45" data-track-index="{6 + k % 2}" data-volume="0.2"></audio>')
    else:
        card = f'<div class="card-gancho" id="{sid}c">{c["card"]}</div>' if c['card'] else ''
        if FINAL:
            VIDEOS.append(f'<video id="{sid}v" class="clip falando cheio" src="assets/video/v{n}_k.mp4" muted playsinline data-start="{ini:.2f}" data-media-start="0" data-duration="{min(D, fv + FOLGA):.2f}" data-track-index="2"></video>')
            if D > fv + FOLGA + 0.05:
                quadro = min(fv + FOLGA - 0.04, dur(f'assets/video/v{n}_k.mp4') - 0.12)
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{quadro:.2f}', '-i', f'assets/video/v{n}_k.mp4', '-frames:v', '1', f'assets/img/congela{n}.png'], cwd=AQUI)
                VIDEOS.append(f'<img id="{sid}q" class="clip falando cheio" src="assets/img/congela{n}.png" data-start="{ini + fv + FOLGA:.2f}" data-duration="{D - fv - FOLGA:.2f}" data-track-index="8">')
            html.append(f'<div class="clip cena transp" id="{sid}" data-start="{ini:.2f}" data-duration="{D:.2f}" data-track-index="1">{card}</div>')
        else:
            html.append(f'<div class="clip cena" id="{sid}" data-start="{ini:.2f}" data-duration="{D:.2f}" data-track-index="1"><div class="foto" id="{sid}f"></div>{card}</div>')
        tl.append(f'tl.from("#{sid}", {T["cena"]}, {ini:.2f});')
        if not FINAL: tl.append(f'tl.fromTo("#{sid}f", {{scale: 1.0}}, {{scale: 1.08, duration: {D:.2f}, ease: "none"}}, {ini:.2f});')
        if c['card']:
            tl.append(f'tl.from("#{sid}c", {T["entrada"]}, {ini + 0.15:.2f});')
    import json, re
    PAL = json.load(open(os.path.join(AQUI, 'dados/palavras-keren.json')))[n - 1]
    limpa = lambda s: re.sub(r'<[^>]+>', '', s)
    conta = [len(limpa(lg).split()) for lg in c['legs']]
    inicios, k = [], 0
    for qt in conta:
        inicios.append(ini + (PAL[min(k, len(PAL) - 1)]['s'] if k else 0)); k += qt
    q = len(c['legs'])
    pos = 'leg-meia' if (painel and FORMATO == 'falando') else ('leg-tela' if painel else '')
    for k, lg in enumerate(c['legs']):
        ls = inicios[k]; ld = (inicios[k + 1] if k < q - 1 else fim) - ls
        html.append(f'<div class="clip leg {pos}" id="{sid}g{k}" data-start="{ls:.2f}" data-duration="{ld:.2f}" data-track-index="3"><span>{lg}</span></div>')
        tl.append(f'tl.from("#{sid}g{k} span", {{scale: 0.85, opacity: 0, duration: 0.18, ease: "back.out(2)"}}, {ls:.2f});')
    t = fim
TOTAL = t
rotulo = f'ESBOÇO · {"misto" if FORMATO == "misto" else "ela o tempo todo"} · tema {TEMA} ({T["nome"]}) · voz Keren, foto parada (sem crédito Higgsfield)'
css = f'''
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#111;font-family:"Inter",sans-serif}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
.cena{{position:absolute;inset:0;overflow:hidden}}
.foto{{position:absolute;inset:0;background:url(assets/img/modelo.jpg) 50% 30%/cover}}
.foto.baixo{{top:960px;height:960px;background-position:50% 32%}}
.falando{{position:absolute;left:0;width:1080px;object-fit:cover;z-index:1}} .falando.cheio{{top:0;height:1920px;object-position:50% 30%;z-index:0}} .falando.baixo{{top:960px;height:960px;object-position:50% 32%;z-index:2}}
.cena{{z-index:1}} .transp{{background:transparent}} .leg{{z-index:5}}
.card-gancho{{position:absolute;top:300px;left:90px;right:90px;background:{T["card"]};color:#fff;font-weight:900;font-size:66px;line-height:1.15;text-align:center;border-radius:28px;padding:30px}}
.card-gancho small{{font-size:44px;font-weight:800;opacity:.9}}
.tela{{background:{T["fundo"]}}}
.topo{{position:absolute;top:230px;left:80px;right:80px}}
.chip{{display:inline-flex;background:{T["tinta"]};border-radius:14px;padding:8px}}
.chip b{{background:{T["destaque"]};color:#fff;font-size:34px;font-weight:900;border-radius:9px;padding:4px 14px}}
.tit{{font-family:{T["tit_fonte"]};font-weight:{T["tit_peso"]};font-size:92px;color:{T["tinta"]};margin-top:22px;line-height:1.05}}
.tit em{{color:{T["destaque"]};font-style:normal}}
.janela{{position:absolute;top:540px;left:56px;right:56px;background:#faf9f5;border:2px solid #e6dfd2;border-radius:40px;box-shadow:0 30px 60px rgba(0,0,0,.18);overflow:hidden;font-family:"Inter",sans-serif;color:#1f1e1d}}
.barra{{height:86px;border-bottom:2px solid #ece5d8;display:flex;align-items:center;gap:14px;padding:0 30px;font-weight:800;font-size:34px}}
.barra i{{color:#d97757;font-style:normal;font-size:44px}}
.corpo{{padding:26px 30px 10px;font-size:36px;line-height:1.5;min-height:430px}}
.balao{{background:#f0ebe1;border-radius:30px;padding:16px 24px;margin:0 0 20px 110px;font-weight:600}}
.corpo s{{color:#3a8f5c;text-decoration:none;font-weight:900}} .corpo b{{color:#c15f3c}}
.digitar{{margin:0 26px 26px;border:2px solid #e0d8ca;border-radius:28px;padding:16px 24px;color:#9b958c;font-size:30px;background:#fff}}
.ln{{overflow-wrap:anywhere}}
.faisca{{position:absolute;right:60px;top:1195px;width:150px}}
.meia .topo{{top:110px}} .meia .tit{{font-size:72px}} .meia .faisca{{top:790px;width:150px}}
.meia .janela{{top:300px;left:70px;right:70px}} .meia .barra{{height:60px;font-size:26px}} .meia .corpo{{font-size:31px;min-height:0;padding:16px 24px 6px}} .meia .balao{{padding:10px 18px;margin-bottom:12px}} .meia .digitar{{font-size:22px;padding:10px 18px;margin:0 20px 18px}}
.leg{{position:absolute;left:0;width:1080px;top:1320px;display:flex;justify-content:center}}
.leg span{{background:{T["leg_fundo"]};color:{T["leg_cor"]};font-weight:900;font-size:52px;line-height:1.2;border-radius:20px;padding:12px 22px;max-width:880px;text-align:center;overflow-wrap:anywhere;box-shadow:0 6px 20px rgba(0,0,0,.25)}}
.leg span b{{background:{T["destaque"]};color:#fff;border-radius:10px;padding:0 8px}}
.leg-tela{{top:1220px;width:880px}} .leg-tela span{{max-width:820px}}
.leg-meia{{top:820px;width:880px}} .leg-meia span{{font-size:44px;max-width:820px}}
.marca{{position:absolute;top:40px;left:0;width:1080px;text-align:center;color:rgba(255,255,255,.8);font-size:24px;font-weight:700;letter-spacing:1px;text-shadow:0 2px 6px rgba(0,0,0,.7)}}
'''
open(os.path.join(AQUI, 'index.html'), 'w').write(f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
{chr(10).join(html)}
{'' if FINAL else f'<div class="clip marca" id="marca" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="9">{rotulo}</div>'}
{chr(10).join(VIDEOS)}
{chr(10).join(sons)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
window.__timelines["main"] = tl;
</script></body></html>''')
print(f'{FORMATO} tema {TEMA}: {TOTAL:.1f} s')
