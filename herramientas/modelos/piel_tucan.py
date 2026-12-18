# La piel nueva del tucán de las islas (#23), hecha con la hoja de 6 vistas (volando) y el mapa de partes de Roger (18 dic 2026).
# Sale de la del halcón (piel_halcon.py): el cuerpo en una sola pieza (cabeza como bolita redonda unida suavecito, pico grandote curvito,
# cola y patitas recogidas) y el ala aparte porque aletea (el juego la pone dos veces, una en espejo, y la gira en su raíz).
# Son 25 tucanes en la isla: va ligerito (como las gaviotas), cuidando que la cabeza y el pico salgan redonditos.
# Colores: negro, babero amarillo con su rayita roja abajo (orillas lisitas), pico naranja con la puntita negra, patitas grises (en la foto
# son grises, en el mapa amarillas). Ojitos saltones, sin boca.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_tucan.py 2400 20000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 2400; MID=int(sys.argv[2]) if len(sys.argv)>2 else 20000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LT=1.55; ZN=.85   # de la puntita del pico a la de la cola y dónde queda el pico (como el tucán de antes)
Ls=np.load('seg/C_perfil_der.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int); Lf=np.load('seg/C_frente.npy').astype(int); Lb=np.load('seg/C_abajo.npy').astype(int)
Hs,Ws=Ls.shape; ss=LT/(Ws-1); Ht,Wt=Lt.shape; st=LT/(Ht-1); Hf,Wf=Lf.shape; fx=(Wt-1)*st/(Wf-1)
cz=ZN-(Ws-1-np.arange(Ws))*ss; zr=ZN-np.arange(Ht)*st
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def rellenar(v,malo):
  i=np.arange(len(v)); ok=~malo&np.isfinite(v); return np.interp(i,i[ok],v[ok]) if ok.any() else v
def deZ(z,arr,zarr,fuera=np.nan): o=np.argsort(zarr); return np.interp(z,zarr[o],arr[o],left=fuera,right=fuera)
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
TRL=[5,6,7,9]   # (la cabeza va aparte, como bolita redonda; lo azul marino aquí es la puntita del pico)   # de lado: el ala doblada va pegada al cuerpo, cuenta como cuerpo
TRA=[1,4,6,7]
_cx=[]
for r in range(Ht):
  q=np.where(np.isin(Lt[r],[1,7]))[0]
  if len(q): _cx.append((q.min()+q.max())/2)
cxt=float(np.median(_cx))
# ---------- de lado: alto ----------
yt=np.full(Ws,np.nan); yb=np.full(Ws,np.nan); mb=np.zeros(Ws,bool)
for c in range(Ws):
  col=Ls[:,c]; t=np.where(np.isin(col,TRL))[0]
  if not len(t) or not np.isin(col,[6,7]).any(): continue   # (las puntitas oscuras de la cola no son cuerpo)
  yt[c]=(Hs-1-t.min())*ss; yb[c]=(Hs-1-t.max())*ss
  pass   # (las patitas recogidas van debajo: la pancita sí se ve)
tiene=np.isfinite(yt); ZT0,ZT1=cz[tiene].min(),cz[tiene].max()
yt=suave(rellenar(yt,~tiene),3); yb=suave(rellenar(yb,mb|~tiene),4)
# ---------- desde arriba: ancho ----------
wt=np.full(Ht,np.nan); mt=np.zeros(Ht,bool)
for r in range(Ht):
  m_=np.isin(Lt[r],[7]).astype(int); c0_=int(round(cxt))
  if not m_[c0_]: mt[r]=True; continue
  a=c0_; b=c0_   # solo el tramo pegado al centro (en las puntas de las alas el mapa trae orillitas negras sueltas)
  while a>0 and m_[a-1]: a-=1
  while b<len(m_)-1 and m_[b+1]: b+=1
  q=np.array([a,b]); wt[r]=max(q.max()-cxt,cxt-q.min())*st
  if np.isin(Lt[r,max(0,a-4):a],[4]).any() or np.isin(Lt[r,b+1:b+5],[4]).any(): mt[r]=True   # un ojito tapa la orilla (donde sale el ala, la orilla del cuerpo sí se ve)
wt=suave(rellenar(wt,mt),3)
# ---------- de frente: dónde va cada cosa de alto (alineado con la coronilla de lado) ----------
_qf=np.where(np.isin(Lf,[1]).any(0))[0]; cxf=(_qf.min()+_qf.max())/2
_rf=np.where(np.isin(Lf,[1]).any(1))[0].min(); _yct=(Hs-1-np.where((Ls==1).any(1))[0].min())*ss   # la coronilla de lado
def yF(row): return _yct-(row-_rf)*fx
print('escalas lado %.5f arriba %.5f frente %.5f'%(ss,st,fx))
# ---------- volumen del cuerpo ----------
h=.006; W2=np.nanmax(wt)+.12; _nx=int(np.ceil(W2/h)); xs_=h*np.arange(-_nx,_nx+1)
ys_=np.arange(-.05,(Hs-1)*ss+.06,h); zs_=np.arange(ZN-LT-.05,ZN+.05,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return (ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h
A=deZ(zs_,yt,cz,0); B=deZ(zs_,yb,cz,0); WW=deZ(zs_,wt,zr,0); fu=(zs_<ZT0)|(zs_>ZT1); A[fu]=0; B[fu]=0
YC=(A+B)/2; RY=np.maximum((A-B)/2,1e-4); RX=np.maximum(WW,1e-4)
tronco=(((np.abs(X)/RX[None,None,:])**2.2+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2.2)<=1)&((A-B)>.01)[None,None,:]&(WW>.004)[None,None,:]
# (Roger, 18 dic: en el cuello había un escalón con rendija y la cabeza salía cuadradita) la cabeza es su propia bolita redonda,
# con su tamaño de lado (lo rojo y los ojitos), de arriba y de frente, y se une suavecito al cuerpo. El cuerpo por rebanadas llega solo hasta la nuca
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M   # solo la mancha más grande (el mapa trae puntitos sueltos)
_hs=ndi.binary_closing(mayor(np.isin(Ls,[1,4])),iterations=2); _c=np.where(_hs.any(0))[0]; _r=np.where(_hs.any(1))[0]
HZ0,HZ1=cz[_c.min()],cz[_c.max()]; HY0,HY1=(Hs-1-_r.max())*ss,(Hs-1-_r.min())*ss
_hf=np.isin(Lf,[1]); _cf=np.where(_hf.any(0))[0]; HRX=(_cf.max()-_cf.min())/2*fx
HC=np.array([0,(HY0+HY1)/2,(HZ0+HZ1)/2]); HR=np.array([HRX,(HY1-HY0)/2,(HZ1-HZ0)/2])
print('cabeza centro',HC.round(3),'radios',HR.round(3))
def ell(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
Dh=ell(np.stack([X,Y,Z],-1),HC,HR).astype(np.float32)
pass   # (el tucán: el cuerpo llega hasta el pecho, debajo de la cabeza; si se corta queda una cara plana)   # el cuerpo llega hasta la nuca (lo de adelante lo pone la cabeza)
Dtb=con_signo(tronco); Dt=smin(Dtb,Dh,.07)
def esferas(C,R,sy=1.,cap=.06):
  D=np.full(X.shape,cap,np.float32)
  for c,r in zip(C,R):
    m=r/min(sy,1)+.03; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+((Y[i0:i1,j0:j1,k0:k1]-c[1])/sy)**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d*min(sy,1))
  return D
def eje(M):
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); return ys,xs,dist[ys,xs]
# pico (de lado, redondito)
_pl=mayor(np.isin(Ls,[13,16])); _pt=mayor(np.isin(Lt,[13,16])); _alto=np.median(_pl.sum(0)[_pl.any(0)])*ss; _ancho=np.median(_pt.sum(1)[_pt.any(1)])*st; SXP=float(np.clip(_ancho/_alto,.4,1.2))
ys,xs,rr=eje(_pl); k_=rr>1.5; CP=np.stack([np.zeros(k_.sum()),(Hs-1-ys[k_])*ss,ZN-(Ws-1-xs[k_])*ss],1)
def esferasX(C,R,sx):   # bolitas aplanadas de lado a lado (el pico: alto de lado, angostito desde arriba)
  D=np.full(X.shape,.06,np.float32)
  for c,r in zip(C,R):
    m=r+.03; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt(((X[i0:i1,j0:j1,k0:k1]-c[0])/sx)**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d*min(sx,1))
  return D
Dpico=esferasX(CP,rr[k_]*ss*1.05,SXP); print('pico: ancho/alto %.2f'%SXP)
# cola de abanico (desde arriba, aplanadita) a la altura que tiene de lado
_ycol=np.full(Ws,np.nan)
for c in range(Ws):
  t=np.where(Ls[:,c]==12)[0]
  if len(t): _ycol[c]=(Hs-1-(t.min()+t.max())/2)*ss
_ok=np.isfinite(_ycol); ZC_=cz[_ok]; YCOL=suave(_ycol[_ok],3)
ys,xs,rr=eje(Lt==12); k_=rr>1.5; x=(xs[k_]-cxt)*st; z=ZN-ys[k_]*st; y=np.interp(z,ZC_,YCOL)
_rcol=(Hs-1-np.where((Ls==12).any(1))[0].min())*ss-(Hs-1-np.where((Ls==12).any(1))[0].max())*ss
Dcola=esferas(np.stack([x,y,z],1),rr[k_]*st,sy=min(.3,.025/max(np.median(rr[k_])*st,1e-3)))   # abanico delgadito
ZCOLA=z.min()   # la puntita de la cola
# patitas recogidas (desde abajo, aplanaditas) a la altura que tienen de lado
_ypat=(Hs-1-np.where((Ls==8).any(1))[0].mean())*ss
ys,xs,rr=eje(Lb==8); k_=rr>1.2; _cxb=float(np.median([(np.where(np.isin(Lb[r],[1,6,7]))[0].min()+np.where(np.isin(Lb[r],[1,6,7]))[0].max())/2 for r in range(Lb.shape[0]) if np.isin(Lb[r],[1,6,7]).any()]))
x=(xs[k_]-_cxb)*st; z=ZN-ys[k_]*st; _yp=np.interp(z,cz,yb)+rr[k_]*st*.15; Dpat=esferas(np.stack([x,_yp,z],1),rr[k_]*st*1.1,sy=.6)   # pegaditas a la pancita (no flotando)
D=smin(smin(smin(Dt,Dpico,.035),Dcola,.03),Dpat,.02); D=ndi.gaussian_filter(D,.8)
D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
print('volumen',D.shape,flush=True)
def _mc(G,P,lo_=lo,h_=h):
  q=(P-lo_)/h_; return ndi.map_coordinates(G,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def sdf(P): return _mc(D,P)
def queParte(P): return np.argmin(np.stack([_mc(Dt,P),_mc(Dpico,P),_mc(Dcola,P),_mc(Dpat,P)],1),1)   # 0 cuerpo, 1 pico, 2 cola, 3 patitas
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
# ---------- ojitos ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Ls==4).astype(np.uint8)); j=1+int(np.argmax(st_[1:,4])); ey=(Hs-1-ce_[j][1])*ss; ez=ZN-(Ws-1-ce_[j][0])*ss
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8)); js=[i for i in range(1,k_) if ce_[i][0]>cxf]; j=max(js,key=lambda i:st_[i,4]); er=np.sqrt(st_[j,4]/np.pi)*fx*1.25
Pe=proj(rayo([.5,ey,ez],[-1,0,0])[None],6)[0]; ne=nrm(Pe[None])[0]*[.6,1,1]+[0,.05,.7]; ne/=np.linalg.norm(ne)
ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004; print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores del cuerpo ----------
def etiqueta(L,u,v):
  u=np.clip(np.round(u).astype(int),0,L.shape[1]-1); v=np.clip(np.round(v).astype(int),0,L.shape[0]-1); return L[v,u]
# colores con orillas lisitas: el babero amarillo (de lado y de frente) con su rayita roja abajo, el pico naranja con la puntita negra
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
_amL=ndi.binary_fill_holes(ndi.binary_closing(mayor(np.isin(Ls,[6])),iterations=4))
_pk=mayor(np.isin(Ls,[13,16])); _rows=np.arange(Ls.shape[0])[:,None]; _mid=np.where(_pk.any(0),np.argmax(_pk,0)+_pk.sum(0)*.5,1e9)[None,:]
_amL|=ndi.binary_dilation(_pk,iterations=10)&(_rows>_mid)&~_pk&(ndi.binary_dilation(_amL,iterations=14))   # el amarillo llega hasta el pico por abajo (si no, quedaba una rayita negra como boquita)
_amL=ndi.binary_fill_holes(ndi.binary_closing(_amL,iterations=8)); _amL|=ndi.binary_dilation(_amL,iterations=10)&(Ls==0); _dAmL=distancia(_amL,ss,8)   # sin huequitos, y un poquito por fuera de la silueta (si no, salían rayitas negras en la orilla del pecho)
_dAmF=distancia(np.isin(Lf,[6]),fx,3)
Lb_=Lb; _cxb2=float(np.median([(np.where(Lb_[r]>0)[0].min()+np.where(Lb_[r]>0)[0].max())/2 for r in range(Lb_.shape[0]) if (np.isin(Lb_[r],[6,7])).any()]))
_dAmB=distancia(np.isin(Lb,[6]),st,3); _dRoB=distancia(np.isin(Lb,[5,6]),st,3)
def abajo(G,P): return ndi.map_coordinates(G,[(ZN-P[:,2])/st,_cxb2+np.abs(P[:,0])/st],order=1,mode='nearest')
def segun(P,GL,GF,GB):   # cada punto toma la vista que lo ve mejor: de frente el pecho, desde abajo la panza, de lado lo demás (nada de amarillo en el lomo)
  n=nrm(P); f=lado(GL,P); return np.where((n[:,1]>.45)&(P[:,2]<HC[2]),-1.,f)   # (en el lomo no hay amarillo; en la carita sí aunque mire hacia arriba)   # (solo de lado, bien lisita: mezclando vistas quedaban rayitas negras dentro del amarillo)
_roL=ndi.binary_dilation(np.isin(Ls,[5]),iterations=3)|_amL; _roL|=ndi.binary_dilation(_roL,iterations=10)&(Ls==0); _dRoL=distancia(_roL,ss,4);   # la rayita roja: lo rosa del mapa (abajo del babero), un poquito más anchita
_dRoF=distancia(np.isin(Lf,[5,6]),fx,3)   # (la rayita roja un poquito más anchita)
_dPun=distancia(Ls==16,ss,3)
def lado(G,P): return ndi.map_coordinates(G,[(Hs-1)-P[:,1]/ss,(Ws-1)-(ZN-P[:,2])/ss],order=1,mode='nearest')
def frente(G,P): return ndi.map_coordinates(G,[_rf+(_yct-P[:,1])/fx,cxf+np.abs(P[:,0])/fx],order=1,mode='nearest')
def adelante(P): return nrm(P)[:,2]>.15
def fRojo(P):   # el babero con su rayita roja (todo junto: luego el amarillo va encima)
  return np.where(queParte(P)==0,np.maximum(segun(P,_dRoL,_dRoF,_dRoB),debajoPico(P)),-1.)
_bz=CP[:,2]; _by=CP[:,1]; _o=np.argsort(_bz)
def debajoPico(P):   # lo del cuerpo pegadito al pico por abajo (ahí también es amarillo: si no, quedaba una rayita negra como boquita)
  ym=np.interp(P[:,2],_bz[_o],_by[_o],left=9,right=9); return np.where((_mc(Dpico,P)<.06)&(P[:,1]<ym)&(P[:,2]>HC[2]),.03-np.maximum(_mc(Dpico,P),0)*.3,-1.)
def fAmarillo(P): return np.minimum(np.where(queParte(P)==0,np.maximum(segun(P,_dAmL,_dAmF,_dAmB),debajoPico(P)),-1.),fRojo(P))
def fPico(P): return np.where(queParte(P)==1,.05,-1.)
def fPunta(P): return np.minimum(lado(_dPun,P),fPico(P))
def fPatas(P): return np.where(queParte(P)==3,.05,-1.)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=120):   # manchitas de color sueltas (de menos de 60 triangulitos) toman el color de alrededor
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
  V,F=afinar(V,F,CAMPOS,prj,1); VAL={}   # (ligerito: afinar una sola vez)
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
P,NF,RB=colorear(V,F,[fRojo,fAmarillo,fPico,fPunta,fPatas],[('fRojo',2),('fAmarillo',1),('fPico',3),('fPunta',4),('fPatas',5)],6,TRI/2,{0:1,1:1.2,2:1.8,3:1.6,4:1.6,5:1.2},proj)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
# el cuerpo se baja para que su centro quede en y=0 (como el de antes: el juego pone la altura de vuelo)
_zm=(ZT0+ZT1)/2; Y0=float(deZ(_zm-.1,(yt+yb)/2,cz))
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=6),'centro y',round(Y0,3))
# costura: al centro de la cabeza y el lomo
_zh=cz[(Ls==1).any(0)]; zh=np.arange(_zh.max()-.04,ZCOLA+.3,-.015); pts=np.array([rayo([0,1.,z],[0,-1,0]) for z in zh]); pts=pts[queParte(pts)==0]
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
seams=[(pts[:,[2,1]]-[0,Y0]).round(3).tolist()] if len(pts)>4 else []
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-[0,Y0,0],N,RB,NF); CUERPO['eyes']=[round(float(v),3) for v in [ex,ey-Y0,zc+.004,er,*ne]]; CUERPO['costura']=seams
np.savez('out/malla.npz',P=P-[0,Y0,0],F=NF,R=RB)
# ---------- el ala (aparte, aletea) ----------
RT=Lt.copy(); RT[:,:int(np.ceil(cxt))]=0
ala=np.isin(RT,[9]); ala=ndi.binary_opening(ala,iterations=1); cc,kk=ndi.label(ala); ala=cc==(1+int(np.argmax(ndi.sum(ala,cc,range(1,kk+1)))))
ysA,xsA=np.where(ala); xA=(xsA-cxt)*st; zA=ZN-ysA*st
_raiz=xA<xA.min()+.03; SX=float(xA.min()); SZ=float(zA[_raiz].mean())
# alto del ala de frente (en cada distancia al centro), y la raíz a esa altura
_ya=np.full(Wf,np.nan)
for c in range(Wf):
  t=np.where(np.isin(Lf[:,c],[9]))[0]
  if len(t): _ya[c]=yF((t.min()+t.max())/2)
