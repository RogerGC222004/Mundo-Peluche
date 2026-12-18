# La piel nueva de la ballena del mar (#28), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026). Sale de piel_delfin.py.
# Gordita y derechita, de una sola pieza (la ondita de la cola y el aleteo de las aletas de los lados los hace el juego: las aletas van
# marcadas con su propio color). Cabeza grande y redonda, aletita de arriba atrás, 2 aletas largas (azules arriba y clarito abajo, como en la
# foto) y la cola con sus 2 aletas planas. La pancita clarita empieza abajo y atrás de los ojos: de frente la IA la pintó con la orilla recta
# debajo de los ojos y parecía una boca grandota. Sin boca. Igual de los dos lados.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_ballena.py 4000 16000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 3600; MID=int(sys.argv[2]) if len(sys.argv)>2 else 16000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LARGO=2.8   # de la punta de la cabeza a la punta de la cola (como la ballena de antes)
def sin_orillitas(L):
  m=L==16
  if not m.any(): return L
  _,(i,j)=ndi.distance_transform_edt(m,return_indices=True); return L[i,j]
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
def todo(Lv): return mayor(Lv>0)   # la ballena es la mancha grande (sin pedacitos de la vista de junto)
Ls,Lf,Lt,Lb=[sin_orillitas(np.load(f'seg/C_{n}.npy').astype(int)) for n in ['perfil_der','frente','arriba','abajo']]
Ls,Lf,Lt,Lb=[np.where(todo(L),L,0) for L in (Ls,Lf,Lt,Lb)]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
# ---------- escalas: el largo de lado, arriba y abajo; de frente el mismo alto que de lado ----------
rs0,rs1,cs0,cs1=ext(Ls>0); ss=LARGO/(cs1-cs0)
rf0,rf1,_,_=ext(Lf>0); fx=ss*(rs1-rs0)/(rf1-rf0)
rt0,rt1,_,_=ext(Lt>0); st=LARGO/(rt1-rt0); rb0,rb1,_,_=ext(Lb>0); sb=LARGO/(rb1-rb0)
_,_,a,b=ext(np.isin(Lf,[7])); cxf=(a+b)/2; _,_,a,b=ext(np.isin(Lt,[7])); cxt=(a+b)/2; _,_,a,b=ext(np.isin(Lb,[6,7])); cxb=(a+b)/2
_r=int(np.median(np.where(np.isin(Ls,[7,6]).any(1))[0])); YC0=0.
def zS(c): return (c-(cs0+cs1)/2)*ss
def yS(r): return ((rs0+rs1)/2-r)*ss
def zT(r): return LARGO/2-(r-rt0)*st
def zB(r): return LARGO/2-(r-rb0)*sb
def xT(c): return (c-cxt)*st
def xB(c): return (c-cxb)*sb
def xF(c): return (cxf-c)*fxx   # (de frente lo ancho se mide con la escala de arriba: el cuerpo mide lo mismo de ancho)
def yF(r): return ((rf0+rf1)/2-r)*fx+(yS(rs0)+yS(rs1))/2-0   # (de frente: mismo centro de alto que de lado)
_,_,a,b=ext(np.isin(Lf,[7,6,13,4])); _,_,c,d=ext(np.isin(Lt,[7,13,4,8])); fxx=(d-c)*st/(b-a)
print('escalas lado %.5f frente %.5f (ancho %.5f) arriba %.5f abajo %.5f'%(ss,fx,fxx,st,sb))
# ---------- rejilla ----------
_,_,_a,_b=ext(Lt>0); XM=max(abs(xT(_a)),abs(xT(_b)))+.08
h=.008; xs_=np.arange(-XM,XM+h/2,h); ys_=np.arange(yS(rs1)-.05,yS(rs0)+.05,h); zs_=np.arange(-LARGO/2-.05,LARGO/2+.05,h); lo=np.array([xs_[0],ys_[0],zs_[0]])   # (las aletas largas llegan lejos: la rejilla de ancho lo que mide desde arriba)
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
# ---------- cuerpo con la cabeza: de lado arriba/abajo en cada z, de arriba el ancho ----------
TR=[7,6,13,4]
yt=np.full(Ls.shape[1],np.nan); yb=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(np.isin(Ls[:,c],TR))[0]
  if len(t):
    yt[c]=yS(t.min()); yb[c]=yS(t.max())
    if t.max()+3<Ls.shape[0] and (Ls[t.max()+1:t.max()+4,c]==9).any(): yb[c]=np.nan   # la aletita tapa la pancita: ahí se rellena (si no, el cuerpo tenía un hueco arriba de la aletita)
