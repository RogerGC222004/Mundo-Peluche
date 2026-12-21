# Una sola piel suave sobre los huesos de la abejita (mascota, v315, vuela): cabeza redonda amarilla, cuerpo de huevito amarillo con 2 rayas gris oscuro
# que le dan la vuelta (anillos parejitos), 2 alas de fieltro blanco, 2 antenitas con su bolita y el aguijón chiquito gris oscuro.
# Hecho a partir de piel_pollito.py. Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_abeja.py huesos.json 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_abeja.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_abeja.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']
def cxf(M,frente=True):   # el centro como en el ajuste: sin la cola (de frente la IA la puso de un lado)
  return _g['cx'](M)
HB={p['n']:p for p in H}
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def cono(P,A,B,ra,rb):   # palito que se afina de A (radio ra) a B (radio rb), con puntas redondas
  ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def palo(P,c,rx,rz,y0,y1,rr):   # cilindrito derecho con orillas redondas
  q=P-c; dxz=(np.sqrt((q[:,0]/rx)**2+(q[:,2]/rz)**2)-1)*min(rx,rz)+rr; dy=np.abs(P[:,1]-(y0+y1)/2)-(y1-y0)/2+rr
  return np.sqrt(np.maximum(dxz,0)**2+np.maximum(dy,0)**2)+np.minimum(np.maximum(dxz,dy),0)-rr
def hb(n): p=HB[n]; return np.array(p['c'],float),np.array(p['r'],float),Rot.from_euler('XYZ',p['e']).as_matrix()
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
# las piezas: (nombre, función de distancia, qué tan suave se une). Solo el lado derecho (x>0): al final se pone el espejo
PZ=[]
def add(n,f,k): PZ.append((n,f,k))
def elip(n,k,esc=(1,1,1),lado=1):
  c,r,Rm=hb(n); r=r*esc
  if HB[n]['t']=='p' and lado<0: c=c*[-1,1,1]; Rm=Rot.from_euler('XYZ',np.array(HB[n]['e'])*[1,-1,-1]).as_matrix()
  add(n,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k)