_xa=np.abs(np.arange(Wf)-cxf)*fx; ok=np.isfinite(_ya)&(np.arange(Wf)>cxf)&(_xa>SX+.04); _o=np.argsort(_xa[ok]); XA_,YA_=_xa[ok][_o],suave(_ya[ok][_o],5)   # (pegadito al cuerpo, de frente se enciman la cola y el cuerpo)
SY=float(np.interp(SX,XA_,YA_))
print('ala: raíz x %.3f y %.3f z %.3f, largo %.3f'%(SX,SY,SZ,xA.max()-SX))
sk,dist=medial_axis(ala,return_distance=True); ys,xs=np.where(sk); rr=dist[ys,xs]*st; xw=(xs-cxt)*st; zw=ZN-ys*st; yw=np.interp(xw,XA_,YA_)
ha=.004; ax_=np.arange(SX-.16,xA.max()+.06,ha); ay_=np.arange(min(yw.min(),SY)-.08,max(yw.max(),SY)+.08,ha); az_=np.arange(zA.min()-.06,zA.max()+.06,ha); alo=np.array([ax_[0],ay_[0],az_[0]])
AX,AY,AZ=np.meshgrid(ax_,ay_,az_,indexing='ij'); DA=np.full(AX.shape,.05,np.float32); SYA=.28
for x0,y0,z0,r in zip(xw,yw,zw,rr):
  m=r+.03; i0,i1=np.searchsorted(ax_,[x0-m,x0+m]); j0,j1=np.searchsorted(ay_,[y0-m,y0+m]); k0,k1=np.searchsorted(az_,[z0-m,z0+m])
  sy=min(SYA,.02/max(r,1e-3))   # el ala delgadita y parejita (acolchadita, no gorda)
  d=np.sqrt((AX[i0:i1,j0:j1,k0:k1]-x0)**2+((AY[i0:i1,j0:j1,k0:k1]-y0)/sy)**2+(AZ[i0:i1,j0:j1,k0:k1]-z0)**2)-r
  DA[i0:i1,j0:j1,k0:k1]=np.minimum(DA[i0:i1,j0:j1,k0:k1],d*sy)
