# La piel nueva del pulpo del mar (#35), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Sentadito en el piso: la cabeza dando vueltas con la forma de frente (abajo se abre en su faldita), y los 8 tentáculos iguales (cada 45°),
# gorditos, que bajan de la cabeza al piso, se adelgazan y terminan con la puntita enrollada derechito hacia arriba (la IA dibujó dos puntitas
# de lado, como un pedacito de más: no se usan; Roger, 18 dic). Una sola piel suave, y las ventositas son botoncitos clarititos por la parte
# de abajo de cada tentáculo (en la curvita quedan hacia afuera, como en la hoja). Sin boca. Los ojitos van aparte (los del mar).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_pulpo.py 3600 → out/piel.json
import numpy as np,json,sys,base64,os
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
import pyfqmr
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 3600
os.makedirs('out',exist_ok=True)
Lf=np.load('seg/C_frente.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int)
ANCHO=2.0   # de puntita a puntita de los tentáculos de los lados (como el de antes)
_ys,_xs=np.where(Lf>0); E=ANCHO/(_xs.max()-_xs.min()); CX=(_xs.min()+_xs.max())/2; R0=_ys.max()   # el piso
def yF(r): return (R0-r)*E
# ---------- la cabeza: de frente, el ancho en cada altura (hasta donde empiezan los tentáculos de los lados) ----------
_r8=np.where((Lf==8).any(1))[0].min(); filas=np.arange(np.where((Lf==1).any(1))[0].min(),_r8+15)
PERF=[]
for r in filas:
  c=np.where(Lf[r]==1)[0]
  if len(c): PERF.append((yF(r),(c.max()-c.min())/2*E))
PERF=np.array(PERF); PERF[:,1]*=1.05; _rt=PERF[0,1]; PERF=np.vstack([[[PERF[0,0]+_rt*.45*np.sin(f),_rt*np.cos(f)] for f in np.linspace(np.pi/2,.15,8)],PERF]); HTOP=PERF[:,0].max(); YB=PERF[:,0].min(); RB=PERF[-1,1]   # (arriba se cierra redondito: la fila de hasta arriba ya tiene ancho y quedaba un hoyito)
print('cabeza: arriba %.3f, ancho %.3f, abajo %.3f (radio %.3f)'%(HTOP,2*PERF[:,1].max(),YB,RB))
h=.01; xs_=np.arange(-1.12,1.12+h/2,h); ys_=np.arange(-.04,HTOP+.06,h); lo=np.array([xs_[0],ys_[0],xs_[0]])
X,Y,Z=np.meshgrid(xs_,ys_,xs_,indexing='ij'); RR=np.hypot(X,Z)
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
_o=np.argsort(PERF[:,0]); rad=np.interp(Y,PERF[_o,0],PERF[_o,1],left=0,right=0)
Dcab=np.where(rad>0,RR-rad,.1).astype(np.float32)
Dcab=np.maximum(Dcab,np.float32(YB-.02)-Y)   # (abajo se cierra con la faldita)
q=np.stack([X,(Y-YB)/.7,Z],-1)/RB; Dfal=((np.linalg.norm(q,axis=-1)-1)*RB*.7).astype(np.float32)   # la faldita: media bolita aplastada donde salen los tentáculos
Dcab=smin(Dcab,Dfal,.12)
# ---------- tentáculos: de la faldita al piso y la puntita enrollada hacia arriba (todos iguales) ----------
_,_,_,_=0,0,0,0
REACH=ANCHO/2
def camino():   # (s = qué tan lejos del centro, y = alto), con el grosor
  P=[(.22,YB+.08,.15),(.4,.2,.125),(.58,.11,.1),(.72,.1,.088)]
  cs,cy,R1,R2=REACH-.2,.3,.2,.075
  for t in np.linspace(0,1,14)[1:]:
    f=-np.pi/2+t*np.radians(300); rr=R1+(R2-R1)*t
    P.append((cs+rr*np.cos(f),cy+rr*np.sin(f),.085-.05*t))
  return np.array(P)
CAM=camino(); CEN=np.array([REACH-.2,.3])
def tubito(pts,rads,n=90):
  D=np.full(X.shape,.1,np.float32); seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; seg/=seg[-1]; s=np.linspace(0,1,n)
  C=np.stack([np.interp(s,seg,pts[:,k]) for k in range(3)],1); Rr=np.interp(s,seg,rads)
  for c,r in zip(C,Rr):
    m=r+.02; i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(xs_,[c[2]-m,c[2]+m])
    d=np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+(Y[i0:i1,j0:j1,k0:k1]-c[1])**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return D
Dten=np.full(X.shape,.1,np.float32)
for k in range(8):
  a=k*np.pi/4; u=np.array([np.sin(a),0,np.cos(a)])
  pts=np.array([u*s+[0,y,0] for s,y,_ in CAM]); Dten=np.minimum(Dten,tubito(pts,CAM[:,2]))
D=smin(Dcab,Dten,.1); D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
def _mc(G,P): q=(P-lo)/h; return ndi.map_coordinates(G,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def sdf(P): return _mc(D,P)
def nrm(P,eps=1e-3):
  g=np.zeros_like(P)
  for i in range(3): dp=np.zeros(3); dp[i]=eps; g[:,i]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=nrm(V); V=V-d[:,None]*g
  return V
V,F,_,_=marching_cubes(D,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=TRI,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)
R=np.zeros(len(V),np.uint8)
# ---------- ventositas: botoncitos por abajo de cada tentáculo (en la curvita, hacia afuera) ----------
SEG=6; ss=np.r_[0,np.cumsum(np.linalg.norm(np.diff(CAM[:,:2],axis=0),axis=1))]
VT=[V];FT=[F];RT=[R]; nv=len(V)
for k in range(8):
  a=k*np.pi/4; u=np.array([np.sin(a),0,np.cos(a)]); w=np.cross([0,1,0],u)
  for t in np.linspace(.3,.78,7):
    L=t*ss[-1]; s=np.interp(L,ss,CAM[:,0]); y=np.interp(L,ss,CAM[:,1]); r=np.interp(L,ss,CAM[:,2])
    n2=np.array([s,y])-CEN if s>CAM[3,0]-.02 else np.array([0.,-1.]); n2/=np.linalg.norm(n2)
    c=u*s+[0,y,0]; n=u*n2[0]+np.array([0,n2[1],0]); p=proj((c+n*r*1.3)[None],6)[0]; n=nrm(p[None])[0]
    t1=w-n*np.dot(w,n); t1/=np.linalg.norm(t1); t2=np.cross(n,t1); rb=r*.42
    ring=[p+n*.006+(np.cos(b)*t1+np.sin(b)*t2)*rb for b in np.arange(SEG)*2*np.pi/SEG]
    pts=np.vstack([p+n*(.006+rb*.3),ring]); ff=np.array([[0,1+j,1+(j+1)%SEG] for j in range(SEG)])
    if np.dot(np.cross(pts[ff[0,1]]-pts[ff[0,0]],pts[ff[0,2]]-pts[ff[0,0]]),n)<0: ff=ff[:,::-1]
    VT.append(pts); FT.append(ff+nv); RT.append(np.ones(len(pts),np.uint8)); nv+=len(pts)
P=np.vstack(VT); NF=np.vstack(FT); RB_=np.concatenate(RT); N=nrm(P)
# ---------- los ojitos: de frente dónde están, encima de la piel de la cabeza ----------
_l,_n=ndi.label(Lf==4); cs=[ndi.center_of_mass(Lf==4,_l,i) for i in range(1,_n+1)]; i=int(np.argmax([c[1] for c in cs])); ey,ex=cs[i]
er=np.sqrt((_l==i+1).sum()/np.pi)*E*1.15; xe=(ex-CX)*E; ye=yF(ey); re=float(np.interp(ye,PERF[_o,0],PERF[_o,1])); ze=np.sqrt(max(re*re-xe*xe,1e-4))
Pe=proj(np.array([[xe,ye,ze+.2]]),8)[0]; ne=nrm(Pe[None])[0]; Pe=Pe+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
print('pulpo',len(P),'puntos',len(NF),'triángulos (ventositas %d)'%(NF.shape[0]-len(F)))
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB_.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
DD={'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode(),'eyes':[round(float(v),3) for v in [*Pe,er,*ne]]}
np.savez('out/malla.npz',P=P,F=NF,R=RB_); json.dump(DD,open('out/piel.json','w'))
json.dump({'nota':'pulpo #35: una sola piel; los tentáculos se mecen con el juego (aw de 0 en la cabeza a 1 en la puntita)','tentaculos':8,'alcance':REACH,'cabeza_arriba':round(HTOP,3),'camino_tentaculo':CAM.round(3).tolist()},open('out/huesos.json','w'))
