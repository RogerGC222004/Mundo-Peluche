# Una sola piel suave sobre los huesos del cerdito, con los colores pintados (frente del hocico, adentro de las orejitas y pezuñas), narices oscuritas y colita de resorte.
# Uso (en la carpeta del ajuste): python3 piel_cerdito.py huesos.json 2200 9000 → out/piel.json. Las orejitas dobladas salen de oreja_cerdito.py (OREJA_CERDO='{...}' para probar medidas)
import numpy as np,json,sys,base64,os,os
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 2400; MID=int(sys.argv[3]) if len(sys.argv)>3 else 9000
HW=.95; os.makedirs('out',exist_ok=True)
E=[]
for p in H:
  c=np.array(p['c'],float); r=np.array(p['r'],float); e=np.array(p['e'],float)
  if p['n']=='cabeza': r=r*[1,1,.82]   # la cabeza más redondita y el hocico saliendo (el mapa pintó los lados del hocico como cabeza)
  if p['n']=='cachete': r=r*[1,1,.72]
  if p['lab']==2: r=np.maximum(r,.03); r[1]=min(r[1],.045)   # orejitas de tela: planas (largo, ancho y poquito grosor)
  E.append((p['n'],c,r,Rot.from_euler('XYZ',e).as_matrix()))
  if p['t']=='p': E.append((p['n']+'_b',c*[-1,1,1],r,Rot.from_euler('XYZ',e*[1,-1,-1]).as_matrix()))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'oreja_cerdito.py')).read())
OREJA.update(json.loads(os.environ.get('OREJA_CERDO','{}'))); EARS=hacer(OREJA)
E=[e for e in E if e[0] not in ('oreja','oreja_b')]+[(nm,e[0],e[1],e[2]) for nm,e in EARS.items()]
NM=[e[0] for e in E]; IX={n:i for i,n in enumerate(NM)}
import cv2
_Lf=np.load('seg/C_frente.npy'); _Ls=np.load('seg/C_perfil_der.npy'); _sF=HW/_Lf.shape[0]; _sS=_sF*1.088
_k,_cc,_st,_cen=cv2.connectedComponentsWithStats(((_Lf==13)|(_Lf==5)).astype(np.uint8),8); _j=1+int(np.argmax(_st[1:,4])); _yy,_xx=np.where(_cc==_j)
_rows=_Lf[int(_Lf.shape[0]*.45):]; _q=np.where((_rows!=0).any(0))[0]; _cF=(_q.min()+_q.max())/2
HOC=dict(y=(_Lf.shape[0]-_yy.mean())*_sF, rx=(_xx.max()-_xx.min())/2*_sF, ry=(_yy.max()-_yy.min())/2*_sF)
_v0=int(_Ls.shape[0]-HOC['y']/_sS); _band=_Ls[max(0,_v0-5):_v0+5]; _u=np.where((_band!=0).any(0))[0].max(); HOC['zf']=(_u-_Ls.shape[1]/2)*_sS; HOC['hl']=.09; HOC['rr']=.03
print('hocico',{k:round(float(v),3) for k,v in HOC.items()})
def hocico_sdf(P):   # el hocico es un cilindrito redondeado acostado (de frente plano, donde van las naricitas)
  q=P-[0,HOC['y'],HOC['zf']-HOC['hl']]; rr=HOC['rr']; rx,ry,hl=HOC['rx']-rr,HOC['ry']-rr,HOC['hl']-rr
  de=(np.sqrt((q[:,0]/rx)**2+(q[:,1]/ry)**2)-1)*min(rx,ry); dz=np.abs(q[:,2])-hl
  return np.minimum(np.maximum(de,dz),0)+np.sqrt(np.maximum(de,0)**2+np.maximum(dz,0)**2)-rr
