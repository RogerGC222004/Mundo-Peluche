# Una sola piel suave sobre los huesos (bolitas), con los colores pintados encima y orillas de color limpias.
# Uso (en la misma carpeta): python3 piel.py huesos.json 2200   → out/piel.json (para el juego) y out/costura.json (la costura del centro)
import numpy as np,json,sys,base64
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 2200
E=[]
for p in H:
  c=np.array(p['c'],float); r=np.array(p['r'],float); e=np.array(p['e'],float)
  if p['lab']==2: r=np.maximum(r,.034)   # las orejitas con un poquito de grosor (tela doble)
  E.append((p['n'],c,r,Rot.from_euler('XYZ',e).as_matrix()))
  if p['t']=='p': E.append((p['n']+'_b',c*[-1,1,1],r,Rot.from_euler('XYZ',e*[1,-1,-1]).as_matrix()))
NM=[e[0] for e in E]; IX={n:i for i,n in enumerate(NM)}
KS={'cola':.03,'oreja':.025,'oreja_doblada':.025,'punta_doblada':.02,'cachete':.06,'cachete_b':.06}
def local(P,i): _,c,r,Rm=E[i]; return ((P-c)@Rm)/r
def esdf(P,i):
  _,c,r,Rm=E[i]; q=(P-c)@Rm; k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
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
# 1) la piel: cubitos que marchan sobre la forma y luego menos triángulos
lo=np.min([c-r.max() for _,c,r,_ in E],0)-.04; hi=np.max([c+r.max() for _,c,r,_ in E],0)+.04; h=.007
xs,ys,zs=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs,ys,zs,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+400000]) for i in range(0,len(G),400000)]).reshape(len(xs),len(ys),len(zs))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
vol6=np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]).sum()
if vol6<0: F=F[:,::-1]
print('cubitos',len(V),len(F))
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=TRI,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh()
V=V.astype(float); F=F.astype(int)
for _ in range(4): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
print('menos',len(V),len(F))
# 2) partes de color (campos que valen >0 adentro de la parte)
def isPart(P,ids):
  D=np.stack([esdf(P,i) for i in range(len(E))],1); m=np.zeros(len(E),bool); m[ids]=True
  return D[:,~m].min(1)-D[:,m].min(1)
ear=[IX[n] for n in ['oreja','oreja_doblada']]   # la puntita doblada va toda de tela por fuera
def fEar(P):
  out=np.full(len(P),-9.)
  for i in ear:
    _,c,r,Rm=E[i]; q=local(P,i)
    s=np.sign(Rm[1,2]) * -1 if NM[i]=='punta_doblada' else np.sign(Rm[2,2])
    inner=np.minimum(1-((q[:,0]/.66)**2+((q[:,1]+.06)/.84)**2), s*q[:,2]*3)
    out=np.maximum(out,np.minimum(isPart(P,[i]),inner))
  return out
NOSE=None
def fNose(P): c,rr=NOSE; return 1-(((P-c)/rr)**2).sum(1)
feet=[IX[n] for n in ['mano','mano_b','pie_tras','pie_tras_b']]
def fPad(P):
  out=np.full(len(P),-9.)
  for i in feet: q=local(P,i); out=np.maximum(out,np.minimum(isPart(P,[i])*20,-q[:,1]-.62))
  return out
def fTail(P): return isPart(P,[IX['cola']])
def fChest(P): return isPart(P,[IX['pecho']])
# la naricita: del mapa de partes (vista de frente) al punto de la piel
Lf=np.load('C_frente.npy'); hF=Lf.shape[0]; sF=1.15/hF
def cxm(M): rows=M[int(M.shape[0]*.45):]; q=np.where((rows!=0).any(0))[0]; return (q.min()+q.max())/2
cF=cxm(Lf); yy,xx=np.where(Lf==5); ny=(hF-yy.mean())*sF; nrx=(xx.max()-xx.min())/2*sF; nry=(yy.max()-yy.min())/2*sF
def rayz(x,y):
  P=np.array([[x,y,1.0]])
  for _ in range(200):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
