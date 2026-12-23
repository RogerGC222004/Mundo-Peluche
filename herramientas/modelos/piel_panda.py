# Una sola piel suave sobre los huesos del osito panda (mascota, v315): blanco con parches negros inclinados en los dos ojos, orejitas negras, hocico blanco
# con naricita negra, la banda negra de los hombros (cruza el pecho y pasa delgadita por la espalda), las 4 patitas negras y su colita de pompón blanco.
# Hecho a partir de piel_hamster.py. Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_panda.py huesos.json 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_panda.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_panda.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']
def cxf(M,frente=True):   # el centro como en el ajuste: sin la cola (de frente la IA la puso de un lado)
  m=M.copy(); m[np.isin(M,[12,16])]=-3; return _g['cx'](m)
HB={p['n']:p for p in H}
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def cono(P,A,B,ra,rb):   # palito que se afina de A (radio ra) a B (radio rb), con puntas redondas
  ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def palo(P,c,rx,rz,y0,y1,rr):   # cilindrito derecho con orillas redondas
  q=P-c; dxz=(np.sqrt((q[:,0]/rx)**2+(q[:,2]/rz)**2)-1)*min(rx,rz)+rr; dy=np.abs(P[:,1]-(y0+y1)/2)-(y1-y0)/2+rr
  return np.sqrt(np.maximum(dxz,0)**2+np.maximum(dy,0)**2)+np.minimum(np.maximum(dxz,dy),0)-rr
def hb(n): p=HB[n]; return np.array(p['c'],float),np.array(p['r'],float),Rot.from_euler('XYZ',p['e']).as_matrix()
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
# las piezas: (nombre, función de distancia, qué tan suave se une). Solo el lado derecho (x>0): al final se pone el espejo
PZ=[]
def add(n,f,k): PZ.append((n,f,k))
def elip(n,k,esc=(1,1,1),lado=1):
  c,r,Rm=hb(n); r=r*esc
  if HB[n]['t']=='p' and lado<0: c=c*[-1,1,1]; Rm=Rot.from_euler('XYZ',np.array(HB[n]['e'])*[1,-1,-1]).as_matrix()
  add(n,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k)
