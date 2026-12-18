# La piel nueva de la ranita de las islas (#25), hecha con la hoja de 6 vistas (fondo magenta) y el mapa de partes de Roger (18 dic 2026).
# Sentadita y redondita, de una sola pieza (en el juego brinca completa). El cuerpo sale de lado (alto) y de arriba (ancho), rebanada por
# rebanada de atrás hacia adelante. Las bolitas de los ojos y los muslos doblados son óvalos suaves, las patitas de adelante salen de frente
# y de lado, y las manitas y las patas palmeadas (planitas en el piso, con sus 4 deditos) salen de la vista de abajo.
# Colores: verde, con la garganta y la pancita clarito (la orilla de arriba como arco suave, bien abajo de los ojos, para que no parezca boca)
# y 6 manchitas verde oscuro en el lomo (cada una donde la pone el mapa). Ojitos saltones en las bolitas. Sin boca. Igual de los dos lados.
# Uso (en la carpeta con seg/ de mapa_partes.py; el mapa se pasa antes con el fondo magenta cambiado a verde): python3 piel_rana.py 4400 16000
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 4400; MID=int(sys.argv[2]) if len(sys.argv)>2 else 16000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
ANCHO=.5   # de punta a punta de las patas de atrás, de frente (como la ranita de antes)
L={n:np.load(f'seg/C_{n}.npy').astype(int) for n in ['frente','perfil_der','arriba','abajo','atras']}
def sin_orillitas(M,quita=()):   # orillitas mezcladas entre dos colores: toman el color de junto
  m=np.isin(M,list(quita))
  if not m.any(): return M
  _,(i,j)=ndi.distance_transform_edt(m,return_indices=True); return M[i,j]
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
# las bolitas de los ojos (azul clarito) son solo las manchas que tienen su ojito: lo demás azul clarito son orillas de los pies
for n,Lv in L.items():
  e=ndi.binary_dilation(Lv==4,iterations=25); lab,k=ndi.label(Lv==13); bueno=np.zeros(k+1,bool); bueno[np.unique(lab[e&(lab>0)])]=True; bueno[0]=False
  malo=(Lv==13)&~bueno[lab]
  if malo.any(): _,(i,j)=ndi.distance_transform_edt(malo,return_indices=True); L[n]=Lv[i,j]
