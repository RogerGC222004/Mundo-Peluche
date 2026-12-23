# Una sola piel suave del gusanito de queso (criatura de la Luna de queso, v315): cabeza grande levantada, 4 pancitas pegaditas (amarilla, anaranjada,
# amarilla, anaranjada) que se van haciendo chiquitas, 2 antenitas con su bolita anaranjada y hoyitos de queso hundiditos. Son bolas claras, así que las
# medidas salen directo del mapa de partes (sin ajustar_huesos): alto y largo del perfil derecho; ancho, a la mitad entre el frente (o atrás) y arriba, porque
# la IA dibujó el frente más ancho. Deja también los huesitos (gusano_huesos_anim.json): cada pancita con el suyo.
# Uso (en la carpeta con mapa.jpg y seg/): python3 piel_gusano.py 6000 30000 → out/piel.json y out/huesos_anim.json
import numpy as np,json,sys,base64,os,cv2
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 6000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 30000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
Ls=np.load('seg/C_perfil_der.npy').astype(int); HS,WS=Ls.shape
Y=lambda v:(HS-v)/HS          # del renglón del perfil a la altura (el gusanito mide 1 de alto, con antenitas)
Z=lambda u:(u-WS/2)/HS        # de la columna del perfil a qué tan adelante
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
def bola(c,r,p=2.):   # óvalo; con p más grande, más llenito (como cojín)
  c=np.array(c,float); r=np.array(r,float)
  def f(P):
    q=np.abs(P-c)/r+1e-9; k0=(q**p).sum(1)**(1/p); g=(q**(p-1))/r/k0[:,None]**(p-1); return (k0-1)/np.maximum(np.linalg.norm(g,axis=1),1e-6)
  return f
def cono(P,A,B,ra,rb):
  ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
PZ=[]
def add(n,f,k): PZ.append((n,f,k))
# pancitas: (columna del centro, medio largo, renglón de arriba, medio ancho, qué tan llenita). Un poquito más largas que su mancha para que se encimen y quede el pliegue
SEG=[('seg1',459,112,297,.246,2.25),('seg2',290,88,304,.233,2.2),('seg3',159,82,327,.200,2.15),('seg4',61,62,370,.141,2.)]
CS={}
for n,u,du,v,rx,p_ in SEG:
  top=Y(v); base=-.025; c=[0,(top+base)/2,Z(u)]; r=[rx,(top-base)/2,du/HS]; CS[n]=(np.array(c),np.array(r)); add(n,bola(c,r,p_),.014)
CH=np.array([0,Y(220),Z(523)]); RH=np.array([.294,.262,.279]); add('cabeza',bola(CH,RH,2.1),.03)
BC=np.array([.218,Y(31),Z(546)]); RB_=.064; BA=np.array([.135,.765,Z(515)]); BA=BA+(CH-BA)*.12
add('antena',lambda P:cono(P,BA,BC,.034,.028),.03); add('bola',lambda P:np.linalg.norm(P-BC,axis=1)-RB_,.01)
NM=[z[0] for z in PZ]
def todas(P): return np.stack([z[1](P) for z in PZ],1)
HOL=np.zeros((0,4))
def hoyos(P): return np.min(np.linalg.norm(P[:,None,:]-HOL[None,:,:3],axis=2)-HOL[None,:,3],1)
def sdf_der(P):
  D=todas(P); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return smax(d,-hoyos(P),.004) if len(HOL) else d
def sdf(P): Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return smax(sdf_der(Q),-P[:,1],.045)   # el piso, con la orilla redondita (sin esquinas)
def isPart(P,names):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); D=todas(Q); m=np.array([n in names for n in NM]); return D[:,~m].min(1)-D[:,m].min(1)
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3): dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
def rayo(P0,d):
  P=np.array([P0],float); d=np.array(d,float)
  for _ in range(600):
    q=sdf(P)[0]
    if q<1e-4: return P[0]
    P+=d*max(q*.7,1e-4)
  return None
# hoyitos: solo del perfil derecho (juntar vistas los repetía) y solo las manchas redonditas (lo demás son orillas entre colores)
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Ls==16).astype(np.uint8),8); _H=[]
for j in range(1,k_):
  x,y,w,h_,a=st_[j]
  if a<300 or a<.5*w*h_: continue
  p=rayo([1.,Y(cen_[j][1]),Z(cen_[j][0])],[-1,0,0]); r=max(w,h_)/2/HS*.97; n=nrm(p[None])[0]; _H.append([*(p+n*r*.8),r*1.28])
