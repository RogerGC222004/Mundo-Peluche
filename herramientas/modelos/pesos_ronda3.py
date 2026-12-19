# Los huesitos de los animalitos del desierto (v313, ronda 3 de animaciones): python3 pesos_ronda3.py cerca3.json huesos_ronda3.json
# Igual que pesos_ronda2.py: cada hueso junta unas bolitas y gira desde su unión; cada punto de la piel es del hueso de la bolita más cercana (cerca de las
# uniones se reparte y la piel se estira). Fénec, liebre y camello usan las bolitas de su ajuste (<animal>_huesos.json, por el tamaño k de su piel).
# Los demás no tenían bolitas: lagartija (columna y patitas de su ajuste), serpiente (su columna, en cadena), escorpión (la cola en cadena; las 8 patitas
# y las pinzas se encuentran solas: lo que sale del cuerpo hacia los lados), tortuguita (sus 4 patas; la cabeza y la colita: lo de enfrente y atrás del caparazón)
# y halcón (cabeza y cola: lo de enfrente y atrás del cuerpo; sus alas son aparte).
import json, sys, os, numpy as np, scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from scipy.spatial.transform import Rotation as Rot
D=json.load(open(sys.argv[1])); OUT=sys.argv[2]; AQUI=os.path.dirname(os.path.abspath(__file__)); TAU=.10
I3=np.eye(3)
def geo(k): v=D[k]; return np.array(v['p'],float).reshape(-1,3), (np.array(v['i']).reshape(-1,3) if v['i'] else None)
def bol_json(f,k):
  H=json.load(open(os.path.join(AQUI,f+'_huesos.json'))); out=[]; S_=np.diag([-1.,1,1])
  for b in H:
    if 'c' not in b: continue
    R=Rot.from_euler('XYZ',b.get('e',[0,0,0])).as_matrix(); c=np.array(b['c'])*k; r=np.array(b['r'])*k
    if b['t']=='p': out+=[(b['n'],'d',c,r,R),(b['n'],'i',c*[-1,1,1],r,S_@R@S_)]
    else: out.append((b['n'],'',c,r,R))
  return out
def dist(P,c,r,R): return np.linalg.norm(((P-c)@R)/r,axis=1)
def eje(A,B,rad):   # una bolita alargada de A a B
  u=B-A; L=np.linalg.norm(u); u/=L; a=np.cross(u,[0,1,0]); a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-6 else np.array([1.,0,0]); b=np.cross(u,a)
  R=np.stack([a,b,u],1); return ((A+B)/2,np.array([rad,rad,L/2+rad*.5]),R)
def ancho(P,z,lim=.2,dz=.02):   # medio ancho del cuerpo en z (sin patitas)
  m=(np.abs(P[:,2]-z)<dz)&(np.abs(P[:,0])<lim); return float(np.percentile(np.abs(P[m,0]),97)) if m.sum()>5 else .03
def alto(P,z,lim=.2,dz=.02):
  m=(np.abs(P[:,2]-z)<dz)&(np.abs(P[:,0])<lim); return (float(P[m,1].min()),float(P[m,1].max())) if m.sum()>5 else (0,.05)
def salida(names,piv,par,blobs,P,extra={}):
  BI={n:i for i,n in enumerate(names)}; bl=[[BI[b],*[round(float(v),4) for v in c],*[round(float(v),4) for v in r],*[round(float(v),5) for v in R.ravel()]] for b,c,r,R in blobs]
  out={'bones':[[n,*[round(float(v),4) for v in piv[n]],(BI[par[n]] if par[n] else -1)] for n in names],'blobs':bl}; out.update(extra)
  Dm=np.stack([dist(P,np.array(b[1:4]),np.array(b[4:7]),np.array(b[7:16]).reshape(3,3)) for b in bl],1); S=np.exp(-(Dm-Dm.min(1,keepdims=True))/TAU); W=np.zeros((len(P),len(names)))
  for j,b in enumerate(bl): W[:,b[0]]+=S[:,j]
  if 'cola' in extra and 'z' in extra['cola']: m=P[:,2]<extra['cola']['z']; W[m]=0; W[m,extra['cola']['b']]=1
  return out,{n:int((W.argmax(1)==BI[n]).sum()) for n in names}
