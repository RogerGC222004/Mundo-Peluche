# La piel nueva del pez payaso (#38), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026). Sale de piel_sardina.py.
# Cuerpo gordito por rebanadas a lo largo (de lado el alto, de arriba el ancho) con la nariz lisita (en la hoja traía un piquito como labios),
# 2 aletas de arriba, la aleta de atrás y la cola de abanico (de pie, con la forma de lado), las 2 aletas de los lados (la forma de lado,
# abiertas hacia afuera como se ven de arriba) y las 2 de la panza (la forma de abajo, inclinadas como de frente).
# Colores propios (el juego no lo pinta): naranja, 3 rayas blancas dibujadas a propósito (sus orillas de lado, con su curvita, y lo que se curvan
# de arriba y de abajo) con su orillita negra parejita, y la orillita negra de afuera de todas las aletas. Sin boca. Los ojitos van aparte (los del mar).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_payaso.py 1600 5000 1 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 2000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 6000; AF=int(sys.argv[3]) if len(sys.argv)>3 else 0   # (AF: afinar las orillas de color, 0 = no: así queda ligerito)
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LARGO=1.2   # de la nariz a la punta de la cola (como el de antes)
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
CUE=[7,3,11,4]
rs0,rs1,cs0,cs1=ext(Ls>0); ss=LARGO/(cs1-cs0)
rt0,rt1,_,_=ext(Lt>0); st=LARGO/(rt1-rt0); rb0,rb1,_,_=ext(Lb>0); sb=LARGO/(rb1-rb0)
_a,_b,_,_=ext(np.isin(Ls,CUE+[8])); _c,_d,_,_=ext(np.isin(Lf,CUE)); fx=ss*(_b-_a)/(_d-_c); RF=(_c+_d)/2; RS=(_a+_b)/2
_,_,a,b=ext(np.isin(Lf,CUE)); cxf=(a+b)/2; _,_,a,b=ext(np.isin(Lt,[7,3,11])); cxt=(a+b)/2; _,_,a,b=ext(np.isin(Lb,[7,3,11])); cxb=(a+b)/2
def zS(c): return (c-(cs0+cs1)/2)*ss
def yS(r): return ((rs0+rs1)/2-r)*ss
def zT(r): return LARGO/2-(r-rt0)*st
def zB(r): return LARGO/2-(r-rb0)*sb
def xT(c): return (c-cxt)*st
def xB(c): return (c-cxb)*sb
def yF(r): return (RF-r)*fx+yS(RS)
def xF(c): return (c-cxf)*fx
print('escalas lado %.5f frente %.5f arriba %.5f abajo %.5f'%(ss,fx,st,sb))
h=.005; XM=max(xT(ext(Lt>0)[3]),xF(ext(Lf>0)[3]))+.05
xs_=np.arange(-XM,XM+h/2,h); ys_=np.arange(min(yS(rs1),yF(ext(Lf>0)[1]))-.05,max(yS(rs0),yF(ext(Lf>0)[0]))+.05,h); zs_=np.arange(-LARGO/2-.05,LARGO/2+.05,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
# ---------- cuerpo: de lado arriba/abajo en cada z, de arriba el ancho ----------
TR=CUE+[8]
yt=np.full(Ls.shape[1],np.nan); yb=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(np.isin(Ls[:,c],TR))[0]
  if len(t):
    yt[c]=yS(t.min()); yb[c]=yS(t.max())
    if t.max()+3<Ls.shape[0] and (Ls[t.max()+1:t.max()+4,c]==9).any(): yb[c]=np.nan
    if t.min()>3 and (Ls[t.min()-4:t.min(),c]==2).any(): yt[c]=np.nan   # (donde está la aleta de arriba se rellena)
_cc=np.arange(Ls.shape[1]); _ok=np.isfinite(yt)|np.isfinite(yb)
for A_ in (yt,yb):
  _k=np.isfinite(A_); A_[_ok&~_k]=np.interp(_cc[_ok&~_k],_cc[_k],A_[_k])
czs=zS(np.arange(Ls.shape[1])); yt[_ok]=suave(yt[_ok],5); yb[_ok]=suave(yb[_ok],5)   # (suavecito: la nariz queda lisita)
wt=np.full(Lt.shape[0],np.nan)
for r in range(Lt.shape[0]):
  m=np.isin(Lt[r],[7,3,11,2]); c=int(round(cxt))
  if not m[c]: continue
  a=c
  while a>0 and m[a-1]: a-=1
  wt[r]=(cxt-a)*st
  if (Lt[max(0,r-3):r+4]==4).any() or (Lt[r]==8).any(): wt[r]=np.nan
_okt=np.isfinite(wt); zt_=zT(np.arange(Lt.shape[0]))
WT=np.interp(zs_,zt_[_okt][::-1],suave(wt[_okt],3)[::-1],left=0,right=0)
_g=ndi.gaussian_filter1d(WT,10); WT=np.where(WT>0,np.maximum(WT,_g),WT)
YT=np.interp(zs_,czs[_ok],yt[_ok],left=np.nan,right=np.nan); YB=np.interp(zs_,czs[_ok],yb[_ok],left=np.nan,right=np.nan)
fu=~np.isfinite(YT)|(WT<=.005); YT[fu]=0; YB[fu]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WT,1e-4); vale=~fu&(RY>.005)
Dcue=con_signo(((np.abs(X)/RX[None,None,:])**2+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2<=1)&vale[None,None,:])
print('cuerpo: largo %.3f, alto %.3f, ancho %.3f'%(np.ptp(zs_[vale]),np.nanmax(YT-YB),WT.max()*2),flush=True)
def de_lado(M,grosor,x0=0.,ang=0.,zr=0.):   # bolitas por el centro de una forma de lado, aplanadas (x0, ang: abierta hacia afuera desde zr)
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
  D=np.full(X.shape,.1,np.float32); n=np.array([np.cos(ang),0,np.sin(ang)])
  for yy,zz,r in zip(yS(ys[k_]),zS(xs[k_]),dist[ys[k_],xs[k_]]*ss*1.05):
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03; c=np.array([x0+max(0.,zr-zz)*np.tan(ang),yy,zz])
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]; dn=dx*n[0]+dz*n[2]
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],(np.sqrt(np.maximum(dx*dx+dy*dy+dz*dz-dn*dn,0)+(dn/f)**2)-r)*f)
  return D
