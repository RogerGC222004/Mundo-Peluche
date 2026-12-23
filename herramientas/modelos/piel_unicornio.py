# Una sola piel suave sobre los huesos del unicornio (mascota, v315): blanco, hocico rosa con 2 naricitas cafés, cuerno dorado en espiral, orejitas en pico
# con su rosa adentro y pezuñas doradas clarito. La melena y la cola de mechones arcoíris pastel (rosa, amarillo, menta, azul y lila) no van en la piel:
# aquí se calcula dónde va cada mechón («mechones» en piel.json) y el juego los arma aparte (petUnicornioMechones).
# Hecho a partir de piel_koala.py. Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg y seg/): python3 piel_unicornio.py huesos.json 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from collections import deque
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
from skimage.morphology import skeletonize
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_unicornio.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_unicornio.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']
def cxf(M,frente=True):   # el centro como en el ajuste: sin la cola (de frente la IA la puso de un lado)
  m=M.copy(); m[np.isin(M,[12,16])]=-3; return _g['cx'](m)
HB={p['n']:p for p in H}
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def cono(P,A,B,ra,rb):   # palito que se afina de A (radio ra) a B (radio rb), con puntas redondas
  ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def palo(P,c,rx,rz,y0,y1,rr):   # cilindrito derecho con orillas redondas
  q=P-c; dxz=(np.sqrt((q[:,0]/rx)**2+(q[:,2]/rz)**2)-1)*min(rx,rz)+rr; dy=np.abs(P[:,1]-(y0+y1)/2)-(y1-y0)/2+rr
  return np.sqrt(np.maximum(dxz,0)**2+np.maximum(dy,0)**2)+np.minimum(np.maximum(dxz,dy),0)-rr
def hb(n): p=HB[n]; return np.array(p['c'],float),np.array(p['r'],float),Rot.from_euler('XYZ',p['e']).as_matrix()
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
# las piezas: (nombre, función de distancia, qué tan suave se une). Solo el lado derecho (x>0): al final se pone el espejo
PZ=[]
def add(n,f,k): PZ.append((n,f,k))
def elip(n,k,esc=(1,1,1),lado=1):
  c,r,Rm=hb(n); r=r*esc
  if HB[n]['t']=='p' and lado<0: c=c*[-1,1,1]; Rm=Rot.from_euler('XYZ',np.array(HB[n]['e'])*[1,-1,-1]).as_matrix()
  add(n,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k)
for n in ['cadera','panza','pecho']: elip(n,.1)
elip('cabeza',.07); elip('cachete',.06); elip('hocico',.05)   # (el hocico rosa: redondito y bien marcado)
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); La=np.load('seg/C_atras.npy').astype(int); sF=SC['frente']; sS=SC['perfil_der']; cF=cxf(Lf)
def sdf_der(P):
  D=np.stack([z[1](P) for z in PZ],1); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def _ray(P0,d):   # de P0 hacia d hasta tocar la tela
  P=np.array([P0],float); d=np.asarray(d,float)/np.linalg.norm(d)
  for _ in range(500):
    q=sdf_der(P)[0]
    if q<1e-4: break
    P+=d*max(q,1e-4)
  return P[0]
def lado_px(M,lab,sc):   # (z, y) de los puntitos de una parte en la vista de lado
  ys,xs=np.where(M==lab); return (xs-M.shape[1]/2)*sc,(M.shape[0]-ys)*sc,ys
# orejitas en pico (como el zorrito): una hoja delgada girada en diagonal que se afina hacia arriba, con el frente hundido
c_o,_r,R_f=hb('oreja'); _b=.035; _a=np.sqrt(max(_r[0]**2+_r[2]**2-_b**2,.0016)); _al=np.arctan2(_r[2],_r[0])
_u=np.array([np.cos(_al),0,-np.sin(_al)]); _n=np.array([np.sin(_al),0,np.cos(_al)])
R_o=R_f@np.stack([_u,[0,1,0],_n],1); r_o=np.array([_a,_r[1],_b]); th_o=2; fr_o=R_o[:,2].copy()
def oreja_sdf(P):
  q=(P-c_o)@R_o; sw=1-.68*np.clip(q[:,1]/r_o[1],0,1)**1.2   # más angostita arriba: pico redondito
  d=ell(q/np.stack([sw,np.ones(len(q)),np.ones(len(q))],1),r_o*[1,1,1.15])*np.minimum(sw,1)
  rc=r_o.copy(); rc[2]*=1.1; rc[:2]*=.72
  cup=ell((P-(c_o+fr_o*r_o[2]*1.3))@R_o,rc)
  return np.maximum(d,-cup)
