# La piel nueva del cangrejo del mar (#37), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Caparazón redondito (el ancho y lo hondo de arriba, el alto de frente: domo arriba y pancita más planita abajo, sin orillita marcada:
# de frente la orillita se veía como una rayita curva de sonrisa), 2 palitos
# con su bolita para los ojitos, 2 bracitos con su pinza grande (la forma de la pinza de lado, con su abertura) y 3 patitas de cada lado
# dobladas como caminando (cada una con su cinturita en el doblez). Colores (el juego le pone su color encima): todo de un tono y la pancita
# más clarita SOLO por abajo (de frente se asomaba como medialuna que parecía sonrisa). Patitas y pinzas aparte (se mueven). Sin boca.
# Igual de los dos lados. Los ojitos saltones van aparte (los del mar), encima de sus palitos.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_cangrejo.py 2200 14000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 1700; MID=int(sys.argv[2]) if len(sys.argv)>2 else 9000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
ANCHO=1.6   # de puntita a puntita de las patitas (como el de antes)
Lf,Ls,Lt=[np.load(f'seg/C_{n}.npy').astype(int) for n in ['frente','perfil_der','arriba']]
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
_,_,a,b=ext(Lt>0); Et=ANCHO/(b-a); _,_,a,b=ext(Lf>0); Ef=ANCHO/(b-a)
t0,t1,c0,c1=ext(Lt==1); CXT=(c0+c1)/2; CRT=(t0+t1)/2; A=(c1-c0)/2*Et; C=(t1-t0)/2*Et   # caparazón desde arriba: medio ancho y medio hondo
f0,f1,g0,g1=ext(Lf>0); CXF=(ext(Lf==1)[2]+ext(Lf==1)[3])/2
def yF(r): return (f1-r)*Ef
def xT(c): return (c-CXT)*Et
def zT(r): return (CRT-r)*Et
s0,s1,sc0,sc1=ext(Ls==1); ss=2*C/(sc1-sc0)   # de lado: el caparazón mide lo mismo de hondo que desde arriba
def zS(c): return C-(sc1-c)*ss
_rs=np.where((Ls>0).any(1))[0]; RS1=_rs.max()
def yS(r): return (RS1-r)*ss*(Ef/ss)**0+0   # (de lado, el piso es la fila de abajo)
YTOP=yF(ext(Lf==1)[0]); YBOT=yF(ext(Lf==6)[1]); _r=np.where((Lf==6).any(1))[0].min(); YR=yF(_r)+.03
print('caparazón: ancho %.3f hondo %.3f, arriba %.3f, orillita %.3f, abajo %.3f'%(2*A,2*C,YTOP,YR,YBOT))
h=.008; xs_=np.arange(-ANCHO/2-.06,ANCHO/2+.06+h/2,h); ys_=np.arange(-.03,yF(f0)+.06,h); zs_=np.arange(zT(t1)-.08,zT(0)+.06,h); lo=np.array([xs_[0],ys_[0],zs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij'); PP=np.stack([X,Y,Z],-1)
def ell(Cc,R):   # bolita estirada (distancia aproximada)
  q=(PP-Cc)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return (k0*(k0-1)/np.maximum(k1,1e-9)).astype(np.float32)
Dcap=ell([0,YR,0],[A,YTOP-YR,C]); Dpan=ell([0,YR,0],[A,YR-YBOT,C])
Dcap=np.where(Y>=YR,Dcap,np.minimum(Dpan,np.maximum(Dcap,YR-Y)))   # domo arriba de la orillita y pancita más planita abajo
def tubito(pts,rads,n=50):
  D=np.full(X.shape,.1,np.float32); pts=np.asarray(pts,float); seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; seg/=seg[-1]; t=np.linspace(0,1,n)
  Cc=np.stack([np.interp(t,seg,pts[:,k]) for k in range(3)],1); Rr=np.interp(t,seg,rads)
  for c,r in zip(Cc,Rr):
    m=r+.02; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
# ---------- patitas: 3 de cada lado (desde arriba dónde salen y hasta dónde llegan; de frente qué tan alto va el doblez) ----------
_l,_n=ndi.label((Lt==9)&(np.arange(Lt.shape[1])>CXT)[None,:]); YK=yF(ext(Lf==9)[0])+.02
Dpat=np.full(X.shape,.1,np.float32); PATAS=[]
for i in range(1,_n+1):
  m=_l==i
  if m.sum()<200: continue
  r_,c_=np.where(m); zk=zT(r_.mean()); xt=xT(c_.max()); zt=zT(r_[c_.argmax()])
  x0=A*np.sqrt(max(0,1-(zk/C)**2))*.8; p0=[x0,YR+.01,zk]; p1=[x0+(xt-x0)*.5,YK,zk+(zt-zk)*.5]; p2=[xt-.03,.035,zt]
  pm=[(p0[k]+p1[k])/2 for k in range(3)]; pn=[(p1[k]+p2[k])/2 for k in range(3)]
  Dpat=np.minimum(Dpat,tubito([p0,pm,p1,pn,p2],[.058,.054,.046,.05,.042])); PATAS.append((p0,p1,p2))   # (con su cinturita en el doblez)
print('patitas',len(PATAS),'de cada lado')
# ---------- bracitos y pinzas: de arriba dónde va la pinza; de lado su forma con su abertura ----------

_ly=(Lt==8)&(np.arange(Lt.shape[1])>CXT)[None,:]; r_,c_=np.where(_ly); XP=xT(c_.mean()); ZPb=zT(r_.max())
_mm=(Lf==8)&(np.arange(Lf.shape[1])>CXF)[None,:]; _rr,_=np.where(_mm); YP=yF(_rr.mean())
_cy=Ls==8; sk,dist=medial_axis(_cy,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.
_c=np.where(_ly.any(0))[0]; GP=(_c.max()-_c.min())*Et*.95   # qué tan gruesa (de lado a lado)
_sy0=np.where(_cy.any(1))[0]; YPS=(_sy0.min()+_sy0.max())/2; _sz=np.where(_cy.any(0))[0]
def pinza():
  D=np.full(X.shape,.1,np.float32)
  for yy,zz,r in zip(YP+(YPS-ys[k_])*ss,ZPb+(xs[k_]-_sz.min())*ss,dist[ys[k_],xs[k_]]*ss*1.05):
    f=min(1.,GP/2/max(r,1e-3)); m=r+.03; c=np.array([XP,yy,zz])
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=(np.sqrt(((X[i0:i1,j0:j1,k0:k1]-c[0])/f)**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r)*f
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
Dpin=pinza()
_q0=[A*.72,YR+.07,C*.55]; _q2=[XP,YP-.02,ZPb+.08]; _q1=[(_q0[0]+_q2[0])/2+.04,(_q0[1]+_q2[1])/2+.03,(_q0[2]+_q2[2])/2]
Dbra=tubito([_q0,[(_q0[k]+_q1[k])/2 for k in range(3)],_q1,[(_q1[k]+_q2[k])/2 for k in range(3)],_q2],[.08,.074,.064,.072,.078])
Dbra=smin(Dbra,Dpin,.05); Dbra=np.minimum(Dbra,Dbra[::-1]); Dpat=np.minimum(Dpat,Dpat[::-1])   # (las dos, en espejo)
print('pinza en x %.3f y %.3f z %.3f, gruesa %.3f'%(XP,YP,ZPb,GP))
# ---------- palitos de los ojitos con su bolita ----------
_l,_n=ndi.label(Lf==13); _cs=[ndi.center_of_mass(Lf==13,_l,i) for i in range(1,_n+1)]; _ey,_ex=max(_cs,key=lambda q:q[1])
EX=abs((_ex-CXF)*Ef); _e=np.where((Lf==13).any(1))[0]; EYb=yF(_e.min())-.04; _l2,_=ndi.label(Ls==13); _zc=np.where((Ls==13).any(0))[0]; EZ=zS((_zc.min()+_zc.max())/2)
_bc=np.where((_l==1).any(0))[0]; ER=(_bc.max()-_bc.min())/2*Ef*.95; EYb=yF(ndi.center_of_mass(Lf==4)[0])   # la bolita del ojito: su ancho de frente, a la altura del ojito negro
# (los palitos y los ojitos van aparte, con su copita de piel: ver abajo)
D=smin(Dcap,Dpat,.04); D=smin(D,Dbra,.05)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcap,np.minimum(Dpat,Dbra)]   # 0 caparazón, 1 patitas y pinzas (se mueven)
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
# ---------- ojitos saltones encima de la bolita de cada palito, mirando al frente ----------
er=ER; ne=np.array([0,.12,1.]); ne/=np.linalg.norm(ne); Pe=np.array([EX,EYb,EZ])+ne*ER*.45
print('ojos',Pe.round(3),'radio',round(er,3))
def fPanza(P):   # solo por abajo: debajo de la orillita y mirando hacia abajo
  n=nrm(P); q=queParte(P); f=np.minimum(YR-.03-P[:,1],-n[:,1]-.45); return np.where(q==0,f,-1.)
def fMueve(P): return np.where(queParte(P)==1,.05,-1.)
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
P,NF,RB=colorear(V,F,[fPanza,fMueve],[('fPanza',1),('fMueve',2)],3,TRI/2,{0:1.3,1:1,2:1.2},proj)   # 0 todo, 1 pancita, 2 patitas y pinzas
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]]); n0=len(P)-len(m2)
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
# ---------- palitos de los ojitos y su copita de piel: piezas aparte, con sus triangulitos fijos (dentro de la piel se perdían y uno no llegaba hasta arriba; Roger, 18 dic)
# cada ojito saltón va dentro de una copita: media bolita atrás (para que tenga volumen y no se vea lo de atrás del ojito) y un aro de piel alrededor
def pieza_lisa(m): return np.asarray(m.vertices,float),np.asarray(m.faces,int),np.asarray(m.vertex_normals,float)
def girar_a(m,eje):   # el eje z de la pieza apunta hacia «eje»
  z=np.array([0,0,1.]); e=eje/np.linalg.norm(eje); v=np.cross(z,e); c=float(np.dot(z,e))
  if np.linalg.norm(v)<1e-8: return m
  vx=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); Rm=np.eye(3)+vx+vx@vx/(1+c); T=np.eye(4); T[:3,:3]=Rm; m.apply_transform(T); return m