def metida(M,px): return M|(ndi.binary_dilation(M,iterations=px)&np.isin(Ls,CUE))
_l2,_n2=ndi.label(Ls==2); Ddor=np.full(X.shape,.1,np.float32)
for i in range(1,_n2+1):
  if (_l2==i).sum()>400: Ddor=np.minimum(Ddor,de_lado(metida(_l2==i,10),.05))   # las 2 aletas de arriba
_l9,_n9=ndi.label(Ls==9); _c9=[ndi.center_of_mass(Ls==9,_l9,i)[1] for i in range(1,_n9+1)]; _s9=ndi.sum(Ls==9,_l9,range(1,_n9+1))
_ids=[i+1 for i in np.argsort(-_s9)[:2]]; _ian=min(_ids,key=lambda i:_c9[i-1])
Dana=de_lado(metida(_l9==_ian,10),.05)   # la de atrás de abajo
_c=np.where((Lt==10).any(0))[0]; Dcol=de_lado(metida(Ls==10,10),min(.07,(_c.max()-_c.min())*st*.8))   # la cola de abanico
# las aletas de los lados: la forma de lado, abiertas hacia afuera (de arriba se ven salir) desde su raíz en el costado
_m8=mayor(Ls==8); _r8,_c8=np.where(_m8); ZR8=zS(_c8.max()); YR8=yS(_r8.mean()); _j=np.argmin(np.abs(zs_-ZR8))
_xr=RX[_j]*np.sqrt(max(0.,1-((YR8-YC[_j])/RY[_j])**2))*.85
_ty,_tx=np.where((Lt==8)&(np.arange(Lt.shape[1])>cxt)[None,:]); ANG=float(np.arctan2(xT(_tx.max())-_xr,max(.05,ZR8-zT(_ty.max()))))
Dlad=de_lado(_m8,.045,_xr,ANG,ZR8)
print('aletas de los lados: abiertas %.0f grados'%np.degrees(ANG))
# las de la panza: la forma desde abajo, inclinadas hacia abajo como se ven de frente
_mb=mayor((Lb==9)&(np.arange(Lb.shape[1])>cxb)[None,:]&(np.arange(Lb.shape[0])<np.mean(np.where(Lb==9)[0]))[:,None])
_mfp=mayor((Lf==9)&(np.arange(Lf.shape[1])>cxf)[None,:]); _ys,_xs=np.where(_mfp); _q=np.stack([xF(_xs),yF(_ys)],1); _pt=_q[np.argmax(np.hypot(_q[:,0],_q[:,1]-yF(RF)))]
_zp=(zB(ext(_mb)[0])+zB(ext(_mb)[1]))/2; _jp=np.argmin(np.abs(zs_-_zp)); YPV=float(YC[_jp]-RY[_jp]*.85); _xp=RX[_jp]*np.sqrt(max(0.,1-((YPV-YC[_jp])/RY[_jp])**2))
PP=float((YPV-_pt[1])/max(.02,_pt[0]-_xp)); _dxp=xB(ext(_mb)[2])-_xp*.5
def inclinadas(M,a_x,a_z,grosor,y0,x0,pend):
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
  n=np.array([pend,1.,0.]); n/=np.linalg.norm(n); D=np.full(X.shape,.1,np.float32)
  for u,v,r in zip(a_x(xs[k_]),a_z(ys[k_]),dist[ys[k_],xs[k_]]*sb*1.05):
    w=max(0.,u-x0); c=np.array([min(u,x0)+w,y0-w*pend,v]); f=min(1.,grosor/2/max(r,1e-3)); m=r+.03
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]; dn=dx*n[0]+dy*n[1]
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],(np.sqrt(np.maximum(dx*dx+dy*dy+dz*dz-dn*dn,0)+(dn/f)**2)-r)*f)
  return D