for n in ['cadera','panza','pecho']: elip(n,.08)
elip('cabeza',.06); elip('cachete',.06); elip('hocico',.03,(.9,1.0,1.1))
# naricita: la manchita rosa del mapa en la punta del hocico (en la foto es negra)
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); La=np.load('seg/C_atras.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
ys,xs=np.where(Ls==5); nz=((xs-Ls.shape[1]/2)*sS).mean(); ny=((Ls.shape[0]-ys)*sS).mean()
ys,xs=np.where(Lf==5); nrx=(xs.max()-xs.min())/2*sF; nry=(ys.max()-ys.min())/2*sF
ys,xs=np.where(Ls==5); zf=(xs.max()-Ls.shape[1]/2)*sS; _ch,_rh,_=hb('hocico')
NC=np.array([0,ny,max(zf,_ch[2]+_rh[2]*1.1)-.008]); add('nariz',lambda P:ell(P-NC,np.array([nrx*.95,nry*.9,.02])),.01)   # que asome un poquito delante del hocico
# orejotas en pico: una hoja delgada girada en diagonal (como el conejo), que se afina hacia arriba, con el frente hundido
c_o,_r,R_f=hb('oreja'); _b=.045;   # (el hámster: orejitas más gorditas, que de lado no se vean como piquito)
_a=np.sqrt(max(_r[0]**2+_r[2]**2-_b**2,.0016)); _al=np.arctan2(_r[2],_r[0])
_u=np.array([np.cos(_al),0,-np.sin(_al)]); _n=np.array([np.sin(_al),0,np.cos(_al)])
R_o=R_f@np.stack([_u,[0,1,0],_n],1); r_o=np.array([_a,_r[1],_b]); th_o=2; fr_o=R_o[:,2].copy()
def oreja_sdf(P):
  q=(P-c_o)@R_o; sw=np.ones(len(q))   # (el hámster: orejitas redondas, sin pico)
  d=ell(q/np.stack([sw,np.ones(len(q)),np.ones(len(q))],1),r_o*[1,1,1.15])*np.minimum(sw,1)
  rc=r_o.copy(); rc[2]*=.85; rc[:2]*=.7   # (cucharita menos honda)
  cup=ell((P-(c_o+fr_o*r_o[2]*1.3))@R_o,rc)
  return np.maximum(d,-cup)
add('oreja',oreja_sdf,.03)
# patitas: las de adelante derechitas, ancas gorditas atrás, y patitas redondas en el piso
# (zorrito) patitas como columnitas derechas hasta el piso, con su pie un poquito más ancho: así el calcetín café es un calcetín y no una bolita
c_p,r_p,_=hb('pata_del'); c_f,r_f,_=hb('pie_del'); _rr=min(r_p[0],r_p[2])*.95; _A=c_p+[0,r_p[1]*.5,0]; _B=np.array([c_f[0],.06,c_f[2]]); _FD=np.array([c_f[0],.05,c_f[2]+.012])
add('pata_del',lambda P:cono(P,_A,_B,_rr,_rr*1.05),.04); add('pie_del',lambda P:ell(P-_FD,np.array([_rr*1.15,.05,_rr*1.35])),.03)
elip('anca',.06); c_a,r_a,_=hb('anca'); c_t,r_t,_=hb('pie_tras'); _rt=min(r_a[0],r_a[2])*.85; _A2=c_a+[0,-r_a[1]*.2,0]; _B2=np.array([c_t[0],.06,c_t[2]]); _FT=np.array([c_t[0],.05,c_t[2]+.012])
add('pie_tras',lambda P:smin(cono(P,_A2,_B2,_rt,_rt*1.05),ell(P-_FT,np.array([_rt*1.15,.05,_rt*1.35])),.03),.04)
# cola esponjada: el esqueleto del dibujo de la cola visto de lado (gris y su puntita), con su grueso; de atrás, qué tan ancha es
from skimage.morphology import skeletonize
from collections import deque
Mt=np.isin(Ls,[12,16]); k_,cc_,st_,_=cv2.connectedComponentsWithStats(Mt.astype(np.uint8),8); Mt=cc_==(1+np.argmax(st_[1:,4])); Mt=ndi.binary_fill_holes(Mt)
Mt=cv2.GaussianBlur(Mt.astype(np.float32),(0,0),5)>.5; dist=ndi.distance_transform_edt(Mt); sk=skeletonize(Mt)
yy,xx=np.where(sk); PTS=list(zip(xx.tolist(),yy.tolist())); idx=set(PTS)
nb=lambda p:[(p[0]+dx,p[1]+dy) for dx in (-1,0,1) for dy in (-1,0,1) if (dx or dy) and (p[0]+dx,p[1]+dy) in idx]
def bfs(a):
  prev={a:None}; q=deque([a]); last=a
  while q:
    p=q.popleft(); last=p
    for n_ in nb(p):
      if n_ not in prev: prev[n_]=p; q.append(n_)
  return prev,last
base=max(PTS,key=lambda p:p[0]); prev,fin=bfs(base)   # de lo más adelante (junto al cuerpo) a lo más lejos (la puntita)
path=[]; p=fin
while p is not None: path.append(p); p=prev[p]
path=np.array(path[::-1],float)
zz=ndi.gaussian_filter1d((path[:,0]-Ls.shape[1]/2)*sS,4); yv=ndi.gaussian_filter1d((Ls.shape[0]-path[:,1])*sS,4); rr=ndi.gaussian_filter1d(np.array([dist[int(v),int(u)] for u,v in path])*sS,6)
k=np.arange(0,len(path),6); k=np.append(k,len(path)-1); CP=np.stack([np.zeros(len(k)),yv[k],zz[k]],1); CR=rr[k]*1.15   # esponjadita como la foto
CP=np.vstack([CP[0]+[0,.01,.06],CP]); CR=np.append(CR[0]*.8,CR)   # la base un poquito metida en el cuerpo
_ta=(np.isin(La,[12,16])).sum(1); _ta=_ta[_ta>0]; KX=float(np.median(_ta))*SC['atras']/2/float(np.median(CR[1:len(CR)//2]))
KX=float(np.clip(KX,.85,1.3)); print('cola',len(CP),'trocitos, ancho de atrás / grueso de lado',round(KX,2))
def cola_sdf(P):
  Q=P.copy(); Q[:,0]/=KX; return np.min(np.stack([cono(Q,CP[i],CP[i+1],CR[i],CR[i+1]) for i in range(len(CP)-1)],1),1)*min(KX,1)
_Lp=np.load('seg/C_perfil_der.npy').astype(int); _yy,_xx=np.where(_Lp==12); TCZ=(_xx.mean()-_Lp.shape[1]/2)*SC['perfil_der']; TCY=(_Lp.shape[0]-_yy.mean())*SC['perfil_der']; TCR=np.sqrt(len(_yy)/np.pi)*SC['perfil_der']*1.05
print('colita de pompón',round(TCZ,3),round(TCY,3),'radio',round(TCR,3))
def cola_sdf(P): return np.linalg.norm(P-[0,TCY,TCZ],axis=1)-TCR   # (el hámster: la colita es un pompón redondo, donde la puso el mapa de lado)
add('cola',cola_sdf,.03)
NM=[z[0] for z in PZ]; IX={n:i for i,n in enumerate(NM)}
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
lo=np.array([-.5,-.01,-.8]); hi=np.array([.5,1.12,.65]); h=.006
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
# el fénec tiene los ojitos a los lados de la cabeza: el lugar sale de la mancha negra vista de lado (a media cabeza, no en el hocico),
# pegado a la tela del lado, y el ojito mira hacia donde mira la tela ahí (igual que el venado)
ys,xs=np.where(Ls==4); ez=((xs-Ls.shape[1]/2)*sS).mean(); ey=((Ls.shape[0]-ys)*sS).mean()
def _rayx(y,z):
  P=np.array([[.6,y,z]])
  for _ in range(500):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,0]-=max(d,1e-4)
  return P[0]
Pe=_rayx(ey,ez); Pf=rayz(ex,ey)   # de lado lo pone más atrás y de frente más adelante: el ojito va a la mitad, pegado a la tela
Pe=proj(Pf[None],6)[0]; ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004; er*=1.25/1.15   # (el panda: el ojito al centro de su parche, un poquito más grande que lo negro del mapa)   # en el mapa solo viene lo negro: el ojito saltón con su blanco es más grande, como en la foto
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'mira',ne.round(2))
# ---------- colores ----------
# lo crema (pechito y pancita): se pinta desde cada vista con la mancha naranja del mapa, suavizada (orillas lisas)
VN=_g['VN']
def cells(im):
  h_,w_=im.shape[:2]; return [im[r*h_//2:(r+1)*h_//2, c*w_//3:(c+1)*w_//3] for r in (0,1) for c in (0,1,2)]
VIEW={}
for k,n in enumerate(VN):
  C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=C.shape
  crema=cv2.GaussianBlur((C==7).astype(np.float32),(0,0),6)>.5 if n=='frente' else np.zeros(C.shape,bool)   # crema: aquí es la pancita blanca que se ve de frente, debajo de la banda (azul en el mapa)
  almo=cv2.GaussianBlur((C==16).astype(np.float32),(0,0),4)>.5 if n=='abajo' else np.zeros(C.shape,bool)   # (el panda: la banda vista desde abajo, para la pancita; ver fAlmo)
  if n=='frente': cu=cxf(C); mf=lambda P,cu=cu,s=SC['frente'],hh=hh:(P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,1.]); sc=SC['frente']
  elif n=='atras': cu=cxf(C,False); mf=lambda P,cu=cu,s=SC['atras'],hh=hh:(-P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,-1.]); sc=SC['atras']
  elif n=='perfil_der': mf=lambda P,s=SC['perfil_der'],hh=hh,ww=ww:(P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([-1.,0,0]); sc=SC['perfil_der']
  elif n=='perfil_izq': mf=lambda P,s=SC['perfil_izq'],hh=hh,ww=ww:(-P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([1.,0,0]); sc=SC['perfil_izq']
  else:   # arriba y abajo: la escala sale de la silueta sin cola ni orejas (largo como de perfil, ancho como de frente)
    sinCO=lambda M:(M!=0)&(M!=12)&(M!=2)&(M!=3)&(M!=16); Cs=np.load('seg/C_perfil_der.npy').astype(int); Cf=np.load('seg/C_frente.npy').astype(int)
    xs=np.where(sinCO(Cs).any(0))[0]; zmin,zmax=(xs.min()-Cs.shape[1]/2)*SC['perfil_der'],(xs.max()-Cs.shape[1]/2)*SC['perfil_der']
    xs=np.where(sinCO(Cf).any(0))[0]; xw=(xs.max()-xs.min())*SC['frente']
    vv=np.where(sinCO(C).any(1))[0]; uu=np.where(sinCO(C).any(0))[0]; kz=(zmax-zmin)/(vv.max()-vv.min()); kx=xw/(uu.max()-uu.min()); ux=(uu.min()+uu.max())/2; v0=vv.min()
    sg=-1 if n=='arriba' else 1
    mf=lambda P,kx=kx,kz=kz,ux=ux,v0=v0,zmax=zmax,sg=sg:(ux+sg*P[:,0]/kx, v0+(zmax-P[:,2])/kz); cam=np.array([0,1.,0]) if n=='arriba' else np.array([0,-1.,0]); sc=(kx+kz)/2
    if n=='arriba': TOPV=(kx,kz,ux,v0,zmax)
  sd={'crema':(ndi.distance_transform_edt(crema)-ndi.distance_transform_edt(~crema))*sc,'almo':(ndi.distance_transform_edt(almo)-ndi.distance_transform_edt(~almo))*sc if almo.any() else np.full(C.shape,-1.)}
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
_c1={}
def pintar1(P,key,n,n0=.62):   # lo que se ve de una sola vista, proyectado derechito (el pechito crema se ve ancho de frente, aunque de lado sea una tirita)
  kk=(n,n0,len(P),float(P.sum()))
  if kk not in _c1:
    mf,cam,sd,C=VIEW[n]; N=nrm(P); i=np.where(N@cam>.1)[0]
    if len(_c1)>4: _c1.clear()
    _c1[kk]=(i,mf(P[i]),np.minimum(N[i]@cam-n0,0)*.2+np.minimum(.2-N[i,1],0)*.3)   # y nada en lo que mira hacia arriba (los hombritos bajo los cachetes salían como alitas)   # sin revisar si se ve: lo de atrás de las patitas también es pechito (la orilla salía en escalones)
  i,(u,v),caida=_c1[kk]; out=np.full(len(P),-1.); out[i]=ndi.map_coordinates(VIEW[n][2][key],[v,u],order=1,mode='nearest')+caida; return out   # se va angostando donde la tela da vuelta: orilla redondita, sin esquinas
def fCrema(P):   # (el panda: el hocico; es blanco como el cuerpo, pero así lleva su propia orilla)
  return np.minimum(isPart(P,['hocico']),-isPart(P,['nariz'])*30)
def _fCremaViejo(P):
  c=np.maximum(np.maximum(pintar1(P,'crema','frente',.3),np.minimum(pintar1(P,'crema','abajo'),np.minimum(HB['pecho']['c'][1]-P[:,1],P[:,2]+.15)*.5)),isPart(P,['hocico'])*20)   # (lo de abajo solo en la pancita, de la mitad hacia adelante: debajo de la nuca salía una rayita crema)
  c=np.maximum(c,isPart(P,['cachete'])*20)   # los cachetes van crema con el hocico, como la foto
  return np.minimum(c,-isPart(P,['oreja','cola','nariz','pata_del','pie_del','pie_tras','anca'])*30)
# la puntita crema de la cola: desde donde empieza lo azul marino a lo largo de la cola hasta la punta (un corte parejito, como anillo)
SEGL=np.linalg.norm(CP[1:]-CP[:-1],axis=1); SAC=np.concatenate([[0],np.cumsum(SEGL)])
_nv=np.array([Ls[int(np.clip(Ls.shape[0]-y/sS,0,Ls.shape[0]-1)),int(np.clip(z/sS+Ls.shape[1]/2,0,Ls.shape[1]-1))]==16 for _,y,z in CP])
_i0=len(CP)-1
while _i0>0 and _nv[_i0-1]: _i0-=1
S0=SAC[_i0]-.01; print('puntita de la cola desde',round(S0,3),'de',round(SAC[-1],3))
def larguito(P,ang=False):   # qué tan lejos de la base de la cola está cada punto, siguiendo la cola (y, si se pide, en qué ángulo alrededor de ella)
  Q=P.copy(); Q[:,0]/=KX; best=np.full(len(P),1e9); sv=np.zeros(len(P)); an=np.zeros(len(P))
  for i in range(len(CP)-1):
    ab=CP[i+1]-CP[i]; t=np.clip(((Q-CP[i])@ab)/max(ab@ab,1e-12),0,1); C_=CP[i]+t[:,None]*ab; d=np.linalg.norm(Q-C_,axis=1)-(CR[i]+(CR[i+1]-CR[i])*t)
    m=d<best; best[m]=d[m]; sv[m]=SAC[i]+t[m]*SEGL[i]
    if ang: pv=np.array([0,-ab[2],ab[1]])/max(np.linalg.norm(ab),1e-9); w=Q-C_; an[m]=np.arctan2(w[m,0],w[m]@pv)
  return (sv,an) if ang else sv
def fPunta(P): return isPart(P,['cola'])   # la colita de pompón (blanca)
# adentro de las orejas: un óvalo en el frente hundido
def fOrejaIn(P): return isPart(P,['oreja'])   # (el panda: las orejitas enteras negras)
def fNariz(P): return isPart(P,['nariz'])
# parches de los ojos: el óvalo inclinado del mapa de frente (verde olivo) alrededor del ojito del lado derecho; el espejo hace el otro
_k,_cc,_st,_=cv2.connectedComponentsWithStats(((Lf==15)|(Lf==4)).astype(np.uint8),8); _js=[j for j in range(1,_k) if _st[j,0]+_st[j,2]/2>cF and ((_cc==j)&(Lf==15)).sum()>200]
_j=max(_js,key=lambda j:((_cc==j)&(Lf==15)).sum()); _yy,_xx=np.where(_cc==_j); (PU,PV),(PA,PB),PANG=cv2.fitEllipse(np.stack([_xx,_yy],1).astype(np.float32))
PA*=1.1; PB*=1.1   # (un poquito más grandes, como la foto)
print('parche',round(PU),round(PV),round(PA),round(PB),round(PANG))
def fParche(P):
  N=nrm(P); du=P[:,0]/sF+cF-PU; dv=(Lf.shape[0]-P[:,1]/sF)-PV; t=np.radians(PANG); a=(du*np.cos(t)+dv*np.sin(t))/(PA/2); b=(-du*np.sin(t)+dv*np.cos(t))/(PB/2)
  f=(1-np.sqrt(a*a+b*b))*min(PA,PB)/2*sF*1.04
  return np.minimum(np.minimum(f,(N[:,2]+.15)*.3),isPart(P,['cabeza','cachete'])*20)
# la banda de los hombros: su orilla de atrás en el mapa de lado (el trozo azul marino más grande) es casi una línea; se ajusta una recta y todo el cuerpo
# delante de ella va negro (arriba, a los lados y por abajo, como un anillo parejo). Así la orilla sale recta y lisa, y lo negro de la pata sube hasta la banda
_Lp=np.load('seg/C_perfil_der.npy').astype(int); _n,_cc=cv2.connectedComponents((_Lp==16).astype(np.uint8),connectivity=8); _j=1+int(np.argmax([(_cc==j).sum() for j in range(1,_n)]))
_rows=[(v,np.percentile(np.where(_cc[v]==_j)[0],5)) for v in range(_Lp.shape[0]) if (_cc[v]==_j).sum()>8]
_yb=np.array([(_Lp.shape[0]-v)*sS for v,_ in _rows]); _zb=np.array([(u-_Lp.shape[1]/2)*sS for _,u in _rows]); BB,BA=np.polyfit(_yb,_zb,1)
print('banda: orilla de atrás z =',round(BA,3),'+',round(BB,3),'· y')
def fAlmo(P):   # lo negro del cuerpo: las 4 patitas enteras y, delante de la orilla de la banda, el cuerpo (la cabeza no)
  pd=np.maximum(isPart(P,['pata_del','pie_del']),isPart(P,['anca','pie_tras'])); bd=np.minimum(P[:,2]-(BA+BB*P[:,1]),isPart(P,['pecho','panza','cadera'])*20)   # (el pecho entero negro: en la foto lo blanco entre las patitas es la pancita, que sigue más atrás; Roger lo notó)
  return np.maximum(pd,bd)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fCrema,fPunta,fOrejaIn,fNariz,fAlmo,fParche]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fCrema')]=1; role[TV('fPunta')]=2; role[TV('fOrejaIn')]=3; role[TV('fNariz')]=4; role[TV('fAlmo')]=5; role[TV('fParche')]=6
NR=7
# islitas crema sueltas (puntitos en el hombro): vuelven al color del cuerpo
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
_isl_i=np.where(role==1)[0]; _isl_e=np.sort(np.concatenate([F[_isl_i][:,[0,1]],F[_isl_i][:,[1,2]],F[_isl_i][:,[2,0]]]),1); _isl_k=_isl_e[:,0]*len(V)+_isl_e[:,1]; _isl_t=np.tile(_isl_i,3)
_isl_o=np.argsort(_isl_k); _isl_k=_isl_k[_isl_o]; _isl_t=_isl_t[_isl_o]; _isl_s=np.where(_isl_k[1:]==_isl_k[:-1])[0]
_isl_n,_isl_lab=connected_components(coo_matrix((np.ones(len(_isl_s)),(np.searchsorted(_isl_i,_isl_t[_isl_s]),np.searchsorted(_isl_i,_isl_t[_isl_s+1]))),shape=(len(_isl_i),len(_isl_i))),directed=False)
_isl_ar=np.linalg.norm(np.cross(V[F[_isl_i,1]]-V[F[_isl_i,0]],V[F[_isl_i,2]]-V[F[_isl_i,0]]),axis=1)/2; _isl_A=np.bincount(_isl_lab,_isl_ar)
role[_isl_i[_isl_A[_isl_lab]<.002]]=0; print('islitas crema quitadas',int((_isl_A<.002).sum()),'de',_isl_n)
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las partecitas chiquitas (naricita, plantas, puntita) con más detalle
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
# costura del centro: de la frente por la coronilla, la nuca y el lomo (no por el hocico, la pancita ni la cola)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(fParche(pts)<-.01)&(isPart(pts,['cola','hocico','nariz','oreja','cachete'])<-.01)&(pts[:,1]>HB['cadera']['c'][1])&(nrm(pts)[:,1]>-.2)   # la foto trae costura también en la frente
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