KS={'hocico':.025,'oreja':.018,'oreja_b':.018,'pezuna_del':.03,'pezuna_del_b':.03,'pezuna_tras':.03,'pezuna_tras_b':.03}
def local(P,i): _,c,r,Rm=E[i]; return ((P-c)@Rm)/r
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def esdf(P,i):
  _,c,r,Rm=E[i]
  if E[i][0]=='hocico': return hocico_sdf(P)
  if E[i][0] in EARS: return ell(bent(P,EARS[E[i][0]]),E[i][2])
  return ell((P-c)@Rm,r)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def sdf(P):
  d=esdf(P,0)
  for i in range(1,len(E)): d=smin(d,esdf(P,i),KS.get(NM[i],.05))
  return d
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
# 1) la piel: cubitos sobre la forma, luego una piel mediana
lo=np.min([c-r.max() for _,c,r,_ in E],0)-.04; hi=np.max([c+r.max() for _,c,r,_ in E],0)+.04; h=.007
xs,ys,zs=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs,ys,zs,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+400000]) for i in range(0,len(G),400000)]).reshape(len(xs),len(ys),len(zs))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F))
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)
# 2) partes de color (campos >0 adentro)
def isPart(P,ids):
  D=np.stack([esdf(P,i) for i in range(len(E))],1); m=np.zeros(len(E),bool); m[ids]=True
  return D[:,~m].min(1)-D[:,m].min(1)
def fHocico(P): return np.minimum(isPart(P,[IX['hocico']])*20,(P[:,2]-(HOC['zf']-.012))*60)   # solo la carita de enfrente del hocico (su contorno va del rosa claro del cuerpo)
def fOreja(P):
  out=np.full(len(P),-9.)
  for nm,e in EARS.items():
    q=bent(P,e); r=e[1]; inner=np.minimum(1-(q[:,0]/(.74*r[0]))**2-((q[:,1]-.12*r[1])/(.8*r[1]))**2, q[:,2]*40)   # el rosa fuerte: un óvalo en la cara de adentro, que sigue el doblez
    out=np.maximum(out,np.minimum(isPart(P,[IX[nm]])*20,inner))
  return out
def fPezuna(P): return isPart(P,[IX[n] for n in ['pezuna_del','pezuna_del_b','pezuna_tras','pezuna_tras_b']])
# naricita y ojos: del mapa de frente
Lf=np.load('seg/C_frente.npy'); hF=Lf.shape[0]; sF=HW/hF; Ls=np.load('seg/C_perfil_der.npy'); La=np.load('seg/C_atras.npy')
def cxm(M): rows=M[int(M.shape[0]*.45):]; q=np.where((rows!=0).any(0))[0]; return (q.min()+q.max())/2
cF=cxm(Lf)
def rayz(x,y):
  P=np.array([[x,y,1.0]])
  for _ in range(300):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
import cv2
def blob(lab,pick):   # la mancha más grande de ese color que cumple pick (las orillas mezcladas dejan puntitos sueltos)
  k,cc,st,cen=cv2.connectedComponentsWithStats((Lf==lab).astype(np.uint8),8); js=[j for j in range(1,k) if pick(cen[j])]; j=max(js,key=lambda j:st[j,4]); return np.where(cc==j)
yy,xx=blob(3,lambda c:c[0]>cF); EARIN=(((xx-cF)*sF).mean(),(hF-yy.mean())*sF,(xx.max()-xx.min())/2*sF*1.05,(yy.max()-yy.min())/2*sF*1.05); print('oreja clarita',np.round(EARIN,3))
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==5).astype(np.uint8),8); js=sorted([j for j in range(1,k_) if abs(cen_[j][0]-cF)<80],key=lambda j:-st_[j,4])[:2]
NAR=[]
for j in js:
  yy,xx=np.where(cc_==j); x=(xx.mean()-cF)*sF; y=(hF-yy.mean())*sF; NAR.append([abs(x),y,(xx.max()-xx.min())/2*sF,(yy.max()-yy.min())/2*sF])
