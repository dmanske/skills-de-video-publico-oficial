# Gera os caminhos SVG do mapa (estados do IBGE) e do trajeto, em "unidades de mundo".
import json, math, sys
K = 100.0
COS = math.cos(math.radians(25))
def proj(lon, lat):
    return ((lon + 54) * K * COS, (-19 - lat) * K)
d = json.load(open(sys.argv[1]))
UFS = {'42':'sc','41':'pr','35':'sp','33':'rj','31':'mg','43':'rs','50':'ms','32':'es','52':'go'}
paths = {}
for f in d['features']:
    c = f['properties']['codarea']
    if c not in UFS: continue
    g = f['geometry']; polys = g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    parts=[]
    for poly in polys:
        for ring in poly:
            pts=[proj(*p) for p in ring]
            # simplificação simples: pula pontos a menos de 0.6 unidade
            out=[pts[0]]
            for p in pts[1:]:
                if math.dist(p,out[-1])>0.6: out.append(p)
            parts.append('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in out)+' Z')
    paths[UFS[c]]=' '.join(parts)
# trajeto pela estrada (paradas + pontos de passagem)
rota = [
 ('blumenau',-49.0661,-26.9194,True),('gaspar',-48.9586,-26.9314,True),
 (None,-48.80,-26.93,False),('itajai',-48.6617,-26.9078,True),(None,-48.66,-26.84,False),
 ('picarras',-48.6717,-26.7639,True),(None,-48.70,-26.55,False),('joinville',-48.8456,-26.3045,True),
 (None,-49.00,-25.85,False),('curitiba',-49.2731,-25.4284,True),
 (None,-48.40,-24.90,False),(None,-47.84,-24.49,False),(None,-47.10,-23.85,False),(None,-46.63,-23.55,False),
 (None,-45.89,-23.18,False),(None,-45.10,-22.75,False),(None,-44.45,-22.47,False),(None,-43.75,-22.75,False),
 ('rio',-43.2302,-22.9122,True)]
pts=[proj(lo,la) for _,lo,la,_ in rota]
L=0; cum=[0]
for a,b in zip(pts,pts[1:]): L+=math.dist(a,b); cum.append(L)
paradas={n:{'x':round(pts[i][0],2),'y':round(pts[i][1],2),'f':round(cum[i]/L,5)} for i,(n,_,_,s) in enumerate(rota) if s}
# graticule (linhas de grade a cada 1 grau)
grade=[]
for lon in range(-54,-39):
    a=proj(lon,-19); b=proj(lon,-31); grade.append(f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}')
for lat in range(-31,-18):
    a=proj(-54,lat); b=proj(-40,lat); grade.append(f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}')
out={'estados':paths,'rota':'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts),'comprimento':round(L,2),'paradas':paradas,'grade':' '.join(grade),
     'centro':{k:[round(v,2) for v in proj(*ll)] for k,ll in {'sc':(-50.4,-27.3),'cluster':(-48.86,-26.62),'curitiba':(-48.98,-26.15),'largo':(-46.25,-24.95)}.items()}}
json.dump(out,open(sys.argv[2],'w'))
print('comprimento',L, {k:v['f'] for k,v in paradas.items()}, out['centro'])
