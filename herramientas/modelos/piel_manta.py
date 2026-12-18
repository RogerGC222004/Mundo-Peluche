# La piel nueva de la mantarraya del mar (#32), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Antes era un plato de 10 esquinas con la cabecita encima. Ahora es una sola piel suave: el cuerpo abultadito en medio y las alas en triángulo,
# planitas, que salen de él (desde arriba la forma; de lado el alto del cuerpo a lo largo; de frente el alto de las alas a lo ancho; las orillas
# se adelgazan redonditas). Las 2 aletitas de la cabeza enrolladitas y la colita delgadita, con la forma de arriba y la altura de lado; la aletita
# de la colita de pie. Colores: azul oscuro por arriba y blanco por abajo, partido justo por la orilla (también las aletitas de la cabeza y la colita).
# Sin boca. Igual de los dos lados. Los ojitos van aparte (los del mar). Las alas siguen aleteando (el juego mueve las puntas).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_manta.py 3000 16000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 3000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 16000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
ANCHO=2.5   # de punta a punta de las alas (como la de antes)
def sin_orillitas(L):
  m=L==16
  if not m.any(): return L
  _,(i,j)=ndi.distance_transform_edt(m,return_indices=True); return L[i,j]
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
def todo(Lv): return mayor(ndi.binary_closing(Lv>0,iterations=3))
Ls,Lf,Lt,Lb=[sin_orillitas(np.load(f'seg/C_{n}.npy').astype(int)) for n in ['perfil_der','frente','arriba','abajo']]
Ls,Lf,Lt,Lb=[np.where(todo(L),L,0) for L in (Ls,Lf,Lt,Lb)]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
CUE=[1,7,6,4]   # cuerpo, alas, panza, ojos (sin aletitas de la cabeza, aletita de la cola ni colita)
# ---------- escalas: de arriba el ancho de ala a ala; de lado el mismo largo que de arriba; de frente el mismo ancho ----------
rt0,rt1,ct0,ct1=ext(Lt>0); st=ANCHO/(ct1-ct0); _,_,a,b=ext(Lt==1); cxt=(a+b)/2
rs0,rs1,cs0,cs1=ext(Ls>0); ss=(rt1-rt0)*st/(cs1-cs0)
_,_,a,b=ext(Lf>0); fx=ANCHO/(b-a); cxf=(a+b)/2
def zT(r): return (rt0+rt1)/2*st-r*st   # (adelante = +z)
def xT(c): return (c-cxt)*st
def zS(c): return (c-(cs0+cs1)/2)*ss
_c=int(round(np.median(np.where((Ls==1).any(0))[0]))); _r=np.where(np.isin(Ls[:,_c],CUE))[0]; RS=(_r.min()+_r.max())/2
_r=np.where(np.isin(Lf[:,int(cxf)],CUE))[0]; RF=(_r.min()+_r.max())/2
def yS(r): return (RS-r)*ss
def yF(r): return (RF-r)*fx
def xF(c): return (c-cxf)*fx
print('escalas arriba %.5f lado %.5f frente %.5f'%(st,ss,fx))
# ---------- rejilla ----------
h=.008; XM=ANCHO/2+.06
_yy=[yS(rs0),yS(rs1),yF(ext(Lf>0)[0]),yF(ext(Lf>0)[1])]
xs_=np.arange(-XM,XM+h/2,h); ys_=np.arange(min(_yy)-.06,max(_yy)+.06,h); zs_=np.arange(zT(rt1)-.06,zT(rt0)+.06,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij'); X2,Z2=np.meshgrid(xs_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
def de_arriba(M): return ndi.map_coordinates(M.astype(np.float32),[(rt0+rt1)/2-Z2/st,cxt+X2/st],order=1,mode='constant')>.5
def perfil(L,cols_a_coord,partes,eje_px):   # arriba y abajo de unas partes en cada columna de una vista (de lado o de frente)
  t=np.full(L.shape[1],np.nan); b=np.full(L.shape[1],np.nan)
  for c in range(L.shape[1]):
    r=np.where(np.isin(L[:,c],partes))[0]
    if len(r): t[c]=eje_px(r.min()); b[c]=eje_px(r.max())
  return t,b
# ---------- cuerpo y alas: alto de lado (a lo largo) y de frente (a lo ancho), con la forma de arriba y orillas redonditas ----------
ts,bs=perfil(Ls,zS,CUE,yS); tf,bf=perfil(Lf,xF,CUE,yF)
def interp(q,coords,vals):
  ok=np.isfinite(vals); return np.interp(q,coords[ok],suave(vals[ok],2))
zc=zS(np.arange(Ls.shape[1])); xc=xF(np.arange(Lf.shape[1]))
_wb=ndi.gaussian_filter(de_arriba(Lt==1).astype(np.float32),5)   # (en el cuerpo: lo más bajo de lado y de frente, en las alas: lo de frente)
TOP=_wb*np.minimum(interp(Z2,zc,ts),interp(X2,xc,tf))+(1-_wb)*interp(X2,xc,tf); BOT=_wb*np.maximum(interp(Z2,zc,bs),interp(X2,xc,bf))+(1-_wb)*interp(X2,xc,bf)
FP=de_arriba(np.isin(Lt,[1,7,4,8])); FP=ndi.binary_opening(FP,iterations=1)
DE=ndi.distance_transform_edt(FP)*h; FIL=np.clip(DE/.06,0,1)**.5   # (cerca de la orilla se adelgaza redondito)
MIDY=(TOP+BOT)/2; MIDY=ndi.gaussian_filter(MIDY,2); HALF=np.maximum((TOP-BOT)/2,.012)*FIL; HALF=np.maximum(HALF,.012*(FP))
Dcue=con_signo(FP[:,None,:]&(np.abs(Y-MIDY[:,None,:])<=HALF[:,None,:]))
print('cuerpo: grueso max %.3f, alas a la orilla %.3f'%(2*HALF.max(),2*HALF[FP&(DE<.2)].mean()),flush=True)
# ---------- aletitas de la cabeza y colita: bolitas por el centro de la forma de arriba, a la altura de lado y con su grosor de lado ----------
def bolitas(Mt,parte,aplana=1.):
  sk,dist=medial_axis(Mt,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
  U=xT(xs[k_]); V=zT(ys[k_]); R=dist[ys[k_],xs[k_]]*st*1.05
  t_,b_=perfil(Ls,zS,[parte],yS); ok=np.isfinite(t_)
  yc=np.interp(V,zc[ok],suave(((t_+b_)/2)[ok],2)); hy=np.interp(V,zc[ok],suave(((t_-b_)/2)[ok],2))*aplana
  D=np.full(X.shape,.1,np.float32)
  for u,v,r,y0,hh in zip(U,V,R,yc,hy):
    f=min(1.,max(hh,.012)/max(r,1e-3)); m=r+.03; c=np.array([u,y0,v])
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    dx=X[i0:i1,j0:j1,k0:k1]-c[0]; dy=Y[i0:i1,j0:j1,k0:k1]-c[1]; dz=Z[i0:i1,j0:j1,k0:k1]-c[2]
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],(np.sqrt(dx*dx+(dy/f)**2+dz*dz)-r)*f)
  return D
