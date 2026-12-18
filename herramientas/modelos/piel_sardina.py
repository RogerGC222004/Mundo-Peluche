# La piel nueva de la sardina del mar abierto (#31), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026). Sale de piel_volador.py.
# Antes usaba la misma figura del pececito de los bancos del arrecife: ahora tiene la suya (el pececito sigue igual hasta el #39).
# Muy ligerita (hay cientos a la vez): el cuerpo sale rebanada por rebanada a lo largo (de lado el alto y de arriba el ancho), la aletita de arriba,
# la de atrás y la cola de tijerita de pie con la forma de lado, las 2 aletitas de los lados planitas con la forma de arriba y las 2 de la panza
# inclinadas hacia abajo (como de frente) con la forma de abajo. Colores: lomo azul, costados plateados, pancita crema que empieza atrás de los ojitos
# (de frente no parece sonrisa), y 6 puntitos de botón de fieltro de cada lado. Sin boca. Igual de los dos lados. Los ojitos van aparte (los del mar).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_sardina.py 300 1200 40 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 300; MID=int(sys.argv[2]) if len(sys.argv)>2 else 1200; FIN=int(sys.argv[3]) if len(sys.argv)>3 else 40
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LARGO=1.3   # de la nariz a la punta de la cola (como el pececito que usaba antes)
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
CUE=[7,13,6,11,4]
rs0,rs1,cs0,cs1=ext(Ls>0); ss=LARGO/(cs1-cs0)
rt0,rt1,_,_=ext(Lt>0); st=LARGO/(rt1-rt0); rb0,rb1,_,_=ext(Lb>0); sb=LARGO/(rb1-rb0)
_a,_b,_,_=ext(np.isin(Ls,CUE+[8])); _c,_d,_,_=ext(np.isin(Lf,CUE)); fx=ss*(_b-_a)/(_d-_c)   # de frente: el cuerpo mide lo mismo de alto que de lado
RF=(_c+_d)/2; RS=(_a+_b)/2
_,_,a,b=ext(np.isin(Lf,[7])); cxf=(a+b)/2; _,_,a,b=ext(np.isin(Lt,[7])); cxt=(a+b)/2; _,_,a,b=ext(np.isin(Lb,[6])); cxb=(a+b)/2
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
TR=CUE+[8]   # (de lado la aletita del costado queda encima del cuerpo)
yt=np.full(Ls.shape[1],np.nan); yb=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(np.isin(Ls[:,c],TR))[0]
  if len(t):
    yt[c]=yS(t.min()); yb[c]=yS(t.max())
    if t.max()+3<Ls.shape[0] and (Ls[t.max()+1:t.max()+4,c]==9).any(): yb[c]=np.nan   # la aletita tapa la pancita: ahí se rellena
_ok=np.isfinite(yt); _okb=_ok&np.isfinite(yb); _cc=np.arange(Ls.shape[1]); yb[_ok]=np.interp(_cc[_ok],_cc[_okb],yb[_okb])
czs=zS(np.arange(Ls.shape[1])); yt[_ok]=suave(yt[_ok],3); yb[_ok]=suave(yb[_ok],3)
wt=np.full(Lt.shape[0],np.nan)
for r in range(Lt.shape[0]):
  m=np.isin(Lt[r],[7,13,11]); c=int(round(cxt))
  if not m[c]: continue
  a=c
  while a>0 and m[a-1]: a-=1
  wt[r]=(cxt-a)*st
  if (Lt[max(0,r-3):r+4]==4).any() or (Lt[r]==8).any(): wt[r]=np.nan   # junto a los ojitos y las aletitas se rellena con lo de arriba y abajo (sin cinturitas)
