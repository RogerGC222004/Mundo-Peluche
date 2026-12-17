# Una sola piel suave sobre los huesos (bolitas), con los colores pintados encima y orillas de color limpias.
# Uso (en la misma carpeta): python3 piel.py huesos.json 2200 9000   → out/piel.json (para el juego) y out/costura.json (la costura del centro)
# (2200: triángulos al final; 9000: piel mediana donde se cortan las orillas de color)
import numpy as np,json,sys,base64,os
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 2200; MID=int(sys.argv[3]) if len(sys.argv)>3 else 9000
E=[]
for p in H:
  c=np.array(p['c'],float); r=np.array(p['r'],float); e=np.array(p['e'],float)
  if p['lab']==2: r=np.maximum(r,.034)   # las orejitas con un poquito de grosor (tela doble)
  E.append((p['n'],c,r,Rot.from_euler('XYZ',e).as_matrix()))
  if p['t']=='p': E.append((p['n']+'_b',c*[-1,1,1],r,Rot.from_euler('XYZ',e*[1,-1,-1]).as_matrix()))
# v313b: las 2 orejitas son una cadenita de huesitos a lo largo (la doblada es el espejo de la derecha, con un doblez suave)
FOLD_G=20; FOLD_TH=128; FOLD_S=.03; FOLD_L=.07   # la puntita se dobla sobre el ancho de la oreja (como tela) hacia adelante, un poquito hacia afuera; dónde se dobla y qué tan largo es el doblez
def cadena(c,r,Rm,fold=False,N=11,M=200):
  v0,u0,n0=Rm[:,0],Rm[:,1],Rm[:,2]; a=r[1]; ss=np.linspace(-a,a,M); ds=ss[1]-ss[0]
  if fold:
    ax=Rot.from_rotvec(n0*np.radians(FOLD_G)).apply(v0); th=np.radians(FOLD_TH)
  S=[];V=[];U=[];NN=[]; p=c-u0*a
  for s in ss:
    if fold:
      t=np.clip((s-(FOLD_S-FOLD_L/2))/FOLD_L,0,1); t=t*t*(3-2*t); Rb=Rot.from_rotvec(ax*th*t).as_matrix()
    else: Rb=np.eye(3)
    v,u,n=Rb@v0,Rb@u0,Rb@n0; S.append(p.copy()); V.append(v); U.append(u); NN.append(n); p=p+u*ds
  S,V,U,NN=map(np.array,(S,V,U,NN)); hw=r[0]*np.sqrt(np.maximum(1-(ss/a)**2,0))
  return (S,V,U,NN,ss,hw,a)
_,c0,r0,R0=[e for e in E if e[0]=='oreja'][0]; Mx=np.diag([-1.,1,1]); r0=r0*[1,1,0]+[0,0,.05]   # orejitas más delgaditas (como en la referencia)
E=[e for e in E if e[0] not in ('oreja','oreja_doblada','punta_doblada')]
SPINES={}; EARN={}; TREE={}
from scipy.spatial import cKDTree
for nm,c,R_,fold in [('oreja',c0,R0,False),('orejad',c0*[-1,1,1],Mx@R0@Mx,True)]:
  SPINES[nm]=cadena(c,r0,R_,fold); TREE[nm]=cKDTree(SPINES[nm][0]); EARN[nm]=[nm]; E.append((nm,c,r0,R_))
def bent(P,nm):
  S,V,U,NN,ss,hw,a=SPINES[nm]; j=TREE[nm].query(P)[1]; D=P-S[j]
  return np.stack([(D*V[j]).sum(1),ss[j]+(D*U[j]).sum(1),(D*NN[j]).sum(1)],1)   # la oreja «enderezada»: ancho, largo y grosor
