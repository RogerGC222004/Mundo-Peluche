# La piel nueva del pez de la lucecita de la Fosa Brillante (#41), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Cuerpo redondito como pelotita (de lado el alto, de arriba el ancho) que se cierra redondito hacia la cola, morado oscuro con la pancita lavanda
# (su orilla sale de lado y de frente), la aleta de arriba y la cola (de pie, con la forma de lado) y las 2 aletas de los lados aparte (la forma de lado,
# abiertas hacia afuera). Conserva su boquita cerrada con sus colmillitos (pedido de Roger: excepción como la sonrisa de Cuco): el labio de abajo es un
# rollito derechito (sin puntas hacia arriba: no parece sonrisa) y encima los 4 colmillitos de punta redondita; los dos se mueven despacito (aw=2).
# La antena curva va aparte (la forma de lado); el foquito que brilla lo pone el juego en su punta (sale en 'lure'). Los ojitos saltones van aparte.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_lucecita.py 2400 6000 120 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis,skeletonize
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 2400; MID=int(sys.argv[2]) if len(sys.argv)>2 else 6000; FIN=int(sys.argv[3]) if len(sys.argv)>3 else 120; AF=1
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LARGO=1.2   # de la nariz a la punta de la cola (la pelotita mide más o menos 1, como el de antes)
def sin_orillitas(L):
  m=L==16
  if not m.any(): return L
  _,(i,j)=ndi.distance_transform_edt(m,return_indices=True); return L[i,j]
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
def todo(Lv): return mayor(ndi.binary_closing(Lv>0,iterations=3))
Ls,Lf,Lt,Lb=[sin_orillitas(np.load(f'seg/C_{n}.npy').astype(int)) for n in ['perfil_der','frente','arriba','abajo']]
Ls,Lf,Lt,Lb=[np.where(todo(L),L,0) for L in (Ls,Lf,Lt,Lb)]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
CUE=[1,4,6]   # cuerpo rojo, ojitos negros, pancita naranja (antena 2, colmillitos 3, foquito 5, cola 7, aleta de arriba 8, de los lados 10, labio 13)
rs0,rs1,cs0,cs1=ext(np.isin(Ls,CUE+[7,10,13])); ss=LARGO/(cs1-cs0)
rt0,rt1,_,_=ext(np.isin(Lt,[1,4,7,8,10,13,3])); st=LARGO/(rt1-rt0); rb0,rb1,_,_=ext(np.isin(Lb,[1,4,6,7,10,13,3])); sb=LARGO/(rb1-rb0)
_a,_b,_,_=ext(np.isin(Ls,CUE+[10])); _c,_d,_,_=ext(np.isin(Lf,CUE)); fx=ss*(_b-_a)/(_d-_c); RF=(_c+_d)/2; RS=(_a+_b)/2
_,_,a,b=ext(np.isin(Lf,CUE)); cxf=(a+b)/2; _,_,a,b=ext(np.isin(Lt,[1,4])); cxt=(a+b)/2; _,_,a,b=ext(np.isin(Lb,[1,6])); cxb=(a+b)/2
def zS(c): return (c-(cs0+cs1)/2)*ss
def yS(r): return ((rs0+rs1)/2-r)*ss
def zT(r): return LARGO/2-(r-rt0)*st
def zB(r): return LARGO/2-(r-rb0)*sb
def xT(c): return (c-cxt)*st
def xB(c): return (c-cxb)*sb
def yF(r): return (RF-r)*fx+yS(RS)
def xF(c): return (c-cxf)*fx
print('escalas lado %.5f frente %.5f arriba %.5f abajo %.5f'%(ss,fx,st,sb))
h=.006; _e0=ext(Ls>0); _ef=ext(Lf>0); XM=max(xT(ext(Lt>0)[3]),xF(_ef[3]))+.05
xs_=np.arange(-XM,XM+h/2,h); ys_=np.arange(min(yS(_e0[1]),yF(_ef[1]))-.05,max(yS(_e0[0]),yF(_ef[0]))+.05,h); zs_=np.arange(zS(_e0[2])-.05,zS(_e0[3])+.05,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
# ---------- cuerpo: de lado arriba/abajo en cada z, de arriba el ancho ----------
TR=CUE+[10,13]   # (el labio de lado casi no sale de la nariz: cuenta como cuerpo)
yt=np.full(Ls.shape[1],np.nan); yb=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(np.isin(Ls[:,c],TR))[0]
  if len(t):
    yt[c]=yS(t.min()); yb[c]=yS(t.max())
    if t.min()>3 and (Ls[t.min()-4:t.min(),c]==8).any(): yt[c]=np.nan   # (donde está la aleta de arriba se rellena)
_cc=np.arange(Ls.shape[1]); _ok=np.isfinite(yt)|np.isfinite(yb)
for A_ in (yt,yb):
  _k=np.isfinite(A_); A_[_ok&~_k]=np.interp(_cc[_ok&~_k],_cc[_k],A_[_k])
czs=zS(np.arange(Ls.shape[1])); yt[_ok]=suave(yt[_ok],4); yb[_ok]=suave(yb[_ok],4)
wt=np.full(Lt.shape[0],np.nan)
for r in range(Lt.shape[0]):
  m=np.isin(Lt[r],[1,2,4,8,13,3]); c=int(round(cxt))
  if not m[c]: continue
  a=c
  while a>0 and m[a-1]: a-=1
  wt[r]=(cxt-a)*st
  if (Lt[r]==10).any(): wt[r]=np.nan
_okt=np.isfinite(wt); zt_=zT(np.arange(Lt.shape[0]))
WT=np.interp(zs_,zt_[_okt][::-1],suave(wt[_okt],3)[::-1],left=0,right=0)
YT=np.interp(zs_,czs[_ok],yt[_ok],left=np.nan,right=np.nan); YB=np.interp(zs_,czs[_ok],yb[_ok],left=np.nan,right=np.nan)
fu=~np.isfinite(YT)|(WT<=.005); YT[fu]=0; YB[fu]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WT,1e-4); vale=~fu&(RY>.005)
LC=.12; _ok=np.where(vale)[0]; _k0=_ok.min(); _ze=zs_[_k0]   # la colita del cuerpo se cierra redondita, metida en la cola
for k in range(_k0-1,-1,-1):
  t=(_ze-zs_[k])/LC
  if t>=1: break
  f=np.sqrt(1-t*t); YC[k]=YC[_k0]; RY[k]=max(RY[_k0]*f,1e-4); RX[k]=max(RX[_k0]*f,1e-4); vale[k]=RY[k]>.005