res={}
# ---------- fénec, liebre y camello: sus bolitas ----------
def por_bolitas(key,gk,f,k,H,cola=None,sinteticas=()):
  P,_=geo(gk); B=bol_json(f,k)+list(sinteticas); names=[];info={}
  for hn,(partes,papa,lado,hacia) in H.items():
    for sd in (['d','i'] if lado else ['']):
      bn=hn+('_'+sd if sd else ''); bl=[b for b in B if b[0] in partes and (not lado or b[1]==sd)]; info[bn]=(bl,papa+('_'+sd if papa and papa in [h for h,v in H.items() if v[2]] else '') if papa else None,sd,hacia); names.append(bn)
  piv={}; par={}
  for bn in names:
    bl,papa,sd,hacia=info[bn]; par[bn]=papa
    if papa is None: piv[bn]=bl[0][2].copy(); continue
    c,r,R=bl[0][2],bl[0][3],bl[0][4]; t=[b for b in B if b[0]==hacia and b[1] in (sd,'')][0][2] if hacia else info[papa][0][0][2]
    u=t-c; u/=np.linalg.norm(u); piv[bn]=c+u*(1/np.linalg.norm((R.T@u)/r))*.9
  ex={}
  if cola:
    names.append('cola'); par['cola']='cuerpo'; z0=cola; tail=P[:,2]<z0; zz=P[tail][:,2].max(); piv['cola']=P[tail&(P[:,2]>zz-.03)].mean(0)*[0,1,1]; info['cola']=([],'cuerpo','',None); ex={'cola':{'b':len(names)-1,'z':round(float(z0),4)}}
  blobs=[(bn,c,r,R) for bn in names for (_,_,c,r,R) in info[bn][0]]
  o,cnt=salida(names,piv,par,blobs,P,ex); print(key,len(P),cnt,{n:[round(float(v),3) for v in piv[n]] for n in names if n!='cuerpo'}); res[key]=o