NM=[e[0] for e in E]; IX={n:i for i,n in enumerate(NM)}
KS={'cola':.03,'oreja':.025,'orejad':.025,'oreja_doblada':.025,'punta_doblada':.02,'cachete':.06,'cachete_b':.06}
def local(P,i): _,c,r,Rm=E[i]; return ((P-c)@Rm)/r
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def esdf(P,i):
  _,c,r,Rm=E[i]
  if E[i][0] not in SPINES: return ell((P-c)@Rm,r)
  q=bent(P,E[i][0]); d=ell(q,r); cut=ell(q-[0,-.02*r[1],r[2]*.95],r*[.68,.84,.8])   # la oreja es una cucharita: el frente está hundido
  h=np.maximum(.012-np.abs(d+cut),0)/.012; return np.maximum(d,-cut)+h*h*.012*.25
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
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh()   # primero a una piel mediana (orillas de color finitas, pero sin tantos puntos)
V=V.astype(float); F=F.astype(int)
for _ in range(3): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
# 2) partes de color (campos que valen >0 adentro de la parte)
def isPart(P,ids):
  D=np.stack([esdf(P,i) for i in range(len(E))],1); m=np.zeros(len(E),bool); m[ids]=True
  return D[:,~m].min(1)-D[:,m].min(1)
def fEar(P):
  out=np.full(len(P),-9.)
  for nm,(S,V,U,NN,ss,hw,a) in SPINES.items():
    q=bent(P,nm); w,sl,nn=q[:,0],q[:,1],q[:,2]
    inner=np.minimum(1-(w/(.62*r0[0]))**2-((sl+.03*a)/(.8*a))**2, nn*30)   # el rosa es un óvalo parejito al frente de la oreja (sigue el doblez)
    out=np.maximum(out,np.minimum(isPart(P,[IX[n] for n in EARN[nm]])*20,inner))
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
def split(V,F,f,VAL):
  # corta los triángulos donde el campo f cambia de signo; VAL guarda el valor de cada campo en cada punto (los puntos nuevos: a la mitad, en línea recta)
  fv=f(V); VAL[f.__name__]=fv; s=fv>0; out=[]; cache={}; NV=[V]; NW={k:[v] for k,v in VAL.items()}; n=len(V)
  def mid(a,b):
    nonlocal n
    k=(min(a,b),max(a,b))
    if k not in cache:
      t=np.clip(fv[a]/(fv[a]-fv[b]),.06,.94); NV.append((V[a]+(V[b]-V[a])*t)[None])
      for kk,v in VAL.items(): NW[kk].append(np.array([v[a]+(v[b]-v[a])*t]))
      cache[k]=n; n+=1
    return cache[k]
  for ti,tri in enumerate(F):
    ss=s[tri]
    if ss.all() or (~ss).all(): out.append(tri); continue
    lone=[i for i in range(3) if (ss.sum()==1)==ss[i]][0]; a,b,c=tri[lone],tri[(lone+1)%3],tri[(lone+2)%3]
    p=mid(a,b); q=mid(a,c); out+= [[a,p,q],[p,b,c],[p,c,q]]
  for kk in VAL: VAL[kk]=np.concatenate(NW[kk])
  return np.concatenate(NV),np.array(out)
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
FIELDS=[fTail,fChest,fEar,fPad]
VAL={}
for f in FIELDS: V,F=split(V,F,f,VAL); print(f.__name__,len(F))
print('cortado',len(V),len(F))
# 4) cada triángulo: su color y su lado (para la tela)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0   # el lado de cada triángulo: con los valores de sus 3 puntas (no se vuelve a medir en el centro)
role[TV('fChest')]=2; role[TV('fTail')]=3; role[TV('fEar')]=1; role[TV('fPad')]=1
reg=np.zeros(len(F),int)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[];off=0
for ro in range(4):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T=max(40,int(TRI*area[role==ro].sum()/area.sum()))
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
def _proj(V,n=2):
  for _ in range(n): d=sdf(V); gg=grad(V); V=V-(d/np.maximum((gg*gg).sum(1),1e-9))[:,None]*gg
  return V
import sys as _s; _s.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from orillas import alisar   # las orillas entre colores, derechitas
_pp=alisar(list(zip(Ps,Fs)),_proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=np.concatenate(Ps); NF=np.concatenate(Fs); RB=(np.concatenate(Rs)*8).astype(np.uint8)
for _ in range(3): d=sdf(P); gg=grad(P); P=P-(d/np.maximum((gg*gg).sum(1),1e-9))[:,None]*gg
N=nrm(P); role=RB[NF[:,0]]//8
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