add('oreja',oreja_sdf,.03)
# cuerno dorado en espiral: de lado da la base y la punta (sale un poquito hacia adelante), de frente lo gordito de la base
hz,hy,_=lado_px(Ls,14,sS); _k=np.argmax(hy); HT=np.array([0,hy[_k],hz[_k]]); _lo=hy<np.percentile(hy,8); HB0=np.array([0,hy[_lo].mean(),hz[_lo].mean()])
_ys,_xs=np.where(Lf==14); _b8=_ys>np.percentile(_ys,90); HRB=np.ptp(_xs[_b8])/2*sF*1.05
HAX=(HT-HB0)/np.linalg.norm(HT-HB0); HB0=HB0-HAX*.04; HLEN=np.linalg.norm(HT-HB0); _hv=np.cross(HAX,[1.,0,0]); _hv/=np.linalg.norm(_hv); _hw=np.cross(HAX,_hv)
HVUELTAS=3.5
def cuerno_ang(P):   # qué tan arriba del cuerno (0 a 1) y su ángulo alrededor
  q=P-HB0; s_=np.clip(q@HAX/HLEN,0,1); return s_,np.arctan2(q@_hw,q@_hv)
def cuerno_sdf(P):
  s_,an=cuerno_ang(P); return cono(P,HB0,HT,HRB,.012)-.006*np.sin(an-2*np.pi*HVUELTAS*s_)*(1-s_*.6)   # (la rayita en espiral)
add('cuerno',cuerno_sdf,.012)
print('cuerno base',HB0.round(3),'punta',HT.round(3),'radio',round(HRB,3))
# melena y cola (Roger: con la piel salían bloquecitos con picos, en columna y con el color cortado a media pieza; en la hoja son mechones curvos
# en zigzag, cada uno de un color). Del mapa de lado: hasta dónde baja la melena y la línea del medio de la cola (su esqueleto, de la raíz a la punta)
_ym,_xm=np.where(ndi.binary_opening(Ls==11,iterations=2)); YMEL=(Ls.shape[0]-_ym.max())*sS; ZMEL=(_xm.min()-Ls.shape[1]/2)*sS; print('la melena baja hasta',round(YMEL,3),'y llega atrás hasta',round(ZMEL,3))
def camino(M,lab,sc):
  m=ndi.binary_opening(M==lab,iterations=2); _nc,_cc=cv2.connectedComponents(m.astype(np.uint8)); m=_cc==(1+np.argmax(np.bincount(_cc.ravel())[1:]))
  dt=ndi.distance_transform_edt(m); sk=skeletonize(m); ys,xs=np.where(sk); idx={(y,x):k for k,(y,x) in enumerate(zip(ys,xs))}
  nb=[[idx[(y+a,x+b)] for a in(-1,0,1) for b in(-1,0,1) if (a or b) and (y+a,x+b) in idx] for y,x in zip(ys,xs)]
  def bfs(s0):
    d=np.full(len(ys),-1); d[s0]=0; pr=np.full(len(ys),-1); q=deque([s0])
    while q:
      u=q.popleft()
      for w in nb[u]:
        if d[w]<0: d[w]=d[u]+1; pr[w]=u; q.append(w)
    return d,pr
  d,_=bfs(0); a=int(np.argmax(d)); d,pr=bfs(a); b=int(np.argmax(d)); path=[b]
  while pr[path[-1]]>=0: path.append(pr[path[-1]])
  C=np.array([[0,(M.shape[0]-ys[k])*sc,(xs[k]-M.shape[1]/2)*sc] for k in path]); T=np.array([dt[ys[k],xs[k]]*sc for k in path])
  if C[0,2]<C[-1,2]: C=C[::-1]; T=T[::-1]   # de la raíz (pegada al anca, más adelante) a la punta
  return np.stack([ndi.uniform_filter1d(C[:,i],9,mode='nearest') for i in range(3)],1),ndi.uniform_filter1d(T,9,mode='nearest')
