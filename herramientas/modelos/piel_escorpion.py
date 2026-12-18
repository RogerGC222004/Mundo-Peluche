# Una sola piel suave para el escorpión del desierto (#20), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Cada parte sale de la vista donde mejor se ve:
#  - cuerpo y cabeza: por rebanadas (de lado el alto de cada rebanada, desde arriba el ancho), como la lagartija
#  - cola y aguijón de gotita: de lado (bolitas a lo largo del centro de la cola, tan gorditas como la cola en ese punto, con un pliegue suave
#    en cada costura del mapa)
#  - 8 patitas, 2 bracitos y 2 pinzas: desde arriba (bolitas a lo largo del centro de cada una), y la altura de cada punto de frente
# Colores: café anaranjado, pancita crema (orilla derechita) y rayitas café oscuro en el lomo. Va en espejo (las dos mitades iguales).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_escorpion.py 6000 30000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 6000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 30000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LT=.9; ZN=.5   # de la puntita de las pinzas a lo de más atrás de la cola, y dónde quedan las puntitas de las pinzas
Ls=np.load('seg/C_perfil_der.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int); Lf=np.load('seg/C_frente.npy').astype(int)
def limpiar(L):   # el mapa trae rayitas: las costuras de patitas y cola (azul marino) y puntitos negros sueltos. Se van con lo de al lado,
  # menos las rayitas del lomo (azul marino junto al cuerpo azul) y los dos ojitos grandes
  L=L.copy(); k,cc,stt,_=cv2.connectedComponentsWithStats((L==4).astype(np.uint8)); grandes=[i for i in range(1,k) if stt[i,4]>.3*stt[1:,4].max()]
  malo=((L==4)&~np.isin(cc,grandes))|(L==16); idx=ndi.distance_transform_edt(malo,return_distances=False,return_indices=True); L2=L[idx[0],idx[1]]
  raya=(L==16)&np.isin(L2,[6,7]); L2[raya]=16; return L2,(L==16)&~raya
Ls,COSs=limpiar(Ls); Lt,COSt=limpiar(Lt); Lf,COSf=limpiar(Lf)
Hs,Ws=Ls.shape; ss=LT/(Ws-1); Ht,Wt=Lt.shape; st=LT/(Ht-1); Hf,Wf=Lf.shape; fy=(Hs-1)*ss/(Hf-1); fx=(Wt-1)*st/(Wf-1)
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def rellenar(v,malo):
  i=np.arange(len(v)); ok=~malo&np.isfinite(v); return np.interp(i,i[ok],v[ok])
def deZ(z,arr,zarr,fuera=np.nan): o=np.argsort(zarr); return np.interp(z,zarr[o],arr[o],left=fuera,right=fuera)
cz=ZN-(Ws-1-np.arange(Ws))*ss; zr=ZN-np.arange(Ht)*st
TR=[1,4,6,7,16]; EXT=[8,9,10]
# ---------- de lado: alto del cuerpo y la cabeza ----------
yt=np.full(Ws,np.nan); yb=np.full(Ws,np.nan); yo=np.full(Ws,np.nan); mb=np.zeros(Ws,bool)
for c in range(Ws):
  col=Ls[:,c]; t=np.where(np.isin(col,TR))[0]
  if not len(t): continue
  yt[c]=(Hs-1-t.min())*ss; yb[c]=(Hs-1-t.max())*ss
  if np.isin(col[t.max()+1:t.max()+6],EXT).any(): mb[c]=True   # una patita tapa la pancita
  o=np.where(col==6)[0]
  if len(o): yo[c]=(Hs-1-o.min())*ss
tiene=np.isfinite(yt); ZT0,ZT1=cz[tiene].min(),cz[tiene].max()
yt=suave(rellenar(yt,~tiene),3); yb=suave(rellenar(yb,mb|~tiene),4)
_to=np.isfinite(yo); yo=suave(rellenar(yo,~_to|mb),6)
# ---------- desde arriba: ancho ----------
TA=[1,7,16,12,15]   # (la cola va encima del lomo: tapa el centro pero no las orillas)
_cx=[]
for r in range(Ht):
  q=np.where(np.isin(Lt[r],[1,7,16]))[0]
  if len(q): _cx.append((q.min()+q.max())/2)
cxt=float(np.median(_cx))
wt=np.full(Ht,np.nan); mt=np.zeros(Ht,bool)
for r in range(Ht):
  q=np.where(np.isin(Lt[r],[1,7,16,4]))[0]
  if not len(q): mt[r]=True; continue
  wt[r]=max(q.max()-cxt,cxt-q.min())*st
  a,b=q.min(),q.max()
  if np.isin(Lt[r,max(0,a-4):a],EXT).any() or np.isin(Lt[r,b+1:b+5],EXT).any() or (Lt[r]==4).any(): mt[r]=True   # una patita, un bracito o un ojito tapa la orilla
wt=suave(rellenar(wt,mt),3)
_q=np.where(np.isin(Lf,[1,7,6]).any(0))[0]; cxf=float(np.median([(np.where(np.isin(Lf[r],[1,6]))[0].min()+np.where(np.isin(Lf[r],[1,6]))[0].max())/2 for r in range(Hf) if np.isin(Lf[r],[1,6]).any()]))
print('escalas lado %.5f arriba %.5f frente %.5f %.5f'%(ss,st,fx,fy))
# ---------- volumen ----------
h=.005; lo=np.array([-(Wt-1)*st/2-.06,-.012,ZN-LT-.04]); hi=-lo*[1,0,0]+[0,(Hs-1)*ss+.04,ZN+.04]
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]; _nx=int(np.ceil(-lo[0]/h)); xs_=h*np.arange(-_nx,_nx+1); lo[0]=xs_[0]   # x parejita de los dos lados (para el espejo)
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
YT=deZ(zs_,yt,cz,0); YB=deZ(zs_,yb,cz,0); WW=deZ(zs_,wt,zr,0); fuera=(zs_<ZT0)|(zs_>ZT1); YT[fuera]=0; YB[fuera]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WW,1e-4); vivo=(YT-YB>.006)&(WW>.004)
tronco=(((np.abs(X)/RX[None,None,:])**2.3+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2.3)<=1)&vivo[None,None,:]
def con_signo(M): return (ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h
Dt=con_signo(tronco)
def esferas(C,R,sy=1.,cap=.06):   # distancia a muchas bolitas (centro C, radio R), aplanadas de arriba a abajo si sy<1
  D=np.full(X.shape,cap,np.float32)
  for c,r in zip(C,R):
    m=r/min(sy,1)+.04; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+((Y[i0:i1,j0:j1,k0:k1]-c[1])/sy)**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d*min(sy,1) if sy<1 else d)
  return D
