# MOLDE de exemplo: Reels "Deixa o Claude Code editar seus vídeos" (clone do formato de um Reels de tutorial).
# Gera index.html, uma cena por passo e a legenda. Uso: python3 dados/gerar_projeto.py (na pasta do projeto)
import json, html, os

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{AQUI}/dados/palavras.json'))
W = [{'t': x['word'].strip(), 's': x['start'], 'e': x['end']} for s in d['segments'] for x in s['words']]
TOTAL = 80.5
lim = lambda t: t.lower().strip('.,?!:')

def ts(palavra, depois=0.0):
    for w in W:
        if w['s'] >= depois - 0.01 and lim(w['t']) == lim(palavra):
            return w['s']
    raise SystemExit(f'palavra não achada: {palavra} depois de {depois}')

CENAS = [('gancho', 0.0), ('p1', 2.0), ('p2', 7.2), ('p3', 18.0), ('p4', 24.7), ('p5', 35.45),
         ('p6', 45.9), ('p7', 55.5), ('p8', 65.6), ('fim', 74.6)]
INI = dict(CENAS)
DUR = {c: round((CENAS[i + 1][1] if i + 1 < len(CENAS) else TOTAL) - s, 3) for i, (c, s) in enumerate(CENAS)}
r = lambda cena, t: round(max(0.0, t - INI[cena]), 3)

LARANJA, ESCURO, BEGE, TINTA = '#c15f3c', '#1f1e1d', '#f4efe6', '#2b2925'
MASCOTE = '''<svg class="masc" viewBox="0 0 16 12" width="130" height="97"><g fill="#c15f3c"><rect x="3" y="0" width="10" height="5"/><rect x="1" y="2" width="14" height="2"/><rect x="3" y="5" width="2" height="4"/><rect x="6" y="5" width="1.5" height="4"/><rect x="8.5" y="5" width="1.5" height="4"/><rect x="11" y="5" width="2" height="4"/></g><rect x="5" y="1.5" width="1.5" height="1.5" fill="#1f1e1d"/><rect x="9.5" y="1.5" width="1.5" height="1.5" fill="#1f1e1d"/><ellipse cx="8" cy="10.6" rx="6" ry=".7" fill="rgba(0,0,0,.14)"/></svg>'''

CSS = '''
    #root { position: absolute; left: 0; top: 0; width: 1080px; height: 960px; overflow: hidden; background: %(B)s; color: %(T)s; font-family: "Inter", sans-serif; }
    .topo { position: absolute; left: 80px; right: 80px; top: 175px; display: flex; align-items: center; justify-content: space-between; }
    .etq { display: inline-flex; align-items: center; gap: 12px; background: %(E)s; color: #fff; border-radius: 20px; padding: 9px 22px 9px 9px; font-weight: 900; font-size: 28px; letter-spacing: 0.02em; }
    .etq b { background: %(L)s; border-radius: 13px; padding: 5px 14px; }
    .pontos { display: flex; gap: 8px; }
    .pt { width: 28px; height: 28px; border-radius: 50%%; border: 3px solid #cfc4b4; font-weight: 700; font-size: 13px; line-height: 22px; text-align: center; color: #b3a898; box-sizing: border-box; }
    .pt.ok { background: %(L)s; border-color: %(L)s; color: #fff; }
    .est { position: absolute; left: 80px; right: 80px; top: 262px; bottom: 0; }
    .tit { font-family: "EB Garamond", serif; font-weight: 500; font-size: 80px; line-height: 1.05; color: %(T)s; margin-bottom: 26px; }
    .tit em { font-style: normal; color: %(L)s; }
    .janela { background: %(E)s; border-radius: 30px; padding: 26px 32px; color: #eee; font-family: "JetBrains Mono", monospace; font-weight: 600; font-size: 31px; line-height: 1.5; min-height: 360px; box-sizing: border-box; overflow-wrap: anywhere; }
    .barra { display: flex; align-items: center; gap: 10px; font-family: "Inter", sans-serif; font-weight: 700; font-size: 28px; color: #ddd; margin-bottom: 20px; }
    .barra i { width: 16px; height: 16px; border-radius: 50%%; display: inline-block; }
    .barra span { margin-left: auto; font-weight: 600; color: #aaa; }
    .seta { color: %(L)s; }
    .hl { background: %(L)s; color: #fff; border-radius: 6px; padding: 0 8px; }
    .ok { color: #8fd18f; }
    .cinza { color: #9a958d; }
    .cartao { background: #fff; border-radius: 30px; padding: 30px 34px; box-shadow: 0 8px 30px rgba(0,0,0,0.08); font-weight: 700; font-size: 34px; color: #333; box-sizing: border-box; }
    .finder { background: #fff; border-radius: 30px; box-shadow: 0 8px 30px rgba(0,0,0,0.08); overflow: hidden; min-height: 360px; display: flex; }
    .lado { width: 200px; background: #f3f1ee; padding: 26px 20px; font-weight: 700; font-size: 28px; color: #999; }
    .lado div { margin-bottom: 14px; }
    .miolo { flex: 1; padding: 26px 30px; }
    .caminho { font-weight: 700; font-size: 28px; color: #888; margin-bottom: 22px; }
    .pastas { display: flex; gap: 22px; flex-wrap: wrap; }
    .pasta { width: 150px; text-align: center; font-weight: 800; font-size: 28px; color: #333; }
    .pasta .ic { font-size: 96px; line-height: 1.05; }
    .vazia { width: 150px; height: 130px; border: 4px dashed #d8cfc2; border-radius: 18px; }
    .masc { position: absolute; right: 70px; bottom: 22px; }
''' % dict(B=BEGE, T=TINTA, E=ESCURO, L=LARANJA)

