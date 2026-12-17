# Una sola piel suave sobre los huesos del gatito: los colores (blanco del hocico, pechito y pancita, rosa de las orejitas y rayitas) se pintan
# «proyectando» la foto y el mapa desde cada vista sobre la piel; la colita es un tubito en S (sale del perfil) unido suavecito al cuerpo.
# Uso (en la carpeta del ajuste, con ref.jpg y mapa.jpg): python3 piel_gatito.py huesos.json 2200 10000 → out/piel.json. Las orejitas salen de oreja_gatito.py
import numpy as np,json,sys,base64,os,cv2
from scipy.spatial.transform import Rotation as Rot
from scipy import ndimage as ndi
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 2400; MID=int(sys.argv[3]) if len(sys.argv)>3 else 9000
os.makedirs('out',exist_ok=True)
# las vistas y sus escalas: las mismas del ajuste
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ajustar_huesos_gatito.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(os.path.dirname(os.path.abspath(__file__)),'ajustar_huesos_gatito.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
HW=_g['HW']; SC=_g['SC']; TB=_g['TB']; HZ0=_g['HZ0']; cxf=_g['cx']
E=[]
for p in H:
  c=np.array(p['c'],float); r=np.array(p['r'],float); e=np.array(p['e'],float)
  if p['lab']==2: r=np.maximum(r,.03)
  if p['n']=='pata_tras': e=e*[.25,1,1]   # la patita de atrás casi derecha (inclinada se asomaba como piquito detrás del pie)
  if p['n'] in ('pie_del','pie_tras'): e=np.array([0,e[1],0]); c=c.copy(); c[1]=r[1]*.97   # los pies planitos y tocando el piso (todos a la misma altura)
  E.append((p['n'],c,r,Rot.from_euler('XYZ',e).as_matrix()))
  if p['t']=='p': E.append((p['n']+'_b',c*[-1,1,1],r,Rot.from_euler('XYZ',e*[1,-1,-1]).as_matrix()))
NM=[e[0] for e in E]; IX={n:i for i,n in enumerate(NM)}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'oreja_gatito.py')).read())
OREJAS={nm:oreja_gatito(E[IX['oreja']][1],E[IX['oreja']][3],lado=1 if nm=='oreja' else -1) for nm in ('oreja','oreja_b')}
KS={'hocico':.05,'oreja':.02,'oreja_b':.02}
# colita: la línea del centro de la mancha gris del perfil, con su grosor
Ls=np.load('seg/C_perfil_der.npy').astype(int); sS=SC['perfil_der']; hS,wS=Ls.shape
T=(Ls==12); sk=skeletonize(T); ys,xs=np.where(sk); pts=set(zip(ys,xs))
def nb(p): return [(p[0]+a,p[1]+b) for a in (-1,0,1) for b in (-1,0,1) if (a or b) and (p[0]+a,p[1]+b) in pts]
ends=[p for p in pts if len(nb(p))==1]; body=np.argwhere((Ls!=0)&(Ls!=12)); 
def dbody(p): return np.min(np.hypot(body[:,0]-p[0],body[:,1]-p[1]))
start=min(ends,key=dbody); prev={start:None}; q=[start]; 
for p in q:
  for n_ in nb(p):
    if n_ not in prev: prev[n_]=p; q.append(n_)
