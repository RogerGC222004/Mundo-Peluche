# Los huesitos de los animalitos de la isla (v313, ronda 1 de animaciones): python3 pesos_isla.py cerca.json huesos_isla.json
# Entra: las figuras de cerca del juego (exportar_cerca.py: cr_conejo, cr_osito… con los puntos en el mismo orden que en el juego) y las bolitas
# de cada animal (<animal>_huesos.json: centro, tamaño y giro de cada parte). Cada hueso junta unas partes (la cabeza: cabeza, cachetes y hocico…)
# y gira desde su unión: en el borde de su parte principal que mira hacia su papá (la patita desde el hombro o la cadera, la cabeza desde el cuello).
# Cada punto de la piel es del hueso de la parte más cercana; solo cerca de las uniones se reparte entre los dos (ahí la piel se estira suavecito)
# y nunca con poquito (menos de 12 %): así las patitas se mueven completas y firmes.
# Sale: para cada animal, sus huesos [nombre, x, y, z (su unión), papá] y sus bolitas [hueso, centro, tamaño, giro]; el juego (critPesos) reparte
# cada punto de la piel entre los huesos con ellas al cargar.
import json, sys, os, base64, numpy as np
from scipy.spatial.transform import Rotation as Rot
D=json.load(open(sys.argv[1])); OUT=sys.argv[2]; AQUI=os.path.dirname(os.path.abspath(__file__))
TAU=.10; CORTE=.12
# animal: (archivo de bolitas, huesos: nombre → (partes, papá, ¿de cada lado?, hacia dónde está su unión))
SPEC={
 'cr_conejo':('conejo',{'cuerpo':(['cuerpo','lomo','pecho','anca'],None,0,None),'cabeza':(['cabeza','cachete','frente_cab'],'cuerpo',0,None),
    'oreja':(['oreja','oreja_doblada'],'cabeza',1,None),'pata_del':(['pata_del','mano'],'cuerpo',1,None),'pata_tras':(['pie_tras'],'cuerpo',1,'anca'),'cola':(['cola'],'cuerpo',0,None)}),
 'cr_osito':('osito',{'cuerpo':(['cuerpo','cadera','pancita'],None,0,None),'cabeza':(['cabeza','cachete','hocico'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
    'brazo':(['brazo','mano'],'cuerpo',1,None),'pierna':(['pierna','pie'],'cuerpo',1,None),'cola':(['cola'],'cuerpo',0,None)}),
 'cr_cerdito':('cerdito',{'cuerpo':(['pecho','panza','cadera'],None,0,None),'cabeza':(['cabeza','cachete','hocico'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
    'pata_del':(['pata_del','pezuna_del'],'cuerpo',1,None),'pata_tras':(['anca','pata_tras','pezuna_tras'],'cuerpo',1,'cadera')}),
 'cr_gatito':('gatito',{'cuerpo':(['pecho','panza','cadera'],None,0,None),'cabeza':(['cabeza','cachete','hocico'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
    'pata_del':(['pata_del','pie_del'],'cuerpo',1,None),'pata_tras':(['anca','pata_tras','pie_tras'],'cuerpo',1,'cadera')}),
 'cr_ovejita':('ovejita',{'cuerpo':(['pecho','panza','cadera'],None,0,None),'cabeza':(['cara','hocico','gorro','copete'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
    'pata_del':(['pata_del','pie_del'],'cuerpo',1,None),'pata_tras':(['pata_tras','pie_tras'],'cuerpo',1,None),'cola':(['cola'],'cuerpo',0,None)}),
 'cr_pato':('patito',{'cuerpo':(['pecho','panza'],None,0,None),'cabeza':(['cabeza','pico','copete'],'cuerpo',0,None),'ala':(['ala'],'cuerpo',1,None),
    'pierna':(['pierna','pie'],'cuerpo',1,None),'cola':(['cola'],'cuerpo',0,None)}),
}
SPEC['cr_osoGoma']=SPEC['cr_osito']
S_=np.diag([-1.,1,1])
def bolitas(f):
  H=json.load(open(os.path.join(AQUI,f+'_huesos.json'))); out=[]; by={b['n']:b for b in H if 'c' in b}
  for b in H:
    if b['t']=='espejo':
      o=by[b['espejo_de']]; R=Rot.from_euler('XYZ',o.get('e',[0,0,0])).as_matrix(); c=np.array(o['c'])*[-1,1,1]
      out.append((b['n'],'d' if c[0]>0 else 'i',c,np.array(o['r']),S_@R@S_)); continue
    R=Rot.from_euler('XYZ',b.get('e',[0,0,0])).as_matrix(); c=np.array(b['c']); r=np.array(b['r'])
    if b['t']=='p': out+= [(b['n'],'d',c,r,R),(b['n'],'i',c*[-1,1,1],r,S_@R@S_)]
    else: out.append((b['n'],('d' if c[0]>0 else 'i') if abs(c[0])>.02 else '',c,r,R))
  return out
def dist(P,c,r,R): return np.linalg.norm(((P-c)@R)/r,axis=1)
def borde(c,r,R,u): v=R.T@u; return 1/np.linalg.norm(v/r)   # (qué tan lejos está la orilla de la bolita en esa dirección)
res={}
for k,(f,H) in SPEC.items():
  if k not in D: continue
  P=np.array(D[k]['p'],float).reshape(-1,3); B=bolitas(f)
  # los huesos (los de cada lado: _d a la derecha (+x), _i a la izquierda)
  names=[]; info={}
  for hn,(partes,papa,lado,hacia) in H.items():
    for sd in (['d','i'] if lado else ['']):
      bn=hn+('_'+sd if sd else ''); bl=[b for b in B if b[0] in (partes or []) and (not lado or b[1]==sd)]
      info[bn]=(bl,papa,sd,hacia); names.append(bn)
  piv={}
  for bn in names:
    bl,papa,sd,hacia=info[bn]
    if papa is None: piv[bn]=bl[0][2].copy(); continue
    c,r,R=bl[0][2],bl[0][3],bl[0][4]
    if hacia: t=[b for b in B if b[0]==hacia and b[1] in (sd,'')][0][2]
    else: t=info[papa][0][0][2]
    u=t-c; u/=np.linalg.norm(u); piv[bn]=c+u*borde(c,r,R,u)*.9
  # la colita del gatito y del cerdito no tiene bolita: los puntos de atrás de la cadera (el gatito) o junto a la colita de resorte (el cerdito)
  extra=None
  if k=='cr_gatito': cad=[b for b in B if b[0]=='cadera'][0]; z0=cad[2][2]-cad[3][2]*.95; extra=P[:,2]<z0
  if k=='cr_cerdito': extra=(np.linalg.norm(P-np.array([0,.647,-.461]),axis=1)<.13)&(P[:,2]<-.42)
  if extra is not None and extra.any():
    names.append('cola'); info['cola']=([], 'cuerpo','',None); zz=P[extra][:,2].max(); cerca=extra&(P[:,2]>zz-.04); piv['cola']=P[cerca].mean(0)*[0,1,1]+[0,0,.01]
  BI={n:i for i,n in enumerate(names)}
  # las bolitas de cada hueso (el juego reparte la piel con ellas al cargar: así sirve con cualquier calidad, aunque las naricitas cambien de puntos)
  blobs=[]
  for bn in names:
    for (nm,sd,c,r,R) in info[bn][0]: blobs.append([BI[bn],*[round(float(v),4) for v in c],*[round(float(v),4) for v in r],*[round(float(v),5) for v in R.ravel()]])
  par=[(BI[info[n][1]] if info[n][1] else -1) for n in names]
  bones=[[n,*[round(float(v),4) for v in piv[n]],par[i]] for i,n in enumerate(names)]
  out={'bones':bones,'blobs':blobs}
  if k=='cr_gatito': out['cola']={'b':BI['cola'],'z':round(float(z0),4)}
  if k=='cr_cerdito': out['cola']={'b':BI['cola'],'c':[0,.647,-.461],'r':.13,'zmax':-.42}
  res[k[3:]]=out
  # (revisión aquí mismo, igual que en el juego: cuántos puntos manda cada hueso)
  Dm=np.stack([dist(P,np.array(bl[1:4]),np.array(bl[4:7]),np.array(bl[7:16]).reshape(3,3)) for bl in blobs],1); dmin=Dm.min(1,keepdims=True); S=np.exp(-(Dm-dmin)/TAU); W=np.zeros((len(P),len(names)))
  for j,bl in enumerate(blobs): W[:,bl[0]]+=S[:,j]
  if extra is not None and extra.any(): W[extra]=0; W[extra,BI['cola']]=1
  print(k, len(P), 'huesos', len(names), {n:int((W.argmax(1)==BI[n]).sum()) for n in names})
json.dump(res,open(OUT,'w'),separators=(',',':'))
