# Una sola piel suave sobre los huesos del Tucán (el que atiende la Isla Selva, v315, de 2 patitas): negro, con la cara y el pecho amarillos, la banda roja,
# el anillo azul clarito de los ojos, el picote naranja curvito (cerradito) con la punta negra, alas negras pegadas a los lados con 3 plumitas en la punta,
# cola corta de 3 plumas y patitas azul clarito con 2 deditos adelante y uno atrás. Los ojitos de frijolito los pone el juego («eyes»).
# Hecho a partir de piel_loro.py. Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_tucantienda.py huesos.json 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_tucantienda.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_tucantienda.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']
def cxf(M,frente=True):   # el centro como en el ajuste (sin las alas)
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
for n in ['panza','pecho']: elip(n,.12)
elip('cabeza',.08)   # (la cabeza redonda va sobre el cuerpo, casi sin cuello)
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); La=np.load('seg/C_atras.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
def lado_px(M,lab,sc):   # (z, y) de los puntitos de una parte en la vista de lado
  ys,xs=np.where(M==lab); return (xs-M.shape[1]/2)*sc,(M.shape[0]-ys)*sc
def _ray(P0,d):   # de P0 hacia d hasta tocar la tela
  P=np.array([P0],float)
  for _ in range(500):
    q=sdf_der(P)[0]
    if q<1e-4: break
    P+=d*max(q,1e-4)
  return P[0]
def hoja(n,c,u,v,ru,rv,rw,k):   # una hojita de fieltro: largo ru por u, ancho rv por v, delgadita rw
  w=np.cross(u,v); Rm=np.stack([u,v,w],1); add(n,lambda P,c=c,Rm=Rm,r=np.array([ru,rv,rw]):ell((P-c)@Rm,r),k)
# pico ganchudo: la silueta de lado (lo rosa del mapa) con su ancho de frente a cada altura, como una pieza gordita de orillas redondas. Su raíz se
# alarga un poquito hacia adentro de la cara (para que no quede pegado solo por la orilla)
_mb=np.isin(Ls,[5,11]).astype(np.uint8); _ys,_xs=np.where(_mb); _z0=_xs.min(); _ext=int(.05/sS); _br=np.where(_mb[:,_z0:_z0+4].any(1))[0]
_mb[_br.min():_br.max()+1,max(0,_z0-_ext):_z0+1]=1
_PD=80; _mb=np.pad(_mb,_PD); _d2=(ndi.distance_transform_edt(1-_mb)-ndi.distance_transform_edt(_mb))*sS   # (positivo afuera). Con orilla de fondo: la punta del pico toca la orilla de la vista y se alargaba sin fin
_fy,_fx=np.where(np.isin(Lf,[5,11])); _rows=np.unique(_fy); _wy=np.array([(Lf.shape[0]-r)*sF for r in _rows]); _ww=np.array([np.ptp(_fx[_fy==r])/2*sF for r in _rows])
_o=np.argsort(_wy); _wy=_wy[_o]; _ww=ndi.uniform_filter1d(_ww[_o],9)
print('pico: de',round((_z0-Ls.shape[1]/2)*sS,3),'a',round((_xs.max()-Ls.shape[1]/2)*sS,3),'ancho máx',round(_ww.max(),3))
def pico_sdf(P):
  d2=ndi.map_coordinates(_d2,[Ls.shape[0]-P[:,1]/sS+_PD,P[:,2]/sS+Ls.shape[1]/2+_PD],order=1,mode='nearest'); w=np.maximum(np.interp(P[:,1],_wy,_ww),.014); r=w*.6
  e=d2+r; q=np.abs(P[:,0])-w+r; return np.minimum(np.maximum(e,q),0)+np.sqrt(np.maximum(e,0)**2+np.maximum(q,0)**2)-r
add('pico',pico_sdf,.012)
NM=[]
def sdf_der(P):
  D=np.stack([z[1](P) for z in PZ],1); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
# alas: una hoja de fieltro gordita donde quedó el óvalo del ajuste (derechita, con su cara de afuera donde la puso el ajuste) y 3 plumitas redondas en la
# punta, atrás y abajo
c_w,r_w,R_w=hb('ala')
if c_w[0]<0: c_w=c_w*[-1,1,1]; R_w=Rot.from_euler('XYZ',np.array(HB['ala']['e'])*[1,-1,-1]).as_matrix()
_iw=np.argsort(r_w); WN=R_w[:,_iw[0]]; WN=WN if WN[0]>0 else -WN; WT=r_w[_iw[0]]
WN=WN*[1,float(os.environ.get('WNY','.25')),1]; WN/=np.linalg.norm(WN)   # (un poquito hacia arriba: así la punta de arriba no sale como cuernito en el hombro)
WL=R_w[:,_iw[2]]; WL=WL-WN*(WL@WN); WL/=np.linalg.norm(WL); WL=WL if WL[1]<0 else -WL   # a lo largo del ala, hacia la punta (abajo y atrás)
WC=np.cross(WN,WL); WC/=np.linalg.norm(WC)
def _rad(d): q=R_w.T@d; return 1/np.linalg.norm(q/r_w)
WTH=max(min(WT,.05),.03); c_w=c_w+WN*max(WT-WTH,0)*.8   # (gordita como ala de peluche. Más afuera dejaba una rayita entre el ala y el cuerpo, de arriba a abajo: Roger)
c_w=c_w+WL*_rad(WL)*.12; WLL=_rad(WL)*1.15; hoja('ala',c_w,WL,WC,WLL,_rad(WC)*1.05,WTH,.045)   # (en la hoja el ala es grande: del hombro casi hasta la cola. Crece hacia la punta, no hacia el hombro. Unión suave: el ala queda pegadita)
json.dump({'c':c_w.round(4).tolist(),'r':[round(float(WLL*1.12),4),round(float(_rad(WC)*1.15),4),round(float(WTH*2.2),4)],'e':Rot.from_matrix(np.stack([WL,WC,WN],1)).as_euler('XYZ').round(4).tolist()},open('out/ala.json','w'))   # (para los huesitos: el ala entera va con su hueso)
for j,a in enumerate([-.5,0,.5]):   # las plumitas de la punta
  d=WL*np.cos(a)+WC*np.sin(a); p=c_w+d*_rad(d)*.95
  hoja(f'ala_p{j}',p,d,np.cross(WN,d),.055,.04,WTH*.9,.008)
print('ala',c_w.round(3),'largo',round(WLL,3),'grosor',round(WTH,3))
# cola: 3 plumas en abanico (de atrás se ven una junto a otra, la de en medio más larga), desde la rabadilla hacia atrás y abajo
c_t,r_t,R_t=hb('cola'); _it=np.argmax(r_t); TA=R_t[:,_it]; TA=TA if TA[2]<0 else -TA; X=np.array([1.,0,0]); NT=np.cross(TA,X); NT/=np.linalg.norm(NT)
TL=r_t[_it]*2*.72; TB_=c_t-TA*r_t[_it]*.97; TWH=max(.035,min(.065,r_t[0]/2.1)); print('cola desde',TB_.round(3),'largo',round(TL,3),'ancho de pluma',round(TWH,3))   # (más cortita que el óvalo del ajuste: de lado se pasaba)
TAILS=[]
for i,(a,f) in enumerate([(0,1),(.32,.86)]):
  u=TA*np.cos(a)+X*np.sin(a); v=np.cross(NT,u); v/=np.linalg.norm(v); TAILS.append((TB_,u,TL*f))
  hoja(f'cola{i}',TB_+u*TL*f*.5,u,v,TL*f*.5,TWH,.026,.02)
# piernitas cortitas amarillas y pies con 2 deditos hacia adelante y uno cortito atrás
c_l,r_l,_=hb('pierna'); c_f,r_f,_=hb('pie'); LX=abs(c_l[0]); LZ=c_l[2]
_top=np.array([LX,c_l[1]+r_l[1]+.05,LZ]); _ank=np.array([LX,.035,LZ])
add('pierna',lambda P:cono(P,_top,_ank,.03,.026),.02)
LTO=max(.07,(c_f[2]+r_f[2])-LZ); print('pierna x',round(LX,3),'z',round(LZ,3),'dedos',round(LTO,3))
add('talon',lambda P:ell(P-[LX,.024,LZ-.005],np.array([.036,.024,.036])),.015)
for j,(a,f) in enumerate([(-.32,1),(.32,1),(3.14159,.55)]):
  d=np.array([np.sin(a),0,np.cos(a)]); A=np.array([LX,.02,LZ]); B=A+d*LTO*f
  add(f'dedo{j}',lambda P,A=A,B=B:cono((P-A)*[1,1.6,1]+A,A,B,.024,.02)/1.6,.012)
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
VN=_g['VN']
VIEW={}
for k,n in enumerate(VN):
  C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=C.shape
  crema=cv2.GaussianBlur((C==6).astype(np.float32),(0,0),3)>.5   # lo amarillo de la cara y el pecho (naranja en el mapa)
  banda=cv2.GaussianBlur((C==16).astype(np.float32),(0,0),2)>.5   # la banda roja (azul marino en el mapa)
  anillo=cv2.GaussianBlur(np.isin(C,[3,4]).astype(np.float32),(0,0),2)>.5   # el anillo azul clarito de los ojos (con el ojo adentro)
  punta=cv2.GaussianBlur((C==11).astype(np.float32),(0,0),2)>.5   # la punta negra del pico
  if n=='frente': cu=cxf(C); mf=lambda P,cu=cu,s=SC['frente'],hh=hh:(P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,1.]); sc=SC['frente']
  elif n=='atras': cu=cxf(C,False); mf=lambda P,cu=cu,s=SC['atras'],hh=hh:(-P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,-1.]); sc=SC['atras']
  elif n=='perfil_der': mf=lambda P,s=SC['perfil_der'],hh=hh,ww=ww:(P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([-1.,0,0]); sc=SC['perfil_der']
  elif n=='perfil_izq': mf=lambda P,s=SC['perfil_izq'],hh=hh,ww=ww:(-P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([1.,0,0]); sc=SC['perfil_izq']
  else:   # arriba y abajo: la escala sale de la silueta sin cola, alas ni copetito (largo como de perfil, ancho como de frente)
    sinCO=lambda M:(M!=0)&(M!=12)&(M!=2)&(M!=5)&(M!=11); Cs=np.load('seg/C_perfil_der.npy').astype(int); Cf=np.load('seg/C_frente.npy').astype(int)
    xs=np.where(sinCO(Cs).any(0))[0]; zmin,zmax=(xs.min()-Cs.shape[1]/2)*SC['perfil_der'],(xs.max()-Cs.shape[1]/2)*SC['perfil_der']
    xs=np.where(sinCO(Cf).any(0))[0]; xw=(xs.max()-xs.min())*SC['frente']
    vv=np.where(sinCO(C).any(1))[0]; uu=np.where(sinCO(C).any(0))[0]; kz=(zmax-zmin)/(vv.max()-vv.min()); kx=xw/(uu.max()-uu.min()); ux=(uu.min()+uu.max())/2; v0=vv.min()
    sg=-1 if n=='arriba' else 1
    mf=lambda P,kx=kx,kz=kz,ux=ux,v0=v0,zmax=zmax,sg=sg:(ux+sg*P[:,0]/kx, v0+(zmax-P[:,2])/kz); cam=np.array([0,1.,0]) if n=='arriba' else np.array([0,-1.,0]); sc=(kx+kz)/2
  _sd=lambda m:(ndi.distance_transform_edt(m)-ndi.distance_transform_edt(~m))*sc if m.any() else np.full(C.shape,-1.)
  VIEW[n]=(mf,cam,{'crema':_sd(crema),'banda':_sd(banda),'anillo':_sd(anillo),'punta':_sd(punta)},C)
_c1={}
def pintar1(P,key,n,n0=.62):   # lo que se ve de una sola vista, proyectado derechito
  kk=(n,n0,len(P),float(P.sum()))
  if kk not in _c1:
    mf,cam,sd,C=VIEW[n]; N=nrm(P); i=np.where(N@cam>.1)[0]
    if len(_c1)>4: _c1.clear()
    _c1[kk]=(i,mf(P[i]),np.minimum(N[i]@cam-n0,0)*.2)
  i,(u,v),caida=_c1[kk]; out=np.full(len(P),-1.); out[i]=ndi.map_coordinates(VIEW[n][2][key],[v,u],order=1,mode='nearest')+caida; return out   # (se angosta donde la tela da vuelta: orilla redondita)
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
_SIN=['ala*','cola*','pierna','talon','dedo*','pico']
def fAmarillo(P): return np.minimum(pintar(P,'crema'),-isPart(P,_SIN)*20)   # la cara y el pecho amarillos (desde la vista que mejor los ve)
def fBanda(P): return np.minimum(pintar(P,'banda'),-isPart(P,_SIN)*20)   # la banda roja
# el anillo azul clarito: un óvalo parejito alrededor del ojito, sobre la tela (de frente su tamaño: la mancha blanca con el ojo adentro)
_k_,_cc_,_st_,_cen_=cv2.connectedComponentsWithStats(np.isin(Lf,[3,4]).astype(np.uint8),8); _j_=max([j for j in range(1,_k_) if _cen_[j][0]>cF],key=lambda j:_st_[j,4])
RAN=np.array([_st_[_j_,2]/2*sF,_st_[_j_,3]/2*sF]); EC=np.array([ex,ey,zc]); print('anillo',RAN.round(3))
def fAnillo(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); d=np.sqrt(((Q[:,0]-EC[0])/RAN[0])**2+((Q[:,1]-EC[1])/RAN[1])**2+((Q[:,2]-EC[2])/max(RAN)*1.2)**2)
  return np.minimum((1-d)*RAN.min(),-isPart(P,_SIN)*20)
def fPico(P): return isPart(P,['pico'])
# la punta negra del pico: de lado, la orilla entre lo naranja y lo café es una rayita derecha (se ajusta a una recta): todo lo de adelante de ella
_e=cv2.dilate((Ls==5).astype(np.uint8),np.ones((5,5),np.uint8))&(Ls==11).astype(np.uint8); _ys,_xs=np.where(_e)
_pz=np.polyfit((Ls.shape[0]-_ys)*sS,(_xs-Ls.shape[1]/2)*sS,1); print('punta del pico: z =',np.round(_pz,3),'· y')
def fPuntaPico(P): return np.minimum((P[:,2]-(_pz[0]*P[:,1]+_pz[1]))*.5,isPart(P,['pico'])*20)
def fPatas(P): return isPart(P,['pierna','talon','dedo*'])
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fAmarillo,fBanda,fAnillo,fPico,fPuntaPico,fPatas]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fAmarillo')]=1; role[TV('fBanda')]=2; role[TV('fAnillo')]=5; role[TV('fPico')]=3; role[TV('fPuntaPico')]=4; role[TV('fPatas')]=6
NR=7
# islitas amarillas sueltas: vuelven al negro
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
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las partecitas chiquitas (pico, patitas, plumitas) con más detalle, y la cabeza roja también (con poquitos salía con picos arriba, junto al copetito)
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
# costura del centro: de la pancita por el frente, la coronilla y la espalda (no por el pico, el copetito ni la cola)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(isPart(pts,['pico','cola*','pierna','talon','dedo*'])<-.01)&(pts[:,1]>.2)&(fAmarillo(pts)<-.01)&(fAnillo(pts)<-.01)   # costura al centro de la cabeza y la espalda (no en lo amarillo)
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
