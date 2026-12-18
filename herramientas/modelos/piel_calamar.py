# La piel nueva del calamar del mar (#34), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Nada acostado con la punta de la capucha por delante (+z) y los bracitos detrás. La capucha y la cabeza salen rebanada por rebanada a lo largo
# (de lado el alto, de arriba el ancho); las 2 aletitas de diamante planitas con la forma de arriba; los 8 bracitos son tubitos gorditos de la
# cabeza a sus puntitas (en anillo, como se ven desde atrás) y en medio se cierra con una bolita (sin hueco que parezca boquita); los 2 tentáculos
# largos van abajo a los lados con su paletita. Colores: capucha y cabeza de un tono, bracitos y tentáculos más claritos (el juego le pone su color
# y le pinta la sombrita de abajo, porque brilla sin sombras). Sin boca. Igual de los dos lados. Los ojitos van aparte (los del mar).
# Uso: python3 reacomodar.py ref.jpg mapa.jpg ref_ok.png mapa_ok.png; python3 mapa_partes.py mapa_ok.png seg; python3 piel_calamar.py 2000 10000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 2000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 10000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LARGO=2.3   # de la punta de la capucha a la punta de las paletitas (como el de antes)
def sin_orillitas(L):
  m=L==16
  if not m.any(): return L
  _,(i,j)=ndi.distance_transform_edt(m,return_indices=True); return L[i,j]
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
Ls,Lt,La=[sin_orillitas(np.load(f'seg/C_{n}.npy').astype(int)) for n in ['perfil_der','arriba','atras']]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
CUE=[1,7,4]   # capucha, cabeza, ojos
rs0,rs1,cs0,cs1=ext(Ls>0); ss=LARGO/(cs1-cs0); rt0,rt1,_,_=ext(Lt>0); st=LARGO/(rt1-rt0)
_,_,a,b=ext(Lt==1); cxt=(a+b)/2
_c=np.where(np.isin(Ls,CUE).any(0))[0]; _r=np.where(np.isin(Ls,CUE))[0]; RS=(_r.min()+_r.max())/2
def zS(c): return (c-(cs0+cs1)/2)*ss
def yS(r): return (RS-r)*ss
def zT(r): return LARGO/2-(r-rt0)*st
def xT(c): return (c-cxt)*st
print('escalas lado %.5f arriba %.5f'%(ss,st))
h=.007; xs_=np.arange(-.5,.5+h/2,h); ys_=np.arange(yS(rs1)-.06,yS(rs0)+.06,h); zs_=np.arange(-LARGO/2-.06,LARGO/2+.06,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij'); PP=np.stack([X,Y,Z],-1)
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
# ---------- capucha y cabeza: de lado arriba/abajo en cada z, de arriba el ancho ----------
yt=np.full(Ls.shape[1],np.nan); yb=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(np.isin(Ls[:,c],CUE+[2]))[0]
  if len(t): yt[c]=yS(t.min()); yb[c]=yS(t.max())
_ok=np.isfinite(yt); czs=zS(np.arange(Ls.shape[1])); yt[_ok]=suave(yt[_ok],3); yb[_ok]=suave(yb[_ok],3)
wt=np.full(Lt.shape[0],np.nan)
for r in range(Lt.shape[0]):
  m=np.isin(Lt[r],[1,7]); c=int(round(cxt))
  if not m[c]: continue
  a=c
  while a>0 and m[a-1]: a-=1
  wt[r]=(cxt-a)*st
  if (Lt[max(0,r-3):r+4]==4).any(): wt[r]=np.nan   # junto a los ojitos se rellena con lo de arriba y abajo
_okt=np.isfinite(wt); zt_=zT(np.arange(Lt.shape[0]))
WT=np.interp(zs_,zt_[_okt][::-1],suave(wt[_okt],3)[::-1],left=0,right=0); _g=ndi.gaussian_filter1d(WT,8); WT=np.where(WT>0,np.maximum(WT,_g),WT)
YT=np.interp(zs_,czs[_ok],yt[_ok],left=np.nan,right=np.nan); YB=np.interp(zs_,czs[_ok],yb[_ok],left=np.nan,right=np.nan)
fu=~np.isfinite(YT)|(WT<=.005); YT[fu]=0; YB[fu]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WT,1e-4); vale=~fu&(RY>.005)
Dcue=con_signo(((np.abs(X)/RX[None,None,:])**2+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**2<=1)&vale[None,None,:])
ZH=zS(ext(np.isin(Ls,[7]))[2])   # donde termina la cabeza (empiezan los bracitos)
_jh=np.argmin(np.abs(zs_-(ZH+.04))); YH=float(YC[_jh]); RH=float(min(RX[_jh],RY[_jh]))
print('cuerpo: largo %.3f, alto %.3f, ancho %.3f, cabeza termina en z %.3f'%(np.ptp(zs_[vale]),np.nanmax(YT-YB),WT.max()*2,ZH),flush=True)
# ---------- aletitas de diamante: la forma de arriba, planitas a la altura de lado, con la raíz metida al costado ----------
def planas(M,a_x,a_z,grosor,y0):
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.2
  D=np.full(X.shape,.1,np.float32)
  for u,v,r in zip(a_x(xs[k_]),a_z(ys[k_]),dist[ys[k_],xs[k_]]*st*1.05):
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03; c=np.array([u,y0,v])
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],(np.sqrt(dx*dx+(dy/f)**2+dz*dz)-r)*f)
  return D
