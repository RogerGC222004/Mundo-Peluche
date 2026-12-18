# El peluchito hongo de la meseta en 3 piezas suaves que encajan (el juego las mueve aparte para sus trucos):
#   cuerpo: huevo crema con patitas, cachetitos rosas (uno por cada cachete del mapa) y costura al centro. Ligerito: hay hasta 87 en la meseta
#   sombrero: domo redondo (la forma sale de girar la silueta del mapa), con puntitos de fieltro dibujados a propósito
#             (uno por cada puntito del mapa, sobre todo de la vista de arriba) y laminitas crema por abajo; el resto va blanco
#             porque el juego lo pinta del color de cada hongo; costuras en cruz como la foto
#   brazo: un bracito colgando desde el hombro (el juego pone uno en el cuerpo y el otro saluda)
# Uso (en la carpeta del ajuste, con mapa.jpg y seg/): python3 piel_hongo.py huesos.json 600 8000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 2600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 16000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_hongo.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_hongo.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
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
OUT={}
# ========== 1) el cuerpo: huevo crema con patitas ==========
PZ.clear(); ESPEJO[0]=True; PISO[0]=True
def elip(n,k,esc=(1,1,1)):
  c,r,Rm=hb(n); r=r*esc; PZ.append((n,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k))
elip('cadera',.08); elip('panza',.08); elip('pecho',.08); elip('pie',.05); _cl,_rl,_=hb('laminas'); TECHO[0]=float(_cl[1])
# ojitos saltones (los pone el juego): lo negro del mapa de frente, pegado a la tela del cuerpo
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); js=[j for j in range(1,k_) if cen_[j][0]>cF]; j=max(js,key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
ex=((xx-cF)*sF).mean(); ey=(Lf.shape[0]-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF*1.12   # (el ojito saltón se ve un poquito más grande que lo negro del mapa)
Pe=rayo([ex,ey,2.],[0,0,-1.]); ne=nrm(Pe[None])[0]; yaw=float(np.arctan2(ne[0],ne[2])); pitch=float(-np.arcsin(np.clip(ne[1],-1,1)))
print('ojos',Pe.round(3),round(er,3),'gira',round(yaw,2),round(pitch,2))
CACH=manchas(['frente','perfil_der'],5,lambda p:p[2]>0,fr=1.0)
print('cachetes',[(p.round(3).tolist(),round(r,3)) for p,r in CACH])
_fc=campo(CACH)
def fCachete(P): return np.minimum(_fc(P),-isPart(P,['pie'])*20)
loB=np.array([-.5,-.01,-.45]); hiB=np.array([.5,.85,.45])
OUT['cuerpo'],Pc_,NFc=pieza('cuerpo',[fCachete],[1],loB,hiB,TRI,MID,chicas=(1,))
yEye=Pe[1]
OUT['cuerpo']['costura']=costura('x',lambda q:((q[:,2]<0)|(q[:,1]<yEye-.13))&(isPart(q,['pie'])<-.01)&(fCachete(q)<-.01)&(q[:,1]>.06)&(nrm(q)[:,1]>-.3),loB,hiB,malla=(Pc_,NFc))
OUT['ojos']=[round(float(v),3) for v in [Pe[0],Pe[1],Pe[2]-.004,er,yaw,pitch]]
# ========== 2) el bracito: cuelga desde el hombro (en el juego el hombro queda en el origen) ==========
c_b,r_b,R_b=hb('brazo'); kL=int(np.argmax(r_b)); ax=R_b[:,kL].copy()
if ax[1]>0: ax=-ax   # que apunte hacia abajo
piv=c_b-ax*r_b[kL]*.7; ang=float(np.arctan2(ax[0],-ax[1]))*.8   # (un poco más caído que el ajuste: de frente la punta salía de la silueta)
L_=r_b[kL]*1.5; rr=float(np.sort(r_b)[:2].mean())
PZ.clear(); ESPEJO[0]=False; PISO[0]=False; TECHO[0]=None; Y0=.5
PZ.append(('brazo',lambda P:ell(P-[0,Y0-L_*.45,0],np.array([rr*.85,L_*.55,rr*.85])),.04))
PZ.append(('mano',lambda P:ell(P-[0,Y0-L_*.85,0],np.array([rr*1.05,rr*1.1,rr*1.0])),.05))   # la manita un poquito más gordita, como la foto
OUT['brazo'],Pb,_=pieza('brazo',[],[],np.array([-.15,Y0-L_*1.15,-.15]),np.array([.15,Y0+.1,.15]),max(80,TRI//8),4000,h=.004)
OUT['brazo']['y0']=Y0; OUT['hombro']=[round(float(v),3) for v in [piv[0],piv[1],piv[2],ang]]
print('hombro',OUT['hombro'],'largo',round(L_,3),'grueso',round(rr,3))
# ========== 3) el sombrero: domo que sale de girar la silueta del mapa, con laminitas por abajo ==========
def perfil(M,c,s_,labs):   # medio ancho del sombrero en cada altura
  m=np.isin(M,labs); hh=M.shape[0]; ys=np.where(m.any(1))[0]; out={}
  for v in ys:
    xs=np.where(m[v])[0]; out[(hh-v)*s_]=max(abs(xs.min()-c),abs(xs.max()-c))*s_
  return out
pf=perfil(Lf,cF,sF,[1,16]); ps=perfil(Ls,Ls.shape[1]/2+HZ0/sS,sS,[1,16])
yy_=np.arange(0,1.2,.002); Rf=np.interp(yy_,sorted(pf),[pf[k] for k in sorted(pf)],left=0,right=0); Rs=np.interp(yy_,sorted(ps),[ps[k] for k in sorted(ps)],left=0,right=0)
RY=ndi.gaussian_filter1d((Rf+Rs)/2,3); YT=yy_[np.where(RY>.005)[0].max()]; YR=min(min(pf),min(ps))   # la orilla de abajo del domo (lo rojo más bajo)
c_l,r_l,_=hb('laminas')
YR=max(YR,c_l[1]-r_l[1]*.2); print('domo de',round(YR,3),'a',round(YT,3),'ancho',round(RY.max(),3))
def domo(P):
  rho=np.hypot(P[:,0],P[:,2]-HZ0); R=np.interp(P[:,1],yy_,RY)
  return np.maximum(np.maximum(rho-R,YR-P[:,1]),P[:,1]-YT)*.9
PZ.clear(); ESPEJO[0]=False; PISO[0]=False
PZ.append(('domo',domo,.02)); PZ.append(('laminas',lambda P:ell(P-c_l,r_l*[1,1.15,1]),.03))
PUNT=manchas(['arriba','perfil_der','perfil_izq','frente','atras'],16,lambda p:p[1]>YR+.02,fr=1.05,sep=1.05)
print('puntitos',len(PUNT))
_fp=campo(PUNT)
def fPuntito(P): return np.minimum(_fp(P),P[:,1]-YR-.01)
def fLaminas(P):   # lo de abajo del sombrero, crema (con una orillita del color del sombrero, como la foto vista desde abajo)
  rho=np.hypot(P[:,0],P[:,2]-HZ0); return np.minimum(np.minimum(isPart(P,['laminas'])*20,-nrm(P)[:,1]-.25),RY.max()*.9-rho)
loS=np.array([-.6,YR-.15,-.6+HZ0]); hiS=np.array([.6,YT+.03,.6+HZ0])
OUT['sombrero'],Ps_,NFs=pieza('sombrero',[fPuntito,fLaminas],[1,2],loS,hiS,int(TRI*1.2),MID,chicas=(1,),fch=1.6)
kc=lambda q:(fPuntito(q)<-.006)&(nrm(q)[:,1]>-.05)&(q[:,1]>YR+.01)
OUT['sombrero']['costura']=costura('x',kc,loS,hiS,malla=(Ps_,NFs))+costura('z',kc,loS,hiS,z0=HZ0,malla=(Ps_,NFs))
OUT['laminas_y']=round(float(c_l[1]-r_l[1]),3); OUT['k_alto']=round(float(YT),3)
json.dump(OUT,open('out/piel.json','w'))
print('listo, bytes',sum(len(OUT[k]['b']) for k in ['cuerpo','brazo','sombrero']))
