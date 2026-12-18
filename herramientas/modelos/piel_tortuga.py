# Una sola piel suave para la tortuguita del desierto (#21), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Cada parte sale de la vista donde mejor se ve:
#  - caparazón (con su orillita y la pancita): por rebanadas a lo largo (de lado el alto, desde arriba el ancho) y la forma de domo de cada
#    rebanada sale de la vista de frente (qué tan ancho es a cada altura)
#  - cabeza y cuello: por rebanadas (de lado y desde arriba)
#  - 4 patas de columnita: dónde van de lado y de frente, gorditas arriba y con el pie redondito
#  - colita: de lado (bolitas a lo largo de su centro)
# Colores: piel beige grisáceo, caparazón café arena con placas café oscuro dibujadas a propósito (del mapa visto desde arriba, con su costura
# clarita entre ellas), pancita crema (orilla derechita), 3 uñitas crema en cada pie y dos naricitas. Sin boca (la foto traía una sonrisita).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_tortuga.py 6000 30000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 6000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 30000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LT=2.45; ZN=1.44   # de la nariz a la puntita de la colita y dónde queda la nariz (como la tortuga de antes, casi de tu tamaño)
Ls=np.load('seg/C_perfil_der.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int); Lf=np.load('seg/C_frente.npy').astype(int); Lb=np.load('seg/C_atras.npy').astype(int)
Hs,Ws=Ls.shape; ss=LT/(Ws-1); Ht,Wt=Lt.shape; st=LT/(Ht-1)
cz=ZN-(Ws-1-np.arange(Ws))*ss; zr=ZN-np.arange(Ht)*st
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def rellenar(v,malo):
  i=np.arange(len(v)); ok=~malo&np.isfinite(v); return np.interp(i,i[ok],v[ok]) if ok.any() else v
def deZ(z,arr,zarr,fuera=np.nan): o=np.argsort(zarr); return np.interp(z,zarr[o],arr[o],left=fuera,right=fuera)
CAP=[6,7,14,16]; CAB=[1,4,5,13]; PAT=[8,10,11]
_cx=[]
for r in range(Ht):
  q=np.where(np.isin(Lt[r],CAP))[0]
  if len(q): _cx.append((q.min()+q.max())/2)
cxt=float(np.median(_cx))
def perfil(L,labs,vista):   # de lado: alto de arriba y de abajo por columna; desde arriba: medio ancho por renglón
  if vista=='lado':
    a=np.full(Ws,np.nan); b=np.full(Ws,np.nan)
    for c in range(Ws):
      t=np.where(np.isin(L[:,c],labs))[0]
      if len(t): a[c]=(Hs-1-t.min())*ss; b[c]=(Hs-1-t.max())*ss
    return a,b
  w=np.full(Ht,np.nan)
  for r in range(Ht):
    q=np.where(np.isin(L[r],labs))[0]
    if len(q): w[r]=max(q.max()-cxt,cxt-q.min())*st
  return w
# ---------- caparazón ----------
ytc,ybc=perfil(Ls,CAP,'lado'); tc=np.isfinite(ytc); ZC0,ZC1=cz[tc].min(),cz[tc].max()
for c in np.where(tc)[0]:   # abajo del caparazón: la pancita (si una pata la tapa, la orilla del caparazón)
  col=Ls[:,c]
  if np.isin(col[int(Hs-1-ybc[c]/ss)+1:],PAT).any(): ybc[c]=np.nan
ytc=suave(rellenar(ytc,~tc),3); ybc=suave(rellenar(ybc,~np.isfinite(ybc)),5)
wc=perfil(Lt,CAP,'arriba'); _mt=~np.isfinite(wc)
for r in range(Ht):
  q=np.where(np.isin(Lt[r],CAP))[0]
  if len(q) and (np.isin(Lt[r,max(0,q.min()-4):q.min()],PAT).any() or np.isin(Lt[r,q.max()+1:q.max()+5],PAT).any()): _mt[r]=True
wc=suave(rellenar(wc,_mt),3)
# forma de domo: qué tan ancho es el caparazón a cada altura (de frente y de atrás, sin cabeza ni patas)
def domo(L):
  H,W=L.shape; rows=np.where(np.isin(L,CAP).any(1))[0]; g=np.full(H,np.nan)
  q=np.where(np.isin(L,CAP).any(0))[0]; cx=(q.min()+q.max())/2
  for r in rows:
    q=np.where(np.isin(L[r],CAP))[0]; g[r]=max(q.max()-cx,cx-q.min())
  g=g[rows.min():rows.max()+1]; return g[::-1]/np.nanmax(g)   # de abajo hacia arriba
GD=domo(Lb); GD=suave(rellenar(GD,~np.isfinite(GD)),3); ug=np.linspace(0,1,len(GD))
# ---------- cabeza y cuello ----------
yth,ybh=perfil(Ls,CAB,'lado'); th=np.isfinite(yth)&(cz>ZC1-.22); ZH0,ZH1=cz[th].min(),cz[th].max()   # el cuello entra poquito bajo el caparazón (si no, se asomaba en el lomo como rayitas)
yth=suave(rellenar(yth,~th),3); ybh=suave(rellenar(ybh,~th),3)
wh=perfil(Lt,CAB,'arriba'); _mh=~np.isfinite(wh)|(zr<ZC1-.22)
for r in range(Ht):
  if (Lt[r]==4).any(): _mh[r]=True   # los ojitos se salen de la cabeza
wh=suave(rellenar(wh,_mh),3)
print('caparazón z %.2f..%.2f  cabeza z %.2f..%.2f'%(ZC0,ZC1,ZH0,ZH1))
# ---------- volumen ----------
h=.012; W2=max(np.nanmax(wc),np.nanmax(wh))+.25; _nx=int(np.ceil(W2/h)); xs_=h*np.arange(-_nx,_nx+1)
ys_=np.arange(-.02,(Hs-1)*ss+.06,h); zs_=np.arange(ZN-LT-.06,ZN+.06,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return (ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h
A=deZ(zs_,ytc,cz,0); B=deZ(zs_,ybc,cz,0); WC=deZ(zs_,wc,zr,0); fu=(zs_<ZC0)|(zs_>ZC1); A[fu]=0; B[fu]=0
U=np.clip((Y-B[None,None,:])/np.maximum(A-B,1e-4)[None,None,:],-1,2)
gU=np.interp(U,ug,GD,left=0,right=0)
# (el domo se redondea en las puntas de adelante y atrás: el ancho de frente se multiplica por cómo se angosta desde arriba)
caparazon=(np.abs(X)<=WC[None,None,:]*gU)&(U>=0)&(U<=1)&((A-B)>.02)[None,None,:]
Dc=con_signo(caparazon)
A=deZ(zs_,yth,cz,0); B=deZ(zs_,ybh,cz,0); WH=deZ(zs_,wh,zr,0); fu=(zs_<ZH0)|(zs_>ZH1); A[fu]=0; B[fu]=0
YC=(A+B)/2; RY=np.maximum((A-B)/2,1e-4); RX=np.maximum(WH,1e-4)
cabeza=(((np.abs(X)/RX[None,None,:])**2.2+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2.2)<=1)&((A-B)>.02)[None,None,:]
Dh=con_signo(cabeza)
# patas: dónde van de lado (z) y de frente (x); gorditas arriba, el pie redondito en el piso
def manchas(L,labs,eje):
  m=np.isin(L,labs); k,cc,stt,ce=cv2.connectedComponentsWithStats(m.astype(np.uint8)); return [(ce[i],stt[i]) for i in range(1,k) if stt[i,4]>.15*stt[1:,4].max()]
PZ=[]
for c,s_ in manchas(Ls,PAT,'z'):
  PZ.append((ZN-(Ws-1-c[0])*ss, s_[2]*ss/2, (Hs-1-s_[1])*ss))   # centro z, medio ancho, de dónde baja
q=np.where(np.isin(Lf,CAP).any(0))[0]; cxf=(q.min()+q.max())/2; Hf,Wf=Lf.shape; fx=np.nanmax(wc)*2/(q.max()-q.min()); fy=np.nanmax(ytc)/(Hf-1-np.where(np.isin(Lf,CAP).any(1))[0].min())
PX=[]
for c,s_ in manchas(Lf,PAT,'x'):
  if c[0]>cxf: PX.append(((c[0]-cxf)*fx, s_[2]*fx/2))
PX=sorted(PX)[-1:]   # las patas de adelante, por fuera
q=np.where(np.isin(Lb,CAP).any(0))[0]; cxb=(q.min()+q.max())/2; fxb=np.nanmax(wc)*2/(q.max()-q.min())
PXB=[((c[0]-cxb)*fxb, s_[2]*fxb/2) for c,s_ in manchas(Lb,PAT,'x') if c[0]>cxb]; PXB=sorted(PXB)[-1:]
PZ=sorted(PZ); print('patas de lado (z, medio ancho, alto):',[tuple(round(v,3) for v in p) for p in PZ],'de frente (x):',PX,'de atrás:',PXB)
PATAS=[]
for (z,rz,top),(x,rx) in ((PZ[-1],PX[0]),(PZ[0],PXB[0])):
  r=(rz+rx)/2*.95; PATAS.append((x,z,r,top))
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def cap_(P,A_,B_,ra,rb):
  ab=B_-A_; t=np.clip(((P-A_)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A_+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
GP=np.stack([np.abs(X).ravel(),Y.ravel(),Z.ravel()],1)
Dp=np.full(len(GP),9.)
# (Roger, 18 dic: antes eran tubos derechitos que subían hasta arriba de la orillita y se salían por fuera del caparazón)
# ahora cada pata sale de abajo de la orillita, metida hacia adentro, se dobla un poquito hacia afuera como codito y baja al piso,
# con el pie más anchito y aplanado
_rb=np.full(Ws,np.nan)
for c in range(Ws):
  t=np.where(Ls[:,c]==14)[0]
  if len(t): _rb[c]=(Hs-1-t.max())*ss
_rb=suave(rellenar(_rb,~np.isfinite(_rb)),6)
def ell_(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=1); k1=np.linalg.norm(q/R,axis=1); return k0*(k0-1)/np.maximum(k1,1e-9)
for i,(x,z,r,top) in enumerate(PATAS):
  yr=float(deZ(z,_rb,cz,top)); adelante=i==0
  Hc=np.array([x*.72,yr-.02,z]); Ec=np.array([x*1.04,yr*.55,z+(.03 if adelante else -.01)]); Fc=np.array([x*1.0,r*.5,z+(.06 if adelante else 0)])
  d=np.minimum(cap_(GP,Hc,Ec,r*.98,r*.95),cap_(GP,Ec,Fc,r*.95,r*.92))
  d=smin(d,ell_(GP,Fc+[0,-.02*0,.02 if adelante else 0],np.array([r*1.12,r*.55,r*1.2])),.06)   # el pie anchito y aplanado
  Dp=np.minimum(Dp,d)
  print('pata',i,'cadera y %.2f'%Hc[1],'codo',Ec.round(2),'pie',Fc.round(2))
Dp=Dp.reshape(X.shape)
# colita
cola=Ls==12; sk,dist=medial_axis(cola,return_distance=True); ys,xs=np.where(sk); rr=dist[ys,xs]; k_=rr>1.5
Ccola=np.stack([np.zeros(k_.sum()),(Hs-1-ys[k_])*ss,ZN-(Ws-1-xs[k_])*ss],1); Rcola=rr[k_]*ss
Dt=np.full(len(GP),9.)
for c,r in zip(Ccola,Rcola): Dt=np.minimum(Dt,np.linalg.norm(GP-c,axis=1)-r)
Dt=Dt.reshape(X.shape); del GP
D=smin(smin(smin(Dc,Dh,.06),Dp,.05),Dt,.04); D=ndi.gaussian_filter(D,.8); D=np.maximum(D,-Y)
D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
print('volumen',D.shape,flush=True)
def _mc(G,P):
  q=(P-lo)/h; return ndi.map_coordinates(G,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def sdf(P): return _mc(D,P)
def queParte(P):   # 0 caparazón, 1 cabeza y cuello, 2 patas, 3 colita
  Q=P.copy(); return np.argmin(np.stack([_mc(Dc,Q),_mc(Dh,Q),_mc(Dp,Q),_mc(Dt,Q)],1),1)
def grad(P,eps=2e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
V,F,_,_=marching_cubes(D,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
print('mediana',len(V),len(F),flush=True)
def rayo(P0,d):
  P=np.array(P0,float)[None]
  for _ in range(1500):
    dd=sdf(P)[0]
    if dd<2e-4: break
    P=P+np.array(d)*max(dd,1e-3)
  return P[0]
# ---------- ojitos ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Ls==4).astype(np.uint8)); j=1+int(np.argmax(st_[1:,4]))
ey=(Hs-1-ce_[j][1])*ss; ez=ZN-(Ws-1-ce_[j][0])*ss
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8)); js=[i for i in range(1,k_) if ce_[i][0]>cxf]; j=max(js,key=lambda i:st_[i,4]); er=np.sqrt(st_[j,4]/np.pi)*fx*1.35
Pe=proj(rayo([1.5,ey,ez],[-1,0,0])[None],6)[0]; ne=nrm(Pe[None])[0]*[.6,1,1]+[0,.1,.7]; ne/=np.linalg.norm(ne)
ex,ey,zc=Pe[0],Pe[1],Pe[2]-.01; print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores ----------
# orillita del caparazón: lo verde azulado de lado (de qué altura a qué altura)
_tr=np.full(Ws,np.nan)
for c in range(Ws):
  t=np.where(Ls[:,c]==14)[0]
  if len(t): _tr[c]=(Hs-1-t.min())*ss
_okr=np.isfinite(_tr); YR=suave(rellenar(_tr,~_okr),6)
yo=np.full(Ws,np.nan)
for c in range(Ws):
  o=np.where(Ls[:,c]==6)[0]
  if len(o): yo[c]=(Hs-1-o.min())*ss
_oko=np.isfinite(yo); yo=suave(rellenar(yo,~_oko),6)
def parte(P,i): return queParte(P)==i
def fPanza(P):
  y0=deZ(P[:,2],yo,cz,-1.); f=np.maximum((y0-P[:,1])*6,np.where(P[:,1]<y0+.06,(-nrm(P)[:,1]-.7)*.3,-1.))   # (lo de abajo de la orillita del caparazón no es pancita)
  return np.where(parte(P,0),f,-1.)
def fCaparazon(P):   # todo el caparazón arriba de la pancita (café arena). La orilla con la piel sale de qué tan cerca está cada parte (lisita, sin islitas)
  otra=np.minimum(np.minimum(_mc(Dh,P),_mc(Dp,P)),_mc(Dt,P)); return np.minimum((otra-_mc(Dc,P))*3,-fPanza(P))
# placas: lo azul marino visto desde arriba, con las orillas lisitas, solo arriba de la orillita
pl=cv2.GaussianBlur((Lt==16).astype(np.float32),(0,0),2.5)>.5
SDP=(ndi.distance_transform_edt(pl)-ndi.distance_transform_edt(~pl))*st
def fPlaca(P):
  u=cxt+P[:,0]/st; v=(ZN-P[:,2])/st; f=ndi.map_coordinates(SDP,[v,u],order=1,mode='nearest')-.012   # deja la costura clarita un poquito más ancha
  yr=deZ(P[:,2],YR,cz,9.); return np.minimum(np.minimum(np.where(parte(P,0),f,-1.),(P[:,1]-yr-.015)*3),-fPanza(P))
# uñitas: 3 en el frente de cada pie (de frente, dónde van de lado a lado)
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==11).astype(np.uint8)); UX=sorted([(ce_[i][0]-cxf)*fx for i in range(1,k_) if st_[i,4]>30 and ce_[i][0]>cxf])
_x0,_z0,_r0,_=PATAS[0]; UX=[u-_x0 for u in UX][:3] if len(UX)>=3 else [-.07,0,.07]
UN=[]
for x,z,r,_ in PATAS:
  for dx in UX: UN.append(rayo([x+dx,.05,z+1.],[0,0,-1]))
RU=max(.04,_r0*.2); print('uñitas',len(UN),'radio',round(RU,3))
def fUna(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return RU-np.min([np.linalg.norm((Q-u)*[1,1.3,1.6],axis=1) for u in UN],0)
# naricitas
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==5).astype(np.uint8)); js=[i for i in range(1,k_) if ce_[i][0]>cxf and st_[i,4]>10]
NAR=[rayo([(ce_[i][0]-cxf)*fx,(Hf-1-ce_[i][1])*fy,ZN+.4],[0,0,-1]) for i in js[:1]]; print('naricita',[n.round(3) for n in NAR])
def fNariz(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return .018-np.min([np.linalg.norm(Q-c,axis=1) for c in NAR],0)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fCaparazon,fPanza,fPlaca,fUna,fNariz]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fCaparazon')]=1; role[TV('fPanza')]=2; role[TV('fPlaca')]=3; role[TV('fUna')]=4; role[TV('fNariz')]=5
NR=6
V,F,role=juntar_orillas(V,F,role,tol=.003,lmax=.035)   # (con más no, en las patas salían triangulotes)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u_,inv=np.unique(Fr,return_inverse=True); Vr=V[u_]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*{0:2.4,1:.7,2:.8,3:1.}.get(ro,1.6)))   # la piel (patas, cuello, cabeza) con más: si no, las patas quedaban con triangulotes planos
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
_QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/_QS*32767)*_QS/32767
_ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
_ok=(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2]); print('triangulitos sin área quitados',int((~_ok).sum())); NF=NF[_ok]
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR))
# costura: al centro de la cabeza
zh=np.arange(ZH1-.06,ZH1-.06-(ZH1-ZH0)*.45,-.012); pts=np.array([rayo([0,2.,z],[0,-1,0]) for z in zh]); pts=pts[queParte(pts)==1]
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.004
seams=[pts[:,[2,1]].round(3).tolist()] if len(pts)>4 else []
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.01,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
json.dump({'patas':[[round(float(v),3) for v in (x,z,r,top)] for x,z,r,top in PATAS],'nota':'tortuguita #21: cada pata (x, z, radio, alto de arriba), en espejo para el otro lado'},open('out/huesos.json','w'))