far=max(prev,key=lambda p:(p[0]-start[0])**2+(p[1]-start[1])**2); path=[]; p=far
while p is not None: path.append(p); p=prev[p]
path=path[::-1]; dt=ndi.distance_transform_edt(T)
C3=np.array([[0,(hS-v)*sS,(u-wS/2)*sS] for v,u in path[::6]]); RAD=np.array([dt[v,u]*sS for v,u in path[::6]])
C3=ndi.uniform_filter1d(C3,3,axis=0,mode='nearest'); RAD=ndi.uniform_filter1d(RAD,3,mode='nearest')*1.05
RAD=np.maximum(RAD*1.1,np.median(RAD)*.95)
dl=C3[-1]-C3[-2]; dl/=np.linalg.norm(dl); rt=max(RAD[-5:].max(),np.median(RAD))*1.12
C3=np.vstack([C3,C3[-1]+dl*rt*.9]); RAD=np.concatenate([RAD,[rt]]); RAD[-3:]=np.maximum(RAD[-3:],rt)   # la línea del centro termina antes de la punta: se alarga y acaba en bolita redonda
d0=C3[0]-C3[1]; d0/=np.linalg.norm(d0); C3=np.vstack([C3[0]+d0*.06,C3]); RAD=np.concatenate([[RAD[0]],RAD])   # la colita entra un poquito al cuerpo
print('colita',len(C3),'puntos, grosor',RAD.min().round(3),RAD.max().round(3))
def cola_sdf(P):
  d=np.full(len(P),9.)
  for i in range(len(C3)-1):
    a,b=C3[i],C3[i+1]; ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); d=np.minimum(d,np.linalg.norm(P-(a+t[:,None]*ab),axis=1)-(RAD[i]+t*(RAD[i+1]-RAD[i])))
  return d
