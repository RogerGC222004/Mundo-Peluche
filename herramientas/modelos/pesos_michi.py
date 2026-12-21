# Los huesitos del Michi galáctico (el que atiende la tienda de la estación, v315): python3 pesos_michi.py huesos.json out/malla.npz michi_huesos_anim.json (de Topo)
# Cuerpo (con el collar), cabeza (con cachetes, orejas y naricita), 2 antenitas (su óvalo sale de la piel: out/antena.json), 2 brazos (el de +x saluda),
# 2 piernas (con su pie) y la colita (un solo hueso, con bolitas a lo largo de su curva: out/cola_huesos.json; gira desde su raíz).
# Igual que pesos_ronda2.py: cada hueso junta unas bolitas del ajuste y gira desde su unión (en la orilla de su bolita principal que mira hacia su papá).
# Medidas en las del ajuste (k=1): el Michi se escala completo a su alto en el juego.
import json, sys, os, numpy as np
from scipy.spatial.transform import Rotation as Rot
H=json.load(open(sys.argv[1])); P=np.load(sys.argv[2])['P']; OUT=sys.argv[3]; TAU=.10
SPEC={'cuerpo':(['pecho','panza'],None,0,None),'cabeza':(['cabeza','cachete','oreja'],'cuerpo',0,None),'antena':(['antena'],'cabeza',1,None),
      'brazo':(['brazo'],'cuerpo',1,None),'pierna':(['pierna','pie'],'cuerpo',1,None),'cola':(['cola'],'cuerpo',0,None)}
_d=os.path.dirname(sys.argv[2]); H.append({'n':'antena','t':'p',**json.load(open(os.path.join(_d,'antena.json')))})   # (como quedó en la piel)
CO=json.load(open(os.path.join(_d,'cola_huesos.json')))
S_=np.diag([-1.,1,1]); B=[]
for b in H:
  R=Rot.from_euler('XYZ',b.get('e',[0,0,0])).as_matrix(); c=np.array(b['c']); r=np.array(b['r'])
  if b['t']=='p': B+=[(b['n'],'d',c,r,R),(b['n'],'i',c*[-1,1,1],r,S_@R@S_)]
  else: B.append((b['n'],'',c,r,R))
for q in CO['pts']: B.append(('cola','',np.array(q,float),np.full(3,CO['r']*1.8),np.eye(3)))   # (la colita va de un solo lado: sus bolitas no llevan espejo)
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
for sd in ('d','i'):   # los brazos giran desde el hombro (lo de arriba de su óvalo), no desde su orilla de adentro
  c,r,R=info['brazo_'+sd][0][0][2:5]; u=R@np.array([0,1.,0]); u=u if u[1]>0 else -u; piv['brazo_'+sd]=c+u*borde(c,r,R,u)*.85
piv['cola']=np.array(CO['c'],float)   # (la colita gira desde su raíz)
BI={n:i for i,n in enumerate(names)}; blobs=[]; extra={}
for bn in names:
  for (nm,sd,c,r,R) in info[bn][0]: blobs.append([BI[bn],*[round(float(v),4) for v in c],*[round(float(v),4) for v in r],*[round(float(v),5) for v in R.ravel()]])
par=[(BI[info[n][1]] if info[n][1] else -1) for n in names]
out=dict(extra); out.update({'bones':[[n,*[round(float(v),4) for v in piv[n]],par[i]] for i,n in enumerate(names)],'blobs':blobs})
Dm=np.stack([np.linalg.norm(((P-np.array(bl[1:4]))@np.array(bl[7:16]).reshape(3,3))/np.array(bl[4:7]),axis=1) for bl in blobs],1); S=np.exp(-(Dm-Dm.min(1,keepdims=True))/TAU); W=np.zeros((len(P),len(names)))
for j,bl in enumerate(blobs): W[:,bl[0]]+=S[:,j]
print({n:int((W.argmax(1)==BI[n]).sum()) for n in names}); print({n:[round(float(v),3) for v in piv[n]] for n in names})
json.dump(out,open(OUT,'w'),separators=(',',':'))