def pontos(n):
    return '<div class="pontos" data-layout-ignore>' + ''.join(
        f'<div class="pt{" ok" if i <= n else ""}" id="pt{i}">{"✓" if i < n else i}</div>' for i in range(1, 9)) + '</div>'

def janela(pasta, corpo):
    return (f'<div class="janela"><div class="barra"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i>'
            f'&nbsp;Claude Code<span>📁 {pasta}</span></div>{corpo}</div>')

def finder(caminho, corpo, lado=True):
    side = '<div class="lado"><div>Favoritos</div><div>Mesa</div><div>Documentos</div><div>Downloads</div></div>' if lado else ''
    return f'<div class="finder">{side}<div class="miolo"><div class="caminho">{caminho}</div>{corpo}</div></div>'

aparece = lambda sel, t, dy=24: f'tl.fromTo("{sel}", {{ opacity: 0, y: {dy} }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }}, {t});'
pula = lambda sel, t: f'tl.fromTo("{sel}", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {t});'
def digita(sel, t, dur):
    return f'tl.fromTo("{sel}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {dur}, ease: "steps({max(6, int(dur * 22))})" }}, {t});'
def digita_linhas(sel, t, dur):  # texto de várias linhas: revela de cima para baixo
    return f'tl.fromTo("{sel}", {{ clipPath: "inset(0 0 100% 0)" }}, {{ clipPath: "inset(0 0 0% 0)", duration: {dur}, ease: "steps({max(4, int(dur * 6))})" }}, {t});'

plins = []

def cena(cid, n, etq, estados, extra_css=''):
    """estados: lista de (início_absoluto, título, html, tweens_relativos)"""
    blocos, ani = [], [
        'tl.fromTo("#etq", { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }, 0.02);',
        'tl.fromTo(".pt", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.25, stagger: 0.025, ease: "back.out(2)" }, 0.05);',
        f'tl.fromTo("#pt{n}", {{ scale: 1 }}, {{ scale: 1.35, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }}, 0.35);',
        f'tl.fromTo(".masc", {{ y: 0 }}, {{ y: -10, duration: 0.45, yoyo: true, repeat: {max(1, int(DUR[cid] / 0.45) - 1)}, ease: "sine.inOut" }}, 0);']
    for i, (t0, tit, corpo, tw) in enumerate(estados):
        a = r(cid, t0)
        blocos.append(f'<div class="est" id="e{i}"><div class="tit">{tit}</div>{corpo}</div>')
        ani.append(f'tl.fromTo("#e{i}", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, {a});')
        if i + 1 < len(estados):
            ani.append(f'tl.to("#e{i}", {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {round(r(cid, estados[i + 1][0]) - 0.25, 3)});')
        ani += tw
    return f'''<template>
  <style>{CSS}{extra_css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="960">
    <div class="topo"><span class="etq" id="etq"><b>PASSO {n}</b>{etq}</span>{pontos(n)}</div>
    {(chr(10) + '    ').join(blocos)}
    {MASCOTE}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(ani)}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
'''

