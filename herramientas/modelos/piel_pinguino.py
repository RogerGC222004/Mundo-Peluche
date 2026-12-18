# La piel nueva del pingüino de la Isla Invierno (#26), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# El cuerpo es un huevito de una sola pieza (rebanada por rebanada de abajo hacia arriba: ancho de frente y fondo de lado) con su pico
# redondito, su colita en punta y sus patitas de 3 deditos (de la vista de abajo). Las aletas van aparte (aletean en el juego): una paleta
# plana con la forma de la vista de lado, colgando un poquito abierta como de frente (desde arriba la IA las dibujó extendidas).
# Colores: negro, con la carita de corazón y la pancita blancas, y el pico y las patitas naranjas. Sin boca. Igual de los dos lados.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_pinguino.py 3000 14000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 3000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
HT=1.45   # de la planta de las patitas a la coronilla (como el pingüino de antes)
def sin_orillitas(L):   # lo azul marino son solo orillitas sueltas del mapa (entre dos colores): toman el color de junto
  m=L==16
  if not m.any(): return L
  _,(i,j)=ndi.distance_transform_edt(m,return_indices=True); return L[i,j]
Ls,Lf,Lt,Lb=[sin_orillitas(np.load(f'seg/C_{n}.npy').astype(int)) for n in ['perfil_der','frente','arriba','abajo']]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
# ---------- escalas ----------
rs0,rs1,_,_=ext(Ls>0); ss=HT/(rs1-rs0); rf0,rf1,_,_=ext(Lf>0); fx=HT/(rf1-rf0)
_,_,a,b=ext(np.isin(Lf,[1])); cxf=(a+b)/2
_rb=int(rs0+(rs1-rs0)*.6); _q=np.where(np.isin(Ls[_rb],[6,7,8]))[0]; czs=(_q.min()+_q.max())/2
def yS(r): return (rs1-r)*ss
def yF(r): return (rf1-r)*fx
def zS(c): return (c-czs)*ss
def xF(c): return (cxf-c)*fx
_,_,a,b=ext(np.isin(Lb,[7,6,16])); cxb=(a+b)/2; _,_,c,d=ext(np.isin(Lf,[7,16])); sb=(d-c)*fx/(b-a)   # desde abajo: el cuerpo mide lo mismo de ancho que de frente
_r0b=ext(Lb==11)[0]; ZPICO=zS(ext(Ls==11)[3])
def zB(r): return ZPICO-(r-_r0b)*sb
print('escalas lado %.5f frente %.5f abajo %.5f'%(ss,fx,sb))
IZQ=(np.arange(Lf.shape[1])<cxf)[None,:]
# ---------- rejilla ----------
h=.008; xs_=np.arange(-.5,.5+h/2,h); ys_=np.arange(-.03,HT+.04,h); zs_=np.arange(zS(0)-.04,zS(Ls.shape[1]-1)+.04,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
def filas(M,y_de,col_a):
  y=[];c=[];r=[]
  for row in range(M.shape[0]):
    q=np.where(M[row])[0]
    if len(q)<2: continue
    a,b=col_a(q.min()),col_a(q.max()); y.append(y_de(row)); c.append((a+b)/2); r.append(abs(b-a)/2)
  y=np.array(y); o=np.argsort(y); return y[o],np.array(c)[o],np.array(r)[o]
def rebanadas(MF,MS,pot=2.1,suav=2,extra_z=None,centro=False,tapa=(.9,.9)):   # una parte redondita: ancho de frente y fondo de lado en cada altura
  yf,xc,rx=filas(MF,yF,xF); yl,zc,rz=filas(MS,yS,zS)
  if centro: rx=xc+rx; xc=xc*0   # (las partes del centro: de frente se mide del centro a la orilla)
  if extra_z is not None: zc=zc-extra_z/2; rz=rz+extra_z/2
  y0=max(yf.min(),yl.min()); y1=min(yf.max(),yl.max())
  XC=np.interp(ys_,yf,suave(xc,suav)); RX=np.interp(ys_,yf,suave(rx,suav)); ZC=np.interp(ys_,yl,suave(zc,suav)); RZ=np.interp(ys_,yl,suave(rz,suav)); K=np.ones_like(ys_)
  for yE,t,sg in ((y0,tapa[0],-1),(y1,tapa[1],1)):   # las puntas redonditas, como media bolita
    j=np.argmin(np.abs(ys_-yE)); c=max(min(RX[j],RZ[j])*t,1e-3); d=(ys_-yE)*sg; m=d>0
    K[m]=np.sqrt(np.clip(1-(d[m]/c)**2,0,1)); XC[m]=XC[j]; ZC[m]=ZC[j]; RX[m]=RX[j]; RZ[m]=RZ[j]
  RX=RX*K; RZ=RZ*K
  return ((np.abs(X-XC[None,:,None])/np.maximum(RX,1e-4)[None,:,None])**pot+(np.abs(Z-ZC[None,:,None])/np.maximum(RZ,1e-4)[None,:,None])**pot<=1)&(K>0)[None,:,None]
# cuerpo (de frente solo el tramo pegado al centro: las aletas van aparte), pico
_cu=np.zeros_like(Lf,bool)
for row in range(Lf.shape[0]):
  c=int(cxf)
  if not np.isin(Lf[row,c],[1,3,4,6,7,11]): continue
  a=c
  while a>0 and np.isin(Lf[row,a-1],[1,3,4,6,7,11]): a-=1
  _cu[row,a:c+1]=True
Dcue=con_signo(rebanadas(_cu,mayor(np.isin(Ls,[1,3,4,6,7,8])),centro=True,tapa=(.35,.3)))
def ell(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return (k0*(k0-1)/np.maximum(k1,1e-9)).astype(np.float32)
_a,_b,_c,_d=ext(mayor(Lf==11)); _e,_f,_g,_k=ext(mayor(Ls==11))   # el pico: un óvalo redondito (por rebanadas le quedaba una colita abajo, como boquita)
CPI=np.array([0,(yF(_a)+yF(_b)+yS(_e)+yS(_f))/4,(zS(_g)+zS(_k))/2-.03]); RPI=np.array([(_d-_c)/2*fx,(abs(yF(_a)-yF(_b))+abs(yS(_e)-yS(_f)))/4,(_k-_g)/2*ss+.03])
Dpic=ell(np.stack([X,Y,Z],-1),CPI,RPI)
# colita: bolitas por su centro, de lado
def esferas(C,R,sx=1.):
  D=np.full(X.shape,.08,np.float32)
  for c,r in zip(C,R):
    m=r+.03; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt(((X[i0:i1,j0:j1,k0:k1]-c[0])/sx)**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d*min(1,sx))
  return D
_ct=mayor(Ls==12); sk,dist=medial_axis(_ct,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.5
Dcol=esferas(np.stack([np.zeros(k_.sum()),yS(ys[k_]),zS(xs[k_])],1),dist[ys[k_],xs[k_]]*ss,sx=1.2)
# patitas: planitas en el piso con sus 3 deditos (la forma desde abajo), un poquito gorditas
Mb=mayor((Lb==10)&(np.arange(Lb.shape[1])>cxb)[None,:]); sk,dist=medial_axis(Mb,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.5
GP=.08; CP=np.stack([(xs[k_]-cxb)*sb,np.full(k_.sum(),GP*.5),zB(ys[k_])],1); RP=dist[ys[k_],xs[k_]]*sb*1.05
_dz=zS(ext(mayor(Ls==10))[3])-float((CP[:,2]+RP).max()); CP[:,2]+=_dz; print('patitas: se mueven %.3f hacia adelante (como de lado)'%_dz)
Dpat=np.full(X.shape,.08,np.float32)
for c,r in zip(CP,RP):
  sy=min(1.,GP/2/max(r,1e-3)); m=r+.03
  i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
  d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+((Y[i0:i1,j0:j1,k0:k1]-c[1])/sy)**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
  Dpat[i0:i1,j0:j1,k0:k1]=np.minimum(Dpat[i0:i1,j0:j1,k0:k1],d*sy)
Dpat=np.maximum(ndi.gaussian_filter(np.minimum(Dpat,Dpat[::-1]),.7),-Y)
print('partes listas',flush=True)
D=smin(Dcue,Dpic,.04); D=smin(D,Dcol,.05); D=smin(D,Dpat,.04)
D=ndi.gaussian_filter(D,.8); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcue,Dpic,Dcol,Dpat]   # 0 cuerpo, 1 pico, 2 colita, 3 patitas
def _mc(G,P,lo_=lo,h_=h):
  q=(P-lo_)/h_; return ndi.map_coordinates(G,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def sdf(P): return _mc(D,P)
def queParte(P): return np.argmin(np.stack([_mc(G,P) for G in PARTES],1),1)
def grad(P,eps=1e-3,f=None):
  f=f or sdf; g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(f(P+dp)-f(P-dp))/(2*eps)
  return g
def nrm(P,f=None): g=grad(P,f=f); return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(V,n=3,f=None):
  f=f or sdf
  for _ in range(n): d=f(V); g=grad(V,f=f); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
def malla(G,lo_,h_,mid,f):
  V,F,_,_=marching_cubes(G,0,spacing=(h_,h_,h_)); V+=lo_
  if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
  c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=mid,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); return proj(V.astype(float)+c0,f=f),F.astype(int)
V,F=malla(D,lo,h,MID,sdf); print('mediana',len(V),len(F),flush=True)
def rayo(P0,d,f=None):
  f=f or sdf; P=np.array(P0,float)[None]
  for _ in range(800):
    dd=f(P)[0]
    if dd<1e-4: break
    P=P+np.array(d)*max(dd,5e-4)
  return P[0]
# ---------- ojitos saltones en la carita ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8)&IZQ.astype(np.uint8)); j=1+int(np.argmax(st_[1:,4]))
Pe=proj(rayo([xF(ce_[j][0]),yF(ce_[j][1]),1.],[0,0,-1])[None],6)[0]; ne=nrm(Pe[None])[0]; ne=ne*[.6,.6,1]+[0,0,.4]; ne/=np.linalg.norm(ne); er=np.sqrt(st_[j,4]/np.pi)*fx*1.35
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores ----------
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
def frente(G,P): return ndi.map_coordinates(G,[rf1-P[:,1]/fx,cxf-np.abs(P[:,0])/fx],order=1,mode='nearest')
def lado(G,P): return ndi.map_coordinates(G,[rs1-P[:,1]/ss,czs+P[:,2]/ss],order=1,mode='nearest')
_bF=ndi.binary_fill_holes(np.isin(Lf,[3,4,6,11])); _bS=ndi.binary_fill_holes(np.isin(Ls,[3,4,6,11]))   # lo blanco (con los ojitos y el pico adentro: si no, alrededor quedaban rayitas negras)
_dBF=distancia(_bF,fx,4); _dBS=distancia(_bS,ss,4)
def fBlanco(P):   # la carita y la pancita: de frente y de lado juntas (cambiando de una vista a otra quedaban rayitas)
  n=nrm(P); q=queParte(P); f=np.full(len(P),-1.)
  f=np.where(n[:,2]>.1,np.maximum(f,frente(_dBF,P)),f)
  f=np.where((np.abs(n[:,0])>.5)&(n[:,2]>-.2),np.maximum(f,lado(_dBS,P)),f)
  return np.where(q==0,f,-1.)
def fNaranja(P): q=queParte(P); return np.where(np.isin(q,[1,3]),.05,-1.)   # el pico y las patitas
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=60):
  import scipy.sparse as sp_
  E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); fid=np.tile(np.arange(len(F)),3)
  o=np.lexsort((E[:,1],E[:,0])); E=E[o]; fid=fid[o]; same=(E[1:]==E[:-1]).all(1); a_=fid[:-1][same]; b_=fid[1:][same]
  for _ in range(12):
    m=role[a_]==role[b_]; G=sp_.coo_matrix((np.ones(m.sum()),(a_[m],b_[m])),shape=(len(F),len(F))); k,lab=sp_.csgraph.connected_components(G,directed=False)
    tam=np.bincount(lab); chico=tam[lab]<mini
    if not chico.any(): break
    vec=np.concatenate([np.stack([a_,b_],1),np.stack([b_,a_],1)]); vec=vec[chico[vec[:,0]]&~chico[vec[:,1]]]
    if not len(vec): break
    role=role.copy(); role[vec[:,0]]=role[vec[:,1]]
  return role
def colorear(V,F,CAMPOS,orden,NR,tri,mult,prj):
  V,F=afinar(V,F,CAMPOS,prj,1); VAL={}
  for f in CAMPOS: V,F=split(V,F,f,VAL)
  role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
  for nom,ro in orden: role[TV(nom)]=ro
  role=sin_islitas(F,role)
  V,F,role=juntar_orillas(V,F,role,tol=.003,lmax=.04)
  area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
  for ro in range(NR):
    Fr=F[role==ro]
    if not len(Fr): continue
    u_,inv=np.unique(Fr,return_inverse=True); Vr=V[u_]; Fr=inv.reshape(-1,3)
    T_=max(24,int(tri*area[role==ro].sum()/area.sum()*mult.get(ro,1.5)))
    S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
    Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
  _pp=alisar(list(zip(Ps,Fs)),prj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
  return prj(np.concatenate(Ps)),np.concatenate(Fs),np.concatenate(Rs).astype(np.uint8)
P,NF,RB=colorear(V,F,[fBlanco,fNaranja],[('fBlanco',1),('fNaranja',2)],3,TRI/2,{0:1,1:1.2,2:2.4},proj)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P); Y0=float(P[:,1].min())
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=3),'piso',round(Y0,3))
# costura: de la frente (arriba de la carita) por encima de la cabeza y por la espalda hasta la colita
_yh=ys_[(Dcue<0).any((0,2))]; HCy=_yh.max()-.35; pts=[]
for a in np.linspace(np.radians(70),np.radians(180),30):
  d=np.array([0,np.sin(a),np.cos(a)]); pts.append(rayo(np.array([0,HCy,0])+d*1.,-d))