for n in ['pecho','panza','cola']: elip(n,.1)
elip('cabeza',.07)   # (la cabeza bien redonda, con su cuellito marcado como la foto)
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); La=np.load('seg/C_atras.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
def sdf_der(P):
  D=np.stack([z[1](P) for z in PZ],1); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def _ray(P0,d):   # de P0 hacia d hasta tocar la tela
  P=np.array([P0],float); d=np.asarray(d,float)/np.linalg.norm(d)
  for _ in range(500):
    q=sdf_der(P)[0]
    if q<1e-4: break
    P+=d*max(q,1e-4)
  return P[0]
def hoja(n,c,u,v,ru,rv,rw,k):   # una hojita de fieltro: largo ru por u, ancho rv por v, delgadita rw
  w=np.cross(u,v); Rm=np.stack([u,v,w],1); add(n,lambda P,c=c,Rm=Rm,r=np.array([ru,rv,rw]):ell((P-c)@Rm,r),k)
def bola_px(M,lab,lado_x=None):   # el centro y el radio de la bolita más gordita de una parte (lo más ancho de la mancha)
  m=(M==lab)
  if lado_x is not None: m&=lado_x
  dt=ndi.distance_transform_edt(m); v,u=np.unravel_index(np.argmax(dt),dt.shape); return u,v,dt[v,u]
# aguijón: un conito gris oscuro que sale de atrás del cuerpo; la punta y su altura de lado, lo gordito de atrás
_ys,_xs=np.where(Ls==12); _k=np.argmin(_xs); ZT=(_xs[_k]-Ls.shape[1]/2)*sS; YT=(Ls.shape[0]-_ys[_xs<_xs.min()+6].mean())*sS
RA=np.sqrt((La==12).sum()/np.pi)*SC['atras']; YA=(Ls.shape[0]-_ys.mean())*sS
AB=_ray([0,YA,ZT-.05],[0,0,1]); AB[2]+=.03; AT=np.array([0,YT,ZT])
print('aguijón base',AB.round(3),'punta',AT.round(3),'radio',round(RA,3))
add('aguijon',lambda P:cono(P,AB,AT,RA,.012),.02)
# alas: un disquito ovalado de fieltro blanco que se ajusta aparte a lo blanco del mapa de frente, de arriba y de lado (con el óvalo del ajuste
# salían larguísimas). Se guarda en out/ala.json para los huesitos
from scipy.optimize import minimize as _min
from scipy.spatial import cKDTree
_TB=_g['TB']; _HZ0=_g['HZ0']; _Lt=np.load('seg/C_arriba.npy').astype(int)
def _pts(M,lab,fn,lado=None):
  ys,xs=np.where(M==lab); Q=fn(xs.astype(float),ys.astype(float),M.shape[0],M.shape[1])
  if lado is not None: Q=Q[lado(Q)]
  return Q[::7]
_kx,_kz,_ux,_vz=_TB['arriba']
WF=_pts(Lf,3,lambda u,v,h,w:np.stack([(u-cF)*sF,(h-v)*sF],1),lambda Q:Q[:,0]>0)   # (x, y) de frente
WT=_pts(_Lt,3,lambda u,v,h,w:np.stack([-(u-_ux)*_kx,(_vz-v)*_kz+_HZ0],1),lambda Q:Q[:,0]>0)   # (x, z) de arriba
WS=_pts(Ls,3,lambda u,v,h,w:np.stack([(u-w/2)*sS,(h-v)*sS],1))   # (z, y) de lado (las dos alas: la IA las dibujó una detrás de otra)
_kd=[cKDTree(WF),cKDTree(WT),cKDTree(WS)]
_an,_rr=np.meshgrid(np.linspace(0,2*np.pi,36,endpoint=False),np.linspace(.15,1,6)); _an=_an.ravel(); _rr=_rr.ravel()
def _disco(q):
  c=q[:3]; a,b=abs(q[3])+.02,abs(q[4])+.02; Rm=Rot.from_euler('XYZ',q[5:8]).as_matrix()
  return c+(np.cos(_an)*_rr*a)[:,None]*Rm[:,0]+(np.sin(_an)*_rr*b)[:,None]*Rm[:,1]
def _loss(q):
  D=_disco(q); L=0
  for kd,M,pr,w in [(_kd[0],WF,D[:,[0,1]],1),(_kd[1],WT,D[:,[0,2]],1),(_kd[2],WS,D[:,[2,1]],1)]:
    L+=w*(np.mean(np.minimum(kd.query(pr)[0],.08))+np.mean(np.minimum(cKDTree(pr).query(M)[0],.08)))
  return L
_c0=np.array([WF[:,0].mean(),WF[:,1].mean(),WT[:,1].mean()]); _q=np.concatenate([_c0,[.2,.12],[0,0,.5]])
for _ in range(3): _q=_min(_loss,_q,method='Powell',options={'maxfev':6000,'xtol':1e-4,'ftol':1e-7}).x
c_w=_q[:3]; WA,WB=abs(_q[3])+.02,abs(_q[4])+.02; R_w=Rot.from_euler('XYZ',_q[5:8]).as_matrix(); WU,WV=R_w[:,0],R_w[:,1]
hoja('ala',c_w,WU,WV,WA,WB,.022,.012)
json.dump({'c':c_w.round(4).tolist(),'r':[round(WA,4),round(WB,4),.022],'e':_q[5:8].round(4).tolist()},open('out/ala.json','w'))
print('ala',c_w.round(3),'largo',round(WA,3),'ancho',round(WB,3),'error',round(_loss(_q),4))
# antenitas: palito delgadito desde la cabeza hasta su bolita (la bolita: lo más gordito de la mancha, de frente y de lado)
_lx=np.zeros(Lf.shape,bool); _lx[:,int(cF):]=True
u,v,rb=bola_px(Lf,14,_lx); BX=(u-cF)*sF; BY1=(Lf.shape[0]-v)*sF; RB=rb*sF*1.05
_ys,_xs=np.where(Ls==14); _top=_ys<np.percentile(_ys,35); BZ=((_xs[_top]-Ls.shape[1]/2)*sS).mean(); BY2=(Ls.shape[0]-_ys[_top].mean())*sS
BC=np.array([BX,(BY1+BY2)/2,BZ]); RBO=RB   # (RB después es otra cosa: los colores de la piel)
_yy,_xx=np.where((Lf==14)&_lx); _b=_yy>np.percentile(_yy,92); PB=np.array([((_xx[_b]-cF)*sF).mean(),(Lf.shape[0]-_yy[_b].mean())*sF,BZ-.02])
c_h,_,_=hb('cabeza'); BA=_ray(BC,PB-BC); BA=BA+(c_h-BA)/np.linalg.norm(c_h-BA)*.03
print('antenita base',BA.round(3),'bolita',BC.round(3),'radio',round(RB,3))
add('antena',lambda P:cono(P,BA,BC,.016,.013),.015); add('antena_bola',lambda P:np.linalg.norm(P-BC,axis=1)-RBO,.01)
_ua=(BC-BA)/np.linalg.norm(BC-BA); _va=np.cross(_ua,[0,0,1.]); _va/=np.linalg.norm(_va); _Ra=np.stack([_ua,_va,np.cross(_ua,_va)],1)   # (para los huesitos: la antenita como un óvalo largo)
json.dump({'c':((BA+BC)/2).round(4).tolist(),'r':[round(float(np.linalg.norm(BC-BA)/2+RBO),4),.05,.05],'e':Rot.from_matrix(_Ra).as_euler('XYZ').round(4).tolist()},open('out/antena.json','w'))
NM=[z[0] for z in PZ]; IX={n:i for i,n in enumerate(NM)}
def todas(P): return np.stack([z[1](P) for z in PZ],1)
def sdf_der(P):
  D=todas(P); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def sdf(P):   # las dos mitades (la izquierda es la derecha en espejo)
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return np.maximum(sdf_der(Q),-P[:,1])
def isPart(P,names):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); D=todas(Q); m=np.array([n in names or any(n.startswith(k+'*') or (k.endswith('*') and n.startswith(k[:-1])) for k in names) for n in NM])
  return D[:,~m].min(1)-D[:,m].min(1)
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
lo=np.array([-.62,-.01,-.75]); hi=np.array([.62,1.12,.72]); h=.006   # (la abejita: alas anchas y cuerpo largo)
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape(len(xs_),len(ys_),len(zs_))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F),flush=True)
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
print('mediana',len(V),len(F),flush=True)
# ojitos saltones (de la mancha negra del mapa de frente)
def rayz(x,y):
  P=np.array([[x,y,1.0]])
  for _ in range(400):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
