# Una sola piel suave sobre los huesos del venado: cabeza, cuello, cuerpo, patas largas, colita y orejas del color caramelo; hocico, pechito y pancita
# crema; pezuñas y naricita café oscuro; adentro de las orejas rosita; cuernitos de fieltro (del mapa, verde olivo); manchitas crema dibujadas a propósito
# (del mapa, azul marino); la colita blanca por abajo y atrás. Costura al centro de la cabeza y del lomo.
# Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_venado.py huesos.json 3600 14000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_venado.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_venado.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; cxf=_g['cx']
HB={p['n']:p for p in H}
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def cono(P,A,B,ra,rb):   # palito que se afina de A (radio ra) a B (radio rb), con puntas redondas
  ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def palo(P,c,rx,rz,y0,y1,rr):   # cilindrito derecho con orillas redondas
  q=P-c; dxz=(np.sqrt((q[:,0]/rx)**2+(q[:,2]/rz)**2)-1)*min(rx,rz)+rr; dy=np.abs(P[:,1]-(y0+y1)/2)-(y1-y0)/2+rr
  return np.sqrt(np.maximum(dxz,0)**2+np.maximum(dy,0)**2)+np.minimum(np.maximum(dxz,dy),0)-rr
def hb(n): p=HB[n]; return np.array(p['c'],float),np.array(p['r'],float),Rot.from_euler('XYZ',p['e']).as_matrix()
# las piezas: (nombre, función de distancia, qué tan suave se une). Solo el lado derecho (x>0): al final se pone el espejo
PZ=[]
def add(n,f,k): PZ.append((n,f,k))
def elip(n,k,esc=(1,1,1),lado=1):
  c,r,Rm=hb(n); r=r*esc
  if HB[n]['t']=='p' and lado<0: c=c*[-1,1,1]; Rm=Rot.from_euler('XYZ',np.array(HB[n]['e'])*[1,-1,-1]).as_matrix()
  add(n,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k)
for n in ['cadera','panza']: elip(n,.06)
elip('pecho',.06,(1,1,.86))   # el pechito no tan salido hacia adelante (como la referencia)
elip('cuello',.06); elip('cabeza',.05); elip('hocico',.035,(1.05,1.05,1.15))
# naricita: la manchita café del mapa en la punta del hocico
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
ys,xs=np.where(Ls==5); nz=((xs-Ls.shape[1]/2)*sS).mean(); ny=((Ls.shape[0]-ys)*sS).mean()
ys,xs=np.where(Lf==5); nrx=(xs.max()-xs.min())/2*sF; nry=(ys.max()-ys.min())/2*sF
NC=np.array([0,ny,nz-.012]); add('nariz',lambda P:ell(P-NC,np.array([nrx*.95,nry*.9,.022])),.012)
# orejas: hojita ovalada (la del ajuste), con el frente hundido como cucharita
c_o,r_o,R_o=hb('oreja'); th_o=int(np.argmin(r_o)); fr_o=R_o[:,th_o].copy()
if fr_o[2]<0: fr_o=-fr_o   # el frente de la oreja mira hacia adelante
r_o=np.maximum(r_o,.02)*[1,1.2,1.2]   # orejas grandes como la referencia (lo delgadito igual)
def oreja_sdf(P):
  d=ell((P-c_o)@R_o,r_o*[1.0 if i!=th_o else 1.15 for i in range(3)])
  rc=r_o.copy(); rc[th_o]*=1.1; rc[[i for i in range(3) if i!=th_o]]*=.72
  cup=ell((P-(c_o+fr_o*r_o[th_o]*1.35))@R_o,rc)
  return np.maximum(d,-cup)