# (adentro del cuerpo no hace falta: el ala empieza un poquito metida)
# (Roger: en la raíz del ala se veía una abertura) el ala entra bien al cuerpo: las bolitas de la raíz se repiten hacia adentro y la punta de adentro
# queda redondita (no plana)
_raizM=xw<xw.min()+.04
for x0,y0,z0,r in zip(xw[_raizM],yw[_raizM],zw[_raizM],rr[_raizM]):
  for dx in (.03,.06,.09):
    x1=x0-dx; m=r+.03; i0,i1=np.searchsorted(ax_,[x1-m,x1+m]); j0,j1=np.searchsorted(ay_,[y0-m,y0+m]); k0,k1=np.searchsorted(az_,[z0-m,z0+m])
    sy=min(SYA,.02/max(r,1e-3)); d=np.sqrt((AX[i0:i1,j0:j1,k0:k1]-x1)**2+((AY[i0:i1,j0:j1,k0:k1]-y0)/sy)**2+(AZ[i0:i1,j0:j1,k0:k1]-z0)**2)-r
    DA[i0:i1,j0:j1,k0:k1]=np.minimum(DA[i0:i1,j0:j1,k0:k1],d*sy)
DA=-smin(-DA,-((SX-.12)-AX),.03); DA=ndi.gaussian_filter(DA,.7); DA[0]=DA[-1]=ha; DA[:,0]=DA[:,-1]=ha; DA[:,:,0]=DA[:,:,-1]=ha
def sdfA(P): return _mc(DA,P,alo,ha)
VA,FA=malla(DA,alo,ha,MID//2,sdfA); print('ala mediana',len(VA),len(FA))
def fOscuro(P): return np.full(len(P),-1.)   # (el ala del tucán es toda negra)
def projA(V,n=3): return proj(V,n,f=sdfA)
PA,FA2,RA=colorear(VA,FA,[fOscuro],[('fOscuro',1)],2,TRI*.4,{0:1,1:1.3},projA)
FA2=limpiar(PA,FA2); NA=nrm(PA,f=sdfA)
ALA=empacar(PA-[SX,SY,0],NA,RA,FA2); ALA['pv']=[round(SX,3),round(SY-Y0,3),0]
print('ala',len(PA),'puntos',len(FA2),'triángulos','por color',np.bincount(RA[FA2[:,0]],minlength=2))
json.dump({**CUERPO,'ala':ALA},open('out/piel.json','w'))
json.dump({'ala':{'raiz':[round(SX,3),round(SY-Y0,3),round(SZ,3)]},'nota':'tucán #23: donde se pega el ala (gira ahí al aletear)'},open('out/huesos.json','w'))