ER=float(os.environ.get('ER','1.85'))   # (en el mapa solo viene lo negro: el ojito saltón con su blanco mide como 1.85 veces)
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); js=[j for j in range(1,k_) if cen_[j][0]>cF]; j=max(js,key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
ex=((xx-cF)*sF).mean(); ey=(Lf.shape[0]-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF*1.15
_zs=[rayz(ex+dx,ey+dy)[2] for dx,dy in [(0,0),(er*.9,0),(-er*.9,0),(0,er*.9),(0,-er*.9)]]; zc=(_zs[0]+max(_zs))/2-.004
# el fénec tiene los ojitos a los lados de la cabeza: el lugar sale de la mancha negra vista de lado (a media cabeza, no en el hocico),
# pegado a la tela del lado, y el ojito mira hacia donde mira la tela ahí (igual que el venado)
ys,xs=np.where(Ls==4); ez=((xs-Ls.shape[1]/2)*sS).mean(); ey=((Ls.shape[0]-ys)*sS).mean()
def _rayx(y,z):
  P=np.array([[.6,y,z]])
  for _ in range(500):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,0]-=max(d,1e-4)
  return P[0]
Pe=_rayx(ey,ez); Pf=rayz(ex,ey)   # de lado lo pone más atrás y de frente más adelante: el ojito va a la mitad, pegado a la tela
Pe=proj(Pf[None],6)[0]; ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004; er*=ER/1.15   # en el mapa solo viene lo negro: el ojito saltón con su blanco es más grande, como en la foto
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'mira',ne.round(2))
def fAla(P):   # las alas blancas: solo lo que sale del cuerpo
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); D=todas(Q); m=np.array([n.startswith('ala') for n in NM]); return np.minimum(D[:,~m].min(1)-D[:,m].min(1),D[:,~m].min(1)-.004)
# las 2 rayas: en el mapa de lado son las 2 manchas azules (la IA las pintó de azul). Su orilla de adelante y la de atrás se ajustan a rectas,
# y todo el cuerpo entre las dos va oscuro (de lado, arriba y abajo: un anillo parejito con orillas lisas)
_n,_cc=cv2.connectedComponents((Ls==7).astype(np.uint8),connectivity=8); _js=sorted(range(1,_n),key=lambda j:-(_cc==j).sum())[:2]
RAYAS=[]
for j in _js:
  rows=[(v,np.percentile(np.where(_cc[v]==j)[0],1)-2,np.percentile(np.where(_cc[v]==j)[0],99)+2) for v in range(Ls.shape[0]) if (_cc[v]==j).sum()>6]
  yv=np.array([(Ls.shape[0]-v)*sS for v,_,_ in rows]); za=np.array([(a-Ls.shape[1]/2)*sS for _,a,_ in rows]); zb_=np.array([(b-Ls.shape[1]/2)*sS for _,_,b in rows])
  RAYAS.append((np.polyfit(yv,za,1),np.polyfit(yv,zb_,1)))