Lf,Ls,Lt,Lb=L['frente'],L['perfil_der'],L['arriba'],L['abajo']
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
# ---------- escalas ----------
_,_,c0,c1=ext(Lf>0); fx=ANCHO/(c1-c0); cxf=(c0+c1)/2; _,rf1,_,_=ext(Lf>0)
r0,rs1,_,_=ext(Ls>0); ss=fx*(rf1-ext(Lf>0)[0])/(rs1-r0)   # de lado: el mismo alto que de frente
_,_,a,b=ext(Lt>0); st=ANCHO/(b-a); cxt=(a+b)/2
_,_,a,b=ext(Lb>0); sb=ANCHO/(b-a); cxb=(a+b)/2
def yF(r): return (rf1-r)*fx
def yS(r): return (rs1-r)*ss
_,_,_,zc1=ext(np.isin(Ls,[1,6])); ZF=0.   # la puntita de la cabeza en z, luego se centra
def zS(c): return (c-zc1)*ss+ZF
_r0t,_,_,_=ext(Lt==1); _r0b,_,_,_=ext(np.isin(Lb,[1,6]))
def zT(r): return ZF-(r-_r0t)*st
def zB(r): return ZF-(r-_r0b)*sb
def xF(c): return (cxf-c)*fx
print('escalas frente %.5f lado %.5f arriba %.5f abajo %.5f'%(fx,ss,st,sb))
# ---------- rejilla ----------
h=.004; ZMIN=zS(0)-.03; xs_=np.arange(-ANCHO/2-.03,ANCHO/2+.03+h/2,h); ys_=np.arange(-.02,yS(r0)+.03,h); zs_=np.arange(ZMIN,ZF+.04,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
def ell(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return (k0*(k0-1)/np.maximum(k1,1e-9)).astype(np.float32)
P3=np.stack([np.abs(X),Y,Z],-1)
# ---------- cuerpo: de lado el alto en cada z, de arriba el ancho ----------
TR=[1,6,7,16]; TRA=TR+[13,4]   # desde arriba las bolitas de los ojos cuentan en lo ancho (si no, entre ellas quedaba una zanja)
yt=np.full(Ls.shape[1],np.nan); yb=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(np.isin(Ls[:,c],TR))[0]; t2=np.where(np.isin(Ls[:,c],TR+[9]))[0]
  if len(t):
    yt[c]=yS(t.min()); yb[c]=yS(t2.max())   # (abajo: el muslo tapa la pancita, la pancita llega hasta donde llega el muslo)
    if t2.max()+3<Ls.shape[0] and np.isin(Ls[t2.max()+1:t2.max()+4,c],[8,15]).any(): yb[c]=np.nan   # la patita de adelante tapa la pancita: ahí se rellena
_ok=np.isfinite(yt); _okb=np.isfinite(yb)&_ok; _cc=np.arange(Ls.shape[1]); yb[_ok]=np.interp(_cc[_ok],_cc[_okb],yb[_okb])
_ok=np.isfinite(yt); czs=zS(np.arange(Ls.shape[1]))
yb[_ok]=suave(yb[_ok],3); yt[_ok]=suave(yt[_ok],3)
wt=np.full(Lt.shape[0],np.nan)
for r in range(Lt.shape[0]):
  m=np.isin(Lt[r],TRA); c=int(round(cxt))
  if not m[c]: continue
  a=c
  while a>0 and m[a-1]: a-=1
  wt[r]=(cxt-a)*st
_okt=np.isfinite(wt); zt_=zT(np.arange(Lt.shape[0]))
WT=np.interp(zs_,zt_[_okt][::-1],suave(wt[_okt],3)[::-1],left=0,right=0)
YT=np.interp(zs_,czs[_ok],yt[_ok],left=np.nan,right=np.nan); YB=np.interp(zs_,czs[_ok],yb[_ok],left=np.nan,right=np.nan)
fu=~np.isfinite(YT); YT[fu]=0; YB[fu]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WT,1e-4)
M=((np.abs(X)/RX[None,None,:])**2.0+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2.0<=1)&(~fu&(WT>.004)&(RY>.004))[None,None,:]
Dcue=np.maximum(con_signo(M),-Y-.0)   # (la pancita plana en el piso)
print('cuerpo: largo %.3f, alto %.3f, ancho %.3f'%(np.ptp(zs_[~fu&(WT>.004)]),np.nanmax(YT),WT.max()*2),flush=True)
# ---------- óvalos: bolitas de los ojos y muslos ----------
def ovalo(lab,izq_f=True,mf=None,ms=None):
  mf=mf if mf is not None else mayor((Lf==lab)&(np.arange(Lf.shape[1])<cxf)[None,:]); ms=ms if ms is not None else mayor(Ls==lab)
  a,b,c,d=ext(mf); e,f,g,k=ext(ms)
  C=np.array([(xF(c)+xF(d))/2,(yF(a)+yF(b)+yS(e)+yS(f))/4,(zS(g)+zS(k))/2]); R=np.array([abs(xF(c)-xF(d))/2,(abs(yF(a)-yF(b))+abs(yS(e)-yS(f)))/4,abs(zS(g)-zS(k))/2]); return C,R
CO,RO=ovalo(13,mf=mayor(np.isin(Lf,[13,4])&(np.arange(Lf.shape[1])<cxf)[None,:]),ms=mayor(np.isin(Ls,[13,4])))
Dojo=smin(ell(P3,CO,RO*1.02),ell(P3,CO-[0,RO[1]*.6,RO[2]*.2],RO*[1,1.2,1.1]),.03);   # (la bolita baja suavecito a la cabeza: si no, debajo quedaba una rendija)
print('bolita del ojo',CO.round(3),RO.round(3))
CM,RM=ovalo(9)
_mt=mayor((Lt==9)&(np.arange(Lt.shape[1])<cxt)[None,:]); _a,_b,_c,_d=ext(_mt); CM[0]=((cxt-_c)+(cxt-_d))/2*st; RM[0]=(_d-_c)/2*st*.8   # (lo ancho del muslo sale de arriba: de frente casi no se ve)
Dmus=ell(P3,CM,RM)
# la espinilla doblada debajo del muslo, acostada en el piso hacia adelante: une el muslo con la pata palmeada (si no, quedaba suelta)
CE=np.array([CM[0],.034,CM[2]+RM[2]*.25]); RE=np.array([RM[0]*.8,.036,RM[2]*1.05]); Dmus=smin(Dmus,ell(P3,CE,RE),.03); print('muslo',CM.round(3),RM.round(3))
# ---------- patitas de adelante: de frente el ancho y de lado el fondo, renglón por renglón ----------
def rebanadas(MF,MS,pot=2.,tapa=.9):
  yf=[];xc=[];rx=[]
  for r in range(MF.shape[0]):
    q=np.where(MF[r])[0]
    if len(q)>1: yf.append(yF(r)); xc.append((xF(q.min())+xF(q.max()))/2); rx.append(abs(xF(q.min())-xF(q.max()))/2)
  yl=[];zc=[];rz=[]
  for r in range(MS.shape[0]):
    q=np.where(MS[r])[0]
    if len(q)>1: yl.append(yS(r)); zc.append((zS(q.min())+zS(q.max()))/2); rz.append(abs(zS(q.max())-zS(q.min()))/2)
  yf,xc,rx,yl,zc,rz=[np.array(v) for v in (yf,xc,rx,yl,zc,rz)]; o=np.argsort(yf); yf,xc,rx=yf[o],xc[o],rx[o]; o=np.argsort(yl); yl,zc,rz=yl[o],zc[o],rz[o]
  y0=max(yf.min(),yl.min()); y1=min(yf.max(),yl.max())
  XC=np.interp(ys_,yf,suave(xc,2)); RXa=np.interp(ys_,yf,suave(rx,2)); ZC=np.interp(ys_,yl,suave(zc,2)); RZ=np.interp(ys_,yl,suave(rz,2)); K=np.ones_like(ys_)
  for yE,sg in ((y0,-1),(y1,1)):
    j=np.argmin(np.abs(ys_-yE)); c=max(min(RXa[j],RZ[j])*tapa,1e-3); d=(ys_-yE)*sg; m=d>0
    K[m]=np.sqrt(np.clip(1-(d[m]/c)**2,0,1)); XC[m]=XC[j]; ZC[m]=ZC[j]; RXa[m]=RXa[j]; RZ[m]=RZ[j]
  RXa=RXa*K; RZ=RZ*K
  M=((np.abs(np.abs(X)-XC[None,:,None])/np.maximum(RXa,1e-4)[None,:,None])**pot+(np.abs(Z-ZC[None,:,None])/np.maximum(RZ,1e-4)[None,:,None])**pot<=1)&(K>0)[None,:,None]
  return M
IZQ=(np.arange(Lf.shape[1])<cxf)[None,:]
Dbra=ndi.gaussian_filter(con_signo(rebanadas(mayor((Lf==8)&IZQ),mayor(Ls==8))),1.2)
# ---------- manitas y patas palmeadas: planitas en el piso, con la forma (y los deditos) de la vista de abajo ----------
def planito(lab,grosor,ymed):
  Mb=mayor((Lb==lab)&(np.arange(Lb.shape[1])>cxb)[None,:])   # (desde abajo el lado se ve al revés: igual da, va en espejo)
  sk,dist=medial_axis(Mb,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.5
  C=np.stack([(xs[k_]-cxb)*sb,np.full(k_.sum(),ymed),zB(ys[k_])],1); R=dist[ys[k_],xs[k_]]*sb*1.08
  D=np.full(X.shape,.05,np.float32)
  for c,r in zip(C,R):
    sy=min(1.,grosor/2/max(r,1e-3)); m=r+.02
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+((Y[i0:i1,j0:j1,k0:k1]-c[1])/sy)**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d*sy)
  D=np.minimum(D,D[::-1]); return np.maximum(D,-Y)
_gp=min(.035,(yS(ext(Ls==10)[0])-0)*.6); Dpie=ndi.gaussian_filter(planito(10,_gp,_gp*.45),1.)
_gm=.035; Dman=ndi.gaussian_filter(planito(15,_gm,_gm*.5),1.)
print('grosor pata %.3f'%_gp)
# ---------- todo junto ----------
D=smin(Dcue,Dojo,.045); D=smin(D,Dmus,.035); D=smin(D,Dbra,.025); D=smin(D,Dman,.03); D=smin(D,Dpie,.03)
D=ndi.gaussian_filter(D,.8); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcue,Dojo,Dmus,Dbra,Dman,Dpie]   # 0 cuerpo, 1 bolita del ojo, 2 muslo, 3 patita, 4 manita, 5 pata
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
# ---------- ojitos saltones: en el frente de cada bolita, mirando al frente, un poquito afuera y arriba ----------
de=np.array([.35,.2,.92]); de/=np.linalg.norm(de); Pe=proj(rayo(CO+de*.5,-de)[None],6)[0]; ne=nrm(Pe[None])[0]; er=float(min(RO[0],RO[1]))*.72
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores ----------
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
_pf=Lf==6; _pf=ndi.binary_fill_holes(ndi.binary_closing(_pf|np.isin(Lf,[8,15])&ndi.binary_dilation(_pf,iterations=30),iterations=6))&~np.isin(Lf,[10,9])   # la pancita sigue por detrás de las patitas
_dPf=distancia(_pf,fx,8); _dPs=distancia(ndi.binary_closing(np.isin(Ls,[6])|(np.isin(Ls,[8,15])&ndi.binary_dilation(Ls==6,iterations=30)),iterations=6),ss,5); _dPb=distancia(ndi.binary_closing(Lb==6,iterations=4),sb,5)
def frente(G,P): return ndi.map_coordinates(G,[rf1-P[:,1]/fx,cxf-np.abs(P[:,0])/fx],order=1,mode='nearest')
def lado(G,P): return ndi.map_coordinates(G,[rs1-P[:,1]/ss,zc1+(P[:,2]-ZF)/ss],order=1,mode='nearest')
def abajo(G,P): return ndi.map_coordinates(G,[_r0b+(ZF-P[:,2])/sb,cxb+np.abs(P[:,0])/sb],order=1,mode='nearest')
ZPAN=float(np.interp(.5,[0,1],[zs_[~fu&(WT>.004)].min(),zs_[~fu&(WT>.004)].max()]))-.05   # (de la mitad para adelante)
def fClaro(P):   # la garganta y la pancita: cada punto con la vista que mejor lo ve (de frente, de lado o desde abajo)
  n=nrm(P); q=queParte(P); a=np.abs(n)
  f=np.full(len(P),-1.); adel=P[:,2]>ZPAN
  f=np.where((n[:,2]>.15)&adel,np.maximum(f,frente(_dPf,P)),f)   # todo junto (de frente, de lado y desde abajo): cambiando de vista quedaban rayitas verdes
  f=np.where((a[:,0]>.6)&(n[:,2]<.15)&adel,np.maximum(f,lado(_dPs,P)),f)
  f=np.where(n[:,1]<-.2,np.maximum(f,abajo(_dPb,P)),f)
  return np.where(q==0,f,-1.)