_mc2=(Lt==2)&(np.arange(Lt.shape[1])>cxt)[None,:]; _r,_c=np.where(_mc2)
_mc2[_r.max():_r.max()+int(.08/st),:]|=ndi.binary_dilation(_mc2,iterations=2)[_r.max()-1][None,:]   # (la raíz entra en la cabeza)
Dcab=bolitas(_mc2,2)
Dcab=np.minimum(Dcab,Dcab[::-1])   # (las dos, en espejo)
_mcol=Lt==10; _r,_c=np.where(_mcol); _mcol[_r.min()-int(.1/st):_r.min(),:]|=_mcol[_r.min()][None,:]   # (la colita entra en el cuerpo)
Dcol=bolitas(_mcol,10,.9)
# la aletita de la colita: de pie, la forma de lado (delgadita)
def de_lado(M,grosor):
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
  D=np.full(X.shape,.1,np.float32)
  for yy,zz,r in zip(yS(ys[k_]),zS(xs[k_]),dist[ys[k_],xs[k_]]*ss*1.05):
    f=min(1.,grosor/2/max(r,1e-3)); m=r+.03; c=np.array([0.,yy,zz])
    i0,i1=np.searchsorted(xs_,[-m,m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=(np.sqrt((X[i0:i1,j0:j1,k0:k1]/f)**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r)*f
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
_md=mayor(Ls==8); _r,_c=np.where(_md); _md[_r.max():_r.max()+int(.06/ss),_c.min():_c.max()+1]=True; _md&=(Ls==8)|np.isin(Ls,CUE)
_a,_b,_c,_d=ext(Lt==8); Ddor=de_lado(_md,min(.07,(_d-_c)*st*.9))
D=smin(Dcue,Dcab,.05); D=smin(D,Dcol,.06); D=smin(D,Ddor,.04)   # (uniones suavecitas)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcue,Dcab,Dcol,Ddor]   # 0 cuerpo y alas, 1 aletitas de la cabeza, 2 colita, 3 aletita de la colita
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
# ---------- ojitos saltones: donde están desde arriba y de lado, encima de la piel y mirando hacia afuera de ella ----------
_l,_n=ndi.label(Lt==4); _i=max(range(1,_n+1),key=lambda i:ndi.center_of_mass(Lt==4,_l,i)[1]); _e=_l==_i
_r,_c=ndi.center_of_mass(_e); er=np.sqrt(_e.sum()/np.pi)*st*1.15
_es=mayor(Ls==4); _rs,_cs=ndi.center_of_mass(_es)   # (de lado a qué altura: van a los lados de la cabeza, no encima)
Pe=proj(rayo([xT(_c)+.3,yS(_rs),zT(_r)],[-1,0,0])[None],6)[0]; ne=nrm(Pe[None])[0]; Pe=Pe+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores: arriba azul oscuro, abajo blanco, partido por la orilla (lo blanco de lado y de frente marca dónde) ----------
_tos,_=perfil(Ls,zS,[6],yS); _tof,_=perfil(Lf,xF,[6],yF)
BS=interp(Z2,zc,_tos); BF=interp(X2,xc,_tof)
WB=ndi.gaussian_filter(de_arriba(Lt==1).astype(np.float32),6)   # (en el cuerpo manda lo de lado, en las alas lo de frente)
B=WB*BS+(1-WB)*BF; B=np.minimum(np.maximum(B,MIDY-HALF*.6),MIDY+HALF*.2)   # (por la orilla, nunca arriba ni abajo de la piel)
for pa in (2,10):   # aletitas de la cabeza y colita: partidas a la mitad de su alto de lado
  t_,b_=perfil(Ls,zS,[pa],yS); ok=np.isfinite(t_); yc=interp(Z2,zc,np.where(ok,(t_+b_)/2,np.nan))
  m_=de_arriba(np.isin(Lt,[pa])); B=np.where(ndi.binary_dilation(m_,iterations=3),yc,B)
ZN=zT(ext(np.isin(Lt,[1,4]))[0])   # la frente de la cabeza
_k=np.clip((Z2-(ZN-.3))/.2,0,1)*WB; B=B-_k*(B-(MIDY-HALF*1.05))   # de frente la carita va azul hasta abajo (lo blanco de abajo de la cabeza parecía sonrisa)
B=ndi.gaussian_filter(B,3)
def fAzul(P):
  b=ndi.map_coordinates(B,[(P[:,0]-xs_[0])/h,(P[:,2]-zs_[0])/h],order=1,mode='nearest'); q=queParte(P)
  return np.where(q==3,.05,P[:,1]-b)   # (la aletita de la colita, toda azul)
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
  V,F=afinar(V,F,CAMPOS,prj,0); VAL={}   # (sin afinar: la sardina va muy ligerita)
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
P,NF,RB=colorear(V,F,[fAzul],[('fAzul',1)],2,TRI/2,{0:1,1:1},proj)   # 0 blanco, 1 azul oscuro
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]]); n0=len(P)-len(m2)
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
# los 6 puntitos de cada lado: botoncitos de fieltro planitos (6 triangulitos cada uno), donde están de lado, pegaditos a la piel
NF=limpiar(P,NF); N=nrm(P)
C0=np.array([0,float(MIDY[np.argmin(np.abs(xs_))].max()*0),float(zT(rt0))-.9])   # el centro: la cabeza (las aletitas) llega a +0.9 de largo, como la de antes
C0[1]=float(np.interp(0,xs_,MIDY[:,np.argmin(np.abs(zs_-(C0[2])))]))
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=2),'centro',C0.round(3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'mantarraya #32: una sola pieza; las alas aletean con el juego (por lo lejos del centro en x)','ancho':ANCHO,'largo':round(float(np.ptp(P[:,2])),3)},open('out/huesos.json','w'))
