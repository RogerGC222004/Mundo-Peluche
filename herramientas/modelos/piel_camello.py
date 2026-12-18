# El camello del desierto en piezas suaves que encajan (el juego mueve las patas al caminar y tú te sientas en la silla):
#   cuerpo: cuerpo con joroba, cuello (sale del dibujo del cuello visto de lado), cabeza con hocico clarito y naricitas, orejitas, pechito clarito,
#           colita con su borla, la silla (cojín rojo con lo de arriba amarillo) y una mantita azul de cada lado pegadita a la joroba. Costura al centro.
#   pata de adelante y pata de atrás: cada una sale de juntar su silueta de frente (o de atrás) y de lado, renglón por renglón, con su pezuña.
# Uso (en la carpeta del ajuste, con mapa.jpg y seg/): python3 piel_camello.py huesos.json 7000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 2600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 16000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_camello.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_camello.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; cxf=_g['cx']; TB=_g['TB']; HZ0=_g['HZ0']
HB={p['n']:p for p in H}
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def hb(n): p=HB[n]; return np.array(p['c'],float),np.array(p['r'],float),Rot.from_euler('XYZ',p['e']).as_matrix()
C_={n:np.load(f'seg/C_{n}.npy').astype(int) for n in ['frente','atras','perfil_der','perfil_izq','arriba','abajo']}
Lf,Ls=C_['frente'],C_['perfil_der']; sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
# ---------- las piezas: (nombre, función de distancia, qué tan suave se une) ----------
PZ=[]; ESPEJO=[True]; PISO=[True]; TECHO=[None]
def todas(P): return np.stack([z[1](P) for z in PZ],1)
def sdf_raw(P):
  D=todas(P); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def sdf(P):
  Q=P.copy()
  if ESPEJO[0]: Q[:,0]=np.abs(Q[:,0])
  d=sdf_raw(Q)
  if TECHO[0] is not None: d=np.maximum(d,P[:,1]-TECHO[0])   # el cuerpo no se asoma por arriba del sombrero
  return np.maximum(d,-P[:,1]) if PISO[0] else d
def isPart(P,names):
  Q=P.copy()
  if ESPEJO[0]: Q[:,0]=np.abs(Q[:,0])
  D=todas(Q); m=np.array([z[0] in names for z in PZ]); return D[:,~m].min(1)-D[:,m].min(1)
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
def rayo(P0,d):   # de un punto, derechito hasta pegar con la tela
  P=np.array([P0],float); d=np.array(d,float)
  for _ in range(600):
    s=sdf(P)[0]
    if s<1e-4: return P[0]
    P=P+d*max(s,1e-4)
    if np.abs(P).max()>3: return None
  return None