C = {}
# Passo 1: baixar --------------------------------------------------------
c = 'p1'; tB = ts('acesso')
C[c] = cena(c, 1, 'BAIXAR', [
    (INI[c], 'Baixe o <em>Claude</em>',
     '<div class="cartao" style="text-align:center;padding:40px"><div style="font-size:84px;color:#c15f3c;line-height:1">✳</div><div style="margin-top:12px">Claude para desktop</div>'
     '<div style="font-weight:500;color:#888;font-size:28px;margin-top:6px">Mac e Windows · grátis</div><div style="height:16px;border-radius:8px;background:#eee;margin-top:28px;overflow:hidden">'
     '<div id="p1b" style="width:100%;height:100%;background:#c15f3c;transform-origin:left center"></div></div></div>',
     [f'tl.fromTo("#p1b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {round(r(c, ts("computador,")) - 0.4, 2)}, ease: "power1.inOut" }}, 0.4);']),
    (tB, 'Abra o <em>Claude Code</em>',
     '<div class="finder" style="min-height:330px"><div class="lado" style="width:300px;color:#555"><div>💬 Chat</div><div id="p1cc" style="background:#c15f3c;color:#fff;border-radius:12px;padding:6px 10px;margin-left:-10px">✳ Claude Code</div><div>📁 Projetos</div></div>'
     '<div class="miolo" style="display:flex;align-items:center;justify-content:center;color:#bbb;font-size:30px">O que vamos fazer?</div></div>',
     [pula('#p1cc', r(c, tB) + 0.5)])])

# Passo 2: pastas --------------------------------------------------------
c = 'p2'; t2b, t2c = ts('dentro'), ts('agora', 15)
nomes = [('Bruto', ts('bruto,')), ('Estilo', ts('estilo,')), ('Trabalho', ts('trabalho')), ('Final', ts('final.'))]
plins += [t for _, t in nomes]
C[c] = cena(c, 2, 'PASTAS', [
    (INI[c], 'Crie uma <em>pasta</em>', finder('Documentos', '<div class="pastas"><div class="pasta" id="p2f"><div class="ic">📁</div>Edição com IA</div></div>'),
     [pula('#p2f', r(c, ts('chamada')))]),
    (t2b, 'Crie <em>4 subpastas</em>', finder('Edição com IA', '<div class="pastas">' + ''.join(
        f'<div style="position:relative;width:150px;height:170px"><div class="vazia" id="p2v{i}"></div><div class="pasta" id="p2s{i}" style="position:absolute;left:0;top:0"><div class="ic">📁</div>{n}</div></div>'
        for i, (n, _) in enumerate(nomes)) + '</div>', lado=False),
     [pula(f'#p2v{i}', round(r(c, ts('quatro')) + i * 0.12, 2)) for i in range(4)] + [pula(f'#p2s{i}', r(c, t)) for i, (_, t) in enumerate(nomes)]),
    (t2c, 'Abra a <em>pasta</em>', janela('—', '<div style="color:#bbb">Abrir uma pasta para começar</div><br><div id="p2bt" style="display:inline-block;background:#c15f3c;color:#fff;border-radius:14px;padding:12px 22px;font-family:Inter,sans-serif;font-weight:800">📁 Edição com IA</div>'),
     [f'tl.fromTo("#p2bt", {{ scale: 1 }}, {{ scale: 0.9, duration: 0.12, yoyo: true, repeat: 1 }}, {r(c, ts("abre"))});'])])