add('oreja',oreja_sdf,.02)
# patas largas y delgaditas, con pezuñas planitas tocando el piso
cm,rm,_=hb('muslo_del'); cp,rp,_=hb('pata_del'); cz,rz_,_=hb('pezuna_del')
elip('muslo_del',.05)
HD=cz[1]+rz_[1]*.9   # alto de la pezuña
add('pata_del',lambda P,A=cm+[0,rm[1]*.2,0],B=np.array([cz[0],HD,cz[2]]),ra=rp[0]*1.2,rb=rp[0]*.78:cono(P,A,B,ra,rb),.04)
add('pezuna_del',lambda P,c=np.array([cz[0],0,cz[2]]),rx=rz_[0]*.95,rzz=rz_[2]*.95:palo(P,c,rx,rzz,0,HD+.004,.02),.012)   # pezuñitas redonditas
ca,ra_,_=hb('anca'); ct_,rt_,Rt=hb('pata_tras'); cz2,rz2,_=hb('pezuna_tras')
elip('anca',.05)
HK=ct_+[0,rt_[1]*.55,0]   # corvejón (donde dobla la pata de atrás)
HT=cz2[1]+rz2[1]*1.6
add('pierna_tras',lambda P,A=ca-[0,ra_[1]*.35,0],B=HK,ra=ra_[0]*.95,rb=rt_[0]*1.05:cono(P,A,B,ra,rb),.05)
add('pata_tras',lambda P,A=HK,B=np.array([cz2[0],HT,cz2[2]]),ra=rt_[0]*1.0,rb=rt_[0]*.75:cono(P,A,B,ra,rb),.03)
add('pezuna_tras',lambda P,c=np.array([cz2[0],0,cz2[2]]),rx=rz_[0]*.95,rzz=rz_[2]*.95:palo(P,c,rx,rzz,0,HT+.004,.02),.012)
# colita esponjadita
elip('cola',.03,(1.12,1.12,1.0))
# cuernitos: el esqueleto de la mancha verde olivo de frente (tronco y ramitas), con su grueso; de lado, qué tan atrás va cada altura
M15=(Lf==15); M15[:,:int(cF)]=False; dist=ndi.distance_transform_edt(M15); sk=skeletonize(M15)
yy,xx=np.where(sk); PTS=np.stack([xx,yy],1)
Ms=(Ls==15); ys2,xs2=np.where(Ms); zrow={}
for y_ in np.unique(ys2): zrow[y_]=((xs2[ys2==y_]-Ls.shape[1]/2)*sS).mean()
def z_de(yv):   # z de los cuernitos a esa altura (de lado), suavecita
  ks=np.array(sorted(zrow)); vs=np.array([zrow[k] for k in ks]); vs=ndi.gaussian_filter1d(vs,6)
  v=Ls.shape[0]-yv/sS; return float(np.interp(v,ks,vs))
# caminos del esqueleto: desde la base (el punto más bajo) hasta cada punta
from collections import deque
idx={tuple(p):i for i,p in enumerate(PTS)}
nb=lambda p:[(p[0]+dx,p[1]+dy) for dx in (-1,0,1) for dy in (-1,0,1) if (dx or dy) and (p[0]+dx,p[1]+dy) in idx]
base=tuple(PTS[np.argmax(PTS[:,1])]); prev={base:None}; q=deque([base])
while q:
  p=q.popleft()
  for n_ in nb(p):
    if n_ not in prev: prev[n_]=p; q.append(n_)
ends=[p for p in prev if len(nb(p))==1 and p!=base]
CAM=[]
for e_ in ends:
  path=[]; p=e_
  while p is not None: path.append(p); p=prev[p]
  path=path[::-1]
  if len(path)<12: continue
  CAM.append(path)
CUER=[]; usados=set()
for path in sorted(CAM,key=len,reverse=True):
  pts=[p for p in path[::7]]+[path[-1]]
  P3=[]
  for (u,v) in pts:
    x=(u-cF)*sF; y=(Lf.shape[0]-v)*sF; r=max(dist[v,u]*sF*1.05,.011); P3.append((np.array([x,y,z_de(y)]),r))
  # la base del tronco un poquito metida en la cabeza
  b0,rb0=P3[0]; P3.insert(0,(b0-np.array([0,.03,0]),rb0))
  for (A,ra),(B,rb) in zip(P3[:-1],P3[1:]):
    key=(round(A[0],3),round(A[1],3),round(B[0],3),round(B[1],3))
    if key in usados or np.linalg.norm(B-A)<1e-3: continue
    usados.add(key); CUER.append((A,B,ra,rb))
