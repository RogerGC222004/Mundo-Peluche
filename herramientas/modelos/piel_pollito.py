# Una sola piel suave sobre los huesos del pollito (mascota, v315, de 2 patitas): amarillo, una bolita de huevo sin cuello, copetito de 3 plumitas,
# pico naranja en piquito, alitas de fieltro con 3 puntitas onduladas, colita de 3 plumitas en abanico y piernitas naranjas con 3 deditos.
# Hecho a partir de piel_koala.py. Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_pollito.py huesos.json 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_pollito.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_pollito.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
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
for n in ['panza','pecho']: elip(n,.12)
elip('cabeza',.16)   # (el pollito: cabeza y cuerpo son una sola bolita de huevo, sin cuello)
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); La=np.load('seg/C_atras.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
def lado_px(M,lab,sc):   # (z, y) de los puntitos de una parte en la vista de lado
  ys,xs=np.where(M==lab); return (xs-M.shape[1]/2)*sc,(M.shape[0]-ys)*sc
def _ray(P0,d):   # de P0 hacia d hasta tocar la tela
  P=np.array([P0],float)
  for _ in range(500):
    q=sdf_der(P)[0]
    if q<1e-4: break
    P+=d*max(q,1e-4)
  return P[0]
def hoja(n,c,u,v,ru,rv,rw,k):   # una hojita de fieltro: largo ru por u, ancho rv por v, delgadita rw
  w=np.cross(u,v); Rm=np.stack([u,v,w],1); add(n,lambda P,c=c,Rm=Rm,r=np.array([ru,rv,rw]):ell((P-c)@Rm,r),k)
# pico en piquito: de frente da lo ancho y lo alto, de lado hasta dónde llega la punta
zb,yb=lado_px(Ls,5,sS); _ys,_xs=np.where(Lf==5); BRX=(_xs.max()-_xs.min())/2*sF; BRY=(_ys.max()-_ys.min())/2*sF
ZT=zb.max(); YT=yb[zb>ZT-.01].mean(); Z0=np.percentile(zb,5); YB=yb.mean()
_BA=np.array([0,YB,Z0-.03]); _BT=np.array([0,YT,ZT]); _KY=BRX/max(BRY,1e-3)
print('pico base',_BA.round(3),'punta',_BT.round(3),'ancho',round(BRX,3),'alto',round(BRY,3))
def pico_sdf(P):
  Q=P.copy(); Q[:,1]=(Q[:,1]-YB)*_KY+YB; return cono(Q,_BA,_BT,BRX,.012)/max(_KY,1)
add('pico',pico_sdf,.015)
NM=[]
def sdf_der(P):
  D=np.stack([z[1](P) for z in PZ],1); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
# copetito: 3 plumitas de fieltro desde la coronilla, una al centro y dos a los lados un poquito abiertas
zc_,yc_=lado_px(Ls,14,sS); TOPY=yc_.max(); _cz=float(np.median(zc_))
CB=_ray([0,1.3,_cz],np.array([0,-1.,0])); CB[1]-=.015; LC=TOPY-CB[1]
print('copetito desde',CB.round(3),'largo',round(LC,3))
for i,(a,f) in enumerate([(0,1),(.6,.78),(-.6,.78)]):
  if a<0: continue   # (el espejo hace la del otro lado)
  u=np.array([np.sin(a),np.cos(a),-.12]); u/=np.linalg.norm(u); v=np.array([np.cos(a),-np.sin(a),0.]); v-=u*(u@v); v/=np.linalg.norm(v)
  hoja(f'pluma{i}',CB+u*LC*f*.5,u,v,LC*f*.55,.04,.024,.02)
# alitas: una hojita de fieltro donde quedó el óvalo del ajuste, con 3 puntitas redondas atrás y abajo (las plumitas onduladas)
c_w,r_w,R_w=hb('ala')
if c_w[0]<0: c_w=c_w*[-1,1,1]; R_w=Rot.from_euler('XYZ',np.array(HB['ala']['e'])*[1,-1,-1]).as_matrix()
_iw=np.argsort(r_w); WN=R_w[:,_iw[0]]; WN=WN if WN[0]>0 else -WN; WT=r_w[_iw[0]]
WN=WN*[1,float(os.environ.get('WNY','0')),1]; WN/=np.linalg.norm(WN)   # (derechita, sin inclinarse hacia arriba: así la orilla de arriba sale redondita y no se entierra en el cuerpo con una orilla recta)
_e1=np.array([0,1.,0])-WN*WN[1]; _e1/=np.linalg.norm(_e1); _e2=np.cross(WN,_e1); _e2=_e2 if _e2[2]>0 else -_e2   # en el plano del ala: hacia arriba y hacia adelante
def _rad(d): q=R_w.T@d; return 1/np.linalg.norm(q/r_w)
WTH=max(min(WT,.032),.022); c_w=c_w+WN*max(WT-WTH,0)*.8   # (más delgadita que el óvalo, pero con su cara de afuera donde la puso el ajuste: así se separa del cuerpo como la foto)
hoja('ala',c_w,_e1,_e2,_rad(_e1)*1.08,_rad(_e2)*1.08,WTH,.015)   # (un poco más grandecita que el óvalo: en la hoja el ala es grande)
for j,ang in enumerate([200,228,256]):   # atrás (180) y abajo (270)
  t=np.radians(ang); d=_e2*np.cos(t)+_e1*np.sin(t); p=c_w+d*_rad(d)*1.05
  hoja(f'ala_p{j}',p,d,np.cross(WN,d),.06,.05,WTH*.9,.008)   # puntitas redondas
print('ala',c_w.round(3),'grosor',round(WTH,3))
# colita: 3 plumitas en abanico en el plano del disquito del ajuste (de atrás se ve el abanico, de lado sale hacia atrás y arriba), desde abajo al centro
c_t,r_t,R_t=hb('cola'); YT_=R_t[:,1]*np.sign(R_t[1,1]); X=np.array([1.,0,0]); NT=np.cross(X,YT_); NT/=np.linalg.norm(NT)
TB_=c_t-YT_*r_t[1]*.85; LT=r_t[1]*2*.95; print('colita desde',TB_.round(3),'largo',round(LT,3),'ancho',round(r_t[0],3))
for i,(a,f) in enumerate([(0,1),(.8,.8)]):
  u=YT_*np.cos(a)+X*np.sin(a); v=np.cross(NT,u)
  hoja(f'cola{i}',TB_+u*LT*f*.5,u,v,LT*f*.5,.05,.028,.02)
# piernitas delgaditas naranjas y pies con 3 deditos hacia adelante (y un talón chiquito)
c_l,r_l,_=hb('pierna'); c_f,r_f,_=hb('pie'); LX=abs(c_l[0]); LZ=c_l[2]
_top=np.array([LX,c_l[1]+r_l[1]+.05,LZ]); _ank=np.array([LX,.035,LZ])
add('pierna',lambda P:cono(P,_top,_ank,.026,.022),.02)
LTO=max(.06,(c_f[2]+r_f[2])-LZ); print('pierna x',round(LX,3),'z',round(LZ,3),'dedos',round(LTO,3))
add('talon',lambda P:ell(P-[LX,.022,LZ-.005],np.array([.032,.022,.032])),.015)
for j,a in enumerate([-.5,0,.5]):
  d=np.array([np.sin(a),0,np.cos(a)]); A=np.array([LX,.018,LZ]); B=A+d*LTO*(1 if a==0 else .85)
  add(f'dedo{j}',lambda P,A=A,B=B:cono((P-A)*[1,1.6,1]+A,A,B,.02,.017)/1.6,.012)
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
lo=np.array([-.5,-.01,-.8]); hi=np.array([.5,1.12,.65]); h=.006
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
ER=float(os.environ.get('ER','1.05'))   # (aquí el mapa pintó el ojito entero)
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
def fAla(P):   # las alitas, de un amarillo un poquito más fuerte: solo lo que sale del cuerpo (lo de la hojita que queda enterrado pintaba un cuadrito encima)
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); D=todas(Q); m=np.array([n.startswith('ala') for n in NM]); return np.minimum(D[:,~m].min(1)-D[:,m].min(1),D[:,~m].min(1)-.006)
def fNaranja(P): return isPart(P,['pico','pierna','talon','dedo*'])   # pico, piernitas y pies
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fAla,fNaranja]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fAla')]=1; role[TV('fNaranja')]=2
NR=3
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
# costura del centro: de la pancita por el frente, la coronilla y la espalda (no por el pico, el copetito ni la colita)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(isPart(pts,['pico','pluma*','cola*','pierna','talon','dedo*'])<-.01)&(pts[:,1]>.12)&(nrm(pts)[:,1]>-.6)   # la foto trae costura al frente y atrás, de la coronilla a la pancita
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