_ok=np.isfinite(yt); _okb=_ok&np.isfinite(yb); _cc=np.arange(Ls.shape[1]); yb[_ok]=np.interp(_cc[_ok],_cc[_okb],yb[_okb])
czs=zS(np.arange(Ls.shape[1])); yt[_ok]=suave(yt[_ok],3); yb[_ok]=suave(yb[_ok],3)
wt=np.full(Lt.shape[0],np.nan)
for r in range(Lt.shape[0]):
  m=np.isin(Lt[r],[7,6,13,8]); c=int(round(cxt))   # (sin los ojitos: desde arriba salen del cuerpo y le hacían un bulto con rayita abajo)
  if not m[c]: continue
  a=c
  while a>0 and m[a-1]: a-=1
  wt[r]=(cxt-a)*st
  if (Lt[max(0,r-3):r+4]==4).any(): wt[r]=np.nan   # donde están los ojitos se rellena con lo de arriba y abajo (si no, la cabeza se adelgazaba ahí como cinturita: Roger, 18 dic)
_okt=np.isfinite(wt); zt_=zT(np.arange(Lt.shape[0]))
WT=np.interp(zs_,zt_[_okt][::-1],suave(wt[_okt],3)[::-1],left=0,right=0)
_g=ndi.gaussian_filter1d(WT,10); WT=np.where(WT>0,np.maximum(WT,_g),WT)   # sin cinturitas: donde el ancho baja de golpe (junto a los ojitos) se rellena parejito (Roger, 18 dic)
YT=np.interp(zs_,czs[_ok],yt[_ok],left=np.nan,right=np.nan); YB=np.interp(zs_,czs[_ok],yb[_ok],left=np.nan,right=np.nan)
fu=~np.isfinite(YT); YT[fu]=0; YB[fu]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WT,1e-4); vale=~fu&(WT>.005)&(RY>.005)
Dcue=con_signo(((np.abs(X)/RX[None,None,:])**2+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2<=1)&vale[None,None,:])
print('cuerpo: largo %.3f, alto %.3f, ancho %.3f'%(np.ptp(zs_[vale]),np.nanmax(YT-YB),WT.max()*2),flush=True)
def eje_y(z): return np.interp(z,zs_[vale],YC[vale])   # la altura del centro del cuerpo en cada z
def planas(M,a_x,a_z,grosor,y_de,eje='y'):   # bolitas por el centro de una forma plana, aplanadas (en y, o en x para la aleta de arriba)
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.2
  U=a_x(xs[k_]); V=a_z(ys[k_]); R=dist[ys[k_],xs[k_]]*(st if eje=='y' else ss)*1.05
  D=np.full(X.shape,.1,np.float32)
  for u,v,r in zip(U,V,R):
    if eje=='y': c=np.array([u,y_de(u,v),v])
    else: c=np.array([0.,u,v])
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]
    d=(np.sqrt(dx**2+(dy/f)**2+dz**2)-r)*f if eje=='y' else (np.sqrt((dx/f)**2+dy**2+dz**2)-r)*f
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
# aleta de arriba: la forma de lado, delgadita (de grueso lo que mide desde arriba)
_a,_b,_c,_d=ext(Lt==8); GA=min(.09,(_d-_c)*st*.9)
_ms=mayor(Ls==8); sk,dist=medial_axis(_ms,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.2
Dale=np.full(X.shape,.1,np.float32)
for yy,zz,r in zip(yS(ys[k_]),zS(xs[k_]),dist[ys[k_],xs[k_]]*ss*1.05):
  f=min(1.,GA/2/max(r,1e-3)); m=r+.03; c=np.array([0.,yy,zz])
  i0,i1=np.searchsorted(xs_,[-m,m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
  d=(np.sqrt((X[i0:i1,j0:j1,k0:k1]/f)**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r)*f
  Dale[i0:i1,j0:j1,k0:k1]=np.minimum(Dale[i0:i1,j0:j1,k0:k1],d)
# aletitas de los lados: la forma de arriba; de frente se ve cuánto bajan hacia afuera
_mf=mayor((Lf==9)&(np.arange(Lf.shape[1])<cxf)[None,:]); ys,xs=np.where(_mf); _xf=xF(xs); _yf=yF(ys)
_o=np.argsort(_xf); _xb=np.linspace(_xf.min(),_xf.max(),20); _yb=np.array([_yf[(np.abs(_xf-x)<.04)].mean() for x in _xb])
GL=.06
# (las hojas no coinciden en lo alto de la aletita: de frente queda más abajo que la pancita. Se usa solo su inclinación de frente:
# la raíz va en el costado bajo del cuerpo y la punta llega a lo que cuelga de lado)
_mt0=mayor((Lt==9)&(np.arange(Lt.shape[1])>cxt)[None,:]); _za,_zb=zT(ext(_mt0)[1]),zT(ext(_mt0)[0]); _j=np.argmin(np.abs(zs_-(_za+_zb)/2))
_yr=YC[_j]-RY[_j]*.45; _yp=_yr-np.ptp(_xb)*.58   # (bajando hacia afuera, como de frente)
_t=(_yb.max()-_yb)/max(np.ptp(_yb),1e-3); _yb=_yr+(_yp-_yr)*_t
print('aletita: raíz a %.3f, punta a %.3f'%(_yr,_yp))
_mt=mayor((Lt==9)&(np.arange(Lt.shape[1])>cxt)[None,:])
_xr=RX[_j]*np.sqrt(max(0.,1-((_yr-YC[_j])/RY[_j])**2)); _dx=xT(ext(_mt)[2])-_xr*.7   # la raíz se mete un poquito al costado del cuerpo (si no, quedaba suelta)
Dlad=planas(_mt,lambda c:xT(c)-_dx,zT,GL,lambda u,v:float(np.interp(u+_dx,_xb,_yb)))
Dlad=np.maximum(Dlad,-Dcue-.02)   # (por dentro del cuerpo no: ahí dejaba una laminita que salía por la pancita como rayita)
Dlad=np.minimum(Dlad,Dlad[::-1])
# la cola: sus 2 aletas planas y horizontales, a la altura del final del cuerpo
GC=.065; _mc_=mayor(Lt==10); _zc=zT(ext(_mc_)[0]); YCOLA=float(eje_y(_zc+.02))
Dcol=planas(_mc_,xT,zT,GC,lambda u,v:YCOLA)
Dcol=np.minimum(Dcol,Dcol[::-1])
# el tronquito de la cola: une el final del cuerpo con las 2 aletas y tapa el huequito del centro (Roger, 18 dic: se veía un triangulito y un escalón)
_cc=int(round(cxt)); _rn=np.where(Lt[:,_cc-2:_cc+3]==10)[0]; ZMUESCA=zT(_rn.max()) if len(_rn) else _zc-.1
def _ell(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return (k0*(k0-1)/np.maximum(k1,1e-9)).astype(np.float32)
_zb=float(zs_[vale].min()); _jz=np.argmin(np.abs(zs_-(_zb+.15)))
CTR=np.array([0,YCOLA,(_zb+.15+ZMUESCA)/2]); RTR=np.array([max(RX[_jz]*.9,.06),max(GC*.75,RY[_jz]*.8),((_zb+.15)-ZMUESCA)/2+.04])
Dcol=smin(Dcol,_ell(np.stack([X,Y,Z],-1),CTR,RTR),.06)
print('tronquito de la cola: z %.3f a %.3f'%(ZMUESCA,_zb+.15))
print('aletas: arriba grosor %.3f, lados grosor %.3f, cola a la altura %.3f'%(GA,GL,YCOLA),flush=True)
D=smin(Dcue,Dale,.05); D=smin(D,Dlad,.12); D=smin(D,Dcol,.08)   # (uniones suavecitas, sin escalón: Roger, 18 dic)
D=ndi.gaussian_filter(D,1.1); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcue,Dale,Dlad,Dcol]   # 0 cuerpo, 1 aleta de arriba, 2 aletitas, 3 cola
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
# ---------- ojitos saltones: de lado dónde están, mirando hacia afuera y un poquito al frente ----------
_e=mayor(Ls==4); _a,_b,_c,_d=ext(_e); EZ=zS((_c+_d)/2); EY=yS((_a+_b)/2); er=(_d-_c)/2*ss*1.15
Pe=proj(rayo([1.,EY,EZ],[-1,0,0])[None],6)[0]; ne=nrm(Pe[None])[0]; ne=ne*[1,.6,.6]+[0,0,.25]; ne/=np.linalg.norm(ne)
ne=nrm(Pe[None])[0]; Pe=Pe+ne*er*.14   # el ojito pegadito encima de la piel y mirando derecho hacia afuera de ella, como en los demás animalitos (Roger, 18 dic: quedaban hundidos y luego despegados)
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores: la pancita (de lado y desde abajo juntas), desde abajo de los ojos hacia atrás ----------
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
_ps=ndi.binary_fill_holes(ndi.binary_closing((Ls==6)|((Ls==9)&ndi.binary_dilation(Ls==6,iterations=40)),iterations=5))   # (detrás de la aletita también es pancita)
_dPs=distancia(_ps,ss,4); _dPb=distancia(ndi.binary_closing(Lb==6,iterations=4),sb,4)
def lado(G,P): return ndi.map_coordinates(G,[(rs0+rs1)/2-P[:,1]/ss,(cs0+cs1)/2+P[:,2]/ss],order=1,mode='nearest')
def abajo(G,P): return ndi.map_coordinates(G,[rb0+(LARGO/2-P[:,2])/sb,cxb+np.abs(P[:,0])/sb],order=1,mode='nearest')
ZCOLA=float(zs_[vale].min())+.32; ZCORTE=EZ-.35   # (la pancita empieza atrás y abajo de los ojos: de frente la orilla recta debajo de los ojos parecía boca)
def fPanza(P):
  n=nrm(P); q=queParte(P); f=np.full(len(P),-1.)
  f=np.where(np.abs(n[:,0])>.35,np.maximum(f,lado(_dPs,P)),f)
  f=np.where(n[:,1]<-.3,np.maximum(f,abajo(_dPb,P)),f)
  f=np.minimum(f,(ZCORTE-P[:,2])*.6+(EY-.3-P[:,1])*.4)   # empieza debajo de los ojos, con orilla inclinadita (nada en el frente de la cabeza)
  f=np.minimum(f,(P[:,2]-ZCOLA)*.8-np.abs(P[:,0])*.5)   # y termina antes de la cola (si no, de atrás se veía una rayita curva como sonrisa debajo de la cola)
  return np.where(q==0,f,-1.)
def fAleta(P): return np.where(queParte(P)==2,.05,-1.)   # las aletas de los lados (el juego las hace aletear)
def fAletaAb(P): n=nrm(P); q=queParte(P); cerca=(q!=2)&(_mc(Dlad,P)<.05)&(n[:,1]<-.2); return np.where((q==2)|cerca,.2-n[:,1],-1.)   # y por abajo clarito, como en la foto (con la orillita: si no, en la raíz quedaba una rayita azul)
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
P,NF,RB=colorear(V,F,[fPanza,fAleta,fAletaAb],[('fPanza',1),('fAleta',2),('fAletaAb',3)],4,TRI/2,{0:1,1:1.2,2:1.4,3:1.4},proj)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
C0=np.array([0,float(eje_y(0.)),float((P[:,2].max()+P[:,2].min())/2)])   # el centro: a media altura del cuerpo y a medio largo (como el de antes)
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=4),'centro',C0.round(3))
# costura por el lomo: de la cabeza a la cola, pasando junto a la aleta de arriba
pts=np.array([rayo([0,1.5,z],[0,-1,0]) for z in np.arange(LARGO/2-.15,-LARGO/2+.45,-.03)]); pts=pts[queParte(pts)==0]
TM=trimesh.Trimesh(P,NF,process=False)
cp_,_,tid=TM.nearest.on_surface(pts); seams=[((cp_+TM.face_normals[tid]*.004)-C0)[:,[2,1]].round(3).tolist()]
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]; CUERPO['costura']=seams
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'ballena #28: una sola pieza (la ondita de la cola y el aleteo los hace el juego; las aletas son los colores 2 y 3)','largo':LARGO,'cola_y':round(YCOLA-C0[1],3)},open('out/huesos.json','w'))