# Passo 3: ferramentas ---------------------------------------------------
c = 'p3'
ferr = [('HyperFrames', 'monta o vídeo'), ('FFmpeg', 'corta e junta'), ('Whisper', 'transcreve a fala'), ('yt-dlp', 'baixa referências')]
t_ins = ts('instalar')
C[c] = cena(c, 3, 'FERRAMENTAS', [
    (INI[c], 'Instale as <em>ferramentas</em>', janela('Edição com IA',
        '<div id="p3c"><span class="seta">&gt;</span> me ajuda a instalar as <span class="hl">ferramentas</span> pra editar vídeo</div><br>' +
        ''.join(f'<div id="p3f{i}"><span class="ok">✓ {n}</span> <span class="cinza">{d}</span></div>' for i, (n, d) in enumerate(ferr))),
     [digita_linhas('#p3c', r(c, ts('cola')), 1.4)] + [aparece(f'#p3f{i}', round(r(c, t_ins) + i * 0.5, 2), 10) for i in range(4)])])
plins += [t_ins + i * 0.5 for i in range(4)]

# Passo 4: referências ---------------------------------------------------
c = 'p4'; t4b = ts('isso', 30)
C[c] = cena(c, 4, 'ESTILO', [
    (INI[c], 'Junte suas <em>referências</em>', finder('Edição com IA › Estilo',
        '<div class="pastas">' + ''.join(f'<div class="pasta" id="p4v{i}"><div style="width:150px;height:110px;border-radius:16px;background:{cor};display:flex;align-items:center;justify-content:center;color:#fff;font-size:50px">▶</div>ref{i + 1}.mp4</div>'
                                         for i, cor in enumerate(['#3b3f4a', '#5a4a3f', '#8a3b2a'])) + '</div>'
        '<div id="p4c" style="display:flex;gap:16px;align-items:center;margin-top:24px"><span style="width:44px;height:44px;border-radius:50%;background:#c15f3c;display:inline-block"></span>'
        '<span style="width:44px;height:44px;border-radius:50%;background:#1f1e1d;display:inline-block"></span><span style="width:44px;height:44px;border-radius:50%;background:#f4efe6;border:3px solid #ddd;display:inline-block"></span>'
        '<span style="font-family:\'EB Garamond\',serif;font-size:48px;margin-left:10px">Aa</span><span style="font-size:28px;color:#888;margin-left:6px">logo.png</span></div>', lado=False),
     [aparece(f'#p4v{i}', round(r(c, ts('vídeos', 26)) + i * 0.3, 2)) for i in range(3)] + [aparece('#p4c', r(c, ts('materiais')))]),
    (t4b, 'O Claude <em>entende</em> você', finder('Edição com IA › Estilo',
        '<div class="pastas">' + ''.join(f'<div class="pasta"><div style="width:150px;height:110px;border-radius:16px;background:{cor}"></div>ref{i + 1}.mp4</div>' for i, cor in enumerate(['#3b3f4a', '#5a4a3f', '#8a3b2a'])) + '</div>'
        '<div id="p4ok" style="display:inline-block;margin-top:24px;background:#1f1e1d;color:#fff;border-radius:16px;padding:12px 22px;font-weight:800;font-size:30px">✳ aprendeu o seu estilo <span style="color:#8fd18f">✓</span></div>', lado=False),
     [pula('#p4ok', r(c, ts('entender')))])])
plins += [ts('entender')]

# Passo 5: estilo.md -----------------------------------------------------
c = 'p5'; t5b = ts('chamado')
regras = [('Edição', 'dinâmica, sem pausas', ts('edição,', 40)), ('Corte', 'a cada 2 a 3 s', ts('corte,')), ('Legenda', 'palavra por palavra', ts('legenda,')), ('Efeitos', 'zoom e whoosh', ts('efeitos'))]
C[c] = cena(c, 5, 'ESTILO.MD', [
    (INI[c], 'Peça pra <em>analisar</em>', janela('Edição com IA', '<div id="p5c"><span class="seta">&gt;</span> analisa a pasta Estilo e cria um arquivo <span class="hl">estilo.md</span> com as regras de edição</div>'),
     [digita_linhas('#p5c', r(c, ts('pede', 35)), 1.6)]),
    (t5b, 'Nasce o <em>estilo.md</em>', '<div class="cartao" style="font-family:\'JetBrains Mono\',monospace;font-size:31px;line-height:1.6;min-height:330px"><div style="color:#c15f3c"># Guia de edição</div>' +
        ''.join(f'<div id="p5r{i}"><b>{n}:</b> <span style="font-weight:500;color:#555">{v}</span></div>' for i, (n, v, _) in enumerate(regras)) + '</div>',
     [aparece(f'#p5r{i}', r(c, t), 10) for i, (*_, t) in enumerate(regras)])])
