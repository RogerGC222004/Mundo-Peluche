# La piel nueva del monito de las islas (#24), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Paradito en dos patitas, de una sola pieza (en el juego solo brinca y gira). Cada parte sale de juntar lo que mide de frente (ancho)
# con lo que mide de lado (fondo), rebanada por rebanada de abajo hacia arriba: cabeza, hocico, orejitas, cuerpo, bracitos con su manita,
# piernitas y pies. La colita sale de lado (bolitas por su centro) y va derecha hacia atrás, al centro, con su espiral (de atrás la IA la
# dibujó de lado). Es igual de los dos lados: se hace la mitad y se copia en espejo.
# Colores: café, con la carita de corazón, el hocico, la pancita, las manitas, los pies y las orejitas clarito, adentro de las orejitas un
# clarito más oscuro y las 2 naricitas oscuras. Sin boca (la IA le dibujó una sonrisita en la foto). Ojitos saltones en la carita.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_mono.py 4000 16000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 4000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 16000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
HT=1.2   # de la planta de los pies a la coronilla (como el monito de antes)
Ls=np.load('seg/C_perfil_der.npy').astype(int); Lf=np.load('seg/C_frente.npy').astype(int)
def sin_orillitas(L):   # lo azul marino son solo orillitas sueltas del mapa (entre dos colores): toman el color de junto
  _,(i,j)=ndi.distance_transform_edt(L==16,return_indices=True); return L[i,j]