CCOL,TCOL=camino(Ls,12,sS); print('cola',CCOL[0].round(3),'->',CCOL[-1].round(3),'gordito',round(float(np.median(TCOL)),3))
# patitas: las de adelante derechitas, ancas gorditas atrás, y patitas redondas en el piso
# (zorrito) patitas como columnitas derechas hasta el piso, con su pie un poquito más ancho: así el calcetín café es un calcetín y no una bolita
c_p,r_p,_=hb('pata_del'); c_f,r_f,_=hb('pie_del'); _rr=min(r_p[0],r_p[2])*.95; _A=c_p+[0,r_p[1]*.5,0]; _B=np.array([c_f[0],.06,c_f[2]]); _FD=np.array([c_f[0],.05,c_f[2]+.012])
add('pata_del',lambda P:cono(P,_A,_B,_rr,_rr*1.05),.04); add('pie_del',lambda P:ell(P-_FD,np.array([_rr*1.15,.05,_rr*1.35])),.03)
elip('anca',.06); c_a,r_a,_=hb('anca'); c_t,r_t,_=hb('pie_tras'); _rt=min(r_a[0],r_a[2])*.85; _A2=c_a+[0,-r_a[1]*.2,0]; _B2=np.array([c_t[0],.06,c_t[2]]); _FT=np.array([c_t[0],.05,c_t[2]+.012])
add('pie_tras',lambda P:smin(cono(P,_A2,_B2,_rt,_rt*1.05),ell(P-_FT,np.array([_rt*1.15,.05,_rt*1.35])),.03),.04)
NM=[z[0] for z in PZ]; IX={n:i for i,n in enumerate(NM)}
def todas(P): return np.stack([z[1](P) for z in PZ],1)
def sdf_der(P):
  D=todas(P); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def sdf(P):   # las dos mitades (la izquierda es la derecha en espejo)
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return np.maximum(sdf_der(Q),-P[:,1])
def isPart(P,names):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); D=todas(Q); m=np.array([n in names or any(n.startswith(k+'*') or (k.endswith('*') and n.startswith(k[:-1])) for k in names) for n in NM])
  return D[:,~m].min(1)-D[:,m].min(1)
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
# dónde va cada mechón (el juego los arma: rollito que se adelgaza a la punta, curvo y un poquito aplanado). p: 4 puntos de su curva (de la raíz a
# la punta), r0/r1: gordito en la raíz y en la punta, f: hacia dónde es delgadito, a: qué tan aplanado, c: su color (0 rosa, 1 amarillo, 2 menta,
# 3 azul, 4 lila), b: su huesito
MECH=[]
def mech(P,r0,r1,f,a,c,b,g=1.): MECH.append({'p':np.round(np.array(P),4).tolist(),'r0':round(r0,4),'r1':round(r1,4),'f':np.round(np.asarray(f,float)/np.linalg.norm(f),3).tolist(),'a':a,'c':c,'b':b,'g':g})   # g: qué tan gordito en la raíz (1: todo; la cola, menos)
# la línea de arriba (en el medio) de la cabeza y el cuello, de justo atrás del cuerno hasta donde baja la melena: el contorno de la tela vista de lado
# (Roger: la melena tiene que cubrir hasta el cuerno; antes empezaba atrás de las orejas y la coronilla quedaba pelona)
_yy=np.arange(0,1.25,.005); _zz=np.arange(-.8,.7,.005); _YG,_ZG=np.meshgrid(_yy,_zz,indexing='ij'); _S=sdf(np.stack([np.zeros(_YG.size),_YG.ravel(),_ZG.ravel()],1)).reshape(_YG.shape)
_ct=max(find_contours(_S,0),key=len); _ct=np.stack([np.zeros(len(_ct)),_ct[:,0]*.005,-.8+_ct[:,1]*.005],1); _nn=nrm(_ct)
_zA=HB0[2]-.05; _ok=(_ct[:,2]<_zA)&(_ct[:,1]>YMEL)&(_ct[:,2]>ZMEL+.03)&(_nn[:,1]-_nn[:,2]>.2)&(isPart(_ct,['cuerno'])<0)
_runs=np.split(np.arange(len(_ct)),np.where(np.diff(_ok.astype(int))!=0)[0]+1); _run=max([r for r in _runs if _ok[r[0]]],key=len); CR=_ct[_run]
if CR[0,1]<CR[-1,1]: CR=CR[::-1]   # de arriba (atrás del cuerno) hacia abajo (la cruz)
_Lc=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(CR,axis=0),axis=1))]); print('cresta de la melena',CR[0].round(3),'->',CR[-1].round(3),'largo',round(_Lc[-1],3))
def caminar(R,d0,L,want,ns=12):   # camina por la tela desde R hacia d0 (siempre pegadito a la superficie) y regresa 4 puntos, un poquito afuera (want)
  P=R.copy(); pts=[P.copy()]
  for _ in range(ns):
    n=nrm(P[None])[0]; d=d0-n*(n@d0); d/=np.linalg.norm(d)+1e-9; P=proj((P+d*L/ns)[None],4)[0]; pts.append(P.copy())
  Q=np.array([pts[0],pts[ns//3],pts[2*ns//3],pts[ns]]); N_=nrm(Q); Q=Q+N_*np.asarray(want)[:,None]; return Q,N_
dn=np.array([0,-1.,0])
NMEL=9; _colm=[0,1,2,3,4,1,2,3,4]
for k in range(NMEL):   # cada mechón sale de la cresta y cae por su lado (uno a la derecha y el siguiente a la izquierda) hacia atrás, acostado sobre la tela
  t=(k+.6)/NMEL; j=int(np.searchsorted(_Lc,t*_Lc[-1])); j=min(max(j,2),len(CR)-3); R=CR[j]; bk=CR[min(j+4,len(CR)-1)]-CR[max(j-4,0)]; bk/=np.linalg.norm(bk)
  sd=1 if k%2==0 else -1; e=1-.2*k/NMEL; X=np.array([sd,0,0.])
  d0=X*.45+bk*.8+dn*.2 if R[2]>c_o[2]-.06 else X*.7+dn*.5+bk*.55   # (los de la coronilla se van más hacia atrás: así no se suben a las orejas)
  P,N_=caminar(R,d0,.26*e,[-.02,.03,.025,.02]); P[-1]+=N_[-1]*.022   # (la puntita se levanta, enroscada)
  mech(P,.048*e,.005,N_[2],.45,_colm[k],'cabeza' if R[2]>HB['cabeza']['c'][2]-.12 else 'cuerpo')
# el copetito (Roger: estaba suelto de la melena): uno rosa y uno menta que nacen de la melena justo detrás del cuerno, pasan por los lados de su base
# y caen sobre la frente hacia afuera (como la hoja), y uno chiquito lila detrás del cuerno
for sd,cc in [(-1,0),(1,2)]:
  R=proj(np.array([[sd*(HRB+.03),CR[0][1],CR[0][2]]]),6)[0]; P,N_=caminar(R,np.array([sd*.85,-.1,.75]),.2,[-.015,.03,.026,.018]); P[-1]+=N_[-1]*.018   # (más hacia el lado: que no tape los ojitos)
  mech(P,.048,.005,N_[2],.45,cc,'cabeza')
R=CR[2].copy(); P,N_=caminar(R,np.array([0,.15,-1.]),.13,[-.015,.03,.026,.02]); P[-1]+=N_[-1]*.02
mech(P,.042,.005,N_[2],.45,4,'cabeza')
# cola (Roger: hacía un bulto): 4 mechones que nacen al final del anca, donde el lomo da la vuelta hacia abajo, delgaditos en la raíz; se arquean un
# poquito hacia atrás y caen hasta donde llega la cola del dibujo, en capas y de distinto largo
_r0=float(np.clip(np.median(TCOL)*.8,.038,.048)); _sel=(_ct[:,2]<-.15)&(_ct[:,1]>.2); _w=_nn[_sel]@np.array([0,.45,-.89]); _raiz=_ct[_sel][np.argmax(_w)]-_nn[_sel][np.argmax(_w)]*.015
DY=CCOL[-1][1]-.03-_raiz[1]; DZ=max(abs(CCOL[-1][2]-_raiz[2]),.12)+.1   # (larga como la del dibujo: baja hasta su punta y se aleja un poco más)
print('raíz de la cola',_raiz.round(3),'baja',round(DY,3),'se aleja',round(DZ,3))
for i,(fr,cc) in enumerate([(.72,0),(.86,1),(1.,3),(.93,4)]):
  P=[]
  for t in (0,.33,.66,1.):
    tt=t*fr; P.append(_raiz+np.array([(i-1.5)*.03*tt,.09*np.sin(np.pi*min(1,tt*1.3))+DY*tt**2+(1.5-i)*.018*tt,-DZ*tt**.8]))   # (sube un poquito y cae)
  P=np.array(P); d=sdf(P[1:]); P[1:]+=nrm(P[1:])*np.maximum(_r0*.6-d,0)[:,None]   # (que no se meta en el anca)
  mech(P,_r0*(1-.05*i),.008,[1,0,0],.6,cc,'cola',g=.5)
print('mechones',len(MECH))
lo=np.array([-.5,-.01,-.8]); hi=np.array([.5,1.25,.7]); h=.006   # (el unicornio: con su cuerno)
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape(len(xs_),len(ys_),len(zs_))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F),flush=True)
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
print('mediana',len(V),len(F),flush=True)
# ojitos saltones (de la mancha negra del mapa de frente)
def rayz(x,y):
  P=np.array([[x,y,1.0]])
  for _ in range(400):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,2]-=max(d,1e-4)
  return P[0]