nc=rayz(0,ny); NOSE=(nc,np.array([nrx*1.05,nry*1.1,.05]))
print('nariz',nc.round(3),round(nrx,3),round(nry,3))
# ojos: centro de las manchas negras
yy,xx=np.where(Lf==4); R_=xx>cF; ex=((xx[R_]-cF)*sF).mean(); ey=(hF-yy[R_].mean())*sF; er=np.sqrt(R_.sum()/np.pi)*sF
zc=max(rayz(ex,ey)[2],rayz(ex+er*.9,ey)[2],rayz(ex-er*.9,ey)[2],rayz(ex,ey+er*.9)[2])
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3))
# 3) cortar los triángulos por las orillas de cada campo (costuras limpias)
def split(V,F,f,only=None):
  fv=f(V); s=fv>0; ok=only(V,F) if only is not None else np.ones(len(F),bool); out=[]; cache={}; NV=[V]; n=len(V)
  def mid(a,b):
    nonlocal n
    k=(min(a,b),max(a,b))
    if k not in cache:
      t=np.clip(fv[a]/(fv[a]-fv[b]),.12,.88); NV.append((V[a]+(V[b]-V[a])*t)[None]); cache[k]=n; n+=1
    return cache[k]
  for ti,tri in enumerate(F):
    ss=s[tri]
    if ss.all() or (~ss).all() or not ok[ti]: out.append(tri); continue
    lone=[i for i in range(3) if (ss.sum()==1)==ss[i]][0]; a,b,c=tri[lone],tri[(lone+1)%3],tri[(lone+2)%3]
    p=mid(a,b); q=mid(a,c); out+= [[a,p,q],[p,b,c],[p,c,q]]
  return np.concatenate(NV),np.array(out)
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
FIELDS=[fTail,fChest,fEar,fPad]
for f in FIELDS: V,F=split(V,F,f); print(f.__name__,len(F))
for _ in range(2): d=sdf(V); gg=grad(V); V=V-(d/np.maximum((gg*gg).sum(1),1e-9))[:,None]*gg
print('cortado',len(V),len(F))
# 4) cada triángulo: su color y su lado (para la tela)
C=V[F].mean(1); role=np.zeros(len(F),int)
role[fChest(C)>0]=2; role[fTail(C)>0]=3; role[fEar(C)>0]=1; role[fPad(C)>0]=1
reg=np.zeros(len(F),int)
key={}; NVs=[]; NF=np.zeros_like(F); RB=[]
for t in range(len(F)):
  for j in range(3):
    k=(F[t,j],role[t],reg[t])
    if k not in key: key[k]=len(NVs); NVs.append(F[t,j]); RB.append(role[t]*8+reg[t])
    NF[t,j]=key[k]
P=V[np.array(NVs)]; N=nrm(P); RB=np.array(RB,np.uint8)
print('final',len(P),'puntos',len(NF),'triángulos', 'por parte',np.bincount(role,minlength=4))
np.savez('out/piel.npz',P=P,N=N,RB=RB,F=NF,eyes=np.array([ex,ey,zc+.004,er]))
# 5) la costura del centro (x=0), pegadita a la piel, sin pasar por la naricita ni la colita
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
nn=nrm(pts); pts=pts+nn*.0035
keep=(pts[:,1]>.16)&(fTail(pts)<-.01)&(fNose(pts)<-.3)
# el pedazo más largo que se queda
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur:
  if runs and keep[0] and runs[0][0]==0: runs[0]=cur+runs[0]
  else: runs.append(cur)
runs=sorted(runs,key=len,reverse=True)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in runs if len(r)>25]
print('costuras',[len(s) for s in seams])
json.dump(seams,open('out/costura.json','w'))

# 6) empacar para el juego: puntos (Int16), normales (Int8), color (Uint8) y triángulos (Uint16)
QS=float(np.abs(P).max())*1.002; p16=np.round(P/QS*32767).astype('<i2'); n8=np.round(N*127).astype('i1'); rb=(RB//8).astype('u1')
buf=p16.tobytes()+n8.tobytes()+rb.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
nose=NOSE[0]; json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode(),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er]],
  'nariz':[round(float(v),3) for v in [*nose,*NOSE[1]]]},open('out/piel.json','w'))
print('bytes',len(buf),'base64',len(base64.b64encode(buf)))