_ma=mayor((Lt==2)&(np.arange(Lt.shape[1])>cxt)[None,:]); _r,_=np.where(Ls==2); YAL=float(yS(np.mean(_r)))
_j=np.argmin(np.abs(zs_-(zT(ext(_ma)[0])+zT(ext(_ma)[1]))/2)); YAL=float(np.clip(YAL,YC[_j]-RY[_j]*.5,YC[_j]+RY[_j]*.3))
_ma2=_ma.copy()
for r in np.where(_ma.any(1))[0]: _ma2[r,int(cxt):np.where(_ma[r])[0].min()+1]=True   # (la aletita se rellena hasta el centro: así queda bien pegada a la capucha, que en la punta es delgadita)
Dale=planas(_ma2,xT,zT,.045,YAL)
# ---------- bracitos y tentáculos: tubitos redonditos (bolitas en fila) ----------
def tubito(pts,rads,n=40):
  D=np.full(X.shape,.1,np.float32); pts=np.asarray(pts,float); rads=np.asarray(rads,float)
  s=np.linspace(0,1,n); seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; seg/=seg[-1]
  C=np.stack([np.interp(s,seg,pts[:,k]) for k in range(3)],1); R_=np.interp(s,seg,rads)
  for c,r in zip(C,R_):
    m=r+.02; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
_,_,c0,_=ext(np.isin(Ls,[8])); ZTIP=zS(c0)+.05   # la puntita de los bracitos (de lado)
# desde atrás: qué tan abiertos van (el anillo de puntitas), con la escala del ancho del cuerpo
_a0,_a1,_b0,_b1=ext(La>0); _,_,_c0,_c1=ext(np.isin(La,[1,7])); fa=2*WT.max()/(_c1-_c0)
_ys,_xs=np.where(La==8); _cy=(_a0+_a1)/2
_yy,_=np.where(Ls==8); RAy=(yS(_yy.min())-yS(_yy.max()))/2*.85   # de lado: qué tan abiertos van de arriba a abajo
_,_,_x0,_x1=ext(Lt==8); RAx=(_x1-_x0)/2*st*.85   # de arriba: de lado a lado
print('bracitos: puntita z %.3f, abiertos %.3f x %.3f'%(ZTIP,RAx,RAy))
RB_=.055
Dbra=np.full(X.shape,.1,np.float32)
for i in range(8):
  a=(i+.5)/8*2*np.pi; u=np.array([np.sin(a),np.cos(a),0.]); ua=u*[RAx,RAy,0]
  r0=RH*.55; p0=np.array([0,YH,ZH+.06])+u*r0; p1=np.array([0,YH,(ZH+ZTIP)/2])+(u*r0+ua)/2*1.05; p2=np.array([0,YH,ZTIP+.04*np.cos(3*a)])+ua
  Dbra=np.minimum(Dbra,tubito([p0,p1,p2],[RB_*1.15,RB_*1.05,RB_*.8]))
Dbra=np.minimum(Dbra,np.linalg.norm(PP-[0,YH,ZH-.02],axis=-1).astype(np.float32)-RH*.75)   # en medio se cierra (sin hueco)
# los 2 tentáculos largos con su paletita: de arriba dónde (x, z) y de lado a qué altura
_l,_n=ndi.label(Lt==6); _ps=[ndi.center_of_mass(Lt==6,_l,i) for i in range(1,_n+1)]; _pr,_pc=max(_ps,key=lambda q:q[1]); _pm=_l==(1+max(range(_n),key=lambda i:_ps[i][1]))
_a,_b,_c,_d=ext(_pm); PZ=zT(_pr); PX=abs(xT(_pc)); PLz=(_b-_a)/2*st; PLx=(_d-_c)/2*st
_r,_=np.where(Ls==6); PY=float(yS(np.mean(_r))) if len(_r) else YH-.1
Dten=np.full(X.shape,.1,np.float32)
for sx in (1,-1):
  q0=np.array([sx*RH*.35,YH-RH*.35,ZH+.04]); q2=np.array([sx*PX,PY,PZ+PLz*.8]); q1=(q0+q2)/2+[0,-.02,0]
  Dten=np.minimum(Dten,tubito([q0,q1,q2],[.03,.026,.024]))
  q=(PP-[sx*PX,PY,PZ])/np.array([PLx,PLx*.6,PLz]); k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/np.array([PLx,PLx*.6,PLz]),axis=-1)
  Dten=np.minimum(Dten,(k0*(k0-1)/np.maximum(k1,1e-9)).astype(np.float32))
