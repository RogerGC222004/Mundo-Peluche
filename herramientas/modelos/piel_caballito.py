# La piel nueva del caballito de mar (#36), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Paradito: el cuerpo en S sale rebanada por rebanada de arriba a abajo (de lado de dónde a dónde va, de frente qué tan ancho), con la cabeza
# redondita; el hocico de tubito (con la puntita cerrada: en la hoja traía un hoyito que parecía boquita), la coronita de 3 bolitas, la aletita
# de abanico en la espalda y la colita enroscada en espiral hacia atrás (en algunas vistas la IA la puso al frente: se usa la de lado; Roger, 18 dic)
# salen con la forma de lado y el grueso de frente. Colores (el juego le pone su color encima): cuerpo, pancita más clarita con 5 rayitas
# de sus anillitos, y la aletita aparte (se mueve). Sin boca. Igual de los dos lados. Los ojitos van aparte (los del mar).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_caballito.py 2400 12000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 2400; MID=int(sys.argv[2]) if len(sys.argv)>2 else 12000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
ALTO=1.3   # de la coronita a lo de abajo de la colita (como el de antes)
def sin_orillitas(L):
  m=L==16
  if not m.any(): return L
  _,(i,j)=ndi.distance_transform_edt(m,return_indices=True); return L[i,j]
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
Ls,Lf=[sin_orillitas(np.load(f'seg/C_{n}.npy').astype(int)) for n in ['perfil_der','frente']]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
CUE=[1,7,6]   # cabeza, cuerpo, pancita
rs0,rs1,_,_=ext(Ls>0); ss=ALTO/(rs1-rs0); rf0,rf1,_,_=ext(Lf>0); fs=ALTO/(rf1-rf0)
_,_,a,b=ext(np.isin(Ls,CUE)); CZ=(a+b)/2; _,_,a,b=ext(np.isin(Lf,CUE)); CXF=(a+b)/2
def yS(r): return 1.15-(r-rs0)*ss
def yF(r): return 1.15-(r-rf0)*fs
def zS(c): return (c-CZ)*ss
print('escalas lado %.5f frente %.5f'%(ss,fs))
h=.006; XM=(ext(Lf>0)[3]-ext(Lf>0)[2])/2*fs+.06
xs_=np.arange(-XM,XM+h/2,h); ys_=np.arange(yS(rs1)-.05,yS(rs0)+.05,h); zs_=np.arange(zS(0)-.05,zS(Ls.shape[1])+.05,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
# ---------- cuerpo: rebanadas de arriba a abajo ----------
zf=np.full(Ls.shape[0],np.nan); zb=np.full(Ls.shape[0],np.nan)
for r in range(Ls.shape[0]):
  c=np.where(np.isin(Ls[r],CUE+[4]))[0]
  if len(c): zf[r]=zS(c.max()); zb[r]=zS(c.min())   # (el cuerpo baja hasta su puntita, donde empieza la colita)
wf=np.full(Lf.shape[0],np.nan)
for r in range(Lf.shape[0]):
  c=np.where(np.isin(Lf[r],CUE))[0]
  if len(c): wf[r]=(c.max()-c.min())/2*fs
  if (Lf[r]==4).any(): c=np.where(np.isin(Lf[r],CUE+[4]))[0]; wf[r]=((c.max()-c.min())/2-9)*fs   # donde están los ojitos se mide con ellos y se les quita lo que sobresalen (rellenar derechito dejaba la cabeza en rombo)
ys_s=yS(np.arange(Ls.shape[0])); ys_f=yF(np.arange(Lf.shape[0])); oks=np.isfinite(zf); okf=np.isfinite(wf)
ZF=np.interp(ys_,ys_s[oks][::-1],suave(zf[oks],2)[::-1],left=np.nan,right=np.nan); ZB=np.interp(ys_,ys_s[oks][::-1],suave(zb[oks],2)[::-1],left=np.nan,right=np.nan)
WX=np.interp(ys_,ys_f[okf][::-1],suave(wf[okf],2)[::-1],left=0,right=0); _g=ndi.gaussian_filter1d(WX,6); WX=np.where(WX>0,np.maximum(WX,_g),WX)
_WXn=np.interp(ys_,ys_f[okf][::-1],suave(wf[okf],2)[::-1],left=np.nan,right=np.nan); _RZ=(ZF-ZB)/2
_k=np.where(np.isfinite(_WXn)&np.isfinite(_RZ))[0]; _j0=_k.min()   # abajo de lo que se ve de frente, el cuerpo sigue adelgazándose igual que de lado (antes quedaba cortado plano)
_m=np.isfinite(_RZ)&~np.isfinite(_WXn)&(np.arange(len(ys_))<_j0); WX[_m]=_RZ[_m]*(WX[_j0]/max(_RZ[_j0],1e-4))
fu=~np.isfinite(ZF)|(WX<.005); ZF[fu]=0; ZB[fu]=0
ZC=(ZF+ZB)/2; RZ=np.maximum((ZF-ZB)/2,1e-4); RX=np.maximum(WX,1e-4); vale=~fu
Dcue=con_signo(((np.abs(X)/RX[None,:,None])**2+((Z-ZC[None,:,None])/RZ[None,:,None])**2<=1)&vale[None,:,None])
print('cuerpo: alto %.3f, ancho %.3f, hondo %.3f'%(np.ptp(ys_[vale]),2*WX.max(),2*RZ.max()),flush=True)
def de_lado(M,grosor):   # bolitas por el centro de una forma de lado, aplanadas de lado a lado (en x=0)
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
  D=np.full(X.shape,.1,np.float32)
  for yy,zz,r in zip(yS(ys[k_]),zS(xs[k_]),dist[ys[k_],xs[k_]]*ss*1.05):
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03; c=np.array([0.,yy,zz])
    i0,i1=np.searchsorted(xs_,[-m,m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=(np.sqrt((X[i0:i1,j0:j1,k0:k1]/f)**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r)*f
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
def ancho_frente(parte): c=np.where((Lf==parte).any(0))[0]; return (c.max()-c.min())*fs if len(c) else .05
def metida(M,partes,px):   # la forma, crecida unos pixeles solo hacia adentro del cuerpo (para que quede bien unida)
  return M|(ndi.binary_dilation(M,iterations=px)&np.isin(Ls,partes))
Dhoc=de_lado(metida(Ls==13,CUE,12),ancho_frente(13))   # hocico de tubito
Dcor=de_lado(metida(Ls==2,CUE,10),min(.08,ancho_frente(2)))   # coronita
Dale=de_lado(metida(Ls==8,CUE,10),.035)   # aletita de la espalda
# la colita en espiral hacia atrás: un tubito redondito que sigue el centro de la colita de lado, desde la puntita de abajo del cuerpo
# hasta el centro de la espiral, adelgazándose (antes era la forma de lado aplanada y se veía cortada y chueca; Roger, 18 dic)
_mc_=mayor(Ls==10); _sk,_dt=medial_axis(_mc_,return_distance=True); _py,_px=np.where(_sk); _ix={(a,b):i for i,(a,b) in enumerate(zip(_py,_px))}
_cb=np.array(np.where(np.isin(Ls,CUE))).T; _bot=_cb[_cb[:,0].argmax()]   # la puntita de abajo del cuerpo
_vec=lambda i:[_ix[(_py[i]+a,_px[i]+b)] for a in (-1,0,1) for b in (-1,0,1) if (a or b) and (_py[i]+a,_px[i]+b) in _ix]
_i0=int(np.argmin(np.hypot(_py-_bot[0],_px-_bot[1])))
from collections import deque
_d=np.full(len(_py),-1); _pr=np.full(len(_py),-1); _d[_i0]=0; _q=deque([_i0])
while _q:
  i=_q.popleft()
  for j in _vec(i):
    if _d[j]<0: _d[j]=_d[i]+1; _pr[j]=i; _q.append(j)
_i=int(np.argmax(_d)); _cam=[]
while _i>=0: _cam.append(_i); _i=_pr[_i]
_cam=_cam[::-1][::4]
_tz=zS(_px[_cam]); _ty=yS(_py[_cam]); _tr=np.minimum(_dt[_py[_cam],_px[_cam]]*ss,ancho_frente(10)/2)*np.linspace(1,.55,len(_cam))
_jb=np.argmin(np.abs(ys_-yS(_bot[0]-45))); _p0=[0,float(ys_[_jb]),float(ZC[_jb])]   # (empieza adentro del cuerpo, un poquito arriba de su puntita)
_pts=np.vstack([_p0,np.stack([np.zeros(len(_cam)),_ty,_tz],1)]); _rs=np.r_[_tr[0]*1.1,_tr]
def tubito(pts,rads,n=120):
  D=np.full(X.shape,.1,np.float32); seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; seg/=seg[-1]; t=np.linspace(0,1,n)
  C=np.stack([np.interp(t,seg,pts[:,k]) for k in range(3)],1); Rr=np.interp(t,seg,rads)
  for c,r in zip(C,Rr):
    m=r+.02; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
Dcol=tubito(_pts,_rs)
print('colita: %d puntos, gruesa %.3f a %.3f'%(len(_cam),_rs.max(),_rs[-1]),flush=True)
D=smin(Dcue,Dhoc,.05); D=smin(D,Dcor,.02); D=smin(D,Dale,.03); D=smin(D,Dcol,.06)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[np.minimum(np.minimum(Dcue,Dhoc),np.minimum(Dcor,Dcol)),Dale]   # 0 todo, 1 la aletita (se mueve)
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
# ---------- ojitos saltones: de lado dónde están, encima de la piel y mirando hacia afuera de ella ----------
_e=mayor(Ls==4); _a,_b,_c,_d=ext(_e); EZ=zS((_c+_d)/2); EY=yS((_a+_b)/2); er=(_b-_a)/2*ss*1.1
Pe=proj(rayo([1.,EY,EZ],[-1,0,0])[None],6)[0]; ne=nrm(Pe[None])[0]; Pe=Pe+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores: pancita (de lado y de frente) con 5 rayitas de anillitos, y la aletita aparte ----------
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
_dPs=distancia(Ls==6,ss,3); _dPf=distancia(Lf==6,fs,3)
def lado(G,P): return ndi.map_coordinates(G,[rs0+(1.15-P[:,1])/ss,CZ+P[:,2]/ss],order=1,mode='nearest')
def frente(G,P): return ndi.map_coordinates(G,[rf0+(1.15-P[:,1])/fs,CXF+P[:,0]/fs],order=1,mode='nearest')
_yy=np.where((Ls==6).any(1))[0]; YP0,YP1=yS(_yy.max()),yS(_yy.min()); YL=np.linspace(YP0,YP1,7)[1:-1]   # 5 rayitas parejitas
def fPanza(P):
  n=nrm(P); q=queParte(P); f=np.full(len(P),-1.)
  f=np.where(np.abs(n[:,0])>.3,np.maximum(f,lado(_dPs,P)),f)
  f=np.where(n[:,2]>.3,np.maximum(f,frente(_dPf,P)),f)
  return np.where(q==0,f,-1.)
def fLinea(P): return np.minimum(fPanza(P),.008-np.min(np.abs(P[:,1][:,None]-YL[None,:]),1))
def fAleta(P): return np.where(queParte(P)==1,.05,-1.)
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
P,NF,RB=colorear(V,F,[fPanza,fLinea,fAleta],[('fPanza',1),('fLinea',2),('fAleta',3)],4,TRI/2,{0:2.2,1:1.1,2:1.6,3:1.2},proj)   # 0 cuerpo, 1 pancita, 2 rayitas, 3 aletita
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]]); n0=len(P)-len(m2)
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
C0=np.array([0,0,float(ZC[vale].mean())])
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=4),'centro',C0.round(3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'caballito de mar #36: una sola pieza; la aletita de la espalda se mueve con el juego (aw=1)','alto':ALTO,'rayitas_y':[round(float(v),3) for v in YL]},open('out/huesos.json','w'))