Dcue=con_signo(((np.abs(X)/RX[None,None,:])**2+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2<=1)&vale[None,None,:])
print('cuerpo: largo %.3f, alto %.3f, ancho %.3f'%(np.ptp(zs_[vale]),np.nanmax(YT-YB),WT.max()*2),flush=True)
def de_lado(M,grosor,x0=0.,ang=0.,zr=0.):   # bolitas por el centro de una forma de lado, aplanadas (x0, ang: abierta hacia afuera desde zr)
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
  D=np.full(X.shape,.1,np.float32); n=np.array([np.cos(ang),0,np.sin(ang)])
  zr=min(zr,float(zS(xs[k_]).max()))   # (abre desde la bolita de más adelante: si no, muy abierta se despega del cuerpo)
  for yy,zz,r in zip(yS(ys[k_]),zS(xs[k_]),dist[ys[k_],xs[k_]]*ss*1.05):
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03; c=np.array([x0+max(0.,zr-zz)*np.tan(ang),yy,zz])
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]; dn=dx*n[0]+dz*n[2]
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],(np.sqrt(np.maximum(dx*dx+dy*dy+dz*dz-dn*dn,0)+(dn/f)**2)-r)*f)
  return D
def metida(M,px): return M|(ndi.binary_dilation(M,iterations=px)&np.isin(Ls,CUE))
Ddor=de_lado(metida(mayor(Ls==8),10),.06)   # la aleta de arriba
_c=np.where((Lt==7).any(0))[0]; Dcol=de_lado(metida(mayor(Ls==7),12),min(.07,(_c.max()-_c.min())*st*.8))   # la cola
# las aletas de los lados (aparte): la forma de lado, abiertas hacia afuera (de arriba se ven salir) desde su raíz en el costado
_m8=mayor(Ls==10); _r8,_c8=np.where(_m8); ZR8=zS(_c8.max()); YR8=yS(_r8.mean()); _j=np.argmin(np.abs(zs_-ZR8))
_xr=RX[_j]*np.sqrt(max(0.,1-((YR8-YC[_j])/RY[_j])**2))*.85
_ty,_tx=np.where((Lt==10)&(np.arange(Lt.shape[1])>cxt)[None,:]); ANG=float(np.arctan2(xT(_tx.max())-_xr,max(.05,ZR8-zT(_ty.max()))))
ANG=min(ANG,np.radians(32))   # (de lado se ven grandotas: van más pegaditas al cuerpo que lo que dice la vista de arriba)
def de_costado(M,grosor,ang,zr):   # como de_lado, pero cada bolita sale de la piel del costado (la pelotita es más ancha atrás de la raíz)
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
  D=np.full(X.shape,.1,np.float32); n=np.array([np.cos(ang),0,np.sin(ang)]); zr=min(zr,float(zS(xs[k_]).max()))
  for yy,zz,r in zip(yS(ys[k_]),zS(xs[k_]),dist[ys[k_],xs[k_]]*ss*1.05):
    k=int(np.argmin(np.abs(zs_-zz))); xsur=RX[k]*np.sqrt(max(0.,1-((yy-YC[k])/RY[k])**2))
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03; c=np.array([xsur*.92+max(0.,zr-zz)*np.tan(ang),yy,zz])
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]; dn=dx*n[0]+dz*n[2]
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],(np.sqrt(np.maximum(dx*dx+dy*dy+dz*dz-dn*dn,0)+(dn/f)**2)-r)*f)
  return D
