# Los huesitos del Tucán (el que atiende la Isla Selva, v315): python3 pesos_tucantienda.py huesos.json out/malla.npz tucantienda_huesos_anim.json (del lorito)
# Cuerpo, cabeza (con el picote), 2 alas que giran desde arriba (la de +x saluda), 2 piernitas (con su pie) y la cola.
# Igual que pesos_ronda2.py: cada hueso junta unas bolitas del ajuste y gira desde su unión (en la orilla de su bolita principal que mira hacia su papá).
# Medidas en las del ajuste (k=1): la mascota se escala completa a su alto en el juego.
import json, sys, numpy as np
from scipy.spatial.transform import Rotation as Rot
H=json.load(open(sys.argv[1])); P=np.load(sys.argv[2])['P']; OUT=sys.argv[3]; TAU=.10
SPEC={'cuerpo':(['pecho','panza'],None,0,None),'cabeza':(['cabeza','pico'],'cuerpo',0,None),'ala':(['ala'],'cuerpo',1,None),
      'pierna':(['pierna','pie'],'cuerpo',1,None),'cola':(['cola'],'cuerpo',0,None)}
_pl=[b for b in H if b['n']=='pierna'][0]
for b in H:   # la bolita del pie: donde la piel puso los deditos (bajo la piernita, 2 hacia adelante y uno atrás), grandecita y derechita: así los deditos enteros van
  # con su piernita (con la del ajuste, la puntita de los de adentro se iba con el cuerpo)
  if b['n']=='pie': b['c']=[abs(_pl['c'][0]),.035,_pl['c'][2]+.05]; b['r']=[.1,.07,.22]; b['e']=[0,0,0]
import os
for b in H:   # el ala: el óvalo de la piel (un poco más grande), así el ala entera va con su hueso al saludar (con el del ajuste solo iba la orillita)
  if b['n']=='ala': b.update(json.load(open(os.path.join(os.path.dirname(sys.argv[2]),'ala.json'))))
S_=np.diag([-1.,1,1]); B=[]
for b in H:
  R=Rot.from_euler('XYZ',b.get('e',[0,0,0])).as_matrix(); c=np.array(b['c']); r=np.array(b['r'])
  if b['t']=='p': B+=[(b['n'],'d',c,r,R),(b['n'],'i',c*[-1,1,1],r,S_@R@S_)]
  else: B.append((b['n'],'',c,r,R))
def borde(c,r,R,u): v=R.T@u; return 1/np.linalg.norm(v/r)
names=[]; info={}
for hn,(partes,papa,lado,hacia) in SPEC.items():
  for sd in (['d','i'] if lado else ['']):
    bn=hn+('_'+sd if sd else ''); info[bn]=([b for b in B if b[0] in partes and (not lado or b[1]==sd)],papa,sd,hacia); names.append(bn)
piv={}
for bn in names:
  bl,papa,sd,hacia=info[bn]
  if papa is None: piv[bn]=bl[0][2].copy(); continue
  c,r,R=bl[0][2],bl[0][3],bl[0][4]; t=[b for b in B if b[0]==hacia and b[1] in (sd,'')][0][2] if hacia else info[papa][0][0][2]
  u=t-c; u/=np.linalg.norm(u); piv[bn]=c+u*borde(c,r,R,u)*.9
for sd in ('d','i'):   # las alitas giran desde arriba (el hombro), no desde su orilla de adentro
  c,r,R=info['ala_'+sd][0][0][2:5]; piv['ala_'+sd]=c+R@np.array([0,r[1]*.75,0])*np.sign(R[1,1])
BI={n:i for i,n in enumerate(names)}; blobs=[]; extra={}
for bn in names:
  for (nm,sd,c,r,R) in info[bn][0]: blobs.append([BI[bn],*[round(float(v),4) for v in c],*[round(float(v),4) for v in r],*[round(float(v),5) for v in R.ravel()]])
par=[(BI[info[n][1]] if info[n][1] else -1) for n in names]
out=dict(extra); out.update({'bones':[[n,*[round(float(v),4) for v in piv[n]],par[i]] for i,n in enumerate(names)],'blobs':blobs})
Dm=np.stack([np.linalg.norm(((P-np.array(bl[1:4]))@np.array(bl[7:16]).reshape(3,3))/np.array(bl[4:7]),axis=1) for bl in blobs],1); S=np.exp(-(Dm-Dm.min(1,keepdims=True))/TAU); W=np.zeros((len(P),len(names)))
for j,bl in enumerate(blobs): W[:,bl[0]]+=S[:,j]
print({n:int((W.argmax(1)==BI[n]).sum()) for n in names}); print({n:[round(float(v),3) for v in piv[n]] for n in names})
json.dump(out,open(OUT,'w'),separators=(',',':'))