plins += [t for *_, t in regras]

# Passo 6: editar --------------------------------------------------------
c = 'p6'; t6b = ts('pede', 47)
C[c] = cena(c, 6, 'EDITAR', [
    (INI[c], 'Coloque o <em>bruto</em>', finder('Edição com IA',
        '<div class="pastas">' + ''.join(f'<div class="pasta" id="p6p{i}"><div class="ic">📁</div>{n}</div>' for i, n in enumerate(['Bruto', 'Estilo', 'Trabalho', 'Final'])) + '</div>'
        '<div id="p6a" style="display:inline-flex;align-items:center;gap:12px;margin-top:20px;background:#f3f1ee;border-radius:16px;padding:10px 18px;font-weight:800;font-size:30px">🎞️ video_bruto.mov</div>', lado=False),
     [aparece('#p6a', r(c, ts('vídeo', 45)), 20), f'tl.to("#p6a", {{ x: -40, y: -150, scale: 0.4, opacity: 0, duration: 0.5, ease: "power2.in" }}, {r(c, ts("bruto", 44)) + 0.1});',
      f'tl.fromTo("#p6p0", {{ scale: 1 }}, {{ scale: 1.15, duration: 0.15, yoyo: true, repeat: 1 }}, {r(c, ts("bruto", 44)) + 0.55});']),
    (t6b, 'Peça a <em>edição</em>', janela('Edição com IA', '<div id="p6c"><span class="seta">&gt;</span> edite esse vídeo seguindo o arquivo <span class="hl">estilo.md</span> e salve o resultado na pasta final</div>'),
     [digita_linhas('#p6c', r(c, ts('edite', 48)), round(ts('final.', 52) - ts('edite', 48), 2))])])
plins += [ts('bruto', 44) + 0.55]

# Passo 7: refinar -------------------------------------------------------
c = 'p7'; t7b = ts('assiste')
itens7 = [('Ajustar cortes e ritmo', ts('ajustes')), ('Corrigir legendas', ts('precisar', 58)), ('Melhorar o áudio', ts('pede', 60)), ('Versão final', ts('corrigir.'))]
C[c] = cena(c, 7, 'REFINAR', [
    (INI[c], 'O Claude <em>edita</em>', janela('Edição com IA', '<div>✳ Editando seu vídeo…</div><div style="height:16px;border-radius:8px;background:#444;margin-top:30px;overflow:hidden"><div id="p7b" style="width:100%;height:100%;background:#c15f3c;transform-origin:left center"></div></div>'
        '<div id="p7ok" style="margin-top:26px" class="ok">✓ salvo em Final/video_final.mp4</div>'),
     [f'tl.fromTo("#p7b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {round(r(c, t7b) - 0.6, 2)}, ease: "power1.inOut" }}, 0.3);', aparece('#p7ok', round(r(c, t7b) - 1.3, 2), 10)]),
    (t7b, 'Assista e <em>refine</em>', '<div style="display:flex;gap:34px;align-items:center"><div style="width:210px;height:373px;border-radius:26px;border:8px solid #1f1e1d;overflow:hidden;flex:none;background:url(assets/img/eu.jpg) center 20%/cover"></div>'
        '<div class="cartao" style="flex:1;font-size:31px"><div style="color:#888;font-size:28px">✳ Refinar edição</div>' +
        ''.join(f'<div id="p7i{i}" style="margin-top:12px"><span style="color:#c15f3c">✓</span> {n}</div>' for i, (n, _) in enumerate(itens7)) + '</div></div>',
     [aparece(f'#p7i{i}', r(c, t), 10) for i, (_, t) in enumerate(itens7)])])
