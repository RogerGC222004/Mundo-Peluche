# Una sola piel suave sobre los huesos de la mariquita (mascota, v315, vuela): caparazón rojo en domo con 6 puntitos negros y su costura al centro, cabeza
# negra redonda con 2 antenitas de bolita, panza negra abajo y 6 patitas negras gorditas. Las alitas blancas van aparte (el juego las arma: aquí solo se
# calcula dónde van). Hecho a partir de piel_abeja.py. Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_mari.py huesos.json 5000 24000
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_mari.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_mari.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']
def cxf(M,frente=True):   # el centro como en el ajuste (sin las alitas)
  return _g['cx'](M)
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
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); La=np.load('seg/C_atras.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
# caparazón: un domo (medio óvalo) que sale de la silueta: de lado su orilla de abajo, lo alto y lo largo; de atrás lo ancho. La orilla, redondita
_Ls7=np.isin(Ls,[7,16]); _ys,_xs=np.where(_Ls7); _zz=(_xs-Ls.shape[1]/2)*sS; _yy=(Ls.shape[0]-_ys)*sS
YR=float(np.percentile(_yy,2)); YT_=float(_yy.max()); ZS0,ZS1=float(_zz.min()),float(_zz.max())
_La7=np.isin(La,[7,16]); _ys,_xs=np.where(_La7); _ca=_g['cx'](La); RXS=float(np.abs(_xs-_ca).max()*SC['atras'])
CC=np.array([0,YR,(ZS0+ZS1)/2]); CR=np.array([RXS,YT_-YR,(ZS1-ZS0)/2])
def smax(a,b,k): return -smin(-a,-b,k)
add('concha',lambda P:smax(ell(P-CC,CR),YR-P[:,1],.03),.0)
print('caparazón: orilla',round(YR,3),'alto',round(YT_,3),'de',round(ZS0,3),'a',round(ZS1,3),'ancho',round(RXS,3))
elip('panza',.025)   # (la panza negra de abajo: se ve la orillita del caparazón)
elip('cabeza',.04)
for n in ['pata1','pata2','pata3']: elip(n,.025)   # 6 patitas gorditas
def sdf_der(P):
  D=np.stack([z[1](P) for z in PZ],1); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def _ray(P0,d):   # de P0 hacia d hasta tocar la tela
  P=np.array([P0],float); d=np.asarray(d,float)/np.linalg.norm(d)
  for _ in range(500):
    q=sdf_der(P)[0]
    if q<1e-4: break
    P+=d*max(q,1e-4)
  return P[0]
def hoja(n,c,u,v,ru,rv,rw,k):   # una hojita de fieltro: largo ru por u, ancho rv por v, delgadita rw
  w=np.cross(u,v); Rm=np.stack([u,v,w],1); add(n,lambda P,c=c,Rm=Rm,r=np.array([ru,rv,rw]):ell((P-c)@Rm,r),k)
def bola_px(M,lab,lado_x=None):   # el centro y el radio de la bolita más gordita de una parte (lo más ancho de la mancha)
  m=(M==lab)
  if lado_x is not None: m&=lado_x
  dt=ndi.distance_transform_edt(m); v,u=np.unravel_index(np.argmax(dt),dt.shape); return u,v,dt[v,u]
# alitas blancas (aparte, en el juego): se asoman por abajo de la orilla de atrás del caparazón, hacia atrás, afuera y abajo. De atrás: lo de afuera y
# abajo; de lado: lo de atrás. La raíz queda escondida bajo el caparazón
_ys,_xs=np.where((La==2)&(np.arange(La.shape[1])[None,:]<_ca)); _wx=-(_xs-_ca)*SC['atras']; _wy=(La.shape[0]-_ys)*SC['atras']   # (de atrás el lado +x queda a la izquierda)
_ys2,_xs2=np.where(Ls==2); _wz=(_xs2-Ls.shape[1]/2)*sS; _wy2=(Ls.shape[0]-_ys2)*sS
_k=np.argmax(_wx-_wy*.5); _k2=np.argmin(_wz); WTIP=np.array([_wx[_k],(_wy[_k]+_wy2[_k2])/2,_wz[_k2]])
WRAIZ=np.array([np.percentile(_wx,10)*.8,YR+.02,np.percentile(_wz,90)+.06])
WU=(WTIP-WRAIZ)/np.linalg.norm(WTIP-WRAIZ); WLEN=float(np.linalg.norm(WTIP-WRAIZ)); WV=np.cross(WU,[0,1.,0]); WV/=np.linalg.norm(WV); WN=np.cross(WU,WV)
if WN[1]<0: WV=-WV; WN=-WN   # (su cara de arriba mira hacia arriba)
WR=float(max(.045,min(.09,WLEN*.32))); W0=.03
json.dump({'c':(WRAIZ+WU*WLEN*.5).round(4).tolist(),'r':[round(WLEN*.58,4),round(WR*1.1,4),.05],'e':Rot.from_matrix(np.stack([WU,WV,WN],1)).as_euler('XYZ').round(4).tolist(),'raiz':WRAIZ.round(4).tolist()},open('out/ala.json','w'))
ALA={'raiz':WRAIZ.round(4).tolist(),'u':WU.round(4).tolist(),'v':WV.round(4).tolist(),'n':WN.round(4).tolist(),'len':round(WLEN,4),'r':round(WR,4),'w0':W0}
print('alita raíz',WRAIZ.round(3),'punta',WTIP.round(3),'largo',round(WLEN,3),'ancho',round(WR,3))
# antenitas: palito delgadito desde la cabeza hasta su bolita (la bolita: lo más gordito de la mancha, de frente y de lado)
_lx=np.zeros(Lf.shape,bool); _lx[:,int(cF):]=True
u,v,rb=bola_px(Lf,14,_lx); BX=(u-cF)*sF; BY1=(Lf.shape[0]-v)*sF; RB=rb*sF*1.05
_ys,_xs=np.where(Ls==14); _top=_ys<np.percentile(_ys,35); BZ=((_xs[_top]-Ls.shape[1]/2)*sS).mean(); BY2=(Ls.shape[0]-_ys[_top].mean())*sS
BC=np.array([BX,(BY1+BY2)/2,BZ]); RBO=RB   # (RB después es otra cosa: los colores de la piel)
_yy,_xx=np.where((Lf==14)&_lx); _b=_yy>np.percentile(_yy,92); PB=np.array([((_xx[_b]-cF)*sF).mean(),(Lf.shape[0]-_yy[_b].mean())*sF,BZ-.02])
c_h,_,_=hb('cabeza'); BA=_ray(BC,PB-BC); BA=BA+(c_h-BA)/np.linalg.norm(c_h-BA)*.03
print('antenita base',BA.round(3),'bolita',BC.round(3),'radio',round(RB,3))
add('antena',lambda P:cono(P,BA,BC,.016,.013),.015); add('antena_bola',lambda P:np.linalg.norm(P-BC,axis=1)-RBO,.01)
_ua=(BC-BA)/np.linalg.norm(BC-BA); _va=np.cross(_ua,[0,0,1.]); _va/=np.linalg.norm(_va); _Ra=np.stack([_ua,_va,np.cross(_ua,_va)],1)   # (para los huesitos: la antenita como un óvalo largo)
json.dump({'c':((BA+BC)/2).round(4).tolist(),'r':[round(float(np.linalg.norm(BC-BA)/2+RBO),4),.05,.05],'e':Rot.from_matrix(_Ra).as_euler('XYZ').round(4).tolist()},open('out/antena.json','w'))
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
lo=np.array([-.72,-.01,-.8]); hi=np.array([.72,1.05,.8]); h=.006   # (la mariquita: ancha y larga)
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
ER=float(os.environ.get('ER','1.05'))   # (aquí el mapa pintó el ojito entero)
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
Pe=proj(Pf[None],6)[0]; ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004; er*=ER/1.15   # en el mapa solo viene lo negro: el ojito saltón con su blanco es más grande, como en la foto
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'mira',ne.round(2))
# ---------- colores ----------
# los puntitos negros: se pintan desde la vista que mejor ve cada lugar (con la mancha azul marino del mapa, suavizada), solo en el caparazón
VN=_g['VN']
def cells(im):
  h_,w_=im.shape[:2]; return [im[r*h_//2:(r+1)*h_//2, c*w_//3:(c+1)*w_//3] for r in (0,1) for c in (0,1,2)]
VIEW={}
for k,n in enumerate(VN):
  C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=C.shape
  crema=cv2.GaussianBlur((C==16).astype(np.float32),(0,0),3)>.5   # los puntitos negros del caparazón (azul marino en el mapa)
  almo=np.zeros(C.shape,bool)
  if n=='frente': cu=cxf(C); mf=lambda P,cu=cu,s=SC['frente'],hh=hh:(P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,1.]); sc=SC['frente']
  elif n=='atras': cu=cxf(C,False); mf=lambda P,cu=cu,s=SC['atras'],hh=hh:(-P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,-1.]); sc=SC['atras']
  elif n=='perfil_der': mf=lambda P,s=SC['perfil_der'],hh=hh,ww=ww:(P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([-1.,0,0]); sc=SC['perfil_der']
  elif n=='perfil_izq': mf=lambda P,s=SC['perfil_izq'],hh=hh,ww=ww:(-P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([1.,0,0]); sc=SC['perfil_izq']
  else:   # arriba y abajo: la escala sale de la silueta sin cola ni orejas (largo como de perfil, ancho como de frente)
    sinCO=lambda M:(M!=0)&(M!=2)&(M!=14); Cs=np.load('seg/C_perfil_der.npy').astype(int); Cf=np.load('seg/C_frente.npy').astype(int)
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
def fNegro(P): return isPart(P,['cabeza','panza','pata*','antena*'])   # cabeza, panza, patitas y antenitas negras
# los 6 puntitos (3 de cada lado): pintados desde cada vista salían repetidos y estirados (la IA los puso un poco distinto en cada vista). Se toman de la
# vista de arriba (ahí se ven los 6): su centro se baja derechito hasta el caparazón y su tamaño es lo más largo de la mancha (de lado se ve parejo).
# Cada puntito es un círculo sobre la tela: lo que queda a menos de su radio de su centro
_kx,_kz,_ux,_v0,_zm=TOPV; _Ct=np.load('seg/C_arriba.npy').astype(int); _k,_cc,_st,_cen=cv2.connectedComponentsWithStats((_Ct==16).astype(np.uint8),8)
MANCHAS=[]
for j in range(1,_k):
  w_,h_,a_=_st[j,2],_st[j,3],_st[j,4]
  if a_<1500 or max(w_,h_)>2.2*min(w_,h_) or _cen[j][0]>_ux: continue   # (las rayitas de las orillas no son puntitos; solo el lado derecho)
  x_=(_ux-_cen[j][0])*_kx; z_=_zm-(_cen[j][1]-_v0)*_kz; c_=_ray([x_,1.3,z_],[0,-1,0]); r_=max(w_*_kx,h_*_kz)/2*1.02
  MANCHAS.append((c_,r_))
print('puntitos',[(c.round(3).tolist(),round(r,3)) for c,r in MANCHAS])
def fMancha(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); f=np.max([r-np.linalg.norm(Q-c,axis=1) for c,r in MANCHAS],0)
  return np.minimum(f,isPart(P,['concha'])*20)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fNegro,fMancha]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fNegro')]=1; role[TV('fMancha')]=2
NR=3
# puntitos negros sueltos muy chiquitos (orillas de la mancha): vuelven al rojo
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
_isl_i=np.where(role==2)[0]; _isl_e=np.sort(np.concatenate([F[_isl_i][:,[0,1]],F[_isl_i][:,[1,2]],F[_isl_i][:,[2,0]]]),1); _isl_k=_isl_e[:,0]*len(V)+_isl_e[:,1]; _isl_t=np.tile(_isl_i,3)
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
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro==0 else 2.5)))   # las partecitas chiquitas (naricita, plantas, puntita) con más detalle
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
# costura del centro: solo en el caparazón (donde se juntan sus dos mitades)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(isPart(pts,['concha'])>.01)&(pts[:,1]>YR+.03)   # la foto trae la costura del caparazón, de adelante hacia atrás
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
json.dump({'ala':ALA,'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