for sx in (1,-1):
  bc=np.array([sx*EX,EYb,EZ]); pe=np.array([sx*Pe[0],Pe[1],Pe[2]]); n_=ne*[sx,1,1]
  partes=[trimesh.creation.cylinder(radius=.042,segment=[[sx*EX,YTOP-.12,EZ-.03],bc-[0,ER*.5,0]],sections=8)]
  b=trimesh.creation.uv_sphere(radius=ER*1.12,count=[12,12]); b=trimesh.Trimesh(b.vertices,b.faces[b.vertices[b.faces].mean(1)[:,2]<0]); b.remove_unreferenced_vertices(); b=girar_a(b,n_); b.apply_translation(pe+n_*ER*.02); partes.append(b)   # la copita de atrás: media bolita que tapa lo de atrás del ojito (y le da volumen)
  t=girar_a(trimesh.creation.torus(major_radius=ER*.98,minor_radius=ER*.24,major_sections=14,minor_sections=5),n_); t.apply_translation(pe-n_*ER*.02); partes.append(t)   # el aro de piel alrededor
  for m in partes:
    v,f,nn=pieza_lisa(m); NF=np.vstack([NF,f+len(P)]); P=np.vstack([P,v]); N=np.vstack([N,nn]); RB=np.concatenate([RB,np.zeros(len(v),np.uint8)])
C0=np.array([0,0,0.])
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'cangrejo #37: una sola pieza; patitas y pinzas se mueven con el juego (aw=1)','ancho':ANCHO,'patitas':[[np.round(p,3).tolist() for p in pa] for pa in PATAS],'pinza':[round(XP,3),round(YP,3),round(ZPb,3)]},open('out/huesos.json','w'))