print('tentáculos: paletita en x %.3f y %.3f z %.3f'%(PX,PY,PZ),flush=True)
D=smin(Dcue,Dale,.04); D=smin(D,Dbra,.05); D=smin(D,Dten,.04)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[np.minimum(Dcue,Dale),np.minimum(Dbra,Dten)]   # 0 capucha, cabeza y aletitas, 1 bracitos y tentáculos
def _mc(G,P,lo_=lo,h_=h):
  q=(P-lo_)/h_; return ndi.map_coordinates(G,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def sdf(P): return _mc(D,P)
def queParte(P): return np.argmin(np.stack([_mc(G,P) for G in PARTES],1),1)
def grad(P,eps=1e-3,f=None):
  f=f or sdf; g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(f(P+dp)-f(P-dp))/(2*eps)
  return g
def nrm(P,f=None): g=grad(P,f=f); return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(V,n=3,f=None):
  f=f or sdf
  for _ in range(n): d=f(V); g=grad(V,f=f); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
def malla(G,lo_,h_,mid,f):
  V,F,_,_=marching_cubes(G,0,spacing=(h_,h_,h_)); V+=lo_
  if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
  c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=mid,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); return proj(V.astype(float)+c0,f=f),F.astype(int)
V,F=malla(D,lo,h,MID,sdf); print('mediana',len(V),len(F),flush=True)
def rayo(P0,d,f=None):
  f=f or sdf; P=np.array(P0,float)[None]
  for _ in range(800):
    dd=f(P)[0]
    if dd<1e-4: break
    P=P+np.array(d)*max(dd,5e-4)
  return P[0]
# ---------- ojitos saltones: de lado dónde están, encima de la piel y mirando hacia afuera de ella ----------
_e=mayor(Ls==4); _a,_b,_c,_d=ext(_e); EZ=zS((_c+_d)/2); EY=yS((_a+_b)/2); er=(_d-_c)/2*ss*1.1
Pe=proj(rayo([1.,EY,EZ],[-1,0,0])[None],6)[0]; ne=nrm(Pe[None])[0]; Pe=Pe+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
def fBrazo(P): return _mc(PARTES[0],P)-_mc(PARTES[1],P)   # más cerca de los bracitos que del cuerpo: más clarito
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=60):
  import scipy.sparse as sp_
  E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); fid=np.tile(np.arange(len(F)),3)
  o=np.lexsort((E[:,1],E[:,0])); E=E[o]; fid=fid[o]; same=(E[1:]==E[:-1]).all(1); a_=fid[:-1][same]; b_=fid[1:][same]
  for _ in range(12):
    m=role[a_]==role[b_]; G=sp_.coo_matrix((np.ones(m.sum()),(a_[m],b_[m])),shape=(len(F),len(F))); k,lab=sp_.csgraph.connected_components(G,directed=False)
    tam=np.bincount(lab); chico=tam[lab]<mini
    if not chico.any(): break
    vec=np.concatenate([np.stack([a_,b_],1),np.stack([b_,a_],1)]); vec=vec[chico[vec[:,0]]&~chico[vec[:,1]]]
    if not len(vec): break
    role=role.copy(); role[vec[:,0]]=role[vec[:,1]]
  return role
def colorear(V,F,CAMPOS,orden,NR,tri,mult,prj):
  V,F=afinar(V,F,CAMPOS,prj,0); VAL={}   # (sin afinar: va ligerito)
  for f in CAMPOS: V,F=split(V,F,f,VAL)
  role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
  for nom,ro in orden: role[TV(nom)]=ro
  role=sin_islitas(F,role)
  V,F,role=juntar_orillas(V,F,role,tol=.003,lmax=.05)
  area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
  for ro in range(NR):
    Fr=F[role==ro]
    if not len(Fr): continue
    u_,inv=np.unique(Fr,return_inverse=True); Vr=V[u_]; Fr=inv.reshape(-1,3)
    T_=max(24,int(tri*area[role==ro].sum()/area.sum()*mult.get(ro,1.5)))
    S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
    Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
  _pp=alisar(list(zip(Ps,Fs)),prj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
  return prj(np.concatenate(Ps)),np.concatenate(Fs),np.concatenate(Rs).astype(np.uint8)
P,NF,RB=colorear(V,F,[fBrazo],[('fBrazo',1)],2,TRI/2,{0:1,1:1.3},proj)   # 0 capucha y cabeza, 1 bracitos y tentáculos
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]]); n0=len(P)-len(m2)
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
C0=np.array([0,YH,float(P[:,2].max())-.95])   # el centro: la punta de la capucha en +0.95 (como el de antes) y a la altura de la cabeza
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=2),'centro',C0.round(3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'calamar #34: una sola pieza; los bracitos y tentáculos se mecen con el juego (aw=1 en lo clarito, más atrás más)','largo':LARGO,'cabeza_z':round(ZH-C0[2],3),'puntita_bracitos_z':round(ZTIP-C0[2],3)},open('out/huesos.json','w'))