# manchitas: cada mancha de arriba, de atrás y de lado se vuelve un punto en la piel; las que caen juntas son la misma
def manchas():
  C=[];R=[]
  for Lv,(fn,dirv) in ((Lt,(lambda u,v:[(u-cxt)*st,1.,zT(v)],[0,-1,0])),(L['atras'],(lambda u,v:None,None)),(Ls,(lambda u,v:[1.,yS(v),zS(u)],[-1,0,0]))):
    if dirv is None: continue
    k,cc,stt,ce=cv2.connectedComponentsWithStats((Lv==16).astype(np.uint8))
    for j in range(1,k):
      if stt[j,4]<400: continue
      u,v=ce[j]; p=fn(u,v)
      if p[0]<0: continue
      P=rayo(p,dirv); C.append(P); R.append(np.sqrt(stt[j,4]/np.pi)*(st if dirv[1] else ss))
  # de atrás: la rejilla de la vista de atrás (mismo ancho que de frente, mismo alto que de lado)
  Lv=L['atras']; _,ra1,ca0,ca1=ext(Lv>0); sa=ANCHO/(ca1-ca0)*0+fx; cxa=(ca0+ca1)/2
  k,cc,stt,ce=cv2.connectedComponentsWithStats((Lv==16).astype(np.uint8))
  for j in range(1,k):
    if stt[j,4]<400: continue
    u,v=ce[j]; x=(u-cxa)*sa
    if x<0: continue
    C.append(rayo([x,(ra1-v)*sa,ZMIN],[0,0,1])); R.append(np.sqrt(stt[j,4]/np.pi)*sa)
  C=np.array(C); R=np.array(R); usado=np.zeros(len(C),bool); out=[]
  for i in np.argsort(-R):
    if usado[i]: continue
    cerca=(np.linalg.norm(C-C[i],axis=1)<max(R[i],.02)*2.4)&~usado; usado|=cerca
    out.append((C[cerca].mean(0),float(R[cerca].mean())))
  return out
