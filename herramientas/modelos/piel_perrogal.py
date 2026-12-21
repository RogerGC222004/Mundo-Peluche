# Una sola piel suave sobre los huesos del perrito galáctico (mascota, v315): verde limón, cabeza redonda con cachetes, hocico verde clarito con su nariz
# verde oscuro, orejas largas verde oscuro que cuelgan, 2 antenitas de bolita, pecho y pancita verde clarito, patitas gorditas, colita y 3 estrellitas
# amarillas en fila sobre el lomo. Costura al centro de la cabeza y del lomo. Hecho a partir de piel_perrito.py.
# Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_perrogal.py huesos.json 5000 22000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_perrogal.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_perrogal.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; cxf=_g['cx']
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
for n in ['cadera','panza','pecho']: elip(n,.06)
elip('cabeza',.05); elip('cachete',.05); elip('hocico',.035)   # el hocico sale un poquito, redondito
# naricita: la manchita rosa del mapa en la punta del hocico
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
ys,xs=np.where(Ls==5); nz=((xs-Ls.shape[1]/2)*sS).mean(); ny=((Ls.shape[0]-ys)*sS).mean()
ys,xs=np.where(Lf==5); nrx=(xs.max()-xs.min())/2*sF; nry=(ys.max()-ys.min())/2*sF
ys,xs=np.where(Ls==5); zf=(xs.max()-Ls.shape[1]/2)*sS; _ch,_rh,_=hb('hocico')
NC=np.array([0,ny,max(zf,_ch[2]+_rh[2]*1.1)-.008]); add('nariz',lambda P:ell(P-NC,np.array([nrx*1.1,nry*.95,.02])),.01)   # que asome un poquito delante del hocico
# orejas largas que cuelgan a los lados de la cabeza: una hoja de fieltro gordita (el ajuste da dónde, qué tan larga y hacia dónde),
# delgada hacia afuera del lado de la cabeza y con la orilla redondita
c_o,_r,R_f=hb('oreja'); _b=.03; _a=np.sqrt(max(_r[0]**2+_r[2]**2-_b**2,.0016)); _al=np.arctan2(_r[2],_r[0])
_u=np.array([np.cos(_al),0,-np.sin(_al)]); _n=np.array([np.sin(_al),0,np.cos(_al)])
R_o=R_f@np.stack([_u,[0,1,0],_n],1); r_o=np.array([_a,_r[1],_b]); th_o=2
def oreja_sdf(P): return ell((P-c_o)@R_o,r_o)
add('oreja',oreja_sdf,.025)
# patitas de adelante: una columna derechita que baja del pecho y una manita al piso que asoma hacia adelante (como la foto: de lado no van inclinadas)
c_p,r_p,_=hb('pata_del'); _rr=min(r_p[0],r_p[2])
_A=c_p+[0,r_p[1]*.7,-r_p[2]*.2]; _B=np.array([c_p[0],.05,c_p[2]+r_p[2]*.1]); _M=np.array([c_p[0],.045,c_p[2]+r_p[2]*.3]); _rm=np.array([r_p[0]*1.05,.045,r_p[2]*.75])
add('pata_del',lambda P:smin(cono(P,_A,_B,_rr*.9,_rr*.85),ell(P-_M,_rm),.04),.04)
# ancas gorditas con pies redonditos
elip('anca',.06); elip('pie_tras',.04,(1,1.1,1))
# colita parada
elip('cola',.03)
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
# antenitas: palito desde la cabeza hasta su bolita (la bolita: lo más gordito de la mancha, de frente y de lado), del mismo verde
_lx=np.zeros(Lf.shape,bool); _lx[:,int(cF):]=True
u,v,rb=bola_px(Lf,14,_lx); BX=(u-cF)*sF; BY1=(Lf.shape[0]-v)*sF; RBO=rb*sF*1.05
_ys,_xs=np.where(Ls==14); _top=_ys<np.percentile(_ys,35); BZ=((_xs[_top]-Ls.shape[1]/2)*sS).mean(); BY2=(Ls.shape[0]-_ys[_top].mean())*sS
BC=np.array([BX,(BY1+BY2)/2,BZ])
_yy,_xx=np.where((Lf==14)&_lx); _b=_yy>np.percentile(_yy,92); PB=np.array([((_xx[_b]-cF)*sF).mean(),(Lf.shape[0]-_yy[_b].mean())*sF,BZ-.02])
c_h,_,_=hb('cabeza'); BA=_ray(BC,PB-BC); BA=BA+(c_h-BA)/np.linalg.norm(c_h-BA)*.03
print('antenita base',BA.round(3),'bolita',BC.round(3),'radio',round(RBO,3))
add('antena',lambda P:cono(P,BA,BC,.022,.018),.02); add('antena_bola',lambda P:np.linalg.norm(P-BC,axis=1)-RBO,.012)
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
lo=np.array([-.5,-.01,-.62]); hi=np.array([.5,1.05,.62]); h=.006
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
# el conejo tiene los ojitos a los lados de la cabeza: el lugar sale de la mancha negra vista de lado (a media cabeza, no en el hocico),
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
Pe=proj(Pf[None],6)[0]; ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004; er*=1.05/1.15   # (en el mapa lo negro ya es el ojito entero)   # el perrito mira al frente: el ojito va donde lo pone la vista de frente (al centro de su parche)
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'mira',ne.round(2))
# ---------- colores ----------
# lo crema (pechito y pancita): se pinta desde cada vista con la mancha naranja del mapa, suavizada (orillas lisas)
VN=_g['VN']
def cells(im):
  h_,w_=im.shape[:2]; return [im[r*h_//2:(r+1)*h_//2, c*w_//3:(c+1)*w_//3] for r in (0,1) for c in (0,1,2)]
VIEW={}
for k,n in enumerate(VN):
  C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=C.shape
  crema=cv2.GaussianBlur((C==6).astype(np.float32),(0,0),6)>.5; almo=np.zeros(C.shape,bool)   # (almo: del perrito, aquí no hay parche)
  _k,_cc,_st,_=cv2.connectedComponentsWithStats(((C==15)|(C==4)).astype(np.uint8),8)   # el parche con su ojito adentro, como un óvalo limpio (la mancha del mapa sale chueca)
  _js=[j for j in range(1,_k) if ((_cc==j)&(C==15)).sum()>200]
  if _js:
    _j=max(_js,key=lambda j:((_cc==j)&(C==15)).sum()); _yy,_xx=np.where(_cc==_j); _el=cv2.fitEllipse(np.stack([_xx,_yy],1).astype(np.float32)); _m=np.zeros(C.shape,np.uint8); cv2.ellipse(_m,_el,1,-1); almo=_m>0
  if n=='frente': cu=cxf(C); mf=lambda P,cu=cu,s=SC['frente'],hh=hh:(P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,1.]); sc=SC['frente']
  elif n=='atras': cu=cxf(C); mf=lambda P,cu=cu,s=SC['atras'],hh=hh:(-P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,-1.]); sc=SC['atras']
  elif n=='perfil_der': mf=lambda P,s=SC['perfil_der'],hh=hh,ww=ww:(P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([-1.,0,0]); sc=SC['perfil_der']
  elif n=='perfil_izq': mf=lambda P,s=SC['perfil_izq'],hh=hh,ww=ww:(-P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([1.,0,0]); sc=SC['perfil_izq']
  else:   # arriba y abajo: la escala sale de la silueta sin colita ni orejas (largo como de perfil, ancho como de frente)
    sinCO=lambda M:(M!=0)&(M!=12)&(M!=2)&(M!=14); Cs=np.load('seg/C_perfil_der.npy').astype(int); Cf=np.load('seg/C_frente.npy').astype(int)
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
def pintar1(P,key,n):   # lo que se ve de una sola vista, proyectado derechito (el pechito crema se ve ancho de frente, aunque de lado sea una tirita)
  kk=(n,len(P),float(P.sum()))
  if kk not in _c1:
    mf,cam,sd,C=VIEW[n]; N=nrm(P); i=np.where(N@cam>.1)[0]
    if len(_c1)>4: _c1.clear()
    _c1[kk]=(i,mf(P[i]),np.minimum(N[i]@cam-.62,0)*.2+np.minimum(.2-N[i,1],0)*.3)   # y nada en lo que mira hacia arriba (los hombritos bajo los cachetes salían como alitas)   # sin revisar si se ve: lo de atrás de las patitas también es pechito (la orilla salía en escalones)
  i,(u,v),caida=_c1[kk]; out=np.full(len(P),-1.); out[i]=ndi.map_coordinates(VIEW[n][2][key],[v,u],order=1,mode='nearest')+caida; return out   # se va angostando donde la tela da vuelta: orilla redondita, sin esquinas
def fCrema(P):   # pecho de frente, pancita desde abajo y atrás entre las patitas; el hocico entero
  c=np.maximum(np.maximum(np.minimum(pintar1(P,'crema','frente'),(.2-np.abs(P[:,0]))*.5),pintar1(P,'crema','abajo')),pintar1(P,'crema','atras'))
  c=np.minimum(c,-isPart(P,['oreja','cola','nariz','pata_del','anca','pie_tras','cabeza','cachete','antena*'])*30)
  return np.maximum(c,isPart(P,['hocico'])*20)
def fOreja(P): return isPart(P,['oreja'])
def fNariz(P): return isPart(P,['nariz'])
# las 3 estrellitas amarillas en fila sobre el lomo (como se ven desde arriba): su centro y su tamaño de la vista de arriba, con una punta hacia la cabeza.
# La estrella es la de Inigo Quilez (5 picos), vista desde arriba y pintada en la tela de arriba del lomo
_kx,_kz,_ux,_v0,_zm=TOPV; _Ct=np.load('seg/C_arriba.npy').astype(int); _k,_cc,_st,_cen=cv2.connectedComponentsWithStats((_Ct==16).astype(np.uint8),8)
ESTR=[]
for j in range(1,_k):
  w_,h_,a_=_st[j,2],_st[j,3],_st[j,4]
  if a_<300 or max(w_,h_)>2.2*min(w_,h_): continue   # (las rayitas de las orillas no son estrellitas)
  x_=(_ux-_cen[j][0])*_kx; z_=_zm-(_cen[j][1]-_v0)*_kz; c_=_ray([0,1.3,z_],[0,-1,0]); r_=max(w_*_kx,h_*_kz)/2*1.05
  if c_[1]>HB['cabeza']['c'][1]-HB['cabeza']['r'][1]*.6 or r_>.09: continue   # (solo las del lomo: lo azul marino junto a la cabeza son orillas)
  ESTR.append((c_,r_))
print('estrellitas',[(c.round(3).tolist(),round(r,3)) for c,r in ESTR])
_K1=np.array([.809016994375,-.587785252292]); _K2=np.array([-_K1[0],_K1[1]])
def estrella2d(p,r,rf=.45):
  p=p.copy(); p[:,0]=np.abs(p[:,0])
  for k_ in (_K1,_K2): p-=2*np.maximum(p@k_,0)[:,None]*k_[None]
  p[:,0]=np.abs(p[:,0]); p[:,1]-=r; ba=rf*np.array([-_K1[1],_K1[0]])-np.array([0,1.]); h_=np.clip((p@ba)/(ba@ba),0,r)
  return np.linalg.norm(p-h_[:,None]*ba[None],axis=1)*np.sign(p[:,1]*ba[0]-p[:,0]*ba[1])
def fEstrella(P):
  f=np.full(len(P),-1.)
  for c_,r_ in ESTR: f=np.maximum(f,np.minimum(-estrella2d(np.stack([P[:,0]-c_[0],P[:,2]-c_[2]],1),r_),(.06-np.abs(P[:,1]-c_[1]))*3))   # (solo en el lomo: no en la nuca, que queda arriba)
  return f
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fCrema,fOreja,fNariz,fEstrella]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fCrema')]=1; role[TV('fOreja')]=2; role[TV('fNariz')]=3; role[TV('fEstrella')]=4
NR=5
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
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las partecitas chiquitas (naricita, almohaditas, colita) con más detalle
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])   # (igual de los dos lados)
_QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/_QS*32767)*_QS/32767   # (se revisa ya empacado: al redondear, un triangulito muy chiquito puede quedar sin área)
_ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
_ok=(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2]); print('triangulitos sin área quitados',int((~_ok).sum()))
NF=NF[_ok]   # (un triangulito sin área hacía que el ojito saltón se acomodara mal: el juego lo busca en cada triángulo; Roger lo vio junto a la nariz)
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR))
# costura del centro: de la coronilla por la nuca y el lomo (no por la carita, la pancita ni la colita)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(fCrema(pts)<-.01)&(isPart(pts,['cola','hocico','nariz','oreja','antena*'])<-.01)&(pts[:,1]>HB['panza']['c'][1])&(nrm(pts)[:,1]>-.2)&(pts[:,2]<HB['cabeza']['c'][2]+HB['cabeza']['r'][2]*.55)&(fEstrella(pts)<-.012)   # de la frente hacia atrás, sin pasar por las estrellitas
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
