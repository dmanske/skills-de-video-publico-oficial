import json, sys
m = json.load(open(sys.argv[1]))
est = m['estados']
cidades = [  # id, rótulo, tempo local do pino, lado do rótulo
 ('blumenau','BLUMENAU',0.78,'cimaesq'),('gaspar','GASPAR',2.18,'baixo'),('itajai','ITAJAÍ',2.96,'dir'),
 ('picarras','PIÇARRAS',3.88,'dir'),('joinville','JOINVILLE',4.76,'esq'),('curitiba','CURITIBA',5.56,'esq'),
 ('rio','MARACANÃ · RIO',6.3,'rio')]
pinos=''.join(f'''
    <div class="mp-ancora" id="mp-a-{c}"><div class="mp-pino" id="mp-p-{c}"><span class="mp-anel"></span><span class="mp-ponto"></span></div><div class="mp-rot mp-rot-{lado}" id="mp-r-{c}">{rot}</div></div>''' for c,rot,_,lado in cidades)
estados=''.join(f'<path id="mp-uf-{k}" class="mp-uf" d="{v}"/>' for k,v in est.items())
html=f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: radial-gradient(circle at 60% 40%, #13202f, #070b11 75%); font-family: "Inter", sans-serif; color: #fff; }}
    #mp-svg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .mp-uf {{ fill: transparent; stroke: rgba(255,255,255,0.28); stroke-linejoin: round; }}
    #mp-grade {{ fill: none; stroke: #8fb3d9; opacity: 0.0; }}
    #mp-rota-brilho {{ fill: none; stroke: #e01e2b; opacity: 0.35; stroke-linecap: round; stroke-linejoin: round; }}
    #mp-rota {{ fill: none; stroke: #ff3b45; stroke-linecap: round; stroke-linejoin: round; }}
    #mp-camada {{ position: absolute; inset: 0; }}
    .mp-ancora {{ position: absolute; left: 0; top: 0; width: 0; height: 0; }}
    .mp-pino {{ position: absolute; left: -22px; top: -22px; width: 44px; height: 44px; opacity: 0; }}
    .mp-anel {{ position: absolute; inset: 0; border-radius: 50%; border: 4px solid #ff3b45; background: rgba(224,30,43,0.25); }}
    .mp-ponto {{ position: absolute; left: 13px; top: 13px; width: 18px; height: 18px; border-radius: 50%; background: #fff; }}
    .mp-rot {{ position: absolute; white-space: nowrap; font-weight: 900; font-size: 34px; letter-spacing: 0.06em; padding: 6px 14px; background: rgba(7,11,17,0.78); border-left: 5px solid #ff3b45; opacity: 0; }}
    .mp-rot-esq {{ right: 34px; top: -26px; }}
    .mp-rot-dir {{ left: 34px; top: -26px; }}
    .mp-rot-baixo {{ left: -60px; top: 34px; }}
    .mp-rot-cimaesq {{ right: -30px; top: -84px; }}
    .mp-rot-rio {{ right: -40px; top: 66px; font-size: 40px; border-left-color: #f2c14e; }}
    .mp-rot-cima {{ left: -150px; top: -100px; font-size: 40px; border-left-color: #f2c14e; }}
    #mp-cabeca {{ position: absolute; left: 0; top: 0; width: 0; height: 0; }}
    #mp-cabeca-ponto {{ position: absolute; left: -14px; top: -14px; width: 28px; height: 28px; border-radius: 50%; background: #fff; box-shadow: 0 0 22px 8px rgba(255,59,69,0.8); opacity: 0; }}
    #mp-estadio {{ position: absolute; left: -42px; top: -52px; width: 84px; height: auto; opacity: 0; filter: drop-shadow(0 0 18px rgba(255,59,69,0.7)); }}
    #mp-titulo-wrap {{ position: absolute; left: 120px; top: 300px; width: 768px; text-align: center; }}
    #mp-titulo {{ display: inline-block; font-weight: 900; font-size: 36px; letter-spacing: 0.12em; padding: 12px 26px; background: rgba(7,11,17,0.8); border: 3px solid #f2c14e; border-radius: 999px; color: #f2c14e; }}
    #mp-sc-wrap {{ position: absolute; left: 120px; top: 380px; width: 768px; text-align: center; }}
    #mp-sc {{ display: inline-block; font-family: "Archivo Black", sans-serif; font-size: 54px; color: #fff; text-shadow: 0 6px 24px rgba(0,0,0,0.7); opacity: 0; }}
    #mp-p-rio {{ display: none; }}
    #mp-credito {{ position: absolute; left: 130px; top: 250px; font-size: 22px; color: rgba(255,255,255,0.55); background: rgba(7,11,17,0.6); padding: 3px 8px; }}
  </style>
  <div id="root" data-composition-id="mapa" data-width="1080" data-height="1920">
    <svg id="mp-svg" viewBox="0 0 1080 1920" data-layout-ignore>
      <g id="mp-cam">
        <image href="assets/mapa/sat-largo2.jpg" x="-90.63" y="-200" width="1450.1" height="1900" preserveAspectRatio="none"/>
        <image id="mp-sat-sc" href="assets/mapa/sat-sc2.jpg" x="335.3" y="590" width="244.7" height="410" preserveAspectRatio="none"/>
        <rect x="-90.63" y="-200" width="1450.1" height="1900" fill="rgba(5,8,14,0.22)"/>
        <path id="mp-grade" d="{m['grade']}"/>
        {estados}
        <path id="mp-rota-brilho" d="{m['rota']}"/>
        <path id="mp-rota" d="{m['rota']}"/>
      </g>
    </svg>
    <div id="mp-camada" data-layout-allow-overflow data-layout-allow-overlap>{pinos}
      <div id="mp-cabeca"><div id="mp-cabeca-ponto"></div></div>
      <div class="mp-ancora" id="mp-a-estadio"><img id="mp-estadio" src="assets/img/escudo-flamengo.png" alt="Escudo do Flamengo" /></div>
    </div>
    <div id="mp-titulo-wrap"><span id="mp-titulo">O CAMINHO DA CARAVANA</span></div>
    <div id="mp-sc-wrap"><span id="mp-sc">SAÍDA: SANTA CATARINA</span></div>
    <div id="mp-credito" data-layout-ignore>Imagens: Esri, Maxar, Earthstar Geographics</div>
  </div>
  <script>
    (function () {{
      const M = {json.dumps({'paradas':m['paradas'],'comprimento':m['comprimento'],'centro':m['centro']})};
      const AX = 504, AY = 560;
      const C = M.centro;
      // câmera: [tempo, x, y, zoom]
      const CAM = [[0, C.sc[0], C.sc[1], 2.2], [0.1, C.sc[0], C.sc[1], 2.2], [0.75, C.cluster[0], C.cluster[1], 7],
                   [4.76, C.cluster[0], C.cluster[1]-6, 7], [5.3, C.curitiba[0], 715, 3.0], [5.65, C.curitiba[0], 715, 3.0],
                   [6.65, 712, 470, 1.22], [7.05, 712, 470, 1.2]];
      const P = M.paradas;
      // avanço da linha: [tempo, fração]
      const ROTA = [[0.78, 0], [2.18, P.gaspar.f], [2.96, P.itajai.f], [3.88, P.picarras.f], [4.76, P.joinville.f], [5.56, P.curitiba.f], [6.68, 1]];
      const suave = (u) => u < 0.5 ? 4*u*u*u : 1 - Math.pow(-2*u + 2, 3) / 2;
      function interp(K, t, n, ease) {{
        if (t <= K[0][0]) return K[0].slice(1);
        for (let i = 1; i < K.length; i++) {{
          if (t <= K[i][0]) {{
            const a = K[i-1], b = K[i]; let u = (t - a[0]) / (b[0] - a[0]); u = ease ? suave(u) : u;
            const out = []; for (let j = 1; j <= n; j++) out.push(a[j] + (b[j] - a[j]) * u); return out;
          }}
        }}
        return K[K.length-1].slice(1);
      }}
      const root = document.querySelector('[data-composition-id="mapa"]');
      const q = (s) => root.querySelector(s);
      const satSC = q('#mp-sat-sc'), cam = q('#mp-cam'), rota = q('#mp-rota'), brilho = q('#mp-rota-brilho'), grade = q('#mp-grade');
      const ufs = root.querySelectorAll('.mp-uf');
      const L = rota.getTotalLength() || M.comprimento;
      [rota, brilho].forEach(p => {{ p.style.strokeDasharray = L + ' ' + (L + 10); }});
      const ancoras = Object.keys(P).map(k => [q('#mp-a-' + k), P[k]]);
      const estadio = q('#mp-a-estadio'), cabeca = q('#mp-cabeca');
      function render(t) {{
        const [cx, cy, z] = interp(CAM, t, 3, true);
        const tx = AX - cx * z, ty = AY - cy * z;
        cam.setAttribute('transform', `translate(${{tx}},${{ty}}) scale(${{z}})`);
        satSC.style.opacity = Math.max(0, Math.min(1, (z - 2.2) / 1.2));
        rota.style.strokeWidth = 9 / z; brilho.style.strokeWidth = 26 / z;
        grade.style.strokeWidth = 1.2 / z; ufs.forEach(u => u.style.strokeWidth = 1.6 / z);
        const [f] = t < ROTA[0][0] ? [0] : interp(ROTA, t, 1, false);
        const off = L * (1 - f); rota.style.strokeDashoffset = off; brilho.style.strokeDashoffset = off;
        const sp = (x, y) => `translate(${{(x*z+tx).toFixed(1)}}px, ${{(y*z+ty).toFixed(1)}}px)`;
        ancoras.forEach(([el, p]) => {{ el.style.transform = sp(p.x, p.y); }});
        estadio.style.transform = sp(P.rio.x, P.rio.y);
        const pt = rota.getPointAtLength(Math.max(0.01, L * f));
        cabeca.style.transform = sp(pt.x, pt.y);
      }}
      const relogio = {{ t: 0 }};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo(relogio, {{ t: 0 }}, {{ t: 7.05, duration: 7.05, ease: "none", onUpdate: () => render(relogio.t) }}, 0);
      render(0);
      // entrada da cena
      tl.fromTo("#mp-svg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power2.out" }}, 0);
      tl.fromTo("#mp-titulo", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 0.15);
      tl.to("#mp-titulo", {{ opacity: 0, y: -20, duration: 0.3, ease: "power2.in" }}, 4.9);
      // "Santa Catarina": o estado acende
      // pinos e nomes, cada um quando a cidade é falada
      const T = {json.dumps({c:t for c,_,t,_ in cidades})};
      Object.keys(T).forEach(k => {{
        tl.fromTo("#mp-p-" + k, {{ opacity: 0, scale: 0.2 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, T[k] - 0.05);
        tl.fromTo("#mp-r-" + k, {{ opacity: 0, x: k === "itajai" || k === "picarras" ? -12 : 12 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, T[k]);
      }});
      // no plano aberto, os nomes do litoral saem para não se amontoar
      tl.to(["#mp-r-gaspar", "#mp-r-itajai", "#mp-r-picarras", "#mp-r-joinville"], {{ opacity: 0, duration: 0.25 }}, 5.65);
      tl.to(["#mp-p-gaspar", "#mp-p-itajai", "#mp-p-picarras", "#mp-p-joinville"], {{ scale: 0.45, duration: 0.4 }}, 5.65);
      tl.to(["#mp-p-blumenau", "#mp-p-curitiba"], {{ scale: 0.7, duration: 0.4 }}, 5.65);
      tl.to("#mp-r-blumenau", {{ opacity: 0, duration: 0.25 }}, 5.65);
      tl.to("#mp-r-curitiba", {{ opacity: 0, duration: 0.25 }}, 6.2);
      tl.fromTo("#mp-cabeca-ponto", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.78);
      tl.to("#mp-cabeca-ponto", {{ opacity: 0, duration: 0.2 }}, 6.68);
      tl.fromTo("#mp-estadio", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1.25, duration: 0.35, ease: "back.out(2)" }}, 6.68);
      window.__timelines["mapa"] = tl;
    }})();
  </script>
</template>
'''
open(sys.argv[2],'w').write(html)
print('ok', len(html))