MAN=[(proj(c[None])[0],r) for c,r in manchas() if r>.015]; print('manchitas',len(MAN),[round(r,3) for _,r in MAN])
def fMancha(P):
  f=np.full(len(P),-1.); q=queParte(P)
  for c,r in MAN: f=np.maximum(f,r-np.linalg.norm(P-c,axis=1))
  return np.where(np.isin(q,[0,2]),f,-1.)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=80):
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
  V,F,role=juntar_orillas(V,F,role,tol=.002,lmax=.025)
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
P,NF,RB=colorear(V,F,[fClaro,fMancha],[('fClaro',1),('fMancha',2)],3,TRI/2,{0:1,1:1.2,2:1.5},proj)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
Y0=float(P[:,1].min()); ZC0=float((P[:,2].max()+P[:,2].min())/2)   # la planta en y=0 y la ranita centrada de adelante hacia atrás
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=3),'piso',round(Y0,3),'centro z',round(ZC0,3))
# costura: por el centro de la cabeza y el lomo
_zc=zs_[~fu&(WT>.004)]; pts=[rayo([0,1.,z],[0,-1,0]) for z in np.arange(_zc.max()-.02,_zc.min()+.02,-.008)]
pts=np.array(pts); pts=pts[queParte(pts)==0]
TM=trimesh.Trimesh(P,NF,process=False)
def pegar(q):
  cp_,_,tid=TM.nearest.on_surface(q); return cp_+TM.face_normals[tid]*.002
seams=[(pegar(q)[:,[2,1]]-[ZC0,Y0]).round(3).tolist() for q in (pts,) if len(q)>4]
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-[0,Y0,ZC0],N,RB,NF); CUERPO['eyes']=[round(float(v),3) for v in [Pe[0],Pe[1]-Y0,Pe[2]-ZC0,er,*ne]]; CUERPO['costura']=seams
np.savez('out/malla.npz',P=P-[0,Y0,ZC0],F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'ranita #25: una sola pieza (brinca completa)','bolita_ojo':[round(float(v),3) for v in [*(CO-[0,Y0,ZC0]),*RO]],'muslo':[round(float(v),3) for v in [*(CM-[0,Y0,ZC0]),*RM]]},open('out/huesos.json','w'))
