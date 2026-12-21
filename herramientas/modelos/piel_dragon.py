# Una sola piel suave sobre los huesos del dragoncito (mascota, v315): verde, hocico amarillo clarito con 2 naricitas, 2 cuernitos crema, pancita
# amarilla con rayitas cosidas (también por abajo de la cola), hilera de picos naranjas de la cabeza a la punta de la cola y la puntita de corazón naranja.
# Las alas de murciélago no van en la piel: aquí se calcula su forma y dónde van («ala» en piel.json) y el juego las arma aparte (petDragonAlas).
# Hecho a partir de piel_unicornio.py. Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_dragon.py huesos.json 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from collections import deque
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_dragon.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_dragon.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']
def cxf(M,frente=True):   # el centro como en el ajuste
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
for n in ['cadera','panza','pecho','cola1','cola2']: elip(n,.1)   # (la cola va con el cuerpo, bien unida)
elip('cabeza',.07); elip('cachete',.06); elip('hocico',.05)   # (el hocico amarillo: redondito y bien marcado)
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); La=np.load('seg/C_atras.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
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
def lado_px(M,lab,sc):   # (z, y) de los puntitos de una parte en la vista de lado
  ys,xs=np.where(M==lab); return (xs-M.shape[1]/2)*sc,(M.shape[0]-ys)*sc,ys
# cuernitos crema (uno de cada lado): de frente la punta, la base y lo gordito de la base; de lado qué tan atrás (los dos se ven encimados)
_ys,_xs=np.where((Lf==3)&(np.arange(Lf.shape[1])[None,:]>cF)); _k=np.argmin(_ys); CT=np.array([(_xs[_k]-cF)*sF,(Lf.shape[0]-_ys[_k])*sF,0.])
_b=_ys>np.percentile(_ys,88); CRB=np.ptp(_xs[_b])/2*sF*1.05; CB=np.array([((_xs[_b]-cF)*sF).mean(),(Lf.shape[0]-_ys[_b].mean())*sF,0.])
hz,hy,_=lado_px(Ls,3,sS); CT[2]=hz[np.argmax(hy)]; CB[2]=hz[hy<np.percentile(hy,12)].mean()
c_h,_,_=hb('cabeza'); CB=CB+(c_h-CB)/np.linalg.norm(c_h-CB)*.035
add('cuerno',lambda P:cono(P,CB,CT,CRB,.018),.015)
print('cuernito base',CB.round(3),'punta',CT.round(3),'radio',round(CRB,3))
# patitas: las de adelante derechitas, ancas gorditas atrás, y patitas redondas en el piso
# (zorrito) patitas como columnitas derechas hasta el piso, con su pie un poquito más ancho: así el calcetín café es un calcetín y no una bolita
c_p,r_p,_=hb('pata_del'); c_f,r_f,_=hb('pie_del'); _rr=min(r_p[0],r_p[2])*.95; _A=c_p+[0,r_p[1]*.5,0]; _B=np.array([c_f[0],.06,c_f[2]]); _FD=np.array([c_f[0],.05,c_f[2]+.012])
add('pata_del',lambda P:cono(P,_A,_B,_rr,_rr*1.05),.04); add('pie_del',lambda P:ell(P-_FD,np.array([_rr*1.15,.05,_rr*1.35])),.03)
elip('anca',.06); c_a,r_a,_=hb('anca'); c_t,r_t,_=hb('pie_tras'); _rt=min(r_a[0],r_a[2])*.85; _A2=c_a+[0,-r_a[1]*.2,0]; _B2=np.array([c_t[0],.06,c_t[2]]); _FT=np.array([c_t[0],.05,c_t[2]+.012])
add('pie_tras',lambda P:smin(cono(P,_A2,_B2,_rt,_rt*1.05),ell(P-_FT,np.array([_rt*1.15,.05,_rt*1.35])),.03),.04)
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
# picos naranjas: en hilera por la línea del medio (el contorno de la tela vista de lado, en x=0), de la coronilla a la punta de la cola, más chiquitos
# hacia la punta; cada uno un conito aplanado de lado que apunta hacia afuera y un poquito hacia atrás
_yy=np.arange(0,1.25,.005); _zz=np.arange(-.9,.7,.005); _YG,_ZG=np.meshgrid(_yy,_zz,indexing='ij'); _S=sdf(np.stack([np.zeros(_YG.size),_YG.ravel(),_ZG.ravel()],1)).reshape(_YG.shape)
_ct=max(find_contours(_S,0),key=len); _ct=np.stack([np.zeros(len(_ct)),_ct[:,0]*.005,-.9+_ct[:,1]*.005],1); _nn=nrm(_ct)
_c2,_r2,_=hb('cola2'); ZTIP=_c2[2]-_r2[2]*.2   # (los picos acaban antes del corazón)
_ok=(_ct[:,2]<c_h[2]+.03)&(_ct[:,2]>ZTIP)&(_nn[:,1]-_nn[:,2]>.2)   # (lo que mira hacia arriba o hacia atrás: de la coronilla por la nuca)
_runs=np.split(np.arange(len(_ct)),np.where(np.diff(_ok.astype(int))!=0)[0]+1); _run=max([r for r in _runs if _ok[r[0]]],key=len); CR=_ct[_run]
if CR[0,2]<CR[-1,2]: CR=CR[::-1]   # de la coronilla hacia la punta de la cola
_Lc=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(CR,axis=0),axis=1))]); NPI=max(6,int(_Lc[-1]/.085)); print('picos',NPI,'en',round(_Lc[-1],3))
for k in range(NPI):
  t=(k+.5)/NPI; j=min(int(np.searchsorted(_Lc,t*_Lc[-1])),len(CR)-1); R=CR[j]; n=nrm(R[None])[0]; bk=CR[min(j+3,len(CR)-1)]-CR[max(j-3,0)]; bk/=np.linalg.norm(bk)+1e-9
  e=1-.5*t; d=n+bk*.3; d/=np.linalg.norm(d)   # (gorditos con la puntita redonda, como de fieltro)
  add(f'pico{k}',lambda P,A=R-n*.015,B=R+d*.08*e,r0=.044*e,r1=.027*e:cono(P*[2.,1,1],A*[2.,1,1],B*[2.,1,1],r0,r1)/2.,.012)