exec(open(os.path.join(AQUI,'cortes.py')).read())
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def pieza(nombre,CAMPOS,ROLES,lo,hi,tri,mid,h=.006,chicas=(),fch=2.5):
  xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
  G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape(len(xs_),len(ys_),len(zs_))
  V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
  if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
  c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=mid,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
  if ESPEJO[0]: V,F=mitad(V,F)
  if CAMPOS: V,F=afinar(V,F,CAMPOS,proj,2)
  VAL={}
  for f in CAMPOS: V,F=split(V,F,f,VAL)
  role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
  for k,f in enumerate(CAMPOS): role[TV(f.__name__)]=ROLES[k]
  NR=max([0]+list(ROLES))+1
  if CAMPOS: V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
  area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
  for ro in range(NR):
    Fr=F[role==ro]
    if not len(Fr): continue
    u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
    T_=max(24,int(tri*(.5 if ESPEJO[0] else 1)*area[role==ro].sum()/area.sum()*(fch if ro in chicas else 1)))
    S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
    Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
  if len(Ps)>1: _pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; Fs=[f_ for _,f_ in _pp]
  _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for f_,o_ in zip(Fs,_o)]
  P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
  if ESPEJO[0]:
    P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
    mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
  QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/QS*32767)*QS/32767   # (se revisa ya empacado: un triangulito sin área confunde al juego)
  _ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
  NF=NF[(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
  N=nrm(P); print(nombre,len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR),flush=True)
  buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  np.savez(f'out/{nombre}.npz',P=P,F=NF,R=RB)
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()},P,NF
def costura(plano,keep,lo,hi,paso=.004,z0=0.,malla=None):   # el corte de la tela con un plano (x=0 o z=0): una línea 3D por cada tramo que se queda
  if plano=='x': a0,a1,b0,b1=lo[1],hi[1],lo[2],hi[2]; mk=lambda A,B:np.stack([np.zeros(A.size),A.ravel(),B.ravel()],1)
  else: a0,a1,b0,b1=lo[1],hi[1],lo[0],hi[0]; mk=lambda A,B:np.stack([B.ravel(),A.ravel(),np.full(A.size,z0)],1)
  aa=np.arange(a0,a1,paso); bb=np.arange(b0,b1,paso); AA,BB=np.meshgrid(aa,bb,indexing='ij'); sl=sdf(mk(AA,BB)).reshape(AA.shape)
  cs=max(find_contours(sl,0),key=len); pts=mk(a0+cs[:,0]*paso,b0+cs[:,1]*paso); pts=proj(pts)
  if malla is not None: TM=trimesh.Trimesh(malla[0],malla[1],process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028   # pegadita a la tela ya ligera (si no, flota donde la tela tiene caritas planas)
  else: pts=pts+nrm(pts)*.0028
  k=keep(pts); runs=[];cur=[]
  for i in range(len(pts)):
    if k[i]: cur.append(i)
    elif cur: runs.append(cur); cur=[]
  if cur:
    if runs and k[0] and runs[0][0]==0: runs[0]=cur+runs[0]
    else: runs.append(cur)
  return [pts[r][::5].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>25]
def manchas(vistas,lab,acepta,fr=.95,minpx=30,sep=.8):   # cada manchita del mapa (en esas vistas) se vuelve un circulito sobre la tela: [(centro, radio)]
  out=[]
  for n in vistas:
    M=(C_[n]==lab).astype(np.uint8); k_,cc_,st_,cen_=cv2.connectedComponentsWithStats(M,8); h_,w_=M.shape
    for j in range(1,k_):
      if st_[j,4]<minpx: continue
      ys,xs=np.where(cc_==j); pts=np.stack([xs,ys],1).astype(np.float32); (cu,cv),(A,B),_=cv2.fitEllipse(pts) if len(pts)>=5 else ((cen_[j][0],cen_[j][1]),(4,4),0)
      if n=='frente': s_=SC[n]; P0,d=[(cu-cF)*s_,(h_-cv)*s_,2.],[0,0,-1.]
      elif n=='atras': s_=SC[n]; P0,d=[-(cu-cxf(C_[n]))*s_,(h_-cv)*s_,-2.],[0,0,1.]
      elif n=='perfil_der': s_=SC[n]; P0,d=[-2.,(h_-cv)*s_,(cu-w_/2)*s_],[1.,0,0]
      elif n=='perfil_izq': s_=SC[n]; P0,d=[2.,(h_-cv)*s_,-(cu-w_/2)*s_],[-1.,0,0]
      else: kx,kz,ux,vz=TB[n]; s_=(kx+kz)/2; P0,d=[-(cu-ux)*kx,2.,(vz-cv)*kz+HZ0],[0,-1.,0]
      p=rayo(P0,d)
      if p is None: continue
      nn=nrm(p[None])[0]
      if -nn@np.array(d)<.35 or not acepta(p): continue
      out.append((p,max(A,B)/2*s_*fr))
  out.sort(key=lambda q:-q[1]); keep=[]
  for p,r in out:
    if all(np.linalg.norm(p-q)>(r+rq)*sep for q,rq in keep): keep.append((p,r))
  return keep
def campo(lista):   # el circulito: positivo adentro (radio menos la distancia al centro)
  C=np.array([p for p,_ in lista]); R=np.array([r for _,r in lista])
  def f(P): return (R[None,:]-np.linalg.norm(P[:,None,:]-C[None,:,:],axis=2)).max(1)
  return f

def esqueleto(M,s_,W2,H_):   # el caminito por en medio de una mancha vista de lado (de su punta más baja a la más lejana), con su grueso
  from skimage.morphology import skeletonize
  from collections import deque
  k_,cc_,st_,_=cv2.connectedComponentsWithStats(M.astype(np.uint8),8); M=cc_==(1+np.argmax(st_[1:,4])); M=ndi.binary_fill_holes(M)
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),3)>.5; dist=ndi.distance_transform_edt(M); sk=skeletonize(M)
  yy,xx=np.where(sk); PTS=list(zip(xx.tolist(),yy.tolist())); idx=set(PTS)
  nb=lambda p:[(p[0]+dx,p[1]+dy) for dx in (-1,0,1) for dy in (-1,0,1) if (dx or dy) and (p[0]+dx,p[1]+dy) in idx]
  def bfs(a):
    prev={a:None}; q=deque([a]); last=a
    while q:
      p=q.popleft(); last=p
      for n_ in nb(p):
        if n_ not in prev: prev[n_]=p; q.append(n_)
    return prev,last
  _,e1=bfs(max(PTS,key=lambda p:p[1])); prev,e2=bfs(e1)   # los dos extremos más lejanos
  path=[]; p=e2
  while p is not None: path.append(p); p=prev[p]
  path=np.array(path[::-1],float)
  zz=ndi.gaussian_filter1d((path[:,0]-W2)*s_,3); yv=ndi.gaussian_filter1d((H_-path[:,1])*s_,3); rr=ndi.gaussian_filter1d(np.array([dist[int(v),int(u)] for u,v in path])*s_,4)
  k=np.arange(0,len(path),5); k=np.append(k,len(path)-1)
  return np.stack([np.zeros(len(k)),yv[k],zz[k]],1),rr[k]