ER=float(os.environ.get('ER','1.55'))   # (el ojito saltón con su blanco, grandote como la hoja: el hocico de aquí sale más grande y tapaba lo de abajo)
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); js=[j for j in range(1,k_) if cen_[j][0]>cF]; j=max(js,key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
ex=((xx-cF)*sF).mean(); ey=(Lf.shape[0]-yy.mean())*sF; er=np.sqrt(len(xx)/np.pi)*sF*1.15
_zs=[rayz(ex+dx,ey+dy)[2] for dx,dy in [(0,0),(er*.9,0),(-er*.9,0),(0,er*.9),(0,-er*.9)]]; zc=(_zs[0]+max(_zs))/2-.004
# el fénec tiene los ojitos a los lados de la cabeza: el lugar sale de la mancha negra vista de lado (a media cabeza, no en el hocico),
# pegado a la tela del lado, y el ojito mira hacia donde mira la tela ahí (igual que el venado)
ys,xs=np.where(Ls==4); ez=((xs-Ls.shape[1]/2)*sS).mean(); ey=((Ls.shape[0]-ys)*sS).mean()
def _rayx(y,z):
  P=np.array([[.6,y,z]])
  for _ in range(500):
    d=sdf(P)[0]
    if d<1e-4: break
    P[0,0]-=max(d,1e-4)
  return P[0]
Pe=_rayx(ey,ez); Pf=rayz(ex,ey)   # de lado lo pone más atrás y de frente más adelante: el ojito va a la mitad, pegado a la tela
Pe=proj(Pf[None],6)[0]; ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); ex,ey,zc=Pe[0],Pe[1]+.015,Pe[2]; er*=ER/1.15   # (más arriba, para que el hocico no lo tape) en el mapa solo viene lo negro: el ojito saltón con su blanco es más grande, como en la foto
print('ojos',round(ex,3),round(ey,3),round(zc,3),round(er,3),'mira',ne.round(2))
# ---------- colores ----------
# lo crema (pechito y pancita): se pinta desde cada vista con la mancha naranja del mapa, suavizada (orillas lisas)
VN=_g['VN']
def cells(im):
  h_,w_=im.shape[:2]; return [im[r*h_//2:(r+1)*h_//2, c*w_//3:(c+1)*w_//3] for r in (0,1) for c in (0,1,2)]
VIEW={}
for k,n in enumerate(VN):
  C=np.load(f'seg/C_{n}.npy').astype(int); hh,ww=C.shape
  crema=cv2.GaussianBlur((C==6).astype(np.float32),(0,0),6)>.5   # crema: el pecho y la pancita blancos (naranja en el mapa)
  almo=np.zeros(C.shape,bool)
  if n=='frente': cu=cxf(C); mf=lambda P,cu=cu,s=SC['frente'],hh=hh:(P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,1.]); sc=SC['frente']
  elif n=='atras': cu=cxf(C,False); mf=lambda P,cu=cu,s=SC['atras'],hh=hh:(-P[:,0]/s+cu, hh-P[:,1]/s); cam=np.array([0,0,-1.]); sc=SC['atras']
  elif n=='perfil_der': mf=lambda P,s=SC['perfil_der'],hh=hh,ww=ww:(P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([-1.,0,0]); sc=SC['perfil_der']
  elif n=='perfil_izq': mf=lambda P,s=SC['perfil_izq'],hh=hh,ww=ww:(-P[:,2]/s+ww/2, hh-P[:,1]/s); cam=np.array([1.,0,0]); sc=SC['perfil_izq']
  else:   # arriba y abajo: la escala sale de la silueta sin cola ni orejas (largo como de perfil, ancho como de frente)
    sinCO=lambda M:(M!=0)&(M!=12)&(M!=2)&(M!=3)&(M!=16); Cs=np.load('seg/C_perfil_der.npy').astype(int); Cf=np.load('seg/C_frente.npy').astype(int)
    xs=np.where(sinCO(Cs).any(0))[0]; zmin,zmax=(xs.min()-Cs.shape[1]/2)*SC['perfil_der'],(xs.max()-Cs.shape[1]/2)*SC['perfil_der']
    xs=np.where(sinCO(Cf).any(0))[0]; xw=(xs.max()-xs.min())*SC['frente']
    vv=np.where(sinCO(C).any(1))[0]; uu=np.where(sinCO(C).any(0))[0]; kz=(zmax-zmin)/(vv.max()-vv.min()); kx=xw/(uu.max()-uu.min()); ux=(uu.min()+uu.max())/2; v0=vv.min()
    sg=-1 if n=='arriba' else 1
    mf=lambda P,kx=kx,kz=kz,ux=ux,v0=v0,zmax=zmax,sg=sg:(ux+sg*P[:,0]/kx, v0+(zmax-P[:,2])/kz); cam=np.array([0,1.,0]) if n=='arriba' else np.array([0,-1.,0]); sc=(kx+kz)/2
    if n=='arriba': TOPV=(kx,kz,ux,v0,zmax)
  sd={'crema':(ndi.distance_transform_edt(crema)-ndi.distance_transform_edt(~crema))*sc,'almo':(ndi.distance_transform_edt(almo)-ndi.distance_transform_edt(~almo))*sc if almo.any() else np.full(C.shape,-1.)}
  VIEW[n]=(mf,cam,sd,C)
def visible(P,N,cam,steps=40):
  Q=P+N*.008; t=np.zeros(len(P)); ok=np.ones(len(P),bool)
  for _ in range(steps):
    d=sdf(Q+cam*t[:,None]); ok&=~(d<.0015); t+=np.maximum(d,.004)
    if (t>1.3).all(): break
  return ok
_cache={}
def pintar(P,key):
  kk=(len(P),float(P.sum()))
  if kk not in _cache:
    N=nrm(P); W=[]
    for n,(mf,cam,sd,C) in VIEW.items():
      w=np.maximum(N@cam,0)**2; w[w>0]*=visible(P[w>0],N[w>0],cam); W.append(w)
    _cache.clear(); _cache[kk]=(N,np.array(W))
  N,W=_cache[kk]; best=W.argmax(0); out=np.full(len(P),-1.)
  for k_,(n,(mf,cam,sd,C)) in enumerate(VIEW.items()):
    m=(best==k_)&(W[k_]>1e-6)
    if m.any(): u,v=mf(P[m]); out[m]=ndi.map_coordinates(sd[key],[v,u],order=1,mode='nearest')
  return out
_c1={}
def pintar1(P,key,n,n0=.62):   # lo que se ve de una sola vista, proyectado derechito (el pechito crema se ve ancho de frente, aunque de lado sea una tirita)
  kk=(n,n0,len(P),float(P.sum()))
  if kk not in _c1:
    mf,cam,sd,C=VIEW[n]; N=nrm(P); i=np.where(N@cam>.1)[0]
    if len(_c1)>4: _c1.clear()
    _c1[kk]=(i,mf(P[i]),np.minimum(N[i]@cam-n0,0)*.2+np.minimum(.2-N[i,1],0)*.3)   # y nada en lo que mira hacia arriba (los hombritos bajo los cachetes salían como alitas)   # sin revisar si se ve: lo de atrás de las patitas también es pechito (la orilla salía en escalones)
  i,(u,v),caida=_c1[kk]; out=np.full(len(P),-1.); out[i]=ndi.map_coordinates(VIEW[n][2][key],[v,u],order=1,mode='nearest')+caida; return out   # se va angostando donde la tela da vuelta: orilla redondita, sin esquinas
def fHocico(P): return isPart(P,['hocico'])   # el hocico rosa
# adentro de las orejas: un óvalo en el frente hundido
def fOrejaIn(P):
  q=(P-c_o)@R_o; e2=np.sqrt((q[:,0]/(r_o[0]*.6))**2+((q[:,1]+r_o[1]*.12)/(r_o[1]*.66))**2)
  fr=(P-c_o)@fr_o; return np.minimum(np.minimum((1-e2)*.03,fr+r_o[2]*.3),isPart(P,['oreja'])*20)
# las 2 naricitas: donde las pintó el mapa de frente, puntitos cafés en el hocico
_n5,_c5=cv2.connectedComponents((Lf==5).astype(np.uint8)); _nn=[]
for j in range(1,_n5):
  ys,xs=np.where(_c5==j)
  if len(ys)>15 and xs.mean()>cF: _nn.append(((xs.mean()-cF)*sF,(Lf.shape[0]-ys.mean())*sF))
NARI=_ray([_nn[0][0]*.9,_nn[0][1],1.2],[0,0,-1]) if _nn else None; print('naricita',None if NARI is None else NARI.round(3))
def fNari(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return np.full(len(P),-1.) if NARI is None else .012-np.linalg.norm((Q-NARI)*[.8,1.5,1],axis=1)   # (una rayita ovalada, como la hoja)
def fCuerno(P): return isPart(P,['cuerno'])
def fCuernoRaya(P):   # la rayita dorada más oscura que sube en espiral
  s_,an=cuerno_ang(P); return np.minimum(np.cos(an-2*np.pi*HVUELTAS*s_-np.pi/2)-.55,isPart(P,['cuerno']))
# pezuñas: lo de las patitas más abajito que donde empieza lo cian del mapa de lado
_hy=(Ls.shape[0]-np.where(Ls==10)[0].min())*sS; print('pezuñas hasta',round(_hy,3))
def fPezuna(P): return np.minimum(_hy-P[:,1],isPart(P,['pata_del','pie_del','pie_tras','anca'])*20)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fHocico,fOrejaIn,fNari,fCuerno,fCuernoRaya,fPezuna]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fHocico')]=1; role[TV('fOrejaIn')]=2; role[TV('fNari')]=3; role[TV('fCuerno')]=4; role[TV('fCuernoRaya')]=5; role[TV('fPezuna')]=6
NR=7
# islitas crema sueltas (puntitos en el hombro): vuelven al color del cuerpo
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
_isl_i=np.where(role==1)[0]; _isl_e=np.sort(np.concatenate([F[_isl_i][:,[0,1]],F[_isl_i][:,[1,2]],F[_isl_i][:,[2,0]]]),1); _isl_k=_isl_e[:,0]*len(V)+_isl_e[:,1]; _isl_t=np.tile(_isl_i,3)
_isl_o=np.argsort(_isl_k); _isl_k=_isl_k[_isl_o]; _isl_t=_isl_t[_isl_o]; _isl_s=np.where(_isl_k[1:]==_isl_k[:-1])[0]
_isl_n,_isl_lab=connected_components(coo_matrix((np.ones(len(_isl_s)),(np.searchsorted(_isl_i,_isl_t[_isl_s]),np.searchsorted(_isl_i,_isl_t[_isl_s+1]))),shape=(len(_isl_i),len(_isl_i))),directed=False)
_isl_ar=np.linalg.norm(np.cross(V[F[_isl_i,1]]-V[F[_isl_i,0]],V[F[_isl_i,2]]-V[F[_isl_i,0]]),axis=1)/2; _isl_A=np.bincount(_isl_lab,_isl_ar)
role[_isl_i[_isl_A[_isl_lab]<.002]]=0; print('islitas crema quitadas',int((_isl_A<.002).sum()),'de',_isl_n)
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las partecitas chiquitas (naricita, plantas, puntita) con más detalle
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
_QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/_QS*32767)*_QS/32767   # (se revisa ya empacado: al redondear, un triangulito muy chiquito puede quedar sin área)
_ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
_ok=(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2]); print('triangulitos sin área quitados',int((~_ok).sum()))
NF=NF[_ok]   # (un triangulito sin área hacía que el ojito saltón se acomodara mal: el juego lo busca en cada triángulo; Roger lo vio junto a la nariz)
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR))
# costura del centro: de la frente por la coronilla, la nuca y el lomo (no por el hocico, la pancita ni la cola)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(isPart(pts,['hocico','oreja','cachete','cuerno'])<-.01)&(pts[:,1]>HB['cadera']['c'][1])&(nrm(pts)[:,1]>-.2)   # la foto trae costura también en la frente
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur:
  if runs and keep[0] and runs[0][0]==0: runs[0]=cur+runs[0]
  else: runs.append(cur)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>25]
print('costuras',[len(s) for s in seams])
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'mech':MECH,'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