_okt=np.isfinite(wt); zt_=zT(np.arange(Lt.shape[0]))
WT=np.interp(zs_,zt_[_okt][::-1],suave(wt[_okt],3)[::-1],left=0,right=0)
_g=ndi.gaussian_filter1d(WT,10); WT=np.where(WT>0,np.maximum(WT,_g),WT)
YT=np.interp(zs_,czs[_ok],yt[_ok],left=np.nan,right=np.nan); YB=np.interp(zs_,czs[_ok],yb[_ok],left=np.nan,right=np.nan)
fu=~np.isfinite(YT); YT[fu]=0; YB[fu]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WT,1e-4); vale=~fu&(WT>.005)&(RY>.005)
Dcue=con_signo(((np.abs(X)/RX[None,None,:])**2+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2<=1)&vale[None,None,:])
print('cuerpo: largo %.3f, alto %.3f, ancho %.3f'%(np.ptp(zs_[vale]),np.nanmax(YT-YB),WT.max()*2),flush=True)
def eje_y(z): return np.interp(z,zs_[vale],YC[vale])
def inclinadas(M,a_x,a_z,grosor,y0,x0,pend,k=1.):   # (k: cuánto más larga es de verdad que como se ve desde arriba o abajo)   # bolitas por el centro de una forma vista de arriba o abajo, en una tablita que baja con la pendiente de frente
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.2
  U=a_x(xs[k_]); V=a_z(ys[k_]); R=dist[ys[k_],xs[k_]]*st*1.05
  n=np.array([pend,1.,0.]); n/=np.linalg.norm(n)   # (de qué lado es plana: perpendicular a la tablita)
  D=np.full(X.shape,.1,np.float32)
  for u,v,r in zip(U,V,R):
    w=max(0.,u-x0)*k; c=np.array([min(u,x0)+w,y0-w*pend,v]); f=min(1.,grosor/2/max(r,1e-3)); m=r+.03
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]
    dn=dx*n[0]+dy*n[1]; q2=dx*dx+dy*dy+dz*dz-dn*dn
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],(np.sqrt(np.maximum(q2,0)+(dn/f)**2)-r)*f)
  return D
