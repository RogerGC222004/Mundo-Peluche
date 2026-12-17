# Una sola piel suave sobre los huesos de la ovejita: la lana con bolitas (como nube), la carita, el hocico, las orejitas y las patitas del segundo color,
# y las pezuñas y la naricita más oscuras. Las bolitas de la lana son parte de la misma piel (se funden suavecito), igual de los dos lados.
# Uso (en la carpeta del ajuste, con mapa.jpg): python3 piel_ovejita.py huesos.json 3000 12000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy.spatial.transform import Rotation as Rot
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes,find_contours
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3000; MID=int(sys.argv[3]) if len(sys.argv)>3 else 12000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
# las vistas y sus escalas: las mismas del ajuste
_src=open(os.path.join(AQUI,'ajustar_huesos_ovejita.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_ovejita.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; cxf=_g['cx']
LANA={'gorro','copete','pecho','panza','cadera','cola'}; RB=float(os.environ.get('RB','.065')); PASO=float(os.environ.get('PASO','.11'))
E=[]; PATA={}
for p in H:
  c=np.array(p['c'],float); r=np.array(p['r'],float); e=np.array(p['e'],float)
  if p['n'] in LANA and p['n']!='cola': r=np.maximum(r-RB*.5,.03)   # la lana se encoge un poquito: las bolitas la vuelven a inflar (la colita es una bolita redonda, sin bolitas encima)
  if p['n'] in ('pata_del','pata_tras'): e=np.zeros(3); PATA[p['n']]=(c,r)
  if p['n'] in ('pie_del','pie_tras'): lc,lr=PATA['pata'+p['n'][3:]]; c=np.array([lc[0],.03,lc[2]]); r=np.array([lr[0]*1.07,.03,lr[2]*1.07]); e=np.zeros(3)
  E.append((p['n'],c,r,Rot.from_euler('XYZ',e).as_matrix()))
  if p['t']=='p': E.append((p['n']+'_b',c*[-1,1,1],r,Rot.from_euler('XYZ',e*[1,-1,-1]).as_matrix()))
NM=[e[0] for e in E]; IX={n:i for i,n in enumerate(NM)}
# patitas: cilindritos de fieltro derechitos (de la pezuña hasta adentro de la lana) y la pezuña, un poquito más ancha, planita y tocando el piso
# la patita entra bien adentro de la lana (hasta pasar dónde empieza la lana arriba de ella, también en su orilla) y se angosta hacia arriba para que la lana la tape
def _ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def _lana_abajo(x,z):
  for y in np.arange(0,.8,.002):
    if min(_ell((np.array([[x,y,z]])-c)@Rm,r)[0] for n,c,r,Rm in E if n in LANA)<0: return y
  return .4
FORMA={}
for n,c,r,_ in E:
  if n.startswith('pata_'):
    rx,rz=r[0]*.97,r[2]*.97; ya=_lana_abajo(c[0],c[2])
    FORMA[n]=(c,rx,rz,.04,ya+.10,.03,ya-.05)
  if n.startswith('pie_'): FORMA[n]=(c,r[0],r[2],0.,.065,.018,9.)
def palo(P,c,rx,rz,y0,y1,rr,ya):
  t=np.clip((P[:,1]-ya)/max(y1-ya,1e-3),0,1); k=1-.55*t   # de ya para arriba se angosta
  q=P-c; dxz=(np.sqrt((q[:,0]/(rx*k))**2+(q[:,2]/(rz*k))**2)-1)*min(rx,rz)*k+rr; dy=np.abs(P[:,1]-(y0+y1)/2)-(y1-y0)/2+rr
  return np.sqrt(np.maximum(dxz,0)**2+np.maximum(dy,0)**2)+np.minimum(np.maximum(dxz,dy),0)-rr
KS={'oreja':.02,'oreja_b':.02,'hocico':.04,'pie_del':.025,'pie_del_b':.025,'pie_tras':.025,'pie_tras_b':.025,'cola':.03}
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def esdf(P,i):
  if NM[i] in FORMA: return palo(P,*FORMA[NM[i]])
  _,c,r,Rm=E[i]; return ell((P-c)@Rm,r)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def base_sdf(P):
  d=esdf(P,0)
  for i in range(1,len(E)): d=smin(d,esdf(P,i),KS.get(NM[i],.05))
  return d
def isPart(P,ids):
  D=np.stack([esdf(P,i) for i in range(len(E))],1); m=np.zeros(len(E),bool); m[ids]=True
  return D[:,~m].min(1)-D[:,m].min(1)
ILANA=[i for i,n in enumerate(NM) if n in LANA]
def grad_f(f,P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(f(P+dp)-f(P-dp))/(2*eps)
  return g
# 1) las bolitas de la lana: puntos repartidos parejito sobre la lana (de un lado y en espejo), un poquito metidos en la piel
def malla(f,h,pad=.06):
  lo=np.min([c-r.max() for _,c,r,_ in E],0)-pad; hi=np.max([c+r.max() for _,c,r,_ in E],0)+pad
  xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
  G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([f(G[i:i+300000]) for i in range(0,len(G),300000)]).reshape(len(xs_),len(ys_),len(zs_))
  V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
  if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]).sum()<0: F=F[:,::-1]
  return V,F,lo,hi
Vb,_,_,_=malla(base_sdf,.012)
Nb=grad_f(base_sdf,Vb); Nb/=np.linalg.norm(Nb,axis=1,keepdims=True)
lana=(isPart(Vb,[i for i in ILANA if NM[i]!='cola'])>.012)&(Vb[:,0]>=-1e-6)
rng=np.random.default_rng(7); cand=np.where(lana)[0]; rng.shuffle(cand)   # semilla fija: sale igual cada vez
tomados=[]; celda={}
def cerca(p):
  k=tuple((p//PASO).astype(int))
  for a in (-1,0,1):
    for b in (-1,0,1):
      for c in (-1,0,1):
        for q in celda.get((k[0]+a,k[1]+b,k[2]+c),[]):
          if np.linalg.norm(q-p)<PASO: return True
  return False
for i in cand:
  p=Vb[i]
  if cerca(p) or cerca(p*[-1,1,1]): continue
  tomados.append(i); k=tuple((p//PASO).astype(int)); celda.setdefault(k,[]).append(p)
BC=[];BR=[]
for i in tomados:
  rb=RB
  c=Vb[i]-Nb[i]*rb*.42
  if c[0]<PASO*.35: c[0]=0.; BC.append(c); BR.append(rb)
  else: BC+= [c,c*[-1,1,1]]; BR+=[rb,rb]
BC=np.array(BC); BR=np.array(BR); TREE=cKDTree(BC)
print('bolitas de lana',len(BC))
def bolitas(P,k=8):
  dd,ii=TREE.query(P,k=k); d=np.linalg.norm(P[:,None,:]-BC[ii],axis=2)-BR[ii]; out=d[:,0]
  for j in range(1,k): out=smin(out,d[:,j],.02)
  return out
def lana_sdf(P):   # distancia a la lana (con sus bolitas)
  D=np.stack([esdf(P,i) for i in ILANA],1).min(1); return np.minimum(D,bolitas(P))
def sdf(P): return smin(base_sdf(P),bolitas(P),.015)
def grad(P,eps=1e-3): return grad_f(sdf,P,eps)
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
# 2) la piel
V,F,lo,hi=malla(sdf,.007); print('cubitos',len(V),len(F))
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)
# 3) colores: lana (1er color), carita/hocico/orejitas/patitas (2o color), pezuñas y naricita (más oscuras)
IB=[i for i,n in enumerate(NM) if n not in LANA]; IPIE=[i for i,n in enumerate(NM) if n.startswith('pie_')]
Lf=np.load('seg/C_frente.npy').astype(int); hF=Lf.shape[0]; sF=SC['frente']; cF=cxf(Lf)
def rayz(x,y):
  P=np.array([[x,y,1.2]])
  for _ in range(400):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
def blob(lab,pick):
  k,cc,st,cen=cv2.connectedComponentsWithStats((Lf==lab).astype(np.uint8),8); js=[j for j in range(1,k) if pick(cen[j])]; j=max(js,key=lambda j:st[j,4]); return np.where(cc==j)
yy,xx=blob(5,lambda c:abs(c[0]-cF)<60); NY=(hF-yy.mean())*sF; NRX=(xx.max()-xx.min())/2*sF; NRY=(yy.max()-yy.min())/2*sF; NC=rayz(0,NY)
yy,xx=blob(4,lambda c:c[0]>cF); ex=((xx-cF)*sF).mean(); ey=(hF-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF
er*=1.15; _zs=[rayz(ex+dx,ey+dy)[2] for dx,dy in [(0,0),(er*.9,0),(-er*.9,0),(0,er*.9),(0,-er*.9)]]; zc=(_zs[0]+max(_zs))/2-.004   # la carita es redondita: el ojito va al ras de su parte más alta (si no, se hunde y solo se ve una orillita)
print('naricita',NC.round(3),round(NRX,3),round(NRY,3),'ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3))
def fColor(P):   # positivo: segundo color (no es lana); donde la patita ya entró a la lana, gana la lana
  Db=np.stack([esdf(P,i)+(np.maximum(P[:,1]-FORMA[NM[i]][6]-.03,0)*.8 if NM[i].startswith('pata_') else 0) for i in IB],1).min(1); return lana_sdf(P)-Db
def fNariz(P): return np.minimum((1-(P[:,0]/NRX)**2-((P[:,1]-NY)/NRY)**2)*min(NRX,NRY)*.5,P[:,2]-(NC[2]-.03))
def fOscuro(P): return np.minimum(np.maximum(isPart(P,IPIE),fNariz(P)),fColor(P)+.004)
# 4) cortar por las orillas de color (mitad derecha, triangulitos finos solo junto a las orillas)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F))
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
V,F=afinar(V,F,[fColor,fOscuro],proj,2); print('afinada',len(V),len(F))
VAL={}
for f in [fColor,fOscuro]: V,F=split(V,F,f,VAL); print(f.__name__,len(F))
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fColor')]=1; role[TV('fOscuro')]=2
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035); print('orillas con menos puntitos',len(V),len(F))
# 5) cada color se simplifica aparte sin mover su orilla
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(3):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(30,int(TRI/2*area[role==ro].sum()/area.sum()*(2.5 if ro==2 else 1.6 if ro==1 else 1)))   # carita, orejitas y patitas con más detalle
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar   # las orillas entre colores, derechitas
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RBv=np.concatenate(Rs).astype(np.uint8)
# espejo: la mitad izquierda es la derecha volteada; los puntos del centro (x=0) se comparten
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RBv=np.concatenate([RBv,RBv[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por parte',np.bincount(RBv[NF[:,0]],minlength=3))
# 6) costura del centro de la carita (de la frente a la barbilla), pegada a la piel que se dibuja
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp,_,tid=TM.nearest.on_surface(pts); pts=cp+TM.face_normals[tid]*.0028
keep=(fColor(pts)>.01)&(isPart(pts,[IX['cara'],IX['hocico']])>0)&(fNariz(pts)<-.004)
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur: runs.append(cur)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>12]
print('costuras',[len(s) for s in seams])
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RBv.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RBv); print('bytes',len(buf))
