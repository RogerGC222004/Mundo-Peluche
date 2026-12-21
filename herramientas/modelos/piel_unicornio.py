# Una sola piel suave sobre los huesos del unicornio (mascota, v315): blanco, hocico rosa con 2 naricitas cafés, cuerno dorado en espiral, orejitas en pico
# con su rosa adentro, melena y cola de mechones arcoíris pastel (rosa, amarillo, menta, azul y lila) y pezuñas doradas clarito.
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
def mechones(n,lab,M,sc,K,pegar,rx,esc=1.,filas=False):   # mechoncitos de fieltro a lo largo de una parte vista de lado (la melena, la cola), uno tras otro como la hoja:
  # siguen la línea del medio de la mancha (su esqueleto, de punta a punta) y lo gordito sale de qué tan ancha es ahí. Con pegar, cada mechón se acuesta
  # sobre la tela del costado (la melena cae sobre la cabeza y el cuello); si no, va al centro (la cola)
  m=M==lab; m=ndi.binary_opening(m,iterations=2); _nc,_cc=cv2.connectedComponents(m.astype(np.uint8)); m=_cc==(1+np.argmax(np.bincount(_cc.ravel())[1:]))
  dt=ndi.distance_transform_edt(m); sk=skeletonize(m)
  ys,xs=np.where(sk); idx={(y,x):k for k,(y,x) in enumerate(zip(ys,xs))}; nb=[[idx[(y+a,x+b)] for a in(-1,0,1) for b in(-1,0,1) if (a or b) and (y+a,x+b) in idx] for y,x in zip(ys,xs)]
  def bfs(s0):
    d=np.full(len(ys),-1); d[s0]=0; pr=np.full(len(ys),-1); q=deque([s0])
    while q:
      u=q.popleft()
      for w in nb[u]:
        if d[w]<0: d[w]=d[u]+1; pr[w]=u; q.append(w)
    return d,pr
  d,_=bfs(int(np.argmin(ys))); a=int(np.argmax(d)); d,pr=bfs(a); b=int(np.argmax(d)); path=[b]
  while pr[path[-1]]>=0: path.append(pr[path[-1]])
  path=path[::-1]
  if ys[path[0]]>ys[path[-1]]: path=path[::-1]   # de arriba hacia abajo
  C=np.array([[0,(M.shape[0]-ys[k])*sc,(xs[k]-M.shape[1]/2)*sc] for k in path]); T=np.array([dt[ys[k],xs[k]]*sc for k in path])
  if filas:   # (la melena: renglón por renglón, el medio de la mancha y qué tan ancha es; su esqueleto sale cortito por las ondas de los mechones)
    vv=[v for v in range(M.shape[0]) if m[v].sum()>=4]; C=np.array([[0,(M.shape[0]-v)*sc,(np.where(m[v])[0].mean()-M.shape[1]/2)*sc] for v in vv]); T=np.array([m[v].sum()*sc*.5 for v in vv])
    ZO=ndi.uniform_filter1d(np.array([(np.where(m[v])[0].min()-M.shape[1]/2)*sc for v in vv]),7,mode='nearest')   # la orilla de atrás de la melena
  C=np.stack([ndi.uniform_filter1d(C[:,i],7,mode='nearest') for i in range(3)],1); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))])
  for i in range(K):
    t=(i+.5)/K; j=min(max(np.searchsorted(L,t*L[-1]),1),len(C)-1); p=C[j].copy(); dd=C[min(j+6,len(C)-1)]-C[max(j-6,0)]; dd=dd if np.linalg.norm(dd)>1e-6 else np.array([0,-1.,0]); dd/=np.linalg.norm(dd)
    th=min(max(T[j],.025),.07)*esc; ln=max(L[-1]/K*.75,th*1.1)
    if pegar:   # la melena va por la línea de la espalda (de atrás de la cabeza a la cruz), saliendo un poquito hacia atrás
      q=_ray([.045,p[1],-1.],[0,0,1]); p[0]=.045
      if q[2]<p[2]+.25: zo=min(ZO[j],q[2]-.04); p[2]=(q[2]+zo)/2; th=max((q[2]-zo)*.55,.03)   # (del lomo hasta la orilla de la melena del dibujo)
    else: p[0]=rx*.35
    w=np.cross(dd,[1.,0,0]); w/=np.linalg.norm(w)+1e-9; ax=np.array([1.,0,0])
    if pegar: b_=.45; w,ax=w*np.cos(b_)+ax*np.sin(b_),ax*np.cos(b_)-w*np.sin(b_)   # (los mechones de la melena se abren un poquito hacia los lados, como caídos)
    Rm=np.stack([dd,w,ax],1)
    add(f'{n}{i}',lambda P,c=p,Rm=Rm,r=np.array([ln,th,rx]):ell((P-c)@Rm,r),.015)
  print(n,'largo',round(L[-1],3),'mechones',K)
  return K
# el copetito: un mechón a cada lado del cuerno, acostado sobre la frente hacia afuera (en la hoja salen junto al cuerno)
for sd_ in [1]:
  _fp=_ray([.075,HB0[1]+.02,1.],[0,0,-1]); _fd=np.array([.75,-.55,.1]); _fd/=np.linalg.norm(_fd); _fw=np.cross(_fd,[0,0,1.]); _fw/=np.linalg.norm(_fw)
  add('melf',lambda P,c=_fp+[.01,0,.01],Rm=np.stack([_fd,_fw,np.cross(_fd,_fw)],1):ell((P-c)@Rm,np.array([.075,.03,.045])),.015)
# melena: 10 mechones de la frente a la cruz, acostados sobre la cabeza y el cuello (en espejo salen de los dos lados)
NMEL=mechones('mel',11,Ls,sS,10,True,.055,filas=True)
# cola: 8 mechones desde el anca hacia atrás y abajo, al centro
_tw=np.ptp(np.where((La==12).any(0))[0])*SC['atras']/2
NCOL=mechones('col',12,Ls,sS,8,False,max(.04,_tw*.75),1.3)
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
ARCO=['#f7b8cc','#f9e3a0','#bfe8cf','#b9d6f2','#cdb8ea']   # rosa, amarillo, menta, azul y lila
def banda(c):   # los mechones de ese color (de arriba hacia abajo en la melena y en la cola)
  def f(P): return isPart(P,[f'mel{i}' for i in range(NMEL) if i*5//NMEL==c]+[f'col{i}' for i in range(NCOL) if i*5//NCOL==c]+(['melf'] if c==0 else []))
  f.__name__=f'fArco{c}'; return f
FARCO=[banda(c) for c in range(5)]
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fHocico,fOrejaIn,fNari,fCuerno,fCuernoRaya,fPezuna]+FARCO
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fHocico')]=1; role[TV('fOrejaIn')]=2; role[TV('fNari')]=3; role[TV('fCuerno')]=4; role[TV('fCuernoRaya')]=5; role[TV('fPezuna')]=6
for c in range(5): role[TV(f'fArco{c}')]=7+c
NR=12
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
keep=(isPart(pts,['hocico','oreja','cachete','cuerno','mel*','col*','melf'])<-.01)&(pts[:,1]>HB['cadera']['c'][1])&(nrm(pts)[:,1]>-.2)   # la foto trae costura también en la frente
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
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