kF=.7846; por_bolitas('fenec','de_fenec','fenec',kF,{'cuerpo':(['pecho','panza','cadera'],None,0,None),'cabeza':(['cabeza','cachete','hocico'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
  'pata_del':(['pata_del','pie_del'],'cuerpo',1,None),'pata_tras':(['anca','pie_tras'],'cuerpo',1,'cadera')},cola=(-.06-.12)*kF)
kL=.8483; por_bolitas('liebre','de_liebre','liebre',kL,{'cuerpo':(['pecho','panza','cadera'],None,0,None),'cabeza':(['cabeza','cachete','hocico'],'cuerpo',0,None),'oreja':(['oreja'],'cabeza',1,None),
  'pata_del':(['pata_del','pie_del'],'cuerpo',1,None),'pata_tras':(['anca','pie_tras'],'cuerpo',1,'cadera'),'cola':(['cola'],'cuerpo',0,None)})
kC=2.7128; cu=eje(np.array([0,.62,.17])*kC,np.array([0,.82,.31])*kC,.1*kC)
por_bolitas('camello','cm_cuerpo','camello',kC,{'cuerpo':(['pecho','panza','cadera','joroba'],None,0,None),'cuello':(['cuello'],'cuerpo',0,None),'cabeza':(['cabeza','hocico','oreja'],'cuello',0,None)},
  cola=-.47*kC,sinteticas=[('cuello','',cu[0],cu[1],cu[2])])
# ---------- lagartija: columna (cabeza, cuerpo y 3 de cola) y 4 patitas ----------
P,_=geo('de_lagartija'); H=json.load(open(os.path.join(AQUI,'lagartija_huesos.json'))); C=np.array(H['columna'])
def tramo(z0,z1): return [c for c in C if z1<=c[2]<=z0]
segs={'cabeza':(.6,.17),'cuerpo':(.17,-.3),'cola1':(-.3,-.48),'cola2':(-.48,-.66),'cola3':(-.66,-1)}
blobs=[]; piv={}; par={'cuerpo':None,'cabeza':'cuerpo','cola1':'cuerpo','cola2':'cola1','cola3':'cola2'}
for n,(z0,z1) in segs.items():
  for c in tramo(z0,z1):
    lo_,hi_=alto(P,c[2],.16); w=max(ancho(P,c[2],.16),.02); blobs.append((n,np.array([0,(lo_+hi_)/2,c[2]]),np.array([w,max((hi_-lo_)/2,.02),.03]),I3))
  pts=tramo(z0,z1); piv[n]=np.array(pts[0] if n!='cabeza' else pts[-1]) if pts else np.array([0,.2,z0])
piv['cuerpo']=np.array([0,.2,0.])
for lado,sg in (('d',1),('i',-1)):
  for pn,nm in (('adelante','pata_del'),('atras','pata_tras')):
    L=H['patas'][pn]; S_,E_,W_,P_=[np.array(L[q])*[sg,1,1] for q in 'SEWP']; bn=nm+'_'+lado; par[bn]='cuerpo'; piv[bn]=S_
    for A_,B_,rr in ((S_,E_,.035),(E_,W_,.032),(W_,P_,.03)): c,r,R=eje(A_,B_,rr); blobs.append((bn,c,r,R))
names=['cuerpo','cabeza','cola1','cola2','cola3','pata_del_d','pata_tras_d','pata_del_i','pata_tras_i']; o,cnt=salida(names,piv,par,blobs,P); res['lagartija']=o; print('lagartija',len(P),cnt)
# ---------- serpiente: la columna en cadena (cabeza, cuello y 6 tramos hacia la colita) ----------
P,_=geo('de_serpiente'); C=np.array(json.load(open(os.path.join(AQUI,'serpiente_huesos.json')))['columna']); n_=len(C)
# (tramos de la columna en este orden; abajo la raíz va primero)
cortes=[0,6,11,16,21,26,31,36,n_]; names=['cabeza','cuerpo','s1','s2','s3','s4','s5','s6']; par={'cuerpo':None,'cabeza':'cuerpo','s1':'cuerpo'}
for i in range(2,len(names)): par[names[i]]=names[i-1]
blobs=[]; piv={}
for i,n in enumerate(names):
  pts=C[cortes[i]:cortes[i+1]]; piv[n]=C[cortes[i+1]-1] if n=='cabeza' else C[cortes[i]]
  for c in pts: r=np.clip(c[1]*1.05,.03,.09); blobs.append((n,c,np.array([r*1.15,r,.03]),I3))
names=['cuerpo','cabeza','s1','s2','s3','s4','s5','s6']; o,cnt=salida(names,piv,par,blobs,P); res['serpiente']=o; print('serpiente',len(P),cnt)
# ---------- escorpión: cola en cadena (de la base a la punta), pinzas y 8 patitas (lo que sale del cuerpo hacia los lados) ----------
P,F=geo('de_escorpion'); C=np.array(json.load(open(os.path.join(AQUI,'escorpion_huesos.json')))['cola'])[::-1]; nC=len(C)
names=['cuerpo']; par={'cuerpo':None}; piv={'cuerpo':np.array([0,.2,0.])}; blobs=[('cuerpo',np.array([0,.22,.05]),np.array([.17,.14,.3]),I3)]
ct=[0,25,55,85,nC]; prev='cuerpo'
for i in range(4):
  n='cola%d'%(i+1); names.append(n); par[n]=prev; prev=n; piv[n]=C[ct[i]]
  for c in C[ct[i]:ct[i+1]:3]: blobs.append((n,c,np.array([.06,.06,.06]),I3))
m=np.abs(P[:,0])>.2; Fm=F[m[F].all(1)]
A=sp.coo_matrix((np.ones(len(Fm)*3),(np.r_[Fm[:,0],Fm[:,1],Fm[:,2]],np.r_[Fm[:,1],Fm[:,2],Fm[:,0]])),shape=(len(P),len(P))); nn,lab=connected_components(A,directed=False); cnt_=np.bincount(lab)
comps=[c for c in range(nn) if cnt_[c]>60 and m[lab==c].all()]
for sg,lado in ((1,'d'),(-1,'i')):
  cs=sorted([c for c in comps if np.sign(P[lab==c][:,0].mean())==sg],key=lambda c:-P[lab==c][:,2].mean())
  for j,c in enumerate(cs):
    Q=P[lab==c]; n=('pinza' if j==0 else 'pata%d'%j)+'_'+lado; names.append(n); par[n]='cuerpo'
    root=Q[np.abs(Q[:,0])<np.abs(Q[:,0]).min()+.03].mean(0); root[0]=sg*.15; piv[n]=root
    tip=Q[np.argmax(np.abs(Q[:,0]-root[0])+np.abs(Q[:,2]-root[2])*.5)]
    cc,r,R=eje(root,tip,.045 if j else .07); blobs.append((n,cc,r,R))
    if j==0: blobs.append((n,Q.mean(0),np.ptp(Q,0)/2+.02,I3))
o,cnt=salida(names,piv,par,blobs,P); res['escorpion']=o; print('escorpion',len(P),cnt)
# ---------- tortuguita: 4 patas, la cabeza (lo de enfrente del caparazón) y la colita ----------
P,_=geo('de_tortuga'); TP=json.load(open(os.path.join(AQUI,'tortuga_huesos.json')))['patas']
names=['cuerpo','cabeza']; par={'cuerpo':None,'cabeza':'cuerpo'}; piv={'cuerpo':np.array([0,.7,0.])}; blobs=[('cuerpo',np.array([0,.75,0.]),np.array([.75,.72,.95]),I3)]
Hd=P[P[:,2]>.98]; piv['cabeza']=np.array([0,float(Hd[:,1].mean()),.92]); blobs.append(('cabeza',Hd.mean(0)*[0,1,1],np.ptp(Hd,0)/2*[1,1,1.3]+.03,I3))
for (x,z,r,top),nm in zip(TP,('pata_del','pata_tras')):
  for sg,lado in ((1,'d'),(-1,'i')):
    n=nm+'_'+lado; names.append(n); par[n]='cuerpo'; piv[n]=np.array([sg*x*.9,top*.85,z]); blobs.append((n,np.array([sg*x,top*.45,z]),np.array([r*1.05,top*.5,r*1.05]),I3))
Tl=P[P[:,2]<-.86]; names.append('cola'); par['cola']='cuerpo'; piv['cola']=np.array([0,float(Tl[:,1].mean()),-.84])
o,cnt=salida(names,piv,par,blobs,P,{'cola':{'b':len(names)-1,'z':-.86}}); res['tortuga']=o; print('tortuga',len(P),cnt,{n:piv[n].round(3).tolist() for n in names})
# ---------- halcón: cabeza (lo de enfrente) y cola (lo de atrás); el cuerpo en medio ----------
P,_=geo('de_halcon')
names=['cuerpo','cabeza']; par={'cuerpo':None,'cabeza':'cuerpo'}; piv={'cuerpo':np.array([0,0,0.]),'cabeza':np.array([0,.04,.3])}
Hd=P[P[:,2]>.32]; blobs=[('cuerpo',np.array([0,0,-.02]),np.array([.2,.2,.3]),I3),('cabeza',Hd.mean(0)*[0,1,1],np.ptp(Hd,0)/2+.02,I3)]
names.append('cola'); par['cola']='cuerpo'; piv['cola']=np.array([0,0,-.36])
o,cnt=salida(names,piv,par,blobs,P,{'cola':{'b':2,'z':-.38}}); res['halcon']=o; print('halcon',len(P),cnt)
json.dump(res,open(OUT,'w'),separators=(',',':')); print('bytes',os.path.getsize(OUT))