def tubo(CP,CR,KX=1.):   # palitos que se afinan, juntos en una sola pieza (más ancho o angosto a lo ancho con KX)
  def f(P):
    Q=P.copy(); Q[:,0]/=KX
    return np.min(np.stack([cono(Q,CP[i],CP[i+1],CR[i],CR[i+1]) for i in range(len(CP)-1)],1),1)*min(KX,1)
  return f
def cono(P,A,B,ra,rb):
  ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def largo(CP,CR,KX=1.):   # qué tan lejos de la punta de inicio está cada punto, siguiendo el tubo
  SEGL=np.linalg.norm(CP[1:]-CP[:-1],axis=1); SAC=np.concatenate([[0],np.cumsum(SEGL)])
  def f(P):
    Q=P.copy(); Q[:,0]/=KX; best=np.full(len(P),1e9); sv=np.zeros(len(P))
    for i in range(len(CP)-1):
      ab=CP[i+1]-CP[i]; t=np.clip(((Q-CP[i])@ab)/max(ab@ab,1e-12),0,1); d=np.linalg.norm(Q-(CP[i]+t[:,None]*ab),axis=1)-(CR[i]+(CR[i+1]-CR[i])*t)
      m=d<best; best[m]=d[m]; sv[m]=SAC[i]+t[m]*SEGL[i]
    return sv
  return f,SAC
def sd2(M,s_):   # distancia con signo de una mancha (en unidades del modelo), positiva adentro
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),2)>.5; return (ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*s_
OUT={}
La=C_['atras']; sA=SC['atras']; cA=cxf(La); Hs,Ws=Ls.shape
# ========== 1) el cuerpo con la silla ==========
PZ.clear(); ESPEJO[0]=True; PISO[0]=False; TECHO[0]=None
def elip(n,k,esc=(1,1,1)):
  c,r,Rm=hb(n); r=r*esc; PZ.append((n,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k))
for n in ['cadera','panza','pecho']: elip(n,.1)
elip('joroba',.1)
CUERPO=[z for z in PZ]
def solo_cuerpo(P):   # el cuerpo sin cuello, cabeza ni silla, bien suavecito (las mantitas cuelgan lisas, sin el pliegue entre la joroba y el cuerpo)
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); d=CUERPO[0][1](Q)
  for z in CUERPO[1:-2]: d=smin(d,z[1](Q),z[2])
  return smin(smin(d,CUERPO[-2][1](Q),.22),CUERPO[-1][1](Q),.22)   # (solo la joroba se junta más suave: así no queda pliegue, y el cuerpo no se infla a los lados)