def local(P,i): _,c,r,Rm=E[i]; return ((P-c)@Rm)/r
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def esdf(P,i):
  if NM[i] in OREJAS: return OREJAS[NM[i]][0](P)
  _,c,r,Rm=E[i]; return ell((P-c)@Rm,r)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def sdf(P):
  d=esdf(P,0)
  for i in range(1,len(E)): d=smin(d,esdf(P,i),KS.get(NM[i],.05))
  return smin(d,cola_sdf(P),.03)
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
# 1) la piel
lo=np.min([c-r.max() for _,c,r,_ in E]+[C3.min(0)-RAD.max()],0)-.04; hi=np.max([c+r.max() for _,c,r,_ in E]+[C3.max(0)+RAD.max()],0)+.04; h=.007
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+300000]) for i in range(0,len(G),300000)]).reshape(len(xs_),len(ys_),len(zs_))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F))
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)
# 2) pintar proyectando: cada vista dice qué hay en cada punto de la piel que ve (sin que otra parte lo tape)
ref=cv2.imread('ref.jpg'); mp=cv2.imread('mapa.jpg')
def cells(im):
  hh,ww=im.shape[:2]; return [im[r*hh//2:(r+1)*hh//2, c*ww//3:(c+1)*ww//3] for r in (0,1) for c in (0,1,2)]
VN=['frente','atras','perfil_der','perfil_izq','arriba','abajo']
def bbox(im):
  g=im.astype(int); m=~((g[:,:,1]>150)&(g[:,:,1]>g[:,:,0]+60)&(g[:,:,1]>g[:,:,2]+60)); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); ys,xs=np.where(m); return ys.min(),xs.min()
VIEW={}
for k,n in enumerate(VN):
  O=np.load(f'seg/O_{n}.npy').astype(int); C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=O.shape
  y0,x0=bbox(cells(mp)[k]); ph=cells(ref)[k][y0:y0+hh,x0:x0+ww]
  hsv=cv2.cvtColor(ph,cv2.COLOR_BGR2HSV); white=(hsv[:,:,1]<70)&(hsv[:,:,2]>140)&(C!=0)
  eyes=cv2.dilate((C==4).astype(np.uint8),np.ones((9,9),np.uint8))>0; white&=~eyes&(O!=3)&(O!=2)
  white=cv2.morphologyEx(white.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0   # sin bigotes ni brillitos
  white=cv2.GaussianBlur(white.astype(np.float32),(0,0),9)>.5   # orillas lisas (sin dientitos)
  white|=(O==13)   # el hocico es blanco
  masks={'blanco':white,'raya':(O==11),'orejain':(O==3)}
  if n=='frente': cu=cxf(C); mf=lambda P,cu=cu,s=SC['frente'],hh=hh:(P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,1.])
  elif n=='atras': cu=cxf(C); mf=lambda P,cu=cu,s=SC['atras'],hh=hh:(-P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,-1.])
  elif n=='perfil_der': mf=lambda P,s=SC['perfil_der'],hh=hh,ww=ww:(P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([-1.,0,0])
  elif n=='perfil_izq': mf=lambda P,s=SC['perfil_izq'],hh=hh,ww=ww:(-P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([1.,0,0])
  else:   # arriba y abajo: su escala sale del cuerpo (sin cabeza ni colita), que de frente y de perfil se ve bien
    BODY=[6,7,8,9,10]; Cs=np.load('seg/C_perfil_der.npy').astype(int); Cf=np.load('seg/C_frente.npy').astype(int)
    xs=np.where(np.isin(Cs,BODY).any(0))[0]; zmin,zmax=(xs.min()-Cs.shape[1]/2)*SC['perfil_der'],(xs.max()-Cs.shape[1]/2)*SC['perfil_der']
    xs=np.where(np.isin(Cf,BODY).any(0))[0]; xw=(xs.max()-xs.min())*SC['frente']
    vv=np.where(np.isin(C,BODY).any(1))[0]; uu=np.where(np.isin(C,BODY).any(0))[0]; kz=(zmax-zmin)/(vv.max()-vv.min()); kx=xw/(uu.max()-uu.min()); ux=(uu.min()+uu.max())/2; v0=vv.min()
    sg=-1 if n=='arriba' else 1
    mf=lambda P,kx=kx,kz=kz,ux=ux,v0=v0,zmax=zmax,sg=sg:(ux+sg*P[:,0]/kx, v0+(zmax-P[:,2])/kz); cam=np.array([0,1.,0]) if n=='arriba' else np.array([0,-1.,0])
  sc=SC.get(n) or (kx+kz)/2
  sd={k_:(ndi.distance_transform_edt(m)-ndi.distance_transform_edt(~m))*sc for k_,m in masks.items()}
  RAYAS=[]
  k_,cc_,st_,_=cv2.connectedComponentsWithStats((O==11).astype(np.uint8),8)
  for j in range(1,k_):
    if st_[j,4]<25: continue
    yy,xx=np.where(cc_==j); Q=np.stack([xx,yy],1).astype(float); c0=Q.mean(0); U_,S_,Vt=np.linalg.svd(Q-c0,full_matrices=False); d=Vt[0]; t=(Q-c0)@d; p_=(Q-c0)@Vt[1]
    RAYAS.append((c0+d*(t.max()+t.min())/2,d,max((t.max()-t.min())/2,2),max(np.abs(p_-p_.mean()).max(),1.5)))
  VIEW[n]=(mf,cam,sd,(hh,ww),RAYAS,sc)
def visible(P,N,cam,steps=40):
  Q=P+N*.008; t=np.zeros(len(P)); ok=np.ones(len(P),bool)
  for _ in range(steps):
    d=sdf(Q+cam*t[:,None]); ok&=~(d<.0015); t+=np.maximum(d,.004)
    if (t>1.3).all(): break
  return ok
_cache={}
def pintar(P,key):
  kk=(len(P),float(P.sum()))
  if kk not in _cache:
    N=nrm(P); W=[]
    for n,(mf,cam,sd,(hh,ww),_r,_s) in VIEW.items():
      w=np.maximum(N@cam,0)**2; w[w>0]*=visible(P[w>0],N[w>0],cam); W.append(w)
    _cache.clear(); _cache[kk]=(N,np.array(W))
  N,W=_cache[kk]; best=W.argmax(0); out=np.full(len(P),-1.)
  for k_,(n,(mf,cam,sd,(hh,ww),_r,_s)) in enumerate(VIEW.items()):
    m=(best==k_)&(W[k_]>1e-6)
    if m.any(): u,v=mf(P[m]); out[m]=ndi.map_coordinates(sd[key],[v,u],order=1,mode='nearest')
  return out
def isPart(P,ids):
  D=np.stack([esdf(P,i) for i in range(len(E))],1); m=np.zeros(len(E),bool); m[ids]=True
  return D[:,~m].min(1)-D[:,m].min(1)
def fBlanco(P): return np.minimum(np.maximum(pintar(P,'blanco'),isPart(P,[IX['hocico']])*20),-isPart(P,[IX['oreja'],IX['oreja_b']])*30)
def seg_field(Q,R,sc):   # Q: puntos en el plano de la vista (pixeles); cada rayita es un trazo (centro, dirección, medio largo, medio ancho) que se afila en las puntas
  best=np.full(len(Q),-9.)
  for c0,d,L,W in R:
    D=Q-c0; t=D@d; pp=np.abs(D@np.array([-d[1],d[0]])); Wt=W*np.sqrt(np.clip(1-(t/L)**2,0,1))
    best=np.maximum(best,np.where(np.abs(t)<=L,Wt-pp,-(np.abs(t)-L)-pp)*sc)
  return best
def trazos(O,lab=11,keep=None):
  R=[]; k_,cc_,st_,_=cv2.connectedComponentsWithStats((O==lab).astype(np.uint8),8)
  for j in range(1,k_):
    if st_[j,4]<25: continue
    yy,xx=np.where(cc_==j)
    if keep is not None and not keep(yy,xx): continue
    Q=np.stack([xx,yy],1).astype(float); c0=Q.mean(0); _,_,Vt=np.linalg.svd(Q-c0,full_matrices=False); d=Vt[0]; t=(Q-c0)@d
    L=max((t.max()-t.min())/2,2)*1.05; R.append((c0+d*(t.max()+t.min())/2,d,L,max(len(xx)/(2*L)/2*1.3,2.2)))
  return R
_Cs=np.load('seg/C_perfil_der.npy').astype(int); _Os=np.load('seg/O_perfil_der.npy').astype(int); _Cf=np.load('seg/C_frente.npy').astype(int); _Of=np.load('seg/O_frente.npy').astype(int)
def _maj(C,yy,xx): v=np.bincount(C[yy,xx],minlength=14); return v.argmax()
R_CUERPO=trazos(_Os,keep=lambda yy,xx:_maj(_Cs,yy,xx)==7)   # lomo (de perfil)
R_COLA=trazos(_Os,keep=lambda yy,xx:_maj(_Cs,yy,xx)==12)     # colita (de perfil)
def _subir(R,px):   # alarga cada rayita del lomo por su punta de arriba, para que cruce la espalda
  out=[]
  for c0,d,L,W in R:
    up=d if d[1]<0 else -d; out.append((c0+up*px/2,d,L+px/2,W))
  return out
R_CUERPO=_subir(R_CUERPO,45)
R_CARA_L=trazos(_Os,keep=lambda yy,xx:_maj(_Cs,yy,xx)==1)          # cachetes (de perfil)
R_CARA_F=trazos(_Of,keep=lambda yy,xx:_maj(_Cf,yy,xx)==1)          # frente de la cabeza
R_PATA_L=trazos(_Os,keep=lambda yy,xx:_maj(_Cs,yy,xx) in (8,9,10))   # patitas (de perfil)
R_PATA_F=trazos(_Of,keep=lambda yy,xx:_maj(_Cf,yy,xx) in (8,9,10))   # patitas (de frente)
_Ob=np.load('seg/O_atras.npy').astype(int); _Cb=np.load('seg/C_atras.npy').astype(int)
R_PATA_B=trazos(_Ob,keep=lambda yy,xx:_maj(_Cb,yy,xx) in (8,9,10))   # patitas (de atrás)
print('rayitas: cuerpo',len(R_CUERPO),'cachetes',len(R_CARA_L),'frente',len(R_CARA_F),'patitas',len(R_PATA_L),len(R_PATA_F),len(R_PATA_B))
def fRaya(P):
  # cada grupo de rayitas solo vale en su parte y mirando hacia su vista, pero sin cortes de golpe: se van afinando hasta desaparecer
  N=nrm(P); mfS,_,_,_,_,scS=VIEW['perfil_der']; mfF,_,_,_,_,scF=VIEW['frente']; mfB,_,_,_,_,scB=VIEW['atras']
  u,v=mfS(P); QS=np.stack([u,v],1); u,v=mfF(P); QF=np.stack([u,v],1); u,v=mfB(P); QB=np.stack([u,v],1)
  hp=isPart(P,[IX['cabeza'],IX['cachete'],IX['cachete_b']])*6
  lp=isPart(P,[IX[n] for n in ['pata_del','pata_del_b','anca','anca_b','pata_tras','pata_tras_b','pie_del','pie_del_b','pie_tras','pie_tras_b']])*6
  cp_=-cola_sdf(P)*6; bp=np.minimum.reduce([-hp,-lp,-cp_+.02])
  suave=lambda x,u0:(x-u0)*.12   # qué tanto se afina al voltear
  a=np.minimum.reduce([seg_field(QS,R_CUERPO,scS),bp,suave(N[:,1],-.45)])
  t_=np.minimum(seg_field(QS,R_COLA,scS),cp_+.02)
  b=np.minimum.reduce([seg_field(QS,R_CARA_L,scS),hp,suave(np.abs(N[:,0]),.35)])
  c=np.minimum.reduce([seg_field(QF,R_CARA_F,scF),hp,suave(N[:,2],.25)])
  d_=np.minimum.reduce([seg_field(QS,R_PATA_L,scS),lp,suave(np.abs(N[:,0]),.3)])
  e_=np.minimum.reduce([seg_field(QF,R_PATA_F,scF),lp,suave(N[:,2],.3)])
  g_=np.minimum.reduce([seg_field(QB,R_PATA_B,scB),lp,suave(-N[:,2],.3)])
  return np.minimum(np.maximum.reduce([a,t_,b,c,d_,e_,g_]),-isPart(P,[IX['oreja'],IX['oreja_b'],IX['hocico']])*20)
def fOrejaIn(P):
  out=np.full(len(P),-9.)
  for nm in ('oreja','oreja_b'): out=np.maximum(out,np.minimum(isPart(P,[IX[nm]])*30,OREJAS[nm][1](P)))
  return out
# ojos, naricita y bigotes (del mapa de frente)
Lf=np.load('seg/O_frente.npy').astype(int); hF=Lf.shape[0]; sF=SC['frente']; cF=cxf(np.load('seg/C_frente.npy').astype(int))
def blob(lab,pick):
  k,cc,st,cen=cv2.connectedComponentsWithStats((Lf==lab).astype(np.uint8),8); js=[j for j in range(1,k) if pick(cen[j])]; j=max(js,key=lambda j:st[j,4]); return np.where(cc==j)
def rayz(x,y):
  P=np.array([[x,y,1.2]])
  for _ in range(300):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
yy,xx=blob(3,lambda c:c[0]>cF); EARIN=(((xx-cF)*sF).mean(),(hF-yy.mean())*sF,(xx.max()-xx.min())/2*sF*.95,(yy.max()-yy.min())/2*sF*.95)
yy,xx=blob(5,lambda c:abs(c[0]-cF)<40); nc=rayz(0,(hF-yy.mean())*sF); nrx=(xx.max()-xx.min())/2*sF; nry=(yy.max()-yy.min())/2*sF
yy,xx=blob(4,lambda c:c[0]>cF); ex=((xx-cF)*sF).mean(); ey=(hF-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF
_zs=[rayz(ex+dx,ey+dy)[2] for dx,dy in [(0,0),(er*.9,0),(-er*.9,0),(0,er*.9),(0,-er*.9)]]; zc=(_zs[0]+min(_zs))/2-.006   # el ojito se mete un poquito: así no queda despegado por abajo
yy,xx=blob(13,lambda c:abs(c[0]-cF)<60); hx=(xx.max()-xx.min())/2*sF; hy=(hF-yy.mean())*sF; hz=rayz(hx*.8,hy)[2]
print('nariz',nc.round(3),round(nrx,3),round(nry,3),'ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'hocico',round(hx,3),round(hy,3),round(hz,3))
# 3) cortar por las orillas de color
def split(V,F,f,VAL):
  fv=f(V); VAL[f.__name__]=fv; s=fv>0; out=[]; cache={}; NV=[V]; NW={k:[v] for k,v in VAL.items()}; n=len(V)
  def mid(a,b):
    nonlocal n
    k=(min(a,b),max(a,b))
    if k not in cache:
      t=np.clip(fv[a]/(fv[a]-fv[b]),.06,.94); NV.append((V[a]+(V[b]-V[a])*t)[None])
      for kk,v in VAL.items(): NW[kk].append(np.array([v[a]+(v[b]-v[a])*t]))
      cache[k]=n; n+=1
    return cache[k]
  for tri in F:
    ss=s[tri]
    if ss.all() or (~ss).all(): out.append(tri); continue
    lone=[i for i in range(3) if (ss.sum()==1)==ss[i]][0]; a,b,c=tri[lone],tri[(lone+1)%3],tri[(lone+2)%3]
    p=mid(a,b); q=mid(a,c); out+= [[a,p,q],[p,b,c],[p,c,q]]
  for kk in VAL: VAL[kk]=np.concatenate(NW[kk])
  return np.concatenate(NV),np.array(out)
def mitad(V,F):   # corta por x=0 y se queda con la mitad derecha (los puntos del corte quedan justo en x=0)
  s=V[:,0]>0; out=[]; cache={}; NV=[V]; n=len(V)
  def mid(a,b):
    nonlocal n
    k=(min(a,b),max(a,b))
    if k not in cache:
      t=V[a,0]/(V[a,0]-V[b,0]); p=V[a]+(V[b]-V[a])*t; p[0]=0.; NV.append(p[None]); cache[k]=n; n+=1
    return cache[k]
  for tri in F:
    ss=s[tri]
    if ss.all(): out.append(tri); continue
    if (~ss).all(): continue
    lone=[i for i in range(3) if (ss.sum()==1)==ss[i]][0]; a,b,c=tri[lone],tri[(lone+1)%3],tri[(lone+2)%3]; p=mid(a,b); q=mid(a,c)
    if ss[lone]: out.append([a,p,q])
    else: out+=[[p,b,c],[p,c,q]]
  V2=np.concatenate(NV); F2=np.array(out); u,inv=np.unique(F2,return_inverse=True); return V2[u],inv.reshape(-1,3)
V,F=mitad(V,F); print('mitad',len(V),len(F))
VAL={}
for f in [fBlanco,fRaya,fOrejaIn]: V,F=split(V,F,f,VAL); print(f.__name__,len(F))
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fRaya')]=3; role[TV('fBlanco')]=2; role[TV('fOrejaIn')]=1
# 4) cada color se simplifica aparte sin mover su orilla
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[];off=0
for ro in range(4):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(30,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,3) else 1.8)))
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
import sys as _s; _s.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from orillas import alisar   # las orillas entre colores, derechitas
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
# espejo: la mitad izquierda es la derecha volteada; los puntos del centro (x=0) se comparten
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
N=nrm(P); print('espejo',len(P),'puntos',len(NF),'triángulos')
print('final',len(P),'puntos',len(NF),'triángulos','por parte',np.bincount(RB[NF[:,0]],minlength=4))
# 5) costura del centro, pegada a la piel que se dibuja; sin pasar por el hocico ni la colita
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp,_,tid=TM.nearest.on_surface(pts); pts=cp+TM.face_normals[tid]*.0028
ybot=E[IX['panza']][1][1]-E[IX['panza']][2][1]*.35
keep=(pts[:,1]>ybot)&(isPart(pts,[IX['hocico']])<-.01)&(cola_sdf(pts)>.02)
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur:
  if runs and keep[0] and runs[0][0]==0: runs[0]=cur+runs[0]
  else: runs.append(cur)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>25]
print('costuras',[len(s) for s in seams])
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er]],'nariz':[round(float(v),3) for v in [*nc,nrx,nry]],
  'hocico':[round(float(v),3) for v in [hx,hy,hz]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
print('bytes',len(buf))