def de_lado(M,grosor):   # bolitas por el centro de una forma de lado, aplanadas de lado a lado (en x=0)
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.2
  D=np.full(X.shape,.1,np.float32)
  for yy,zz,r in zip(yS(ys[k_]),zS(xs[k_]),dist[ys[k_],xs[k_]]*ss*1.05):
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03; c=np.array([0.,yy,zz])
    i0,i1=np.searchsorted(xs_,[-m,m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=(np.sqrt((X[i0:i1,j0:j1,k0:k1]/f)**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r)*f
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
def pendiente(M):   # de frente: cuánto baja la aletita por cada cm hacia afuera (su dirección más larga; da igual el lado, es espejo)
  ys,xs=np.where(M); q=np.stack([xF(xs),yF(ys)],1); q-=q.mean(0); w,v=np.linalg.eigh(q.T@q); d=v[:,1]
  if d[0]<0: d=-d
  return float(-d[1]/max(abs(d[0]),1e-3))
def punta(M):   # de frente: la puntita de la aletita (lo más lejos del centro del pez)
  ys,xs=np.where(M); q=np.stack([xF(xs),yF(ys)],1); i=np.argmax(np.hypot(q[:,0],q[:,1]-yF(RF))); return q[i]
# aletita de arriba y la de atrás (de abajo, cerca de la cola): la forma de lado, delgaditas
_mdor=mayor(Ls==2); _r,_c=np.where(_mdor); _mdor[_r.max():_r.max()+int(.04/ss),_c.min():_c.max()+1]|=True   # (con la raíz metida al lomo)
Ddor=de_lado(_mdor&((Ls==2)|np.isin(Ls,CUE)),.035)
_l,_n=ndi.label(Ls==9); _cm=[ndi.center_of_mass(Ls==9,_l,i)[1] for i in range(1,_n+1)]; _sz=ndi.sum(Ls==9,_l,range(1,_n+1))
_ids=[i+1 for i in np.argsort(-_sz)[:2]]; _ia=min(_ids,key=lambda i:_cm[i-1]); _ip=max(_ids,key=lambda i:_cm[i-1])
_man=_l==_ia; _r,_c=np.where(_man); _man[_r.min()-int(.04/ss):_r.min()+1,_c.min():_c.max()+1]=True; _man&=(_l==_ia)|np.isin(Ls,CUE)
Dana=de_lado(_man,.03)
# la cola de tijerita: de pie, la forma de lado (un poquito adentro del final del cuerpo para que quede unida)
GC=.035; _mcola=Ls==10; _r,_c=np.where(_mcola); _mcola[_r[_c>=_c.max()-6].min():_r[_c>=_c.max()-6].max()+1,_c.max():_c.max()+int(.05/ss)]=True
Dcol=de_lado(_mcola,GC)
def _ell(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return (k0*(k0-1)/np.maximum(k1,1e-9)).astype(np.float32)
_jz=np.where(vale)[0].min()+2; _zb=float(zs_[_jz])
Dcol=smin(Dcol,_ell(np.stack([X,Y,Z],-1),np.array([0,YC[_jz],_zb-.02]),np.array([RX[_jz]*1.05,RY[_jz]*1.05,.07])),.04)
# las aletitas de los lados: la forma de arriba, a la altura y con la caída de frente, con la raíz metida al costado
_mf=mayor((Lf==8)&(np.arange(Lf.shape[1])>cxf)[None,:]); PL=pendiente(_mf)
_mt=mayor((Lt==8)&(np.arange(Lt.shape[1])>cxt)[None,:]); _za,_zb2=zT(ext(_mt)[1]),zT(ext(_mt)[0]); _j=np.argmin(np.abs(zs_-(_za+_zb2)/2))
_ys,_xs=np.where(_mf); _in=_xs<=np.percentile(_xs,10); YPE=float(yF(np.mean(_ys[_in])))   # la altura de la raíz de frente
YPE=float(np.clip(YPE,YC[_j]-RY[_j]*.7,YC[_j]+RY[_j]*.3)); _xr=RX[_j]*np.sqrt(max(0.,1-((YPE-YC[_j])/RY[_j])**2)); _dx=xT(ext(_mt)[2])-_xr*.95   # (casi en la orilla del cuerpo: de arriba la aletita se ve completa)
Dlad=inclinadas(_mt,lambda c:xT(c)-_dx,zT,.04,YPE,_xr,PL)
# las aletitas de la panza: la forma desde abajo, inclinadas hacia abajo como se ven de frente
_mfp=mayor((Lf==9)&(np.arange(Lf.shape[1])>cxf)[None,:]); PP=pendiente(_mfp)
_mb=mayor((Lb==9)&(np.arange(Lb.shape[1])>cxb)[None,:]); _zp=(zB(ext(_mb)[0])+zB(ext(_mb)[1]))/2; _jp=np.argmin(np.abs(zs_-_zp))
YPV=float(YC[_jp]-RY[_jp]*.9); _xp=RX[_jp]*np.sqrt(max(0.,1-((YPV-YC[_jp])/RY[_jp])**2)); _dxp=xB(ext(_mb)[2])-_xp*.5
_pt=punta(_mfp); PP=float((YPV-_pt[1])/max(.02,_pt[0]-_xp))   # de frente: de la raíz a la puntita
KP=max(1.,(_pt[0]-_xp)/max(1e-3,xB(ext(_mb)[3])-_dxp-_xp))   # desde abajo se ven cortitas (van inclinadas): se alargan hasta la puntita de frente
Dpan=inclinadas(_mb,lambda c:xB(c)-_dxp,zB,.035,YPV,_xp,PP,KP)
print('aletitas: lados a %.3f caída %.2f, panza a %.3f caída %.2f largo x%.2f, puntita de frente %s raíz x %.3f'%(YPE,PL,YPV,PP,KP,_pt.round(3),_xp),flush=True)
D=smin(Dcue,Ddor,.03); D=smin(D,Dcol,.05)   # (uniones suavecitas; las aletitas de los lados, de la panza y la de atrás van aparte, metidas en el cuerpo: así no se pierden al hacerla ligerita)
Dlad=ndi.gaussian_filter(Dlad,1.); Dpan=ndi.gaussian_filter(Dpan,1.); Dana=ndi.gaussian_filter(Dana,1.)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcue,Ddor,Dcol]   # 0 cuerpo, 1 aletita de arriba, 2 cola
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
# ---------- colores: lomo azul (de lado y desde arriba), pancita crema (de lado y desde abajo) desde atrás de los ojitos; lo demás plateado ----------
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
_cerca=ndi.binary_dilation(Ls==6,iterations=25)
_ps=ndi.binary_fill_holes(ndi.binary_closing((Ls==6)|((np.isin(Ls,[8,9]))&_cerca),iterations=5))   # (detrás de las aletitas también es pancita)
_dPs=distancia(_ps,ss,4); _dPb=distancia(ndi.binary_closing(Lb==6,iterations=4),sb,4)
_as=ndi.binary_fill_holes(ndi.binary_closing((Ls==7)|((Ls==11)&ndi.binary_dilation(Ls==7,iterations=12)),iterations=5))
_dAs=distancia(_as,ss,4); _dAt=distancia(ndi.binary_closing(Lt==7,iterations=4),st,4)
def lado(G,P): return ndi.map_coordinates(G,[(rs0+rs1)/2-P[:,1]/ss,(cs0+cs1)/2+P[:,2]/ss],order=1,mode='nearest')
def abajo(G,P): return ndi.map_coordinates(G,[rb0+(LARGO/2-P[:,2])/sb,cxb+np.abs(P[:,0])/sb],order=1,mode='nearest')
def arriba(G,P): return ndi.map_coordinates(G,[rt0+(LARGO/2-P[:,2])/st,cxt+np.abs(P[:,0])/st],order=1,mode='nearest')
ZCOLA=float(zs_[vale].min())+.08; ZCORTE=EZ-.1
def fPanza(P):
  n=nrm(P); q=queParte(P); f=np.full(len(P),-1.)
  f=np.where(np.abs(n[:,0])>.35,np.maximum(f,lado(_dPs,P)),f)
  f=np.where(n[:,1]<-.3,np.maximum(f,abajo(_dPb,P)),f)
  f=np.minimum(f,(ZCORTE-P[:,2])*.6+(EY-.04-P[:,1])*.4)   # empieza atrás de los ojitos (de frente la carita queda plateada: nada de sonrisa)
  f=np.minimum(f,(P[:,2]-ZCOLA)*.8-np.abs(P[:,0])*.5)   # y termina antes de la cola en piquito
  return np.where(q==0,f,-1.)
def fAzul(P):
  n=nrm(P); q=queParte(P); f=np.full(len(P),-1.)
  f=np.where(np.abs(n[:,0])>.3,np.maximum(f,lado(_dAs,P)),f)
  f=np.where(n[:,1]>.3,np.maximum(f,arriba(_dAt,P)),f)
  return np.where(q==0,f,np.where(np.isin(q,[1,2]),.05,-1.))   # la aletita de arriba y la cola, azules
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
  V,F=afinar(V,F,CAMPOS,prj,0); VAL={}   # (sin afinar: la sardina va muy ligerita)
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
NA=[]   # (de dónde a dónde van los puntos de cada aletita aparte, para sacar bien su luz)
P,NF,RB=colorear(V,F,[fAzul,fPanza],[('fAzul',1),('fPanza',2)],3,TRI/2,{0:1,1:1,2:1},proj)   # 0 plateado, 1 azul, 2 crema (3 aletitas plateadas y 4 crema van aparte)
for G_,ro in ((Dlad,3),(Dpan,4)):   # las aletitas de un lado (el otro sale en espejo), cada una con poquitos triangulitos: 3 plateada, 4 crema
  fs=lambda Q,G_=G_:_mc(G_,Q); Va,Fa=malla(G_,lo,h,FIN,fs); P=np.vstack([P,Va]); NF=np.vstack([NF,Fa+len(P)-len(Va)]); RB=np.concatenate([RB,np.full(len(Va),ro,np.uint8)]); NA.append((len(P)-len(Va),len(P),fs,False))
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]]); n0=len(P)-len(m2)
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
# los 6 puntitos de cada lado: botoncitos de fieltro planitos (6 triangulitos cada uno), donde están de lado, pegaditos a la piel
_l,_n=ndi.label(Ls==11); BOT=[]
for i in range(1,_n+1):
  m=_l==i
  if m.sum()<60: continue
  r_,c_=ndi.center_of_mass(m); rr=np.sqrt(m.sum()/np.pi)*ss
  Pb=proj(rayo([1.,yS(r_),zS(c_)],[-1,0,0])[None],6)[0]; nb=nrm(Pb[None])[0]; BOT.append((Pb,nb,rr))