NAR=np.mean(NAR,0); nc=np.array([NAR[0],NAR[1],HOC['zf']]); nrx,nry=NAR[2],NAR[3]
print('narices',nc.round(3),round(nrx,3),round(nry,3))
yy,xx=blob(4,lambda c:c[0]>cF); ex=((xx-cF)*sF).mean(); ey=(hF-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF*1.45   # el mapa pintó todo el ojito de negro; el saltón lleva su orilla blanca
zc=max(rayz(ex,ey)[2],rayz(ex+er*.9,ey)[2],rayz(ex-er*.9,ey)[2],rayz(ex,ey+er*.9)[2],rayz(ex,ey-er*.9)[2])
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3))
# 3) cortar por las orillas de color (piel mediana), recordando el valor de cada campo en cada punto
def split(V,F,f,VAL):
  fv=f(V); VAL[f.__name__]=fv; s=fv>0; out=[]; cache={}; NV=[V]; NW={k:[v] for k,v in VAL.items()}; n=len(V)
  def mid(a,b):
    nonlocal n
    k=(min(a,b),max(a,b))
    if k not in cache:
      t=np.clip(fv[a]/(fv[a]-fv[b]),.06,.94); NV.append((V[a]+(V[b]-V[a])*t)[None])
      for kk,v in VAL.items(): NW[kk].append(np.array([v[a]+(v[b]-v[a])*t]))
      cache[k]=n; n+=1
    return cache[k]
  for tri in F:
    ss=s[tri]
    if ss.all() or (~ss).all(): out.append(tri); continue
    lone=[i for i in range(3) if (ss.sum()==1)==ss[i]][0]; a,b,c=tri[lone],tri[(lone+1)%3],tri[(lone+2)%3]
    p=mid(a,b); q=mid(a,c); out+= [[a,p,q],[p,b,c],[p,c,q]]
  for kk in VAL: VAL[kk]=np.concatenate(NW[kk])
  return np.concatenate(NV),np.array(out)
VAL={}
for f in [fHocico,fOreja,fPezuna]: V,F=split(V,F,f,VAL); print(f.__name__,len(F))
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
for n in ['fHocico','fOreja','fPezuna']: role[TV(n)]=1
# 4) cada color se simplifica por separado sin mover su orilla
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[];off=0
for ro in range(2):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T=max(40,int(TRI*area[role==ro].sum()/area.sum()*(1 if ro==0 else 2.5)))   # las partes de color son chiquitas y con forma (hocico, pezuñas): les tocan más triángulos
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
import sys as _s; _s.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from orillas import alisar   # las orillas entre colores, derechitas
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8); N=nrm(P)
print('final',len(P),'puntos',len(NF),'triángulos','por parte',np.bincount(RB[NF[:,0]],minlength=2))
# colita de resorte: se pega atrás, a la altura de la mancha gris del perfil; su tamaño, el de la mancha
sS=sF*1.088; ys_,xs_=np.where(Ls==12); ty=(Ls.shape[0]-ys_.mean())*sS; tam=max(xs_.max()-xs_.min(),ys_.max()-ys_.min())*sS
Pz=np.array([[0,ty,-1.0]])
for _ in range(300):
  d=sdf(Pz)[0]
  if d<1e-4: break
  Pz[0,2]+=max(d,1e-4)
COLA0=Pz[0]; COLAK=tam/.11
print('colita',COLA0.round(3),round(COLAK,2))
# 5) costura del centro (x=0): cabeza, hocico, pancita y espalda; sin pasar por la naricita, la colita ni entre las piernas
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
import trimesh   # la costura se pega a la piel que de verdad se dibuja (la de menos triángulos), no a la forma ideal: así no queda flotando
TM=trimesh.Trimesh(P,NF,process=False); cp,_,tid=TM.nearest.on_surface(pts); pts=cp+TM.face_normals[tid]*.0028
ybot=E[IX['panza']][1][1]-E[IX['panza']][2][1]*.35
keep=(pts[:,1]>ybot)&(fHocico(pts)<-.01)&(np.linalg.norm(pts-COLA0,axis=1)>.05)
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur:
  if runs and keep[0] and runs[0][0]==0: runs[0]=cur+runs[0]
  else: runs.append(cur)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>25]
print('costuras',[len(s) for s in seams])
# 6) empacar
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er]],'nariz':[round(float(v),3) for v in [*nc,nrx,nry]],'cola':[round(float(v),3) for v in [*COLA0,COLAK]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
print('bytes',len(buf))