# cuello: el dibujo verde azulado visto de lado; de arriba, qué tan ancho es
CPn,CRn=esqueleto(Ls==14,sS,Ws/2,Hs); _tn=(Lf==14).sum(1); _r=np.where(_tn>0)[0]; _tn=_tn[_r[0]:_r[0]+max(3,len(_r)//3)]   # el ancho, del cuello de frente justo abajo de la cabeza (más abajo ya es el pechito)
KXn=float(np.clip(np.median(_tn)*sF/2/np.median(CRn),.6,1.3)); print('cuello',len(CPn),'trocitos, ancho/grueso',round(KXn,2))
if CPn[0,1]>CPn[-1,1]: CPn=CPn[::-1]; CRn=CRn[::-1]   # que empiece abajo (en el cuerpo)
CPn=np.vstack([CPn[0]+[0,-.05,-.04],CPn,CPn[-1]+[0,.03,.02]]); CRn=np.concatenate([[CRn[0]],CRn,[CRn[-1]*.9]])
PZ.append(('cuello',tubo(CPn,CRn,KXn),.06))
elip('cabeza',.05); elip('hocico',.04,(1.05,1,1.1)); elip('oreja',.02)
# colita con su borla (gris y azul marino vistos de lado)
CPt,CRt=esqueleto(np.isin(Ls,[12,16]),sS,Ws/2,Hs)
if CPt[0,1]<CPt[-1,1]: CPt=CPt[::-1]; CRt=CRt[::-1]   # que empiece arriba (pegada al cuerpo)
CPt=np.vstack([CPt[0]+[0,.02,.05],CPt]); CRt=np.concatenate([[CRt[0]],CRt])*1.05
PZ.append(('cola',tubo(CPt,CRt),.03))
_lt,_SACt=largo(CPt,CRt); _nv=np.array([Ls[int(np.clip(Hs-y/sS,0,Hs-1)),int(np.clip(z/sS+Ws/2,0,Ws-1))]==16 for _,y,z in CPt]); _i0=len(CPt)-1
while _i0>0 and _nv[_i0-1]: _i0-=1
S0t=_SACt[_i0]-.005
# silla: cojín de lado (naranja) y de frente; es una caja redondita encima de la joroba
ys,xs=np.where(Ls==6); cz0,cz1=(np.percentile(xs,1)-Ws/2)*sS,(np.percentile(xs,99)-Ws/2)*sS; cy0,cy1=(Hs-np.percentile(ys,99))*sS,(Hs-np.percentile(ys,1))*sS
ys,xs=np.where(Lf==6); chx=max(abs(np.percentile(xs,1)-cF),abs(np.percentile(xs,99)-cF))*sF
CC=np.array([0,(cy0+cy1)/2,(cz0+cz1)/2]); CH=np.array([chx,(cy1-cy0)/2,(cz1-cz0)/2]); CC[1]-=CH[1]*.3; CH[1]*=.55; RR_=min(CH[1]*.9,.05)   # el cojín es una rosca delgadita (lo de arriba del dibujo es la pancita amarilla que se infla)
_AM=np.array([0,CC[1]+CH[1],CC[2]]); _AMr=np.array([CH[0]*.74,.035,CH[2]*.74])
def cojin(P):
  q=np.abs(P-CC)-(CH-RR_)+[0,0,0]; q[:,1]=np.where(P[:,1]<CC[1],np.abs(P[:,1]-CC[1])-(CH[1]+.03-RR_),q[:,1])   # por abajo se mete un poquito en la joroba
  return smin(np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-RR_,ell(P-_AM,_AMr),.02)   # con su pancita amarilla inflada arriba
_JR=np.array([0,CC[1]-CH[1]-.06,CC[2]]); _JRr=np.array([CH[0]*.95,.11,CH[2]*1.05])
PZ.append(('joroba2',lambda P:ell(P-_JR,_JRr),.1)); CUERPO.append(PZ[-1])   # la joroba llega hasta la silla (en el ajuste lo de la silla no contaba y quedaba bajita)
PZ.append(('cojin',cojin,.015)); print('cojín',CC.round(3),CH.round(3))
# mantitas: lo café visto de lado, una capita pegada a la joroba
SDM=sd2(Ls==11,sS)
_ys,_xs=np.where(Lf==11); _xa=np.abs(_xs-cF)*sF; _yy=(Lf.shape[0]-_ys)*sF; _yk=np.unique(np.round(_yy,3)); _xk=np.array([_xa[np.round(_yy,3)==q].mean() for q in _yk])
_xk=ndi.gaussian_filter1d(_xk,4)   # de frente: qué tan afuera cuelga la mantita en cada altura (cae lisita por el lado, como la foto)
def manta(P):
  u=np.clip(P[:,2]/sS+Ws/2,0,Ws-1); v=np.clip(Hs-P[:,1]/sS,0,Hs-1); r2=ndi.map_coordinates(SDM,[v,u],order=1,mode='nearest')
  xs=np.interp(P[:,1],_yk,_xk); return np.maximum(np.abs(np.abs(P[:,0])-xs)-.012,-r2)
PZ.append(('manta',manta,.008))
# ojitos saltones a los lados de la cabeza: de lado y de frente, a la mitad, pegados a la tela
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); js=[j for j in range(1,k_) if cen_[j][0]>cF]; j=max(js,key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
exf=((xx-cF)*sF).mean(); eyf=(Lf.shape[0]-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF*1.5   # en la foto el ojito saltón con su blanco es más grande que lo negro del mapa
ys,xs=np.where(Ls==4); ezs=((xs-Ws/2)*sS).mean(); eys=((Hs-ys)*sS).mean()
Pa=rayo([.6,eys,ezs],[-1.,0,0]); Pb_=rayo([exf,eyf,1.5],[0,0,-1.]); Pe=proj(((Pa+Pb_)/2)[None],6)[0]
ne=nrm(Pe[None])[0]+[0,0,.4]; ne/=np.linalg.norm(ne); print('ojos',Pe.round(3),round(er,3),ne.round(2))
NAR=manchas(['frente','perfil_der'],5,lambda p:p[2]>0,fr=1.2,minpx=10)
print('naricitas',len(NAR)); _fn=campo(NAR) if NAR else (lambda P:np.full(len(P),-1.))
def fHocico(P): return isPart(P,['hocico'])
def fPechito(P):   # el pechito clarito: lo verde azulado de frente, solo en lo que mira al frente (de lado el cuello va del color del cuerpo, como la foto)
  u=P[:,0]/sF+cF; v=Lf.shape[0]-P[:,1]/sF; d=ndi.map_coordinates(SDP,[v,u],order=1,mode='nearest'); N=nrm(P)
  return np.minimum(np.minimum(np.minimum(d+np.minimum(N[:,2]-.55,0)*.2,(.45-N[:,1])*.2),isPart(P,['cuello','pecho','panza'])*20),-isPart(P,['cabeza','hocico'])*20)   # (y nada en lo que mira hacia arriba)
SDP=sd2(Lf==14,sF)
def fNariz(P): return np.minimum(_fn(P),isPart(P,['hocico'])*20)
_lc=_lt
def fBorla(P): return np.minimum(_lc(P)-S0t,isPart(P,['cola'])*20)
def fCojin(P): return isPart(P,['cojin'])
def fArriba(P):   # lo de arriba del cojín, amarillo (con su orilla roja alrededor, como la foto vista desde arriba)
  return np.minimum(np.minimum(P[:,1]-(CC[1]+CH[1]*.6),CH[0]*.74-np.abs(P[:,0])),np.minimum(CH[2]*.74-np.abs(P[:,2]-CC[2]),isPart(P,['cojin'])*20))
def fManta(P): return isPart(P,['manta'])
CAMPOS=[fHocico,fPechito,fNariz,fBorla,fCojin,fArriba,fManta]; ROLES=[1,2,3,4,5,6,7]
loB=np.array([-.45,.2,-.75]); hiB=np.array([.45,1.08,.65])
OUT['cuerpo'],Pc_,NFc=pieza('cuerpo',CAMPOS,ROLES,loB,hiB,TRI,MID,chicas=(3,4,6))
OUT['cuerpo']['costura']=costura('x',lambda q:(fCojin(q)<-.01)&(fManta(q)<-.01)&(fHocico(q)<-.01)&(fPechito(q)<-.01)&(isPart(q,['cola','oreja','cuello'])<-.01)&(nrm(q)[:,1]>-.2),loB,hiB,malla=(Pc_,NFc))
OUT['ojos']=[round(float(v),3) for v in [Pe[0],Pe[1],Pe[2]-.004,er,*ne]]
OUT['silla_y']=round(float(_AM[1]+_AMr[1]*.6),3)
# ========== 2) las patas: de frente (o de atrás) y de lado, renglón por renglón ==========
def renglones(M,cen,s_,sg,mitad):   # por cada altura: centro y medio ancho de la mancha (con mitad: solo del lado +x)
  H_,W_=M.shape; out={}
  for v in np.where(M.any(1))[0]:
    x=(np.where(M[v])[0]-cen)*s_*sg
    if mitad: x=x[x>0]
    if len(x)<2: continue
    out[(H_-v)*s_]=((x.min()+x.max())/2,(x.max()-x.min())/2)
  return out
def pata(nombre,lab,vista):
  M=np.isin(C_[vista],[lab,10]); cen=cF if vista=='frente' else cA; s_=SC[vista]
  fr=renglones(M,cen,s_,1 if vista=='frente' else -1,True)
  # de lado: solo la pata de ese color (y su pezuña cian justo abajo)
  Ml=Ls==lab; ys,xs=np.where(Ml); z0,z1=xs.min()-25,xs.max()+25; Ml=Ml|((Ls==10)&(np.arange(Ws)[None,:]>=z0)&(np.arange(Ws)[None,:]<=z1))
  ld=renglones(Ml,Ws/2,sS,1,False)
  yt=min(max(ld),max(fr)); yb=0.0; Y=np.arange(yb,yt,.004)
  def itp(D,k): ks=sorted(D); return ndi.gaussian_filter1d(np.interp(Y,ks,[D[q][k] for q in ks]),3)
  XC,RX,ZC,RZ=itp(fr,0),itp(fr,1),itp(ld,0),itp(ld,1)
  ok_=np.where((RX>=.7*np.median(RX))&(RZ>=.7*np.median(RZ)))[0]; yt=float(Y[ok_.max()]); m_=Y<=yt; Y,XC,RX,ZC,RZ=Y[m_],XC[m_],RX[m_],ZC[m_],RZ[m_]   # arriba, donde se junta con el cuerpo, el dibujo se adelgaza: la pata sigue derechita hacia adentro
  top=np.array([XC[-1],yt,ZC[-1]]); print(nombre,'hasta',round(yt,3),'arriba',np.round(top,3),'grueso',round(RX[-1],3),round(RZ[-1],3))
  def f(P):
    y=np.clip(P[:,1],yb,yt); xc=np.interp(y,Y,XC); rx=np.interp(y,Y,RX); zc=np.interp(y,Y,ZC); rz=np.interp(y,Y,RZ)
    d=(np.sqrt(((P[:,0]-xc)/rx)**2+((P[:,2]-zc)/rz)**2)-1)*np.minimum(rx,rz)
    return np.maximum(np.maximum(d,yb-P[:,1]),P[:,1]-(yt+.1))
  return f,top
PATAS={}
for nombre,lab,vista in [('pata_del',8,'frente'),('pata_tras',9,'atras')]:
  f,top=pata(nombre,lab,vista)
  PZ.clear(); ESPEJO[0]=False; PISO[0]=True; PZ.append((nombre,f,.01))
  def fPezuna(P): return -nrm(P)[:,1]-.6   # la planta de la pezuña, más oscurita
  lo_=np.array([top[0]-.2,-.01,top[2]-.25]); hi_=np.array([top[0]+.2,top[1]+.14,top[2]+.25])
  OUT[nombre],_,_=pieza(nombre,[fPezuna],[1],lo_,hi_,max(400,TRI//6),8000,h=.005)
  OUT[nombre]['cadera']=[round(float(v),3) for v in [top[0],top[1]+.02,top[2]]]
json.dump(OUT,open('out/piel.json','w'))
print('listo, bytes',sum(len(OUT[k]['b']) for k in ['cuerpo','pata_del','pata_tras']))