Dpan=inclinadas(_mb,lambda c:xB(c)-_dxp,zB,.045,YPV,_xp,PP)
D=Dcue
for G_ in [Ddor,Dana,Dcol,Dlad,Dpan]: D=smin(D,G_,.035)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcue,np.minimum(np.minimum(Ddor,Dana),Dcol),Dlad,Dpan]   # 0 cuerpo, 1 aletas de pie, 2 de los lados, 3 de la panza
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
# ---------- ojitos saltones: de lado dónde están, encima de la piel ----------
_e=mayor(Ls==4); _a,_b,_c,_d=ext(_e); EZ=zS((_c+_d)/2); EY=yS((_a+_b)/2); er=(_d-_c)/2*ss*1.1
Pe=proj(rayo([1.,EY,EZ],[-1,0,0])[None],6)[0]; ne=nrm(Pe[None])[0]; Pe=Pe+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- las 3 rayas: de lado sus orillas (con su curvita) en cada alto, y de arriba/abajo lo que se curvan a lo ancho ----------
LIN=.022   # la orillita negra (más delgadita se cortaba en pedacitos al hacerlo ligerito)
def orillas(L,bandas_c):   # en cada fila de lado: dónde empieza y termina lo blanco de cada raya (si no la tapa la aleta o el ojito)
  res=[[] for _ in bandas_c]
  for r in range(L.shape[0]):
    row=L[r]; w=np.where(row==3)[0]
    if not len(w): continue
    for run in np.split(w,np.where(np.diff(w)>1)[0]+1):
      if len(run)<3: continue
      k=int(np.argmin([abs(run.mean()-b) for b in bandas_c]))
      if abs(run.mean()-bandas_c[k])>60: continue
      lft,rgt=run.min(),run.max()
      if (row[max(0,lft-4):lft]==8).any() or (row[rgt+1:rgt+5]==8).any() or (row[max(0,lft-4):rgt+5]==4).any(): continue
      res[k].append((r,lft,rgt))
  return [np.array(x) for x in res]
_lw,_nw=ndi.label(Ls==3); _cw=sorted([(ndi.sum(Ls==3,_lw,i),ndi.center_of_mass(Ls==3,_lw,i)[1]) for i in range(1,_nw+1)],reverse=True)[:3]; BC=sorted([c for _,c in _cw])
FIT=[]
for o in orillas(Ls,BC):
  y=yS(o[:,0]); FIT.append((np.polyfit(y,zS(o[:,1]),4),np.polyfit(y,zS(o[:,2]),4),y.min(),y.max()))