# ---------- cola y aguijón (de lado) ----------
def eje(M):   # el centro de una mancha y qué tan gordita es en cada punto
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); return ys,xs,dist[ys,xs]
cola=ndi.binary_closing(Ls==12,iterations=2)
costuras=ndi.binary_dilation(COSs&(Ls==12),iterations=3)
ys,xs,rr=eje(cola); keep=rr>3; ys,xs,rr=ys[keep],xs[keep],rr[keep]
rr=rr*np.where(costuras[ys,xs],.86,1.)   # pliegue suave en cada costura (bolitas infladas en fila)
CC=np.stack([np.zeros(len(ys)),(Hs-1-ys)*ss,ZN-(Ws-1-xs)*ss],1); Dc=esferas(CC,rr*ss)
ys,xs,rr=eje(Ls==15); keep=rr>2; CA=np.stack([np.zeros(keep.sum()),(Hs-1-ys[keep])*ss,ZN-(Ws-1-xs[keep])*ss],1); Da=esferas(CA,rr[keep]*ss)
print('cola',len(CC),'bolitas, aguijón',len(CA))
# ---------- patitas, bracitos y pinzas (desde arriba; la altura de frente) ----------
def ancho_cuerpo(z): return float(deZ(z,wt,zr,0))
def alto_lado(lb):   # el centro de lo de ese color de lado, para cada z (bracitos y pinzas)
  o=np.full(Ws,np.nan)
  for c in range(Ws):
    r=np.where(Ls[:,c]==lb)[0]
    if len(r): o[c]=(Hs-1-(r.min()+r.max())/2)*ss
  ok=np.isfinite(o); return cz[ok],suave(o[ok],5)
Dl=np.full(X.shape,.06,np.float32); RT=Lt.copy(); RT[:,:int(np.ceil(cxt))]=0   # solo el lado derecho de la foto (luego espejo)
# patitas: cada una sale del cuerpo un poquito hacia arriba hasta la rodilla y de ahí baja al piso (como la foto de frente)
_cc,_n=ndi.label(RT==8)
for i in range(1,_n+1):
  m=_cc==i
  if m.sum()<150: continue
  sk,dist=medial_axis(m,return_distance=True); ys,xs=np.where(sk); rr=dist[ys,xs]; keep=rr>2; ys,xs,rr=ys[keep],xs[keep],rr[keep]
  x=(xs-cxt)*st; z=ZN-ys*st; r=rr*st*1.2; zm=z.mean(); xb=ancho_cuerpo(zm)*.8; xt=x.max()   # un poquito más gorditas (en la foto se ven rellenitas)
  ok=x>xb; x,z,r=x[ok],z[ok],r[ok]
  ysh=float((deZ(zm,yt,cz,0)+deZ(zm,yb,cz,0))/2-.25*(deZ(zm,yt,cz,0)-deZ(zm,yb,cz,0))/2)
  t=np.clip((x-xb)/max(xt-xb,.02),0,1); k1=np.clip(t/.45,0,1); k2=np.clip((t-.45)/.55,0,1); s1=k1*k1*(3-2*k1); s2=k2*k2*(3-2*k2)
  y=np.where(t<.45,ysh+.015*s1,(ysh+.015)*(1-s2)+r*s2); y=np.maximum(y,r)
  Dl=np.minimum(Dl,esferas(np.stack([x,y,z],1),r))
  print('patita z %.2f'%zm,len(x),'bolitas, hombro y %.3f, del cuerpo %.3f a la puntita %.3f'%(ysh,xb,xt))