SEG=6
for Pb,nb,rr in BOT:
  for sx in (1,-1):
    c=Pb*[sx,1,1]; n=nb*[sx,1,1]; t1=np.cross(n,[0,0,1.]); t1/=np.linalg.norm(t1); t2=np.cross(n,t1)
    ring=[c+n*.004+(np.cos(a)*t1+np.sin(a)*t2)*rr for a in np.arange(SEG)*2*np.pi/SEG]
    ring=[proj(q[None],3)[0]+n*.004 for q in ring]
    k0=len(P); P=np.vstack([P,[c+n*(.004+rr*.25)],ring]); RB=np.concatenate([RB,np.full(SEG+1,5,np.uint8)])
    ff=np.array([[k0,k0+1+j,k0+1+(j+1)%SEG] for j in range(SEG)])
    if np.dot(np.cross(P[ff[0,1]]-P[ff[0,0]],P[ff[0,2]]-P[ff[0,0]]),n)<0: ff=ff[:,::-1]
    NF=np.vstack([NF,ff])
print('botoncitos',len(BOT),'de cada lado')
_fa=lambda Q:_mc(Dana,Q); Va,Fa=malla(Dana,lo,h,FIN,_fa); NA.append((len(P),len(P)+len(Va),_fa,True)); P=np.vstack([P,Va]); NF=np.vstack([NF,Fa+len(P)-len(Va)]); RB=np.concatenate([RB,np.full(len(Va),3,np.uint8)])   # la aletita de atrás (de pie en medio: completa, sin espejo)
NF=limpiar(P,NF); N=nrm(P)
for a_,b_,fs,sola in NA:   # las aletitas aparte: su luz sale de su propia forma (en los dos lados)
  if sola: N[a_:b_]=nrm(P[a_:b_],f=fs); continue
  for ii in (np.arange(a_,b_),nuevo[np.arange(a_,b_)]):
    ii=ii[ii>=0]; Q=P[ii]*[1 if ii.min()<n0 else -1,1,1]; Nq=nrm(Q,f=fs); N[ii]=Nq*[1 if ii.min()<n0 else -1,1,1]
C0=np.array([0,float(eje_y(0.)),float((P[:,2].max()+P[:,2].min())/2)+.06])   # el centro: a media altura del cuerpo y a medio largo (como el de antes)
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=2),'centro',C0.round(3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]; CUERPO['botones']=len(BOT)
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'sardina #31: una sola pieza; la cola se mueve de lado a lado con el juego (el peso es -z)','largo':LARGO,'aletitas_lados_y':round(YPE-C0[1],3),'aletitas_panza_y':round(YPV-C0[1],3)},open('out/huesos.json','w'))