# la puntita de corazón: de atrás su ancho y su alto, de lado dónde queda. Gordito y mirando hacia atrás y hacia arriba (así se ve de atrás y de arriba),
# con sus dos bolitas hacia el cuerpo y su pico hacia la punta
_ys,_xs=np.where(La==11); HW_=np.ptp(_xs)*SC['atras']*1.15; HH_=np.ptp(_ys)*SC['atras']*1.15; hz,hy,_=lado_px(Ls,11,sS); HC=np.array([0,hy.mean(),hz.mean()])   # (justo en la punta de la cola, pegadito)
def corazon(P):   # un corazón de verdad (el de Inigo Quilez, en 2D) con grosor y orillas redondas, como de fieltro relleno
  d_=P-HC; px=np.abs(d_[:,0])/(HW_/1.2); py=(d_[:,1]*.7071+d_[:,2]*.7071)/(HH_/1.15)+.6; w=d_[:,1]*.7071-d_[:,2]*.7071
  a=np.sqrt((px-.25)**2+(py-.75)**2)-np.sqrt(2)/4; m=np.maximum(px+py,0)*.5
  b=np.sqrt(np.minimum(px**2+(py-1)**2,(px-m)**2+(py-m)**2))*np.sign(px-py); d2=np.maximum(np.where(px+py>1,a,b),.14-np.sqrt(px**2+(py-1.1)**2))*min(HW_/1.2,HH_/1.15)   # (con su piquito marcado entre las dos bolitas)
  th=HW_*.13; r=HW_*.08; e=d2+r; q=np.abs(w)-(th-r)
  return np.minimum(np.maximum(e,q),0)+np.sqrt(np.maximum(e,0)**2+np.maximum(q,0)**2)-r