Dlad=de_costado(_m8,.06,ANG,ZR8)
print('aletas de los lados: abiertas %.0f grados, de x %.3f a %.3f'%(np.degrees(ANG),X[Dlad<0].min(),X[Dlad<0].max()))
D=smin(smin(Dcue,Ddor,.035),Dcol,.05)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcue,np.minimum(Ddor,Dcol)]   # 0 cuerpo, 1 aletas de pie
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
def rayo(P0,d,f=None):
  f=f or sdf; P=np.array(P0,float)[None]
  for _ in range(800):
    dd=f(P)[0]
    if dd<1e-4: break
    P=P+np.array(d)*max(dd,5e-4)
  return P[0]
fcue=lambda Q:_mc(Dcue,Q)
def tubo(pts,rad):   # bolitas seguiditas por una línea (un rollito)
  pts=np.asarray(pts,float); rad=np.broadcast_to(np.asarray(rad,float),(len(pts),)).copy(); Q=[];R=[]
  for a_,b_,ra,rb in zip(pts[:-1],pts[1:],rad[:-1],rad[1:]):
    n=max(2,int(np.linalg.norm(b_-a_)/(h*.7))+1)
    for t in np.linspace(0,1,n,endpoint=False): Q.append(a_+(b_-a_)*t); R.append(ra+(rb-ra)*t)
  Q.append(pts[-1]); R.append(rad[-1]); G=np.full(X.shape,.1,np.float32)
  for c,r in zip(Q,R):
    m=r+.02; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    G[i0:i1,j0:j1,k0:k1]=np.minimum(G[i0:i1,j0:j1,k0:k1],np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r)
  return G
# ---------- el labio de abajo: de frente dónde va, derechito, pegado a la carita (de lado, cuánto sale) ----------
_ml=mayor(Lf==13); _cl=np.where(_ml.any(0))[0]; _rows=[np.where(_ml[:,c])[0] for c in _cl]
_mitc=[r.mean() for r,c in zip(_rows,_cl) if abs(c-cxf)<(_cl.max()-_cl.min())*.2]; YL=float(yF(np.mean(_mitc)))
RL=float(np.median([len(r) for r in _rows]))/2*fx; XL=min(abs(xF(_cl.min())),abs(xF(_cl.max())))-RL*.6
_zl=zS(ext(Ls==13)[3])-RL; _z0=rayo([0.,YL,zs_[-1]],[0,0,-1],fcue)[2]; DL=min(RL*.5,max(0.,_zl-_z0))
LAB=[]
for x in np.linspace(-XL*.9,XL*.9,19):
  P_=rayo([x,YL,zs_[-1]],[0,0,-1],fcue); LAB.append([x,YL,P_[2]+DL])
_u=np.abs(np.linspace(-1,1,19)); Dlab=tubo(LAB,RL*(1-.35*_u**4));   # (las puntas un poquito más delgaditas y pegadas a la carita) print('labio: alto %.3f, ancho %.3f, radio %.3f, sale %.3f'%(YL,2*XL,RL,DL))
# ---------- la antena: de lado, su línea del centro desde la cabeza hasta el foquito ----------
_ma=mayor(Ls==2); _sk=skeletonize(_ma); _dist=ndi.distance_transform_edt(_ma); _py,_px=np.where(_sk)
_vec=lambda p:[(p[0]+a,p[1]+b) for a in (-1,0,1) for b in (-1,0,1) if (a or b) and 0<=p[0]+a<_sk.shape[0] and 0<=p[1]+b<_sk.shape[1] and _sk[p[0]+a,p[1]+b]]
_ends=[p for p in zip(_py,_px) if len(_vec(p))==1]; _m5=Ls==5; _c5=np.array(ndi.center_of_mass(_m5))
_ini=max(_ends,key=lambda p:np.hypot(p[0]-_c5[0],p[1]-_c5[1]))
_prev={_ini:None}; _cola=[_ini]
while _cola:
  p=_cola.pop(0)
  for q in _vec(p):
    if q not in _prev: _prev[q]=p; _cola.append(q)
