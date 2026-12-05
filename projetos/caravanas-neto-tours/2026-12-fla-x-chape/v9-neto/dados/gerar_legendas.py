import json, sys, html
OFF = 0.0  # versão 8: voz do Neto começa junto com o vídeo
CORR = {'NetoTours':'Neto Tours','Viagens.':'Viagens,','sonhos.':'sonhos,','Realizando':'realizando','Criando':'criando','Maracanã.':'Maracanã!','Deca.':'deca!','Viagens,':'Viagens:','Pissarras,':'Piçarras,','DECA.':'deca!','Campo,':'campo,','vaga.':'vaga!','Viagens.':'Viagens:','sonhos.':'sonhos,'}
w = json.load(open(sys.argv[1]))['words']
ws = [{'t':CORR.get(x['text'].strip(), x['text'].strip()),'s':x['start']+OFF,'e':x['end']+OFF} for x in w if x['text'].strip()!='hein?']
grupos=[]; g=[]
for i,x in enumerate(ws):
    g.append(x)
    fim = x['t'][-1] in '.,!?'
    pausa = i+1<len(ws) and ws[i+1]['s']-x['e']>=0.15
    if len(g)==3 or fim or pausa or i==len(ws)-1:
        grupos.append(g); g=[]
# junta grupo de 1 palavra curta ao seguinte quando não há pausa
out=[]
for gr in grupos:
    if out and len(out[-1])==1 and len(out[-1][0]['t'])<=3 and out[-1][0]['t'][-1] not in '.,!' and len(out[-1])+len(gr)<=3:
        out[-1]+=gr
    else: out.append(gr)
grupos=out
divs=[]; js=[]
for gi,gr in enumerate(grupos):
    ini=round(gr[0]['s']-0.05,3)
    prox = grupos[gi+1][0]['s']-0.05 if gi+1<len(grupos) else 29.3
    TROCAS=[1.42,6.01,8.91,15.83,18.80,20.65,22.54]
    corte=min([t for t in TROCAS if t>gr[0]['s']]+[99])
    fim=round(min(prox, gr[-1]['e']+0.6, corte),3)
    spans=''.join(f'<span class="lg-p" id="lg-{gi}-{wi}">{html.escape(x["t"].upper())}</span> ' for wi,x in enumerate(gr))
    topo = ' style="top:860px"' if 8.91 <= gr[0]['s'] < 15.83 else (' style="top:860px"' if 1.42 <= gr[0]['s'] < 6.01 else '')
    divs.append(f'<div class="lg-g clip" id="lg-{gi}"{topo} data-start="{ini}" data-duration="{round(fim-ini,3)}" data-track-index="0"><div class="lg-linha" id="lg-l-{gi}">{spans.strip()}</div></div>')
    for wi,x in enumerate(gr):
        js.append(f'tl.fromTo("#lg-{gi}-{wi}",{{opacity:0,scale:0.6,y:16}},{{opacity:1,scale:1,y:0,duration:0.12,ease:"back.out(2.4)"}},{x["s"]:.3f});')
        js.append(f'tl.fromTo("#lg-{gi}-{wi}",{{color:"#e8925f"}},{{color:"#e8925f",duration:0.01}},{x["s"]:.3f});')
        js.append(f'tl.to("#lg-{gi}-{wi}",{{color:"#ffffff",duration:0.12}},{x["e"]:.3f});')
    js.append(f'tl.fromTo("#lg-l-{gi}",{{opacity:1}},{{opacity:0,duration:0.1,ease:"power2.in"}},{fim-0.1:.3f});')
doc=f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .lg-g {{ position: absolute; left: 0; top: 1138px; width: 1008px; height: 100px; display: flex; align-items: center; justify-content: center; text-align: center; overflow: visible; }}
    .lg-linha {{ width: 780px; margin-left: 0; text-align: center; overflow-wrap: anywhere; }}
    .lg-p {{ display: inline-block; margin: 0 0.12em; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 58px; line-height: 1.05; color: #fff;
      text-shadow: 0 4px 14px rgba(0,0,0,0.9), 0 0 3px rgba(0,0,0,1), 0 0 18px rgba(0,0,0,0.7); opacity: 0; }}
  </style>
  <div id="root" data-composition-id="legendas" data-width="1080" data-height="1920">
    {chr(10).join("    "+d for d in divs)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    "+j for j in js)}
    window.__timelines["legendas"] = tl;
  </script>
</template>
'''
open(sys.argv[2],'w').write(doc)
for gi,gr in enumerate(grupos): print(gi, ' '.join(x['t'] for x in gr))
