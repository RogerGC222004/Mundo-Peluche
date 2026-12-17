# Una sola piel suave sobre los huesos del osito, con los colores pintados (hocico, pancita, adentro de las orejitas, almohaditas y plantas)
# Uso (en la carpeta del ajuste): python3 piel_osito.py huesos.json 2400 9000 → out/piel.json (partes: 0 cuerpo, 1 claritos, 2 cabeza)
import numpy as np,json,sys,base64,os
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 2400; MID=int(sys.argv[3]) if len(sys.argv)>3 else 9000
HW=1.2; os.makedirs('out',exist_ok=True)
E=[]
for p in H:
  c=np.array(p['c'],float); r=np.array(p['r'],float); e=np.array(p['e'],float)
  if p['lab']==2: r=np.maximum(r,.034); c=c+[0,0,.035]   # orejitas un poquito más adelante: así su frente clarito no queda tapado por la cabeza (como en la referencia)
  E.append((p['n'],c,r,Rot.from_euler('XYZ',e).as_matrix()))
  if p['t']=='p': E.append((p['n']+'_b',c*[-1,1,1],r,Rot.from_euler('XYZ',e*[1,-1,-1]).as_matrix()))
NM=[e[0] for e in E]; IX={n:i for i,n in enumerate(NM)}
KS={'hocico':.03,'oreja':.025,'oreja_b':.025,'cola':.03,'pancita':.03}
def local(P,i): _,c,r,Rm=E[i]; return ((P-c)@Rm)/r
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def esdf(P,i): _,c,r,Rm=E[i]; return ell((P-c)@Rm,r)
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
def fHocico(P): return isPart(P,[IX['hocico']])
def fPancita(P): return isPart(P,[IX['pancita']])
def fOreja(P):
  out=np.full(len(P),-9.)
  for n in ['oreja','oreja_b']:
    i=IX[n]; q=local(P,i); Rm=E[i][3]; sg=np.sign(Rm[2,2])
    ex_,ey_,erx,ery=EARIN; sx=np.sign(E[i][1][0])
    inner=np.minimum(1-((P[:,0]-sx*ex_)/erx)**2-((P[:,1]-ey_)/ery)**2, sg*q[:,2]*3)   # el clarito de la oreja: donde está la mancha blanca del mapa (vista de frente)
    out=np.maximum(out,np.minimum(isPart(P,[i])*20,inner))
  return out
def fMano(P):
  out=np.full(len(P),-9.)
  for n in ['mano','mano_b']:
    i=IX[n]; _,c,r,Rm=E[i]; q=local(P,i); w=q@Rm.T; w/=np.linalg.norm(w,axis=1,keepdims=True)+1e-9
    d=np.array([-np.sign(c[0])*.35,-.45,.82]); d/=np.linalg.norm(d)
    out=np.maximum(out,np.minimum(isPart(P,[i])*20,w@d-.62))
  return out
def fPlanta(P):
  out=np.full(len(P),-9.)
  for n in ['pie','pie_b']:
    i=IX[n]; q=local(P,i); out=np.maximum(out,np.minimum(isPart(P,[i])*20,-q[:,1]-.6))
  return out
def fCola(P): return isPart(P,[IX['cola']])
def fCabeza(P): return isPart(P,[IX[n] for n in ['cabeza','cachete','cachete_b','hocico','oreja','oreja_b']])   # la cabeza entera (el osito de gomita la pinta de su segundo color)
# naricita y ojos: del mapa de frente
Lf=np.load('seg/C_frente.npy'); hF=Lf.shape[0]; sF=HW/hF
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
yy,xx=blob(5,lambda c:abs(c[0]-cF)<40); ny=(hF-yy.mean())*sF; nrx=(xx.max()-xx.min())/2*sF; nry=(yy.max()-yy.min())/2*sF; nc=rayz(0,ny)
print('nariz',nc.round(3),round(nrx,3),round(nry,3))
yy,xx=blob(4,lambda c:c[0]>cF); ex=((xx-cF)*sF).mean(); ey=(hF-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF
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
for f in [fCabeza,fHocico,fPancita,fOreja,fMano,fPlanta]: V,F=split(V,F,f,VAL); print(f.__name__,len(F))
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fCabeza')]=2
for n in ['fHocico','fPancita','fOreja','fMano','fPlanta']: role[TV(n)]=1
# 4) cada color se simplifica por separado sin mover su orilla
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[];off=0
for ro in range(3):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T=max(40,int(TRI*area[role==ro].sum()/area.sum()))
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
import sys as _s; _s.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from orillas import alisar   # las orillas entre colores, derechitas
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8); N=nrm(P)
print('final',len(P),'puntos',len(NF),'triángulos','por parte',np.bincount(RB[NF[:,0]],minlength=3))
# 5) costura del centro (x=0): cabeza, hocico, pancita y espalda; sin pasar por la naricita, la colita ni entre las piernas
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
import trimesh   # la costura se pega a la piel que de verdad se dibuja (la de menos triángulos), no a la forma ideal: así no queda flotando
TM=trimesh.Trimesh(P,NF,process=False); cp,_,tid=TM.nearest.on_surface(pts); pts=cp+TM.face_normals[tid]*.0028
nose_d=np.linalg.norm((pts-nc)/[nrx*1.6,nry*1.8,.06],axis=1)
cuerpo=E[IX['cadera']]; ybot=cuerpo[1][1]-cuerpo[2][1]*.55
keep=(pts[:,1]>ybot)&(fCola(pts)<-.01)&(nose_d>1)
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
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er]],'nariz':[round(float(v),3) for v in [*nc,nrx,nry]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
print('bytes',len(buf))
