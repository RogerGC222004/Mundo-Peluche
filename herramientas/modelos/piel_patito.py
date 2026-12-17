# Una sola piel suave sobre los huesos del patito: cabeza, cuerpo, alitas, colita en piquito y copetito de 3 plumitas del primer color,
# y el pico, las piernitas y las patas palmeadas (con 3 deditos) del segundo color. Costura al centro de la cabeza y del cuerpo.
# Uso (en la carpeta del ajuste, con mapa.jpg): python3 piel_patito.py huesos.json 3000 12000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3000; MID=int(sys.argv[3]) if len(sys.argv)>3 else 12000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_patito.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_patito.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; cxf=_g['cx']
HB={p['n']:p for p in H}
def _u(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def cono(P,A,B,ra,rb):   # palito que se afina de A (radio ra) a B (radio rb), con puntas redondas
  ab=B-A; t=np.clip(((P-A)@ab)/(ab@ab),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def palo(P,c,rx,rz,y0,y1,rr):   # cilindrito derecho con orillas redondas
  q=P-c; dxz=(np.sqrt((q[:,0]/rx)**2+(q[:,2]/rz)**2)-1)*min(rx,rz)+rr; dy=np.abs(P[:,1]-(y0+y1)/2)-(y1-y0)/2+rr
  return np.sqrt(np.maximum(dxz,0)**2+np.maximum(dy,0)**2)+np.minimum(np.maximum(dxz,dy),0)-rr
# las piezas: (nombre, color 0/1, función de distancia, qué tan suave se une)
PZ=[]
def elip(n,col,k=.05,esc=(1,1,1)):
  p=HB[n]; c=np.array(p['c']); r=np.array(p['r'])*esc; Rm=Rot.from_euler('XYZ',p['e']).as_matrix()
  PZ.append((n,col,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k))
  if p['t']=='p':
    Rm2=Rot.from_euler('XYZ',np.array(p['e'])*[1,-1,-1]).as_matrix(); c2=c*[-1,1,1]; PZ.append((n+'_b',col,lambda P,c=c2,r=r,Rm=Rm2:ell((P-c)@Rm,r),k))
for n in ['cabeza','pecho','panza']: elip(n,0)
elip('ala',0,.015)   # alitas pegadas pero que se vean como alitas
elip('pico',1,.025,(1,.85,1))
# colita en piquito: de adentro del cuerpo hacia arriba y atrás, afilándose
p=HB['cola']; c=np.array(p['c']); r=np.array(p['r']); Rm=Rot.from_euler('XYZ',p['e']).as_matrix(); ax=Rm[:,int(np.argmax(r))]
if ax[2]>0: ax=-ax
CA=c-ax*r.max()*.9; CB=c+ax*r.max()*1.05; PZ.append(('cola',0,lambda P:cono(P,CA,CB,r.min()*1.25,.018),.04))
# copetito: 3 plumitas en abanico (al centro hacia arriba, y una a cada lado inclinada)
p=HB['copete']; cc=np.array(p['c']); rr=np.array(p['r']); base=np.array([0,cc[1]-rr[1]*1.6,cc[2]]); L=rr[1]*2.6+.02
for i,(ax_,az_) in enumerate([(0,.25),(.6,-.15),(-.6,-.15)]):   # una al centro un poquito hacia adelante y dos a los lados un poquito hacia atrás
  d=np.array([np.sin(ax_),1,az_]); d=d/np.linalg.norm(d); PZ.append((f'pluma{i}',0,lambda P,B=base+d*L*(1 if i==0 else .85):cono(P,base,B,.028,.017),.025))
# piernitas y patas palmeadas con 3 deditos (planitas, tocando el piso)
pi=HB['pierna']; pe=HB['pie']; pc=np.array(pe['c']); pr=np.array(pe['r'])
lx=np.array(pi['c'])[0]; LZ=float(os.environ.get('LZ','-.035'))   # la piernita sale casi a la mitad del cuerpo, como en la referencia (Roger)
for sg,suf in [(1,''),(-1,'_b')]:
  x=lx*sg
  PZ.append(('pierna'+suf,1,lambda P,x=x:cono(P,np.array([x,.035,LZ]),np.array([x,.2,LZ]),.028,.038),.03))   # piernita, más delgadita en el tobillo
  # pata palmeada: planita, sale hacia adelante desde el tobillo, con 3 deditos en abanico unidos por la membrana y puntas redonditas
  A=np.array([x,.018,LZ+.005]); PZ.append(('pie'+suf,1,lambda P,A=A:ell(P-A-[0,0,.02],np.array([.058,.018,.058])),.03))
  for j,a in enumerate([-.62,0,.62]):
    d=np.array([np.sin(a)*sg,0,np.cos(a)]); B=A+[0,0,.015]+d*.085
    PZ.append((f'dedo{j}'+suf,1,lambda P,A=A+[0,0,.02],B=B:cono((P-A)*[1,1.8,1]+A,A,B,.028,.026)/1.8,.012))
NM=[z[0] for z in PZ]; IX={n:i for i,n in enumerate(NM)}; COL=np.array([z[1] for z in PZ])
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def todas(P): return np.stack([z[2](P) for z in PZ],1)
def sdf(P):
  D=todas(P); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][3])
  return np.maximum(d,-P[:,1])   # nada abajo del piso
def isPart(P,ids):
  D=todas(P); m=np.zeros(len(PZ),bool); m[ids]=True; return D[:,~m].min(1)-D[:,m].min(1)
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
lo=np.array([-.42,-.01,-.45]); hi=np.array([.42,.95,.5]); h=.006
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+300000]) for i in range(0,len(G),300000)]).reshape(len(xs_),len(ys_),len(zs_))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F))
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)
# ojitos (del mapa de frente)
Lf=np.load('seg/C_frente.npy').astype(int); hF=Lf.shape[0]; sF=SC['frente']; cF=cxf(Lf)
def rayz(x,y):
  P=np.array([[x,y,1.2]])
  for _ in range(400):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); js=[j for j in range(1,k_) if cen_[j][0]>cF]; j=max(js,key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
ex=((xx-cF)*sF).mean(); ey=(hF-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF*1.25   # ojitos saltones grandes, como la referencia
_zs=[rayz(ex+dx,ey+dy)[2] for dx,dy in [(0,0),(er*.9,0),(-er*.9,0),(0,er*.9),(0,-er*.9)]]; zc=(_zs[0]+max(_zs))/2-.004   # la cabeza es redondita: el ojito va al ras de su parte más alta
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3))
I1=[i for i in range(len(PZ)) if COL[i]==1]
def fNaranja(P): return isPart(P,I1)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F))
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
V,F=afinar(V,F,[fNaranja],proj,2); print('afinada',len(V),len(F))
VAL={}; V,F=split(V,F,fNaranja,VAL)
role=(VAL['fNaranja'][F].mean(1)>0).astype(int)
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(2):
  Fr=F[role==ro]; u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(30,int(TRI/2*area[role==ro].sum()/area.sum()*(1.8 if ro==1 else 1)))   # pico y patitas con más detalle
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por parte',np.bincount(RB[NF[:,0]],minlength=2))
# costura del centro: cabeza y cuerpo (no el pico, ni el copete, ni la colita)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp,_,tid=TM.nearest.on_surface(pts); pts=cp+TM.face_normals[tid]*.0028
keep=(isPart(pts,[IX['cabeza'],IX['pecho'],IX['panza']])>.012)&(fNaranja(pts)<-.01)&(pts[:,1]>.12)
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur: runs.append(cur)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>12]
print('costuras',[len(s) for s in seams])
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