_fin=max(_prev,key=lambda p:-np.hypot(p[0]-_c5[0],p[1]-_c5[1])); _cam=[]; p=_fin
while p is not None: _cam.append(p); p=_prev[p]
_cam=_cam[::-1][::4]; ANT=np.array([[0.,yS(r),zS(c)] for r,c in _cam]); RA=float(np.median([_dist[r,c] for r,c in _cam]))*ss
_d0=ANT[0]-ANT[1]; _d0/=np.linalg.norm(_d0); ANT=np.vstack([ANT[0]+_d0*.06,ANT])   # (la base metida en la cabeza)
Dant=tubo(ANT,RA); LURE=[float(yS(_c5[0])),float(zS(_c5[1])),float(np.sqrt(_m5.sum()/np.pi)*ss)]
print('antena: %d puntos, radio %.3f; foquito en y %.3f z %.3f radio %.3f'%(len(ANT),RA,*LURE))
# ---------- ojitos saltones: de frente dónde están, encima de la piel ----------
_e=mayor((Lf==4)&(np.arange(Lf.shape[1])>cxf)[None,:]); _a,_b,_c,_d=ext(_e); er=(_d-_c)/2*fx*1.15
Pe=proj(rayo([xF((_c+_d)/2),yF((_a+_b)/2),zs_[-1]],[0,0,-1],fcue)[None],6,f=fcue)[0]; ne=nrm(Pe[None],f=fcue)[0]; Pe=Pe+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- los colmillitos (los 2 de la derecha; los otros salen en espejo): de frente dónde y qué tan grandes ----------
_lt,_nt=ndi.label(Lf==3); DIEN=[]
for i in range(1,_nt+1):
  m=_lt==i
  if m.sum()<200: continue
  ry,rx=np.where(m)
  if rx.mean()<=cxf: continue
  DIEN.append((float(xF(rx.mean())),float((rx.max()-rx.min())/2*fx),float((ry.max()-ry.min())*fx)))
print('colmillitos',[(round(a,3),round(b,3),round(c,3)) for a,b,c in DIEN])
exec(open(os.path.join(AQUI,'cortes.py')).read())
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=30):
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
  V,F=afinar(V,F,CAMPOS,prj,AF); VAL={}
  for f in CAMPOS: V,F=split(V,F,f,VAL)
  role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
  for nom,ro in orden: role[TV(nom)]=ro
  role=sin_islitas(F,role)
  V,F,role=juntar_orillas(V,F,role,tol=.003,lmax=.05)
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
V,F=malla(D,lo,h,MID,sdf); print('mediana',len(V),len(F),flush=True)
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
def lado(G,P): return ndi.map_coordinates(G,[(rs0+rs1)/2-P[:,1]/ss,(cs0+cs1)/2+P[:,2]/ss],order=1,mode='nearest')
# la pancita: de lado dónde empieza (de arriba) en cada z, y de frente cuánto baja hacia los lados
_yp=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(Ls[:,c]==6)[0]
  if len(t) and not (Ls[:t.min(),c]==10).any() and not np.isin(Ls[max(0,t.min()-6):t.min(),c],[13,3]).any(): _yp[c]=yS(t.min())
_k=np.isfinite(_yp); _yp=np.interp(czs,czs[_k],suave(_yp[_k],4))
_yf=np.full(Lf.shape[1],np.nan)
for c in range(Lf.shape[1]):
  t=np.where(Lf[:,c]==6)[0]
  if len(t): _yf[c]=yF(t.min())
_k=np.isfinite(_yf); _xf=xF(np.arange(Lf.shape[1]))[_k]; _yf=suave(_yf[_k],4); _yf0=float(np.interp(0.,_xf,_yf))
_o=np.argsort(np.abs(_xf)); _axf=np.abs(_xf)[_o]; _dyf=(_yf-_yf0)[_o]
def fPanza(P): return np.where(queParte(P)==0,np.interp(P[:,2],czs,_yp)+np.interp(np.abs(P[:,0]),_axf,_dyf)-P[:,1],-1.)
def fAleta(P): return np.where(queParte(P)==1,1.,-1.)
P,NF,RB=colorear(V,F,[fPanza,fAleta],[('fPanza',1),('fAleta',2)],3,TRI/2,{0:1.,1:1.2,2:1.},proj)   # 0 morado, 1 pancita lavanda, 2 aletas
PIEZ=[]   # (de dónde a dónde van los puntos de cada pieza aparte y su forma, para sacar bien su luz)
def pieza(G,n,ro,cortar):
  global P,NF,RB
  f_=lambda Q,G=G:_mc(G,Q); Va,Fa=malla(G,lo,h,n,f_)
  if cortar: Va,Fa=mitad(Va,Fa)
  u_,inv=np.unique(Fa,return_inverse=True); Va=Va[u_]; Fa=inv.reshape(-1,3)
  A0=len(P); P=np.vstack([P,Va]); NF=np.vstack([NF,Fa+A0]); RB=np.concatenate([RB,np.full(len(Va),ro,np.uint8)]); PIEZ.append((A0,len(P),f_))