Ls=sin_orillitas(Ls); Lf=sin_orillitas(Lf)
Hs,Ws=Ls.shape; Hf,Wf=Lf.shape
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M   # solo la mancha más grande
# ---------- escalas: de lado y de frente, de la planta de los pies a la coronilla ----------
_r=np.where((Ls>0).any(1))[0]; rs0=_r.min(); rs1=np.where(np.isin(Ls,[10]).any(1))[0].max(); ss=HT/(rs1-rs0)
_r=np.where(np.isin(Lf,[1]).any(1))[0]; rf0=_r.min(); rf1=np.where(np.isin(Lf,[10]).any(1))[0].max(); fx=HT/(rf1-rf0)
_c=np.where(np.isin(Lf,[1,2]).any(0))[0]; cxf=(_c.min()+_c.max())/2   # el centro: la cabeza con sus orejitas
_rb=int(rs0+(rs1-rs0)*.55); _q=np.where(np.isin(Ls[_rb],[6,7]))[0]; czs=(_q.min()+_q.max())/2   # z=0 a la mitad de la pancita
def yS(row): return (rs1-row)*ss
def yFr(row): return (rf1-row)*fx
def zS(col): return (col-czs)*ss
print('escalas lado %.5f frente %.5f'%(ss,fx))
IZQ=np.arange(Wf)<cxf   # de frente se usa la mitad sin colita (la de la izquierda de la foto)
# ---------- la rejilla ----------
h=.006; xs_=np.arange(-.5,.5+h/2,h); ys_=np.arange(-.03,HT+.04,h); zs_=np.arange(zS(0)-.03,zS(Ws-1)+.03,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
def filas(M,esc,y_de,col_a):   # por cada renglón de la foto: centro y radio de la parte (en metros), en la altura que le toca
  y=[];c=[];r=[]
  for row in range(M.shape[0]):
    q=np.where(M[row])[0]
    if len(q)<2: continue
    a,b=col_a(q.min()),col_a(q.max()); y.append(y_de(row)); c.append((a+b)/2); r.append(abs(b-a)/2)
  y=np.array(y); o=np.argsort(y); return y[o],np.array(c)[o],np.array(r)[o]
def rebanadas(MF,MS,pot=2.3,suav=1.5,extra_z=None,centro=False,tapa=(.9,.9),ancho=None):   # una parte redondita: ancho de frente y fondo de lado en cada altura
  yf,xc,rx=filas(MF,fx,yFr,lambda c:(cxf-c)*fx); yl,zc,rz=filas(MS,ss,yS,zS)
  if centro: rx=xc+rx; xc=xc*0   # (las partes del centro: de frente se mide solo la mitad, del centro a la orilla)
  if ancho: rx=rx*max(1.,ancho/rx.max())   # (lo más ancho, si de frente está tapado)
  if extra_z is not None: zc=zc-extra_z/2; rz=rz+extra_z/2
  y0=max(yf.min(),yl.min()); y1=min(yf.max(),yl.max())
  XC=np.interp(ys_,yf,suave(xc,suav)); RX=np.interp(ys_,yf,suave(rx,suav)); ZC=np.interp(ys_,yl,suave(zc,suav)); RZ=np.interp(ys_,yl,suave(rz,suav))
  # las puntas redonditas: más allá de donde termina la foto, la parte se cierra como media bolita (si no, quedaba cortada plana)
  K=np.ones_like(ys_)
  for yE,t,sg in ((y0,tapa[0],-1),(y1,tapa[1],1)):
    j=np.argmin(np.abs(ys_-yE)); c=max(min(RX[j],RZ[j])*t,1e-3); d=(ys_-yE)*sg; m=d>0
    K[m]=np.sqrt(np.clip(1-(d[m]/c)**2,0,1)); XC[m]=XC[j]; ZC[m]=ZC[j]; RX[m]=RX[j]; RZ[m]=RZ[j]
  RX=RX*K; RZ=RZ*K
  M=((np.abs(X-XC[None,:,None])/np.maximum(RX,1e-4)[None,:,None])**pot+(np.abs(Z-ZC[None,:,None])/np.maximum(RZ,1e-4)[None,:,None])**pot<=1)&(K>0)[None,:,None]
  return M
def espejo(M): return M|M[::-1]
def lado_izq(M): return M&IZQ[None,:]
def pedazo(Lab,labs,izq=False,grande=True):
  M=np.isin(Lab,labs)
  if izq: M=lado_izq(M)
  return mayor(M) if grande else M
# cabeza (de lado sin el hocico, que sale), hocico, orejitas
Mcab=rebanadas(pedazo(Lf,[1,14,13,4,5],True),pedazo(Ls,[1,14,2,3,4]),pot=2.0,suav=2,centro=True,tapa=(.3,.3))
Mhoc=rebanadas(pedazo(Lf,[13,5],True),pedazo(Ls,[13,5]),pot=2.2,extra_z=.06,centro=True,tapa=(.5,.5))
Mor=espejo(rebanadas(pedazo(Lf,[2,3],True),pedazo(Ls,[2,3]),pot=2.0,suav=1))
# cuerpo: de frente solo el tramo pegado al centro (los bracitos van aparte); de lado con los bracitos encima (están pegaditos)
_cu=np.zeros_like(Lf,bool)
for row in range(Hf):
  c=int(cxf)
  if not np.isin(Lf[row,c],[6,7]): continue
  a=c
  while a>0 and np.isin(Lf[row,a-1],[6,7]): a-=1
  _cu[row,a:c+1]=True
_cs=np.isin(Ls,[6,7,8,15])&np.isin(Ls,[6,7]).any(1)[:,None]
# de frente los bracitos tapan las orillas del cuerpo: lo ancho sale de arriba (el cuerpo es 1.1 veces la cabeza de ancho)
Lt=np.load('seg/C_arriba.npy').astype(int); _q=np.where(np.isin(Lt,[1,14,13]).any(0))[0]; _cab=_q.max()-_q.min()
_cue=max(np.ptp(np.where(Lt[r]==7)[0]) for r in range(Lt.shape[0]) if (Lt[r]==7).sum()>5)
_q=np.where(np.isin(Lf,[1]).any(0))[0]; ANCHO_CUE=(_q.max()-_q.min())*fx/2*_cue/_cab; print('cuerpo: medio ancho %.3f'%ANCHO_CUE)
Mcue=rebanadas(_cu,mayor(_cs),pot=2.1,suav=2,centro=True,tapa=(.3,.9),ancho=ANCHO_CUE)
Mbra=espejo(rebanadas(pedazo(Lf,[8,15],True),pedazo(Ls,[8,15]),pot=2.0,suav=1.5))
# los pies: un frijolito ovalado de cada lado (de frente el ancho, de lado el largo y el alto), con la planta plana
_pf=pedazo(Lf,[10],True); _c=np.where(_pf.any(0))[0]; PX=((cxf-_c.min())+(cxf-_c.max()))/2*fx; PRX=(_c.max()-_c.min())/2*fx
_ps=pedazo(Ls,[10]); _c=np.where(_ps.any(0))[0]; _r=np.where(_ps.any(1))[0]; PZ=(zS(_c.min())+zS(_c.max()))/2; PRZ=(_c.max()-_c.min())/2*ss; PH=yS(_r.min())
print('pies: x %.3f ancho %.3f, z %.3f largo %.3f, alto %.3f'%(PX,PRX*2,PZ,PRZ*2,PH))
def ell(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
_P3=np.stack([np.abs(X),Y,Z],-1); Dpie=np.maximum(ell(_P3,np.array([PX,PH*.35,PZ]),np.array([PRX*1.05,PH*.75,PRZ*1.02])),-Y).astype(np.float32); del _P3
Mpi=espejo(rebanadas(pedazo(Lf,[9],True),pedazo(Ls,[9]),pot=2.0,suav=1.5))
print('partes listas',flush=True)
Mpi&=(Y>PH*.85)   # (la piernita termina dentro del pie: si no, su puntita asomaba junto al tobillo)
Dcab=con_signo(Mcab); Dhoc=con_signo(Mhoc); Dor=con_signo(Mor); Dcue=con_signo(Mcue); Dbra=con_signo(Mbra); Dpi=con_signo(Mpi)
# colita: bolitas por su centro, de lado, en x=0
_ct=mayor(Ls==12); sk,dist=medial_axis(_ct,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>2
CT=np.stack([np.zeros(k_.sum()),yS(ys[k_]),zS(xs[k_])],1); RT=dist[ys[k_],xs[k_]]*ss*1.05
# (de frente se asomaba la panza de la espiral entre los pies, como una bolita colgando) la colita se sube un poquito para que su parte
# más baja quede detrás del cuerpo, arriba de la entrepierna; la raíz (pegada a la espalda) se queda donde está
_cr=np.where(np.isin(Lf[:,int(cxf)],[6,7]))[0].max(); YCR=yFr(_cr); _lift=max(0.,YCR+.005-float((CT[:,1]-RT).min()))
_w=np.clip((CT[:,2].max()-CT[:,2])/.15,0,1); CT[:,1]+=_lift*_w; print('colita: entrepierna %.3f, se sube %.3f'%(YCR,_lift))
Dcol=np.full(X.shape,.06,np.float32)
for c,r in zip(CT,RT):
  m=r+.03; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
  d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
  Dcol[i0:i1,j0:j1,k0:k1]=np.minimum(Dcol[i0:i1,j0:j1,k0:k1],d)
print('colita: %d bolitas, grosor %.3f'%(len(RT),np.median(RT)*2))
# todo junto, suavecito (la cabeza con el cuerpo un poco más suave: es el cuello)
D=smin(Dcab,Dhoc,.03); D=smin(D,Dor,.02); D=smin(D,Dcue,.05); D=smin(D,Dbra,.03); D=smin(D,Dpi,.03); D=smin(D,Dpie,.025); D=smin(D,Dcol,.03)
D=ndi.gaussian_filter(D,.9); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
print('volumen',D.shape,flush=True)
PARTES=[Dcab,Dhoc,Dor,Dcue,Dbra,Dpi,Dpie,Dcol]   # 0 cabeza, 1 hocico, 2 orejita, 3 cuerpo, 4 bracito, 5 piernita, 6 pie, 7 colita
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
# ---------- ojitos (de frente, en la carita) ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((lado_izq(Lf==4)).astype(np.uint8)); j=1+int(np.argmax(st_[1:,4]))
ex0=(cxf-ce_[j][0])*fx; ey0=yFr(ce_[j][1]); er=np.sqrt(st_[j,4]/np.pi)*fx*1.7
Pe=proj(rayo([ex0,ey0,1.],[0,0,-1])[None],6)[0]; ne=nrm(Pe[None])[0]; ne=ne*[.6,.6,1]+[0,0,.4]; ne/=np.linalg.norm(ne)
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores (orillas lisitas: cada mancha de la foto se vuelve distancia con signo y se ve de frente) ----------
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
def frente(G,P): return ndi.map_coordinates(G,[rf1-P[:,1]/fx,cxf-np.abs(P[:,0])/fx],order=1,mode='nearest')
_dCara=distancia(np.isin(Lf,[14,4]),fx,3); _dPan=distancia(Lf==6,fx,4); _mn=lado_izq(Lf==15); _mn=np.maximum.accumulate(_mn,0); _dMano=distancia(_mn,fx,3)   # la manita llega hasta la puntita de abajo (debajo de lo verde olivo todo es manita)
_dDen=distancia(Lf==3,fx,2); _dNar=distancia(ndi.binary_dilation(Lf==5,iterations=2),fx,1)
def parte(P,k): return queParte(P)==k
def fClaro(P):
  n=nrm(P); q=queParte(P); f=np.full(len(P),-1.)
  f=np.where((q==0)&(n[:,2]>.05),frente(_dCara,P),f)   # la carita de corazón
  f=np.where(q==1,.05,f)   # el hocico
  f=np.where(q==2,.05,f)   # las orejitas
  f=np.where((q==3)&(n[:,2]>.1),frente(_dPan,P),f)   # la pancita
  f=np.where(q==4,frente(_dMano,P),f)   # las manitas
  f=np.where(q==6,.05,f)   # los pies
  return f
def fDentro(P): n=nrm(P); return np.where((queParte(P)==2)&(n[:,2]>.2),frente(_dDen,P),-1.)   # adentro de las orejitas
def fNariz(P): n=nrm(P); return np.where((queParte(P)==1)&(n[:,2]>.3),frente(_dNar,P),-1.)   # las 2 naricitas
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=60):   # manchitas de color sueltas (de menos de 60 triangulitos) toman el color de alrededor
  import scipy.sparse as sp_
  E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); fid=np.tile(np.arange(len(F)),3)
  o=np.lexsort((E[:,1],E[:,0])); E=E[o]; fid=fid[o]; same=(E[1:]==E[:-1]).all(1); a_=fid[:-1][same]; b_=fid[1:][same]
  for _ in range(12):
    m=role[a_]==role[b_]; G=sp_.coo_matrix((np.ones(m.sum()),(a_[m],b_[m])),shape=(len(F),len(F))); k,lab=sp_.csgraph.connected_components(G,directed=False)
    tam=np.bincount(lab); chico=(tam[lab]<mini)&(role!=3)   # (las naricitas son chiquitas a propósito)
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
  V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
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
P,NF,RB=colorear(V,F,[fClaro,fDentro,fNariz],[('fClaro',1),('fDentro',2),('fNariz',3)],4,TRI/2,{0:1,1:1.5,2:1.4,3:1.5},proj)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
Y0=float(P[:,1].min())   # la planta de los pies en y=0
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=4),'piso',round(Y0,3))
# costura: al centro de la cabeza (de la frente a la nuca) y de la espalda (de la nuca a la colita)
_yh=ys_[Mcab.any((0,2))]; HCy=(_yh.min()+_yh.max())/2; _zh=zs_[Mcab.any((0,1))]; HCz=(_zh.min()+_zh.max())/2; HR=(_yh.max()-_yh.min())/2
pts=[]
for a in np.linspace(np.radians(55),np.radians(200),40):   # sobre la cabeza: de la frente (arriba de la carita) a la nuca
  d=np.array([0,np.sin(a),np.cos(a)]); pts.append(rayo(np.array([0,HCy,HCz])+d*1.,-d))
pts=np.array(pts); pts=pts[np.isin(queParte(pts),[0])]
_yc=ys_[Mcue.any((0,2))]; pb=[]
for y in np.arange(HCy-HR*.8,_yc.min()+.08,-.015): pb.append(rayo([0,y,-1.],[0,0,1]))
pb=np.array(pb); pb=pb[queParte(pb)==3]
TM=trimesh.Trimesh(P,NF,process=False)
def pegar(pts):
  cp_,_,tid=TM.nearest.on_surface(pts); return cp_+TM.face_normals[tid]*.0028
seams=[(pegar(q)[:,[2,1]]-[0,Y0]).round(3).tolist() for q in (pts,pb) if len(q)>4]
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-[0,Y0,0],N,RB,NF); CUERPO['eyes']=[round(float(v),3) for v in [Pe[0],Pe[1]-Y0,Pe[2],er,*ne]]; CUERPO['costura']=seams
np.savez('out/malla.npz',P=P-[0,Y0,0],F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'monito #24: una sola pieza (solo brinca y gira)','alto':HT,'cabeza':[0,round(HCy-Y0,3),round(HCz,3),round(HR,3)]},open('out/huesos.json','w'))