def bandas_top(L,zf_,xf_):   # de arriba (o abajo): cuánto se adelanta cada orilla a lo ancho, de la cola hacia la nariz (como BC)
  lw,nw=ndi.label(L==3); cs=sorted([(ndi.sum(L==3,lw,i),i) for i in range(1,nw+1)],reverse=True)[:3]; out=[]
  for _,i in sorted(cs,key=lambda q:-ndi.center_of_mass(L==3,lw,q[1])[0]):
    m=lw==i; xx=[];b_=[];f_=[]
    for c in np.where(m.any(0))[0]:
      r=np.where(m[:,c])[0]; xx.append(abs(xf_(c))); b_.append(zf_(r.max())); f_.append(zf_(r.min()))
    xx=np.array(xx); o=np.argsort(xx); xx=xx[o]; b_=np.array(b_)[o]; f_=np.array(f_)[o]
    out.append((xx,ndi.gaussian_filter1d(b_-b_[0],2),ndi.gaussian_filter1d(f_-f_[0],2)))
  return out
BT=bandas_top(Lt,zT,xT); BB=bandas_top(Lb,zB,xB)
def zona(P):   # + adentro de lo blanco de alguna raya, - afuera (en metros)
  x=np.abs(P[:,0]); y=P[:,1]; z=P[:,2]; best=np.full(len(P),-1.)
  jj=np.clip(np.searchsorted(zs_,z),0,len(zs_)-1); u=np.clip(x/np.maximum(RX[jj],1e-3),0,1); arriba=y>YC[jj]
  for k,(pb,pf,y0,y1) in enumerate(FIT):
    yy=np.clip(y,y0,y1); T=BT[k]; Bt=BB[k]; w=1-u**2
    zb=np.polyval(pb,yy)+np.where(arriba,np.interp(x,T[0],T[1]),np.interp(x,Bt[0],Bt[1]))*w
    zf=np.polyval(pf,yy)+np.where(arriba,np.interp(x,T[0],T[2]),np.interp(x,Bt[0],Bt[2]))*w
    best=np.maximum(best,np.minimum(z-zb,zf-z))
  return best
def fBlanco(P): return np.where(queParte(P)==0,zona(P),-1.)
def fLinea(P): d=zona(P); return np.where(queParte(P)==0,LIN/2-np.abs(d+LIN/2),-1.)
# la orillita negra de afuera de las aletas: cerca de la orilla de su forma (de lado, o desde abajo las de la panza) y lejos del cuerpo
def distancia(M,esc): return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
_dLs=distancia(np.isin(Ls,[2,9,10,8]),ss); _dLb=distancia(Lb==9,sb)
def lado(G,P): return ndi.map_coordinates(G,[(rs0+rs1)/2-P[:,1]/ss,(cs0+cs1)/2+P[:,2]/ss],order=1,mode='nearest')
def fOrilla(P):
  q=queParte(P); lejos=_mc(Dcue,P)>.035
  d=np.where(q==3,ndi.map_coordinates(_dLb,[rb0+(LARGO/2-P[:,2])/sb,cxb+np.abs(P[:,0])/sb],order=1,mode='nearest'),lado(_dLs,P))
  return np.where((q>0)&lejos,.024-d,-1.)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=8):   # (pocos: las rayitas negras son delgaditas y con mini=60 se borraban)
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
P,NF,RB=colorear(V,F,[fBlanco,fLinea,fOrilla],[('fBlanco',1),('fLinea',2),('fOrilla',2)],3,TRI/2,{0:1.3,1:1.1,2:1.6},proj)   # 0 naranja, 1 blanco, 2 negro
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]]); n0=len(P)-len(m2)
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
C0=np.array([0,float(np.interp(0.,zs_[vale],YC[vale])),float((P[:,2].max()+P[:,2].min())/2)])
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=3),'centro',C0.round(3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'pez payaso #38: una sola pieza; la cola se menea con el juego (el peso es -z)','largo':LARGO},open('out/huesos.json','w'))