print('cuernitos',len(CAM),'ramitas',len(CUER),'trocitos')
for j,(A,B,ra,rb) in enumerate(CUER): add(f'cuerno{j}',lambda P,A=A,B=B,ra=ra,rb=rb:cono(P,A,B,ra,rb),.008)
NM=[z[0] for z in PZ]; IX={n:i for i,n in enumerate(NM)}
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def todas(P): return np.stack([z[1](P) for z in PZ],1)
def sdf_der(P):
  D=todas(P); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def sdf(P):   # las dos mitades (la izquierda es la derecha en espejo)
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return np.maximum(sdf_der(Q),-P[:,1])
def isPart(P,names):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); D=todas(Q); m=np.array([n in names or any(n.startswith(k+'*') or (k.endswith('*') and n.startswith(k[:-1])) for k in names) for n in NM])
  return D[:,~m].min(1)-D[:,m].min(1)
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
lo=np.array([-.34,-.01,-.5]); hi=np.array([.34,1.02,.5]); h=.006
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape(len(xs_),len(ys_),len(zs_))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F),flush=True)
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
print('mediana',len(V),len(F),flush=True)
# ojitos saltones (de la mancha negra del mapa de frente)
def rayz(x,y):
  P=np.array([[x,y,1.0]])
  for _ in range(400):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); js=[j for j in range(1,k_) if cen_[j][0]>cF]; j=max(js,key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
ex=((xx-cF)*sF).mean(); ey=(Lf.shape[0]-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF*1.15
_zs=[rayz(ex+dx,ey+dy)[2] for dx,dy in [(0,0),(er*.9,0),(-er*.9,0),(0,er*.9),(0,-er*.9)]]; zc=(_zs[0]+max(_zs))/2-.004
# el venado tiene los ojitos a los lados de la cabeza: el lugar sale de la mancha negra vista de lado (a media cabeza, no en el hocico),
# pegado a la tela del lado, y el ojito mira hacia donde mira la tela ahí (de frente se buscaba desde adelante y uno caía junto a la nariz; Roger)
ys,xs=np.where(Ls==4); ez=((xs-Ls.shape[1]/2)*sS).mean(); ey=((Ls.shape[0]-ys)*sS).mean()
def _rayx(y,z):
  P=np.array([[.6,y,z]])
  for _ in range(500):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,0]-=max(d,1e-4)
  return P[0]
Pe=_rayx(ey,ez); ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); ex,zc=Pe[0],Pe[2]-.004; er*=1.35/1.15   # miran de lado y un poco al frente (de frente se ven los dos, como la referencia), grandes como en la foto
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'mira',ne.round(2))
# ---------- colores ----------
# lo crema (pechito y pancita): se pinta desde cada vista con la mancha naranja del mapa, suavizada (orillas lisas)
VN=_g['VN']
def cells(im):
  h_,w_=im.shape[:2]; return [im[r*h_//2:(r+1)*h_//2, c*w_//3:(c+1)*w_//3] for r in (0,1) for c in (0,1,2)]
VIEW={}
for k,n in enumerate(VN):
  C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=C.shape
  crema=cv2.GaussianBlur((C==6).astype(np.float32),(0,0),6)>.5
  if n=='frente': cu=cxf(C); mf=lambda P,cu=cu,s=SC['frente'],hh=hh:(P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,1.]); sc=SC['frente']
  elif n=='atras': cu=cxf(C); mf=lambda P,cu=cu,s=SC['atras'],hh=hh:(-P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,-1.]); sc=SC['atras']
  elif n=='perfil_der': mf=lambda P,s=SC['perfil_der'],hh=hh,ww=ww:(P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([-1.,0,0]); sc=SC['perfil_der']
  elif n=='perfil_izq': mf=lambda P,s=SC['perfil_izq'],hh=hh,ww=ww:(-P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([1.,0,0]); sc=SC['perfil_izq']
  else:   # arriba y abajo: la escala sale de la silueta sin colita, orejas ni cuernitos (largo como de perfil, ancho como de frente)
    sinCO=lambda M:(M!=0)&(M!=12)&(M!=2)&(M!=3)&(M!=15); Cs=np.load('seg/C_perfil_der.npy').astype(int); Cf=np.load('seg/C_frente.npy').astype(int)
    xs=np.where(sinCO(Cs).any(0))[0]; zmin,zmax=(xs.min()-Cs.shape[1]/2)*SC['perfil_der'],(xs.max()-Cs.shape[1]/2)*SC['perfil_der']
    xs=np.where(sinCO(Cf).any(0))[0]; xw=(xs.max()-xs.min())*SC['frente']
    vv=np.where(sinCO(C).any(1))[0]; uu=np.where(sinCO(C).any(0))[0]; kz=(zmax-zmin)/(vv.max()-vv.min()); kx=xw/(uu.max()-uu.min()); ux=(uu.min()+uu.max())/2; v0=vv.min()
    sg=-1 if n=='arriba' else 1
    mf=lambda P,kx=kx,kz=kz,ux=ux,v0=v0,zmax=zmax,sg=sg:(ux+sg*P[:,0]/kx, v0+(zmax-P[:,2])/kz); cam=np.array([0,1.,0]) if n=='arriba' else np.array([0,-1.,0]); sc=(kx+kz)/2
    if n=='arriba': TOPV=(kx,kz,ux,v0,zmax)
  sd={'crema':(ndi.distance_transform_edt(crema)-ndi.distance_transform_edt(~crema))*sc}
  VIEW[n]=(mf,cam,sd,C)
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
    for n,(mf,cam,sd,C) in VIEW.items():
      w=np.maximum(N@cam,0)**2; w[w>0]*=visible(P[w>0],N[w>0],cam); W.append(w)
    _cache.clear(); _cache[kk]=(N,np.array(W))
  N,W=_cache[kk]; best=W.argmax(0); out=np.full(len(P),-1.)
  for k_,(n,(mf,cam,sd,C)) in enumerate(VIEW.items()):
    m=(best==k_)&(W[k_]>1e-6)
    if m.any(): u,v=mf(P[m]); out[m]=ndi.map_coordinates(sd[key],[v,u],order=1,mode='nearest')
  return out
NOCREMA=['oreja','cola','pezuna_del','pezuna_tras','nariz','cuerno*','pata_del','pata_tras','pierna_tras','muslo_del','anca']
def fCrema(P): return np.minimum(np.maximum(pintar(P,'crema'),isPart(P,['hocico'])*20),-isPart(P,NOCREMA)*30)
# manchitas: cada manchita azul marino del mapa (de lado y de arriba) se vuelve un circulito crema sobre la piel
def ray(P0,d):
  P=np.array([P0],float)
  for _ in range(500):
    dd=sdf(P)[0]
    if dd<1e-4: break
    P[0]+=d*max(dd,1e-4)
  return P[0]
SPOT=[]
def blobs(C):
  m=(C==16).astype(np.uint8); k_,cc,st,cen=cv2.connectedComponentsWithStats(m,8); out=[]
  for j in range(1,k_):
    if st[j,4]<60: continue
    ring=cv2.dilate((cc==j).astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)&(cc!=j)
    if (C[ring]==7).mean()<.6: continue   # (las de las orillas entre colores no son manchitas)
    out.append((cen[j][0],cen[j][1],np.sqrt(st[j,4]/np.pi)))
  return out
for (u,v,rk) in blobs(Ls):
  z=(u-Ls.shape[1]/2)*sS; y=(Ls.shape[0]-v)*sS; P=ray([.6,y,z],np.array([-1.,0,0])); SPOT.append((P,rk*sS))
kx,kz,ux,v0,zmax=TOPV; Ct=np.load('seg/C_arriba.npy').astype(int)
for (u,v,rk) in blobs(Ct):
  x=abs((ux-u)*kx); z=zmax-(v-v0)*kz; P=ray([x,1.2,z],np.array([0,-1.,0])); r=rk*(kx+kz)/2
  if not any(np.linalg.norm(P-Q)<(r+rq)*1.15 for Q,rq in SPOT): SPOT.append((P,r))   # (la misma manchita vista de lado y de arriba va una sola vez)
print('manchitas',len(SPOT))
SC3=np.array([p for p,_ in SPOT]); SR=np.array([r for _,r in SPOT])
def fMancha(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); d=np.linalg.norm(Q[:,None,:]-SC3[None],axis=2); return np.minimum((SR[None]-d).max(1),-isPart(P,NOCREMA[:-5]+['cabeza','hocico'])*30)
# colita: blanca por abajo y por atrás (la de arriba café)
DT=np.array([0,.6,.8]); DT/=np.linalg.norm(DT)
def fBlanco(P): return np.minimum(isPart(P,['cola'])*20,.12-nrm(P)@DT)
# adentro de las orejas: un óvalo en el frente hundido
def fRosa(P):
  q=(P-c_o)@R_o; o=[i for i in range(3) if i!=th_o]; e2=np.sqrt((q[:,o[0]]/(r_o[o[0]]*.68))**2+(q[:,o[1]]/(r_o[o[1]]*.68))**2)
  fr=(P-c_o)@fr_o; return np.minimum(np.minimum((1-e2)*.03,fr+r_o[th_o]*.3),isPart(P,['oreja'])*20)
def fNariz(P): return isPart(P,['nariz'])
def fPezuna(P): return isPart(P,['pezuna_del','pezuna_tras'])
def fCuerno(P): return isPart(P,['cuerno*'])
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fCrema,fMancha,fBlanco,fRosa,fNariz,fPezuna,fCuerno]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fCrema')]=1; role[TV('fMancha')&(role==0)]=6; role[TV('fBlanco')]=7; role[TV('fRosa')]=4; role[TV('fNariz')]=3; role[TV('fPezuna')]=2; role[TV('fCuerno')]=5
NR=8
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las partecitas chiquitas (manchitas, cuernitos, naricita) con más detalle
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
_QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/_QS*32767)*_QS/32767   # (se revisa ya empacado: al redondear, un triangulito muy chiquito puede quedar sin área)
_ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
_ok=(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2]); print('triangulitos sin área quitados',int((~_ok).sum()))
NF=NF[_ok]   # (un triangulito sin área hacía que el ojito saltón se acomodara mal: el juego lo busca en cada triángulo; Roger lo vio junto a la nariz)
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR))
# costura del centro: cabeza y lomo (no por el hocico, la pancita ni la colita)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(fCrema(pts)<-.01)&(isPart(pts,['cola','hocico','nariz','cuerno*','oreja'])<-.01)&(pts[:,1]>HB['panza']['c'][1])&(nrm(pts)[:,1]>-.2)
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
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