add('corazon',corazon,.008)
print('corazón',HC.round(3),'ancho',round(HW_,3),'alto',round(HH_,3))
# alas de murciélago (aparte, en el juego): su forma es la mancha magenta de frente (lado derecho), en el plano de frente, girada hacia atrás desde la raíz
# lo que de lado se va hacia atrás; sus varillas van de la esquina de arriba de la raíz a las puntitas de abajo (entre las ondas)
_m=((Lf==2)&(np.arange(Lf.shape[1])[None,:]>cF)).astype(np.uint8); _cs,_=cv2.findContours(_m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); _c=max(_cs,key=cv2.contourArea)
_c=cv2.approxPolyDP(_c,1.5,True)[:,0,:].astype(float); WP=np.stack([(_c[:,0]-cF)*sF,(Lf.shape[0]-_c[:,1])*sF],1)
_wz,_wy,_=lado_px(Ls,2,sS); XR=WP[:,0].min(); SPAN=WP[:,0].max()-XR; ZR_=np.percentile(_wz,90)+.04; YR=WP[WP[:,0]<XR+.03][:,1].max()-.03
_Lt=np.load('seg/C_arriba.npy').astype(int); _ct_=cxf(_Lt); _big=lambda m:max(cv2.connectedComponentsWithStats(m.astype(np.uint8),8)[2][1:,4],default=0)
_Af=_big((Lf==2)&(np.arange(Lf.shape[1])[None,:]>cF))*sF**2; _As=_big(Ls==2)*sS**2; _At=_big((_Lt==2)&(np.arange(_Lt.shape[1])[None,:]>_ct_))*(np.ptp(np.where(Ls!=0)[1])*sS/np.ptp(np.where(_Lt!=0)[0]))**2   # (la escala de arriba: el largo como de perfil)
_nv=np.array([_As,_At,_Af]); _nv/=np.linalg.norm(_nv); print('ala: áreas de lado, arriba y frente',np.round([_As,_At,_Af],4),'normal',_nv.round(2))
TH=min(.6,float(np.arctan2(_nv[0],_nv[2]))); LEAN=min(.6,float(np.arcsin(np.clip(_nv[1],0,.8))))   # (gira hacia atrás y se recuesta hacia atrás: así se ve de frente, de lado y de arriba)
SXA=.85/np.cos(TH)   # (al girar se ve más angosta de frente: se estira un poco a lo largo, sin llegar a lo de la hoja de lado, que la IA dibujó más grande)
_n=len(WP); _lm=[i for i in range(_n) if WP[i,1]<WP[i-1,1] and WP[i,1]<=WP[(i+1)%_n,1] and WP[i,0]>XR+.06]
_lm=sorted(_lm,key=lambda i:WP[i,1])[:4]; VAR=WP[sorted(_lm,key=lambda i:WP[i,0])]
ALA={'pts':(WP-[XR,YR]).round(4).tolist(),'var':(VAR-[XR,YR]).round(4).tolist(),'raiz':[round(float(XR-.05),4),round(float(YR),4),round(float(ZR_),4)],'th':round(TH,3),'lean':round(LEAN,3),'sx':round(float(SXA),3)}
print('ala raíz',ALA['raiz'],'largo',round(SPAN,3),'gira',round(np.degrees(TH),1),'se recuesta',round(np.degrees(LEAN),1),'grados','varillas',len(VAR))
NM=[z[0] for z in PZ]; IX={n:i for i,n in enumerate(NM)}   # (ya con los picos y el corazón)
lo=np.array([-.5,-.01,-.95]); hi=np.array([.5,1.25,.7]); h=.006   # (el dragoncito: con su cola larga)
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
Pe=proj(Pf[None],6)[0]; ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); ex,ey,zc=Pe[0],Pe[1]+.015,Pe[2]; er*=ER/1.15   # (más arriba, para que el hocico no lo tape) en el mapa solo viene lo negro: el ojito saltón con su blanco es más grande, como en la foto
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'mira',ne.round(2))
# ---------- colores ----------
# lo crema (pechito y pancita): se pinta desde cada vista con la mancha naranja del mapa, suavizada (orillas lisas)
VN=_g['VN']
def cells(im):
  h_,w_=im.shape[:2]; return [im[r*h_//2:(r+1)*h_//2, c*w_//3:(c+1)*w_//3] for r in (0,1) for c in (0,1,2)]
VIEW={}
for k,n in enumerate(VN):
  C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=C.shape
  crema=cv2.GaussianBlur(np.isin(C,[6,12]).astype(np.float32),(0,0),6)>.5   # la pancita amarilla (naranja en el mapa) y lo de abajo de la cola (gris)
  almo=np.zeros(C.shape,bool)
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
def fHocico(P): return isPart(P,['hocico'])   # el hocico amarillo clarito
# las 2 naricitas: donde las pintó el mapa de frente, rayitas cafés en el hocico
_n5,_c5=cv2.connectedComponents((Lf==5).astype(np.uint8)); _nn=[]
for j in range(1,_n5):
  ys,xs=np.where(_c5==j)
  if len(ys)>15 and xs.mean()>cF: _nn.append(((xs.mean()-cF)*sF,(Lf.shape[0]-ys.mean())*sF))
NARI=_ray([_nn[0][0]*.9,_nn[0][1],1.2],[0,0,-1]) if _nn else None; print('naricita',None if NARI is None else NARI.round(3))
def fNari(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return np.full(len(P),-1.) if NARI is None else .012-np.linalg.norm((Q-NARI)*[.8,1.5,1],axis=1)   # (una rayita ovalada)
def fCuerno(P): return isPart(P,['cuerno'])
# la pancita: de frente el pecho, desde abajo la panza y lo de abajo de la cola (sin patitas, cabeza ni picos)
_zr=_g['ZR']
def fPanza(P):
  c=np.maximum(pintar1(P,'crema','frente',.3),np.minimum(pintar1(P,'crema','abajo'),(HB['pecho']['c'][1]-P[:,1])*.5))
  c=np.maximum(c,np.minimum(pintar1(P,'crema','abajo'),np.minimum(HB['cola1']['c'][1]-P[:,1],_zr-P[:,2])*.5))   # (lo de abajo de la cola)
  return np.minimum(c,-isPart(P,['pata_del','pie_del','pie_tras','anca','cabeza','cachete','hocico','cuerno','corazon','pico*'])*30)
_yO,_zO=HB['panza']['c'][1],HB['panza']['c'][2]
def fRayita(P):   # las rayitas cosidas de la pancita, de lado a lado: alrededor del centro de la panza (en el pecho van acostaditas y por abajo de un lado
  # al otro, sin hacer anillos) y en la cola a lo largo
  s_=np.where(P[:,2]>_zr,np.arctan2(P[:,2]-_zO,-(P[:,1]-_yO))*.3,-P[:,2]); f=np.abs(((s_/.055)%1)-.5); return np.minimum((f-.43)*.055,fPanza(P))
def fNaranja(P): return isPart(P,['pico*','corazon'])   # los picos y la puntita de corazón
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fHocico,fNari,fCuerno,fPanza,fRayita,fNaranja]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fHocico')]=1; role[TV('fNari')]=2; role[TV('fCuerno')]=3; role[TV('fPanza')]=4; role[TV('fRayita')]=5; role[TV('fNaranja')]=6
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
keep=(isPart(pts,['hocico','cachete','cuerno','pico*','corazon','cola1','cola2'])<-.01)&(pts[:,1]>HB['cadera']['c'][1])&(nrm(pts)[:,1]>-.2)&(fPanza(pts)<-.005)   # la foto trae costura también en la frente (no en la pancita)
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