plins += [t for _, t in itens7]

# Passo 8: skill ---------------------------------------------------------
c = 'p8'; t8b, t8c = ts('pede', 68), ts('reutilizar')
C[c] = cena(c, 8, 'SKILL', [
    (INI[c], 'Formato <em>pronto</em>', finder('Edição com IA › Final', '<div style="display:flex;align-items:center;gap:30px"><div style="width:170px;height:302px;border-radius:22px;border:7px solid #1f1e1d;background:url(assets/img/eu.jpg) center 20%/cover"></div>'
        '<div id="p8ok" style="font-weight:800;font-size:32px">video_final.mp4<div style="color:#3a9a3a;margin-top:8px">✓ pronto</div></div></div>', lado=False),
     [pula('#p8ok', r(c, ts('formato')))]),
    (t8b, 'Transforme em <em>skill</em>', janela('Edição com IA', '<div id="p8c"><span class="seta">&gt;</span> transforma esse processo de edição numa <span class="hl">skill</span></div>'),
     [digita_linhas('#p8c', r(c, t8b), 1.2)]),
    (t8c, 'Use <em>sempre</em> que quiser', '<div class="cartao" style="display:flex;gap:28px;align-items:center"><div style="width:120px;height:120px;border-radius:26px;background:#c15f3c;color:#fff;font-size:66px;display:flex;align-items:center;justify-content:center;flex:none">✳</div>'
        '<div><div style="font-size:30px;color:#888">Skill criada com sucesso!</div><div style="font-size:40px;margin-top:4px">edicao-de-video</div>'
        '<div id="p8r" style="display:inline-block;margin-top:12px;background:#e8f5e8;color:#2f7d32;border-radius:12px;padding:6px 14px;font-size:28px">✓ reutilizável</div></div></div>',
     [pula('#p8r', r(c, t8c) + 0.4)])])
plins += [ts('pronto,'), t8c + 0.4]

# Fim --------------------------------------------------------------------
c = 'fim'
lista = ['1. Baixe o Claude', '2. Crie as pastas', '3. Ferramentas', '4. Junte referências', '5. Crie o estilo.md', '6. Peça a edição', '7. Assista e refine', '8. Vire uma skill']
t_com, t_vid = ts('comenta'), ts('vídeo', 78)
C[c] = f'''<template>
  <style>{CSS}
    .lista {{ position: absolute; left: 80px; right: 60px; top: 300px; display: grid; grid-template-columns: 1fr 1fr; gap: 20px 24px; font-weight: 800; font-size: 31px; color: #333; }}
    .lista div {{ display: flex; align-items: center; gap: 12px; }}
    .lista i {{ flex: none; width: 38px; height: 38px; border-radius: 50%; background: #c15f3c; color: #fff; font-style: normal; font-size: 22px; line-height: 38px; text-align: center; }}
    .com {{ position: absolute; left: 80px; width: 560px; top: 640px; }}
    .placa {{ position: absolute; right: 40px; bottom: 150px; background: #fff; border: 5px solid #c15f3c; border-radius: 10px; padding: 6px 18px; font-family: "JetBrains Mono", monospace; font-weight: 800; font-size: 34px; color: #1f1e1d; }}
  </style>
  <div id="root" data-composition-id="fim" data-width="1080" data-height="960">
    <div class="tit" id="tit" style="position:absolute;left:80px;top:175px">Os <em>8 passos</em></div>
    <div class="lista">{''.join(f'<div><i>✓</i>{html.escape(x)}</div>' for x in lista)}</div>
    <div class="cartao com" id="com"><div style="color:#888;font-size:28px;font-weight:600">você · agora</div><div id="comt" style="color:#c15f3c;font-size:46px;font-weight:900;margin-top:8px">VÍDEO</div>
      <div style="display:inline-block;margin-top:10px;background:#fbeee8;color:#c15f3c;border-radius:10px;padding:4px 12px;font-size:28px">tutorial completo no direct</div></div>
    <div class="placa" id="placa">VÍDEO</div>
    {MASCOTE}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#tit", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.05);
    tl.fromTo(".lista div", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.25, stagger: 0.09, ease: "power3.out" }}, 0.2);
    tl.fromTo("#com", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }}, {r(c, t_com) - 0.2});
    {digita('#comt', r(c, t_com) + 0.2, 0.5)}
    tl.fromTo("#placa", {{ opacity: 0, y: 30, rotation: -8 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.35, ease: "back.out(2)" }}, {r(c, t_vid)});
    tl.fromTo(".masc", {{ y: 0 }}, {{ y: -10, duration: 0.45, yoyo: true, repeat: 10, ease: "sine.inOut" }}, 0);
    window.__timelines["fim"] = tl;
  </script>
</template>
'''