for y in np.arange(HCy-.03,yS(ext(Ls==12)[0])+.05,-.03): pts.append(rayo([0,y,-1.],[0,0,1]))
pts=np.array(pts); pts=pts[queParte(pts)==0]
TM=trimesh.Trimesh(P,NF,process=False)
cp_,_,tid=TM.nearest.on_surface(pts); seams=[((cp_+TM.face_normals[tid]*.004)[:,[2,1]]-[0,Y0]).round(3).tolist()]
# ---------- la aleta (aparte): paleta plana con la forma de la vista de lado, colgando abierta como de frente ----------
Mf=mayor((Lf==8)&IZQ); ys,xs=np.where(Mf); Q=np.stack([xF(xs),yF(ys)],1); m0=Q.mean(0); w,v=np.linalg.eigh(np.cov((Q-m0).T)); ax=v[:,1]*(1 if v[1,1]<0 else -1)
ALFA=float(np.arctan2(ax[0],-ax[1]))   # cuánto se abre hacia afuera (de frente)
_t=(Q-m0)@ax; TOP=m0+ax*_t.min(); GR=min(.075,float(np.ptp((Q-m0)@np.array([-ax[1],ax[0]])))*.55)
Ms=mayor(Ls==8); a_,b_,c_,d_=ext(Ms); ZP=(zS(c_)+zS(d_))/2; YP=yS(a_)
sk,dist=medial_axis(Ms,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.5
CA=np.stack([np.zeros(k_.sum()),(yS(ys[k_])-YP)/np.cos(ALFA),zS(xs[k_])-ZP],1); RA=dist[ys[k_],xs[k_]]*ss
ha=.005; axs=np.arange(-.08,.08+ha/2,ha); ays=np.arange(CA[:,1].min()-RA.max()-.03,.08,ha); azs=np.arange(CA[:,2].min()-RA.max()-.03,CA[:,2].max()+RA.max()+.03,ha); alo=np.array([axs[0],ays[0],azs[0]])   # (con orilla de sobra: si la aleta tocaba la orilla, quedaba abierta)
AX,AY,AZ=np.meshgrid(axs,ays,azs,indexing='ij'); DA=np.full(AX.shape,.08,np.float32)
for c,r in zip(CA,RA):
  sx=min(1.,GR/2/max(r,1e-3)); m=r+.03
  i0,i1=np.searchsorted(axs,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ays,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(azs,[c[2]-m,c[2]+m])
  d=np.sqrt(((AX[i0:i1,j0:j1,k0:k1]-c[0])/sx)**2+(AY[i0:i1,j0:j1,k0:k1]-c[1])**2+(AZ[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
  DA[i0:i1,j0:j1,k0:k1]=np.minimum(DA[i0:i1,j0:j1,k0:k1],d*sx)
DA=np.maximum(ndi.gaussian_filter(DA,1.),AY-.01)   # (arriba, en el hombro, se corta: ahí entra al cuerpo)
def sdfA(P): return _mc(DA,P,alo,ha)
VA,FA=malla(DA,alo,ha,6000,sdfA); S=pyfqmr.Simplify(); S.setMesh(VA,FA); S.simplify_mesh(target_count=int(TRI*.17),aggressiveness=4,preserve_border=False,verbose=0); VA,FA,_=S.getMesh(); VA=proj(VA.astype(float),f=sdfA); FA=FA.astype(int)
print('aleta cerrada:',trimesh.Trimesh(VA,FA,process=True).is_watertight)   # (con muy poquitos triangulitos se le abría la orillita y de atrás se veía hueca)
NA=nrm(VA,f=sdfA); ca,sa=np.cos(ALFA),np.sin(ALFA); Rz=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]])
VA=VA@Rz.T; NA=NA@Rz.T
PV=np.array([TOP[0]-.02,TOP[1]-Y0,ZP])   # el hombro: de ahí cuelga y aletea
print('aleta: abre %.0f°, grosor %.3f, hombro'%(np.degrees(ALFA),GR),PV.round(3),'triángulos',len(FA))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-[0,Y0,0],N,RB,NF); CUERPO['eyes']=[round(float(v),3) for v in [Pe[0],Pe[1]-Y0,Pe[2],er,*ne]]; CUERPO['costura']=seams
ALA=empacar(VA,NA,np.zeros(len(VA),np.uint8),FA); ALA['pv']=[round(float(v),3) for v in PV]; CUERPO['ala']=ALA
np.savez('out/malla.npz',P=P-[0,Y0,0],F=NF,R=RB,VA=VA,FA=FA)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'pingüino #26: cuerpo de una pieza y aletas aparte (aletean en su hombro)','aleta_hombro':ALA['pv'],'aleta_abre_grados':round(float(np.degrees(ALFA)),1)},open('out/huesos.json','w'))