pieza(Dlad,FIN,2,False)   # la aleta de un lado (la otra sale en espejo)
pieza(Dlab,FIN*2,3,True)   # el labio (la mitad: la otra sale en espejo)
pieza(Dant,FIN,0,True)   # la antena (igual)
# los colmillitos: de punta redondita, nacen en el labio y suben por delante de la carita (un poquito hacia adelante)
_prof=np.array([[1,-.5],[.82,-.2],[.6,.08],[.4,.28],[.25,.41],[.1,.48],[0,.5]]); SEGD=8; DN=[]
for x,r,hh in DIEN:
  yb_=YL+RL*.5; zc=max(float(rayo([x,yb_+hh*q,zs_[-1]],[0,0,-1],fcue)[2]) for q in (.3,.6,1.))+r*.6   # (delante de la carita en todo su alto: si no, se ve hueco)
  ang=np.arange(SEGD)*2*np.pi/SEGD; Vd=[]
  for pr,py in _prof[:-1]:
    for a in ang: Vd.append([np.cos(a)*pr*r,(py+.5)*hh,np.sin(a)*pr*r*.8])
  Vd.append([0,hh,0]); Vd=np.array(Vd); nr=len(_prof)-1; Fd=[]
  for i in range(nr-1):
    for j in range(SEGD): a_=i*SEGD+j; b_=i*SEGD+(j+1)%SEGD; Fd+= [[a_,b_,b_+SEGD],[a_,b_+SEGD,a_+SEGD]]
  tip=len(Vd)-1
  for j in range(SEGD): Fd.append([(nr-1)*SEGD+j,(nr-1)*SEGD+(j+1)%SEGD,tip])
  Fd=np.array(Fd); t_=.15; Rx=np.array([[1,0,0],[0,np.cos(t_),-np.sin(t_)],[0,np.sin(t_),np.cos(t_)]]); Vd=Vd@Rx.T+[x,yb_,zc]
  _cn=np.cross(Vd[Fd[:,1]]-Vd[Fd[:,0]],Vd[Fd[:,2]]-Vd[Fd[:,0]]); _rad=Vd[Fd].mean(1)*[1,0,1]
  if (np.einsum('ij,ij->i',_cn,_rad)<0).sum()>len(Fd)/2: Fd=Fd[:,::-1]   # (las caritas hacia afuera: si no, el colmillito se ve hueco)
  m_=trimesh.Trimesh(Vd,Fd,process=False)
  A0=len(P); P=np.vstack([P,m_.vertices]); NF=np.vstack([NF,np.asarray(m_.faces)+A0]); RB=np.concatenate([RB,np.full(len(Vd),4,np.uint8)]); DN.append((A0,len(P),np.asarray(m_.vertex_normals)))
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]]); n0=len(P)-len(m2)
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
for a_,b_,f_ in PIEZ:   # las piezas aparte: su luz sale de su propia forma (en los dos lados)
  for ii,sx in ((np.arange(a_,b_),1),(nuevo[np.arange(a_,b_)],-1)):
    ii=ii[ii>=0]; N[ii]=nrm(P[ii]*[sx,1,1],f=f_)*[sx,1,1]
for a_,b_,Nd in DN:
  N[a_:b_]=Nd; ii=nuevo[np.arange(a_,b_)]; N[ii]=Nd*[-1,1,1]
C0=np.array([0,float(np.interp(0.,zs_[vale],YC[vale])),float((P[:,2].max()+P[:,2].min())/2)])
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=5),'centro',C0.round(3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]
CUERPO['lure']=[round(LURE[0]-C0[1],3),round(LURE[1]-C0[2],3),round(LURE[2],3)]
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'pez de la lucecita #41: una sola pieza; la cola se menea con el juego (el peso es -z); el labio y los colmillitos (aw=2) se mueven despacito','largo':LARGO},open('out/huesos.json','w'))
