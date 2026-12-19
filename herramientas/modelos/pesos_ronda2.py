# Los huesitos de los animalitos del bosque y la meseta (v313, ronda 2 de animaciones): python3 pesos_ronda2.py cerca2.json huesos_ronda2.json
# Igual que pesos_isla.py (ver ahí): cada hueso junta unas partes (bolitas de <animal>_huesos.json, por el tamaño k de su piel) y gira desde su unión.
# Venado, conejo del bosque, ardilla y búho: piel con huesitos. Peluchito hongo y gaviota (se dibujan en grupo): el juego mueve sus puntos
# en la tarjeta de video con el mismo reparto (un hueso por punto además del cuerpo).
import json, sys, os, numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:]
from scipy.spatial.transform import Rotation as Rot
D=json.load(open(sys.argv[1])); OUT=sys.argv[2]; AQUI=os.path.dirname(os.path.abspath(__file__)); TAU=.10
K={'venado':1.8367,'conejo_bosque':.7642,'ardilla':.6178,'buho':.8997,'hongo':.9325,'gaviota':1.}
SPEC={
 'venado':('fo_venado','venado',{'cuerpo':(['pecho','panza','cadera'],None,0,None),'cuello':(['cuello'],'cuerpo',0,None),'cabeza':(['cabeza','hocico'],'cuello',0,None),
    'oreja':(['oreja'],'cabeza',1,None),'pata_del':(['muslo_del','pata_del','pezuna_del'],'cuerpo',1,None),'pata_tras':(['anca','pata_tras','pezuna_tras'],'cuerpo',1,'cadera'),'cola':(['cola'],'cuerpo',0,None)}),
 'conejoB':('fo_conejo','conejo_bosque',{'cuerpo':(['pecho','panza','cadera','anca'],None,0,None),'cabeza':(['cabeza','cachete','hocico'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
    'pata_del':(['pata_del'],'cuerpo',1,None),'pata_tras':(['pie_tras'],'cuerpo',1,'anca'),'cola':(['cola'],'cuerpo',0,None)}),
 'ardilla':('fo_ardilla','ardilla',{'cuerpo':(['pecho','panza','cadera'],None,0,None),'cabeza':(['cabeza','cachete','hocico'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
    'brazo':(['brazo'],'cuerpo',1,None),'pata_tras':(['anca','pie_tras'],'cuerpo',1,'cadera')}),
 'buho':('fo_buho','buho',{'cuerpo':(['pecho','panza','cadera','pie'],None,0,None),'cabeza':(['cabeza','pico','oreja'],'cuerpo',0,None),'ala':(['ala'],'cuerpo',1,None),'cola':(['cola'],'cuerpo',0,None)}),
 'hongo':('mf_cuerpo','hongo',{'cuerpo':(['pecho','panza','cadera'],None,0,None),'pie':(['pie'],'cuerpo',1,None),'brazo':(['brazo'],'cuerpo',1,None)}),
 'gaviota':('gv_camina','gaviota',{'cuerpo':(['pecho','panza','ala','punta','cola'],None,0,None),'cabeza':(['cabeza','pico'],'cuerpo',0,None),'pierna':(['pierna','pie'],'cuerpo',1,None)}),
 'gaviotaV':('gv_vuela','gaviota',{'cuerpo':(['pecho','panza','cola'],None,0,None),'cabeza':(['cabeza','pico'],'cuerpo',0,None),'pierna':(['pierna','pie'],'cuerpo',1,None)}),
}
S_=np.diag([-1.,1,1])
def bolitas(f,k):
  H=json.load(open(os.path.join(AQUI,f+'_huesos.json'))); out=[]
  for b in H:
    if 'c' not in b: continue
    R=Rot.from_euler('XYZ',b.get('e',[0,0,0])).as_matrix(); c=np.array(b['c'])*k; r=np.array(b['r'])*k
    if b['t']=='p': out+= [(b['n'],'d',c,r,R),(b['n'],'i',c*[-1,1,1],r,S_@R@S_)]
    else: out.append((b['n'],('d' if c[0]>0 else 'i') if abs(c[0])>.02 else '',c,r,R))
  return out
def dist(P,c,r,R): return np.linalg.norm(((P-c)@R)/r,axis=1)
def borde(c,r,R,u): v=R.T@u; return 1/np.linalg.norm(v/r)
res={}
for key,(gk,f,H) in SPEC.items():
  P=np.array(D[gk]['p'],float).reshape(-1,3); B=bolitas(f,K[f])
  names=[]; info={}
  for hn,(partes,papa,lado,hacia) in H.items():
    for sd in (['d','i'] if lado else ['']):
      bn=hn+('_'+sd if sd else ''); bl=[b for b in B if b[0] in partes and (not lado or b[1]==sd)]
      if key=='hongo' and bn=='brazo_d': continue   # (el bracito derecho del hongo es otra pieza: se mueve aparte)
      info[bn]=(bl,papa,sd,hacia); names.append(bn)
  piv={}
  for bn in names:
    bl,papa,sd,hacia=info[bn]
    if papa is None: piv[bn]=bl[0][2].copy(); continue
    c,r,R=bl[0][2],bl[0][3],bl[0][4]
    t=[b for b in B if b[0]==hacia and b[1] in (sd,'')][0][2] if hacia else info[papa][0][0][2]
    u=t-c; u/=np.linalg.norm(u); piv[bn]=c+u*borde(c,r,R,u)*.9
  if key=='hongo': piv['brazo_i']=np.array([-0.238,0.388,0.003])   # (el hombro, igual que el del bracito derecho: MFK.a)
  BI={n:i for i,n in enumerate(names)}; out={}
  if key=='ardilla':   # la colita grande no tiene bolita: lo de atrás de la cadera
    cad=[b for b in B if b[0]=='cadera'][0]; z0=cad[2][2]-cad[3][2]*.95; names.append('cola'); BI['cola']=len(names)-1
    tail=P[:,2]<z0; zz=P[tail][:,2].max(); piv['cola']=P[tail&(P[:,2]>zz-.03)].mean(0)*[0,1,1]; info['cola']=([],'cuerpo','',None); out['cola']={'b':BI['cola'],'z':round(float(z0),4)}
  blobs=[]
  for bn in names:
    for (nm,sd,c,r,R) in info[bn][0]: blobs.append([BI[bn],*[round(float(v),4) for v in c],*[round(float(v),4) for v in r],*[round(float(v),5) for v in R.ravel()]])
  par=[(BI[info[n][1]] if info[n][1] else -1) for n in names]
  out.update({'bones':[[n,*[round(float(v),4) for v in piv[n]],par[i]] for i,n in enumerate(names)],'blobs':blobs}); res[key]=out
  Dm=np.stack([dist(P,np.array(bl[1:4]),np.array(bl[4:7]),np.array(bl[7:16]).reshape(3,3)) for bl in blobs],1); dmin=Dm.min(1,keepdims=True); S=np.exp(-(Dm-dmin)/TAU); W=np.zeros((len(P),len(names)))
  for j,bl in enumerate(blobs): W[:,bl[0]]+=S[:,j]
  if 'cola' in out: W[P[:,2]<out['cola']['z']]=0; W[P[:,2]<out['cola']['z'],BI['cola']]=1
  print(key, len(P), {n:int((W.argmax(1)==BI[n]).sum()) for n in names}, {n:[round(float(v),3) for v in piv[n]] for n in names if n!='cuerpo'})
json.dump(res,open(OUT,'w'),separators=(',',':'))