HOL=np.array(_H); print('hoyitos',len(HOL),'por lado')
def fNar(P): return isPart(P,['seg2','seg4'])      # las pancitas anaranjadas: la orilla queda justo en el pliegue
def fHoyo(P): Q=np.c_[np.abs(P[:,0]),P[:,1:]]; return np.max(HOL[None,:,3]+.002-np.linalg.norm(Q[:,None,:]-HOL[None,:,:3],axis=2),1)
def fBola(P): return isPart(P,['bola'])
lo=np.array([-.36,-.01,-.72]); hi=np.array([.36,1.04,.72]); h=.006
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape(len(xs_),len(ys_),len(zs_))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
# ojos saltones: del tamaño de la hoja, pegados a la cabeza y mirando hacia donde mira la tela (un poco más al frente)
Lf=np.load('seg/C_frente.npy').astype(int); sF=1/Lf.shape[0]; ys,xs=np.where((Lf==4)&(np.arange(Lf.shape[1])[None,:]>Lf.shape[1]/2))
ex=(xs.mean()-Lf.shape[1]/2)*sF*.95; er=np.sqrt(len(xs)/np.pi)*sF*.97; ey=float(Y(np.where(Ls==4)[0].mean())); Pe=rayo([ex,ey,1.2],[0,0,-1]); ne=nrm(Pe[None])[0]+[0,0,.35]; ne/=np.linalg.norm(ne); ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004
print('ojos',np.round([ex,ey,zc,er],3),'mira',ne.round(2))
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fNar,fHoyo,fBola]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fNar')]=1; role[TV('fHoyo')]=2; role[TV('fBola')]=3
NR=4
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro==0 else 1.5 if ro==1 else 2.5)))   # los hoyitos y las bolitas con más detalle
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
_QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/_QS*32767)*_QS/32767   # (se revisa ya empacado: al redondear, un triangulito muy chiquito puede quedar sin área)
_ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
_ok=(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2]); print('triangulitos sin área quitados',int((~_ok).sum()))
NF=NF[_ok]   # (un triangulito sin área hacía que el ojito saltón se acomodara mal: el juego lo busca en cada triángulo; Roger lo vio junto a la nariz)
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR))
# costura del centro: por la carita, la coronilla, la nuca y todo el lomo
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(fHoyo(pts)<-.006)&(pts[:,1]>.12)&(nrm(pts)[:,1]>-.55)
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur:
  if runs and keep[0] and runs[0][0]==0: runs[0]=cur+runs[0]
  else: runs.append(cur)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>25]
print('costuras',[len(s) for s in seams])
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
# ---------- huesitos: cada pancita con el suyo (todas cuelgan de la primera, para que la ola las mueva de lado), la cabeza en el cuello y las antenitas ----------
I=np.eye(3).ravel().tolist(); f4=lambda v:[round(float(x),4) for x in v]; _u=(BC-BA)/np.linalg.norm(BC-BA)
bones=[['cuerpo',*f4(CS['seg1'][0]),-1],['cabeza',0,.42,round(float(CH[2]-.06),4),0]]+[[n,*f4(CS[n][0]),0] for n in ('seg2','seg3','seg4')]+[['antena_d',*f4(BA),1],['antena_i',*f4(BA*[-1,1,1]),1]]
blobs=[[0,*f4(CS['seg1'][0]),*f4(CS['seg1'][1]),*I],[1,*f4(CH),*f4(RH),*I]]+[[k+2,*f4(CS[n][0]),*f4(CS[n][1]),*I] for k,n in enumerate(('seg2','seg3','seg4'))]
for k,sx in ((5,1),(6,-1)):
  u=_u*[sx,1,1]; v=np.cross(u,[0,0,1.]); v/=np.linalg.norm(v); M=np.stack([u,v,np.cross(u,v)],1); L=np.linalg.norm(BC-BA)/2+RB_
  blobs.append([k,*f4(((BA+BC)/2+_u*RB_*.5)*[sx,1,1]),*f4([L,.075,.075]),*[round(float(x),5) for x in M.ravel()]])
json.dump({'bones':bones,'blobs':blobs},open('out/huesos_anim.json','w'),separators=(',',':'))