# Gancho -----------------------------------------------------------------
C['gancho'] = '''<template>
  <style>
    #root { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; font-family: "Inter", sans-serif; }
    .titg { position: absolute; left: 90px; width: 900px; top: 300px; background: rgba(120,62,30,0.93); color: #fff; border-radius: 34px; padding: 28px 30px; text-align: center; font-weight: 900; font-size: 62px; line-height: 1.15; }
  </style>
  <div id="root" data-composition-id="gancho" data-width="1080" data-height="1920">
    <div class="titg" id="titg">Deixa o Claude Code editar seus vídeos e vai tomar um cafezinho ☕</div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#titg", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }, 0.02);
    window.__timelines["gancho"] = tl;
  </script>
</template>
'''
for cid, txt in C.items():
    open(f'{AQUI}/compositions/{cid}.html', 'w').write(txt)

# Legenda ----------------------------------------------------------------
ws = []
for w in W:
    t = w['t']
    if t.startswith('.md') and ws:
        ws[-1]['t'] += t; ws[-1]['e'] = w['e']; continue
    t = t.replace('Cloud', 'Claude')
    if lim(t) == 'vídeo' and w['s'] > 77: t = t.replace('vídeo', 'VÍDEO')
    ws.append({'t': t, 's': w['s'], 'e': w['e']})
grupos, g = [], []
for i, x in enumerate(ws):
    g.append(x)
    fim = x['t'][-1] in '.,!?:'
    pausa = i + 1 < len(ws) and ws[i + 1]['s'] - x['e'] >= 0.2
    if len(g) == 3 or fim or pausa or i == len(ws) - 1:
        grupos.append(g); g = []
TROCAS = [s for _, s in CENAS[1:]] + [TOTAL]
divs, js = [], []
for gi, gr in enumerate(grupos):
    ini = round(max(0, gr[0]['s'] - 0.04), 3)
    prox = grupos[gi + 1][0]['s'] - 0.04 if gi + 1 < len(grupos) else TOTAL - 0.1
    corte = min([t for t in TROCAS if t > gr[0]['s']])
    fim = round(min(prox, gr[-1]['e'] + 0.5, corte), 3)
    topo = 1150 if gr[0]['s'] < INI['p1'] else 960
    spans = ' '.join(f'<span class="lp" id="l{gi}w{wi}">{html.escape(x["t"])}</span>' for wi, x in enumerate(gr))
    divs.append(f'<div class="lg clip" id="l{gi}" style="top:{topo - 50}px" data-start="{ini}" data-duration="{round(fim - ini, 3)}" data-track-index="0"><div class="pill" id="lp{gi}">{spans}</div></div>')
    js.append(f'tl.fromTo("#lp{gi}", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.1, ease: "power2.out" }}, {ini});')
    for wi, x in enumerate(gr):
        js.append(f'tl.fromTo("#l{gi}w{wi}", {{ backgroundColor: "rgba(193,95,60,0)" }}, {{ backgroundColor: "rgba(193,95,60,1)", duration: 0.06 }}, {x["s"]:.3f});')
        fimw = gr[wi + 1]['s'] if wi + 1 < len(gr) else fim - 0.02
        js.append(f'tl.to("#l{gi}w{wi}", {{ backgroundColor: "rgba(193,95,60,0)", duration: 0.06 }}, {max(x["s"] + 0.07, fimw - 0.06):.3f});')