print('rayas',[(np.round(a,3).tolist(),np.round(b,3).tolist()) for a,b in RAYAS])
def fRaya(P):
  f=np.full(len(P),-1.)
  for (a1,a0),(b1,b0) in RAYAS: f=np.maximum(f,np.minimum(P[:,2]-(a0+a1*P[:,1]),(b0+b1*P[:,1])-P[:,2]))
  return np.minimum(f,isPart(P,['pecho','panza','cola'])*20)
def fPunta(P): return isPart(P,['aguijon','antena*'])   # aguijón y antenitas (el mismo gris oscuro, pero aparte: así llevan más detalle y la bolita sale redondita)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fAla,fRaya,fPunta]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fAla')]=1; role[TV('fRaya')]=2; role[TV('fPunta')]=3
NR=4
# islitas crema sueltas (puntitos en el hombro): vuelven al color del cuerpo
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
_isl_i=np.where(role==1)[0]; _isl_e=np.sort(np.concatenate([F[_isl_i][:,[0,1]],F[_isl_i][:,[1,2]],F[_isl_i][:,[2,0]]]),1); _isl_k=_isl_e[:,0]*len(V)+_isl_e[:,1]; _isl_t=np.tile(_isl_i,3)
_isl_o=np.argsort(_isl_k); _isl_k=_isl_k[_isl_o]; _isl_t=_isl_t[_isl_o]; _isl_s=np.where(_isl_k[1:]==_isl_k[:-1])[0]
_isl_n,_isl_lab=connected_components(coo_matrix((np.ones(len(_isl_s)),(np.searchsorted(_isl_i,_isl_t[_isl_s]),np.searchsorted(_isl_i,_isl_t[_isl_s+1]))),shape=(len(_isl_i),len(_isl_i))),directed=False)
_isl_ar=np.linalg.norm(np.cross(V[F[_isl_i,1]]-V[F[_isl_i,0]],V[F[_isl_i,2]]-V[F[_isl_i,0]]),axis=1)/2; _isl_A=np.bincount(_isl_lab,_isl_ar)
role[_isl_i[_isl_A[_isl_lab]<.002]]=0; print('islitas crema quitadas',int((_isl_A<.002).sum()),'de',_isl_n)
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las partecitas chiquitas (naricita, plantas, puntita) con más detalle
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
# costura del centro: alrededor de la cabeza y del cuerpo (no por las alas, las antenitas ni el aguijón)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(isPart(pts,['ala*','antena*','aguijon'])<-.01)&(pts[:,1]>.02)   # la foto trae costura al centro de la cabeza y del cuerpo, arriba y abajo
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