for lb,sy in ((9,1.),(10,.8)):   # bracitos y pinzas: la altura de lado
  ys,xs,rr=eje(RT==lb); keep=rr>2; ys,xs,rr=ys[keep],xs[keep],rr[keep]
  x=(xs-cxt)*st; z=ZN-ys*st; r=rr*st
  az,ay=alto_lado(lb); o=np.argsort(az); y=np.interp(z,az[o],ay[o]); y=np.maximum(y,r*sy)
  Dl=np.minimum(Dl,esferas(np.stack([x,y,z],1),r,sy))
  print('parte',lb,len(x),'bolitas, alto %.3f a %.3f'%(y.min(),y.max()))
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
Dl=np.minimum(Dl,Dl[::-1])   # espejo
Dcola=smin(Dc,Da,.015)
D=smin(smin(Dt,Dl,.025),Dcola,.03); D=ndi.gaussian_filter(D,.8); D=np.maximum(D,-Y)
D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
print('volumen',D.shape,flush=True)
def _mc(G,P):
  q=(P-lo)/h; return ndi.map_coordinates(G,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def sdf(P): return _mc(D,P)
def queParte(P):   # 0 cuerpo, 1 patitas/bracitos/pinzas, 2 cola
  return np.argmin(np.stack([_mc(Dt,P),_mc(Dl,P),_mc(Dcola,P)],1),1)
def grad(P,eps=1e-3):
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
  for _ in range(800):
    dd=sdf(P)[0]
    if dd<1e-4: break
    P=P+np.array(d)*max(dd,5e-4)
  return P[0]
# ---------- ojitos (de frente: dónde y qué tan grandes, de lado: qué tan adelante) ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8)); js=[i for i in range(1,k_) if ce_[i][0]>cxf and st_[i,4]>100]; j=max(js,key=lambda i:st_[i,4])
ex=(ce_[j][0]-cxf)*fx; ey=(Hf-1-ce_[j][1])*fy; er=np.sqrt(st_[j,4]/np.pi)*(fx+fy)/2
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Ls==4).astype(np.uint8)); j=1+int(np.argmax(st_[1:,4])); ez=ZN-(Ws-1-ce_[j][0])*ss
Pe=proj(np.array([[ex,ey,ez]]),8)[0]; ne=nrm(Pe[None])[0]*[.6,1,1]+[0,.1,.7]; ne/=np.linalg.norm(ne)
ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004; print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores ----------
_zh=cz[np.isin(Ls,[1]).any(0)]; ZH0=_zh.min()   # donde empieza la cabeza (ahí ya no van rayitas)
def enCuerpo(P): return queParte(P)==0
def fPanza(P):
  y0=deZ(P[:,2],yo,cz,-1.); f=np.maximum((y0-P[:,1])*8,np.where(P[:,2]<ZH0,(-nrm(P)[:,1]-.6)*.3,-1.))   # abajo de la cabeza va del color del cuerpo, como la foto
  return np.where(enCuerpo(P)&(P[:,2]>ZT0)&(P[:,2]<ZT1),f,-1.)
# rayitas del lomo: las rayitas azul marino del cuerpo vistas de lado (cada una le da la vuelta al lomo)
_alto=np.isin(Ls,[6,7,16]).sum(0); RAY=[]; _c=np.where((Ls==16).sum(0)>.3*np.maximum(_alto,1))[0]   # (solo las rayitas que cruzan el cuerpo de arriba a abajo, no la orillita)
if len(_c):
  for g in np.split(_c,np.where(np.diff(_c)>2)[0]+1):
    RAY.append((float(cz[g].mean()),max(len(g)*ss/2,.006)))
print('rayitas del lomo',len(RAY),[round(z,3) for z,_ in RAY])
def fRaya(P):
  f=np.full(len(P),-1.)
  for z,hw in RAY: f=np.maximum(f,(hw*.8-np.abs(P[:,2]-z)))
  return np.minimum(np.minimum(np.where(enCuerpo(P)&(P[:,2]<ZH0),f,-1.),-fPanza(P)),(ZH0-P[:,2]))
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fPanza,fRaya]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fPanza')]=1; role[TV('fRaya')]=2
qp=queParte(V[F].mean(1)); role[(role==0)&(qp==1)]=3   # patitas y pinzas aparte (mismo color) para darles más triangulitos
NR=4
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u_,inv=np.unique(Fr,return_inverse=True); Vr=V[u_]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1.8 if ro==3 else 1 if ro in (0,1) else 2)))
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
# costura: al centro de la cabeza (de la frente a la nuca)
zh=np.arange(_zh.max()-.03,ZH0+.01,-.006); pts=np.array([rayo([0,1.,z],[0,-1,0]) for z in zh]); pts=pts[queParte(pts)==0]
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
seams=[pts[:,[2,1]].round(3).tolist()] if len(pts)>4 else []
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
json.dump({'cola':CC[::4].round(3).tolist(),'nota':'escorpión #20: centro de la cola (x, y, z), para moverla más adelante'},open('out/huesos.json','w'))