open(f'{AQUI}/compositions/legendas.html', 'w').write(f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .lg {{ position: absolute; left: 0; width: 1080px; height: 100px; display: flex; align-items: center; justify-content: center; }}
    .pill {{ background: #1f1e1d; border-radius: 20px; padding: 10px 16px; max-width: 900px; text-align: center; overflow-wrap: anywhere; box-shadow: 0 6px 20px rgba(0,0,0,0.25); }}
    .lp {{ display: inline-block; font-family: "Inter", sans-serif; font-weight: 900; font-size: 50px; line-height: 1.2; color: #fff; padding: 0 10px; border-radius: 12px; }}
  </style>
  <div id="root" data-composition-id="legendas" data-width="1080" data-height="1920">
    {(chr(10) + '    ').join(divs)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(js)}
    window.__timelines["legendas"] = tl;
  </script>
</template>
''')

# Index ------------------------------------------------------------------
PARTES = [(1, 0.0, 14.85), (2, 14.85, 26.89), (3, 26.89, 41.43), (4, 41.43, 55.94), (5, 55.94, 70.52), (6, 70.52, TOTAL)]
pessoa = [f'<video id="eu-cheio" class="clip eu cheio" src="assets/video/v1.mp4" muted playsinline data-start="0" data-duration="{INI["p1"]}" data-track-index="2"></video>']
for n, a, b in PARTES:
    a2 = max(a, INI['p1'])
    pessoa.append(f'<video id="eu{n}" class="clip eu meio" src="assets/video/v{n}.mp4" muted playsinline data-start="{a2}" data-media-start="{round(a2 - a, 3)}" data-duration="{round(b - a2, 3)}" data-track-index="2"></video>')
hosts = [f'<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{s}" data-duration="{DUR[cid]}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="{1920 if cid == "gancho" else 960}" style="z-index:{4 if cid == "gancho" else 3}"></div>' for cid, s in CENAS]
sons = [f'<audio id="sw{i}" class="clip" src="assets/audio/whoosh{1 + i % 2}.mp3" data-start="{round(s - 0.06, 3)}" data-duration="0.8" data-track-index="5" data-volume="0.22"></audio>' for i, (_, s) in enumerate(CENAS[1:])]
pl = sorted(plins)
faixa = [f'<audio id="sp{i}" class="clip" src="assets/audio/pin{1 + i % 2}.mp3" data-start="{round(t, 3)}" data-duration="0.45" data-track-index="{6 + i % 2}" data-volume="0.2"></audio>' for i, t in enumerate(pl)]
fala_fim = W[-1]['e']
open(f'{AQUI}/index.html', 'w').write(f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {BEGE}; }}
      #root {{ position: relative; width: 100%; height: 100%; background: {BEGE}; }}
      .eu {{ position: absolute; left: 0; object-fit: cover; }}
      .cheio {{ top: 0; width: 1080px; height: 1920px; object-position: 50% 30%; }}
      .meio {{ top: 960px; width: 1080px; height: 960px; object-position: 50% 18%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      {(chr(10) + '      ').join(pessoa)}
      {(chr(10) + '      ').join(hosts)}
      <div id="legendas" data-composition-id="legendas" data-composition-src="compositions/legendas.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:10"></div>
      <audio id="narracao" class="clip" src="assets/audio/narracao.mp3" data-start="0" data-duration="80.2" data-track-index="4" data-volume="1"></audio>
      <audio id="trilha" class="clip" src="assets/audio/trilha.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="9" data-volume="1" data-fade-out="1.0"
        data-automation='{{"version":1,"lanes":[{{"target":"volume","points":[{{"t":0,"v":0.13}},{{"t":{round(fala_fim + 0.05, 2)},"v":0.13}},{{"t":{round(fala_fim + 0.3, 2)},"v":0.4}},{{"t":{TOTAL},"v":0.4}}]}}]}}'></audio>
      {(chr(10) + '      ').join(sons + faixa)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')
print('cenas', DUR)
for gi, gr in enumerate(grupos): print(gi, ' '.join(x['t'] for x in gr))
