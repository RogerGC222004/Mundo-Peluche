# Una sola piel suave sobre los huesos del Michi galáctico (el que atiende la tienda de la estación, v315, parado en 2 patitas): verde, cabeza ancha con
# cachetitos, orejas de gato en pico con su verde clarito adentro, naricita verde oscuro en triángulo, 2 antenitas, collar morado con su estrellita amarilla,
# pancita verde clarito, bracitos con almohaditas verde oscuro, piernas cortitas, pies con almohaditas abajo y, en la espalda, 4 estrellitas amarillas.
# Aparte (el juego los arma; aquí solo se calcula dónde van): los ojitos de frijolito («eyes», un poco más grandes que en la hoja: idea de Roger), las
# bolitas de las antenas y el sol azul de la espalda que brillan («brillo»: el sol es Galeia en chiquito, idea de Roger), los hilitos que unen las
# estrellitas con el sol («hilitos»), los bigotitos («bigotitos») y la costura. La colita va de un solo lado: se pega al final, sin espejo (de cola_michi.py).
# Hecho a partir de piel_topo.py y piel_perrogal.py.
# Uso (en la carpeta del ajuste, con mapa.jpg, ref.jpg, seg/ y out/cola.json): python3 piel_michi.py huesos.json 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr,trimesh
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); TRI=int(sys.argv[2]) if len(sys.argv)>2 else 3600; MID=int(sys.argv[3]) if len(sys.argv)>3 else 14000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_michi.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_michi.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; TB=_g['TB']; HZ0=_g['HZ0']; LM=_g['L']; cxm=lambda n:_g['cx'](LM[n])   # (el centro sale del mapa ya traducido: sin la colita)
HB={p['n']:p for p in H}
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def cono(P,A,B,ra,rb):   # palito que se afina de A (radio ra) a B (radio rb), con puntas redondas
  ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def hb(n): p=HB[n]; return np.array(p['c'],float),np.array(p['r'],float),Rot.from_euler('XYZ',p['e']).as_matrix()
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
RAW={n:np.load(f'seg/C_{n}.npy').astype(int) for n in _g['VN']}
Lf,Ls,La=RAW['frente'],RAW['perfil_der'],RAW['atras']; sF,sS,sA=SC['frente'],SC['perfil_der'],SC['atras']; cF,cA=cxm('frente'),cxm('atras')
def a_px(n,P):   # de 3D a la foto de cada vista (igual que en el ajuste)
  h,w=RAW[n].shape
  if n=='frente': return P[:,0]/sF+cF, h-P[:,1]/sF
  if n=='atras': return cA-P[:,0]/sA, h-P[:,1]/sA
  if n=='perfil_der': return P[:,2]/sS+w/2, h-P[:,1]/sS
  if n=='perfil_izq': return w/2-P[:,2]/SC['perfil_izq'], h-P[:,1]/SC['perfil_izq']
  k,_,ux,vz=TB[n]; sg=-1 if n=='arriba' else 1
  return ux+sg*P[:,0]/k, vz-(P[:,2]-HZ0)/k
def de_frente(u,v): return (u-cF)*sF,(Lf.shape[0]-v)*sF
def de_atras(u,v): return -(u-cA)*sA,(La.shape[0]-v)*sA
def de_lado(u,v): return (u-Ls.shape[1]/2)*sS,(Ls.shape[0]-v)*sS
def mancha(M,lab,cond=None):   # la mancha más grande de una parte (sus pixeles)
  m=(M==lab) if cond is None else (M==lab)&cond
  k_,cc_,st_,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),8); j_=1+int(np.argmax(st_[1:,4])); return np.where(cc_==j_)
# las piezas: (nombre, función de distancia, qué tan suave se une). Solo el lado derecho (x>0): al final se pone el espejo
PZ=[]
def add(n,f,k): PZ.append((n,f,k))
def elip(n,k,esc=(1,1,1)):
  c,r,Rm=hb(n); r=r*esc; add(n,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k)
for n in ['panza','pecho']: elip(n,.08)
elip('cabeza',.05); elip('cachete',.06)   # (cabeza ancha con cachetitos)
def tri2d(p,A,B,C_):   # distancia a un triangulito (negativa adentro)
  def seg(p,a,b): pa=p-a; ba=b-a; t=np.clip((pa@ba)/(ba@ba),0,1); return np.linalg.norm(pa-t[:,None]*ba,axis=1)
  d=np.minimum(np.minimum(seg(p,A,B),seg(p,B,C_)),seg(p,C_,A)); c=lambda a,b:(b[0]-a[0])*(p[:,1]-a[1])-(b[1]-a[1])*(p[:,0]-a[0])
  s1,s2,s3=c(A,B),c(B,C_),c(C_,A); inside=((s1>=0)&(s2>=0)&(s3>=0))|((s1<=0)&(s2<=0)&(s3<=0)); return np.where(inside,-d,d)
def sdf_der0(P):   # (lo que hay antes de las orejas: cabeza, cachetes y cuerpo)
  D=np.stack([z[1](P) for z in PZ],1); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
# orejas de gato como en la hoja (Roger): un triangulito de fieltro con la punta redonda, parado en lo de arriba de la cabeza e inclinado como ella;
# el frente es plano con lo de adentro hundidito (ahí va el verde clarito) y la espalda es gordita y redonda. El triangulito sale del mapa de frente (la
# punta, la esquina de adentro y la de afuera, donde la oreja toca la cabeza); de lado y desde arriba la oreja se ve ancha porque su frente mira un poco hacia
# afuera: el frente va inclinado (OK) y su grosor sale de la vista de lado
_ys,_xs=np.where(np.isin(Lf,[2,3])&(np.arange(Lf.shape[1])[None,:]>cF)); _i=np.argmin(_ys); OT=np.array(de_frente(_xs[_i],_ys[_i]))
_rows=np.arange(_ys.min(),_ys.max()+1); _wl=np.array([_xs[_ys==r].min() if (_ys==r).any() else 1e9 for r in _rows]); _r0=_rows[np.argmin(_wl)]
OI=np.array(de_frente(_wl.min(),_r0)); _ro=_ys.max(); OO=np.array(de_frente(_xs[_ys>=_ro-6].mean(),_ro))
_bm=(OI+OO)/2; _bd=(OO-OI)/np.linalg.norm(OO-OI); _bn=np.array([-_bd[1],_bd[0]]); _bn*=np.sign(_bn@(OT-_bm))
OI2=OI-_bn*.05-_bd*.012; OO2=OO-_bn*.05+_bd*.012   # (la base se mete en la cabeza)
OT2=_bm+(OT-_bm)*float(os.environ.get('OESC','1.06')); _G=(OI+OO+OT2)/3; OREJ=[_G+(v-_G)*(1-.012/np.linalg.norm(v-_G)*k) for v,k in [(OI2,.6),(OO2,.6),(OT2,1.)]]   # (la punta un poquito más alta: al redondearla .012 baja)
OIN=[_G+(v-_G)*.68-_bn*.004 for v in (OI,OO,OT2)]   # lo de adentro (verde clarito, hundidito)
OYAW=float(os.environ.get('OYAW','.45')); OXM=float(_bm[0]); OTH=.075
_zz=np.arange(.5,-.5,-.002)
for _dy in np.arange(.02,-.12,-.01):   # (de frente, a la mitad de la base de la oreja: dónde está la tela de la cabeza; si ahí no hay cabeza, un poquito más abajo)
  _dd=sdf_der0(np.stack([np.full(len(_zz),OXM),np.full(len(_zz),_bm[1]+_dy),_zz],1))
  if (_dd<0).any(): break
OZ=float(_zz[np.argmax(_dd<0)])+float(os.environ.get('OZD','.01'))   # (el frente de la oreja, donde toca la cabeza: así sale de la tela y no queda escondida adentro)
print('oreja: punta',OT.round(3),'adentro',OI.round(3),'afuera',OO.round(3),'frente en z',round(OZ,3))
_e1=np.array([np.cos(OYAW),0,-np.sin(OYAW)]); _e3=np.array([np.sin(OYAW),0,np.cos(OYAW)])   # (el frente de la oreja mira un poco hacia afuera, como en la hoja: por eso de lado se ve ancha)
def oreja_loc(P):   # (x, y) como de frente y qué tan adelante del frente de la oreja (0 en el frente, negativo hacia atrás)
  q=P-np.array([OXM,0,OZ]); return np.stack([OXM+(q@_e1)*np.cos(OYAW),P[:,1]],1), q@_e3
def oreja_sdf(P):
  p2,zl=oreja_loc(P); s2=tri2d(p2,*OREJ)-.012; hgt=np.clip(((p2-_bm)@_bn)/max((OT-_bm)@_bn,1e-6),0,1)
  th=OTH*np.clip(-s2/.05,0,1)**.6*(1-.5*hgt)+.01   # (gordita en medio y en la base, más delgadita en las orillas y la punta)
  d=smax(smax(s2,zl,.004),-(zl+th),.004)
  cup=np.maximum(tri2d(p2,*OIN)-.004,-zl-.011)   # lo de adentro, hundidito
  return smax(d,-cup,.004)
add('oreja',oreja_sdf,.025)
# bracitos, piernas y pies: los óvalos del ajuste (los pies un poquito más largos hacia adelante)
elip('brazo',.05); elip('pierna',.05); elip('pie',.03,(1,1,1.05))
def sdf_der(P):
  D=np.stack([z[1](P) for z in PZ],1); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def _ray(P0,d):   # de P0 hacia d hasta tocar la tela (solo el lado derecho)
  P=np.array([P0],float); d=np.array(d,float); d/=np.linalg.norm(d)
  for _ in range(600):
    q=sdf_der(np.c_[np.abs(P[:,0]),P[:,1:]])[0]
    if q<1e-4: break
    P+=d*max(q,1e-4)
  return P[0]
# la naricita: un bultito en la cara donde está la mancha verde oscuro de frente (el triángulo se pinta)
_ys,_xs=mancha(Lf,5); NRX=np.ptp(_xs)/2*sF; NRY=np.ptp(_ys)/2*sF; _,NY=de_frente(0,_ys.mean()); NTOP=(Lf.shape[0]-_ys.min())*sF
NS=_ray([0,NY,1.2],[0,0,-1]); NC=np.array([0,NY,NS[2]-.004]); add('nariz',lambda P:ell(P-NC,np.array([NRX*.85,NRY*.75,.014])),.012)
print('naricita',NC.round(3),'medio ancho',round(NRX,3),'alto',round(2*NRY,3))
# antenitas: palito del mismo verde desde la cabeza hasta su bolita (la bolita brilla: la pone el juego). La bolita: lo más gordito de la mancha
# verde azulado (de frente y de lado); el palito: el verde olivo
_lx=np.zeros(Lf.shape,bool); _lx[:,int(cF):]=True
dt=ndi.distance_transform_edt((Lf==14)&_lx); v_,u_=np.unravel_index(np.argmax(dt),dt.shape); BX,BY1=de_frente(u_,v_); RBO=dt[v_,u_]*sF*1.05
_ys,_xs=np.where(Ls==14); _top=_ys<np.percentile(_ys,40); BZ,BY2=de_lado(_xs[_top].mean(),_ys[_top].mean())
BC=np.array([BX,(BY1+BY2)/2,BZ])
_dt=ndi.distance_transform_edt((Lf==15)&_lx); RST=max(.012,float(np.percentile(_dt[_dt>0],85))*sF)
_yy,_xx=np.where((Lf==15)&_lx); _b=_yy>np.percentile(_yy,90); PB=np.array([*de_frente(_xx[_b].mean(),_yy[_b].mean()),BZ-.01])
c_h,_,_=hb('cabeza'); BA=_ray(BC,PB-BC); BA=BA+(c_h-BA)/np.linalg.norm(c_h-BA)*.03
print('antenita base',BA.round(3),'bolita',BC.round(3),'radio bolita',round(RBO,3),'palito',round(RST,3))
add('antena',lambda P:cono(P,BA,BC,RST*1.1,RST*.9),.02)
_ua=(BC-BA)/np.linalg.norm(BC-BA); _va=np.cross(_ua,[0,0,1.]); _va/=np.linalg.norm(_va); _Ra=np.stack([_ua,_va,np.cross(_ua,_va)],1)   # (para los huesitos: la antenita como un óvalo largo)
json.dump({'c':((BA+BC)/2).round(4).tolist(),'r':[round(float(np.linalg.norm(BC-BA)/2+RBO),4),.05,.05],'e':Rot.from_matrix(_Ra).as_euler('XYZ').round(4).tolist()},open('out/antena.json','w'))
# el collar morado: una banda alrededor del cuello, inclinada como se ve de lado (de frente: su ancho; de lado: de dónde a dónde)
_ys,_xs=np.where(Ls==17); _z,_y=de_lado(_xs,_ys); _A=np.polyfit(_z,_y,1); CZ0,CZ1=float(_z.min()),float(_z.max())
_ys,_xs=np.where(Lf==17); _x,_yf=de_frente(_xs,_ys); CAX=float(np.abs(_x).max()); _c=np.abs(_x)<.03; CHW=float(np.ptp(_yf[_c]))/2 if _c.any() else .02
CZC=(CZ0+CZ1)/2; CAZ=(CZ1-CZ0)/2*1.06; CAX*=1.06; _cosA=1/np.sqrt(1+_A[0]**2)   # (un poquito más gordito que el cuello: si no, los cachetitos lo tapan de frente)
_PN=np.array([0,1.,-_A[0]])/np.sqrt(1+_A[0]**2)   # (hacia arriba del collar)
CT=.02   # el collar es una banda de verdad, en 3D (idea de Roger): la arma el juego, lisita, alrededor del cuello; aquí solo se calcula por dónde va
print('collar: inclinación',np.round(_A,3),'ancho',round(CAX,3),'de',round(CZ0,3),'a',round(CZ1,3),'medio alto',round(CHW,3))
# la plaquita: una estrellita amarilla en 3D colgando al frente del collar, con su aro (las arma el juego; aquí solo dónde van y de qué tamaño)
_K1=np.array([.809016994375,-.587785252292]); _K2=np.array([-_K1[0],_K1[1]])
def estrella2d(p,r,rf=.45):
  p=p.copy(); p[:,0]=np.abs(p[:,0])
  for k_ in (_K1,_K2): p-=2*np.maximum(p@k_,0)[:,None]*k_[None]
  p[:,0]=np.abs(p[:,0]); p[:,1]-=r; ba=rf*np.array([-_K1[1],_K1[0]])-np.array([0,1.]); h_=np.clip((p@ba)/(ba@ba),0,r)
  return np.linalg.norm(p-h_[:,None]*ba[None],axis=1)*np.sign(p[:,1]*ba[0]-p[:,0]*ba[1])
_k,_cc,_st,_cen=cv2.connectedComponentsWithStats(cv2.morphologyEx((Lf==16).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),8); _j=1+int(np.argmax(_st[1:,4])); _yy,_xx=np.where(_cc==_j)   # (sin el hilito de donde cuelga)
_,TY=de_frente(0,_yy.mean()); TR=np.ptp(_xx)*sF/1.9; TS=_ray([0,TY,1.2],[0,0,-1]); TTH=.022
_h=1e-3; TN=np.array([0,(sdf_der(np.array([TS+[0,_h,0]]))[0]-sdf_der(np.array([TS-[0,_h,0]]))[0]),(sdf_der(np.array([TS+[0,0,_h]]))[0]-sdf_der(np.array([TS-[0,0,_h]]))[0])]); TN/=np.linalg.norm(TN)
TC=TS+TN*(TTH*.5+.004); T_V=np.cross(TN,[1.,0,0]); T_V/=np.linalg.norm(T_V); T_V*=np.sign(T_V[1])   # (la estrellita va derechita sobre el pecho, inclinada como la tela, y asomada: si no, se hunde en las orillas)
_tip=TC+T_V*TR*.92; ARO=[0,*(_tip+T_V*.006)[1:].round(4).tolist(),.011,.0035,round(float(-np.arcsin(TN[1])),4)]   # el aro de donde cuelga (lo pone el juego: es delgadito)
print('plaquita',TC.round(3),'mira',TN.round(2),'radio',round(TR,3),'aro',ARO)
NM=[z[0] for z in PZ]; IX={n:i for i,n in enumerate(NM)}
def todas(P): return np.stack([z[1](P) for z in PZ],1)
def sdf_der(P):
  D=todas(P); d=D[:,0]
  for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][2])
  return d
def sdf(P):   # las dos mitades (la izquierda es la derecha en espejo)
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return np.maximum(sdf_der(Q),-P[:,1])
def isPart(P,names):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); D=todas(Q); m=np.array([n in names for n in NM])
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
def rayo(P0,d):   # de P0 hacia d hasta tocar la tela (las dos mitades)
  P=np.array([P0],float); d=np.array(d,float); d/=np.linalg.norm(d)
  for _ in range(600):
    q=sdf(P)[0]
    if q<1e-4: break
    P+=d*max(q,1e-4)
  return P[0]
lo=np.array([-.5,-.01,-.5]); hi=np.array([.5,1.02,.5]); h=.006
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape(len(xs_),len(ys_),len(zs_))
V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F),flush=True)
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
print('mediana',len(V),len(F),flush=True)
# ojitos de frijolito: donde está la mancha del ojo de frente, pegados a la tela; un poco más grandes que en la hoja (Roger: «un poco más grandes»)
OJO=float(os.environ.get('OJO','1.25'))
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); js=[j for j in range(1,k_) if cen_[j][0]>cF]; j=max(js,key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
ex,ey=de_frente(xx.mean(),yy.mean()); er=np.sqrt(len(xx)/(1.5*np.pi))*sF*OJO   # (el frijolito mide r de ancho y 1.5 r de alto)
Pe=rayo([ex,ey,1.2],[0,0,-1]); ne=nrm(Pe[None])[0]+[0,0,.45]; ne/=np.linalg.norm(ne); zc=Pe[2]-.004
print('ojos',round(ex,3),round(ey,3),round(zc,3),'radio',round(er,3),'mira',ne.round(2))
# los bigotitos: 2 de cada lado, de los cachetitos junto a la naricita hacia afuera (uno un poquito hacia arriba y otro hacia abajo)
BIG=[]
for a in [.1,-.12]:
  p0=rayo([NRX*2.6,NY-NRY*1.6+a*.08,1.2],[0,0,-1]); d=np.array([1,a,-.28]); d/=np.linalg.norm(d)
  BIG.append([p0.round(4).tolist(),(p0+d*.1).round(4).tolist(),(p0+d*.2+[0,-.008,0]).round(4).tolist()])
# ---------- la espalda: 4 estrellitas amarillas (en pares, iguales de los dos lados) y en medio el sol azul ----------
_k,_cc,_st,_cen=cv2.connectedComponentsWithStats(cv2.morphologyEx((La==16).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),8)   # (sin las rayitas que las unen)
_E=[(de_atras(*_cen[j]),max(_st[j,2],_st[j,3])/2*sA) for j in range(1,_k) if _st[j,4]>150]
_E.sort(key=lambda e:abs(e[0][0])); (SX0,SY0),SR0=_E[0]; SUNY=SY0; SUNR=SR0*1.6   # la del centro (la más cerca de x=0) es el sol, más grande
_es=[(abs(x),y,r) for (x,y),r in _E[1:]]; _es.sort(key=lambda e:-e[1]); ESTR=[]
for par in (_es[:2],_es[2:4]): ESTR.append((float(np.mean([e[0] for e in par])),float(np.mean([e[1] for e in par])),float(np.mean([e[2] for e in par]))*1.3))   # (en la hoja se ven grandecitas)
print('estrellitas (x, y, radio)',np.round(ESTR,3).tolist(),'sol',round(SUNY,3),round(SUNR,3))
def fEstrella(P):
  f=np.full(len(P),-1.); N_=nrm(P); atr=np.minimum(-N_[:,2]-.25,-P[:,2])*2
  for x_,y_,r_ in ESTR: f=np.maximum(f,np.minimum(-estrella2d(np.stack([np.abs(P[:,0])-x_,P[:,1]-y_],1),r_),atr))
  return f
# ---------- colores ----------
VIEW={}
for n in ['frente','atras','perfil_der','perfil_izq']:
  C=RAW[n]; sc=SC[n]
  claro=cv2.GaussianBlur((C==6).astype(np.float32),(0,0),5)>.5   # la pancita (naranja en el mapa)
  almo=cv2.GaussianBlur((C==11).astype(np.float32),(0,0),1.5)>.5   # las almohaditas de las manitas (café en el mapa)
  cam={'frente':[0,0,1.],'atras':[0,0,-1.],'perfil_der':[-1.,0,0],'perfil_izq':[1.,0,0]}[n]   # (el perfil derecho se ve desde -x)
  VIEW[n]=(np.array(cam),{k:(ndi.distance_transform_edt(m)-ndi.distance_transform_edt(~m))*sc if m.any() else np.full(C.shape,-1.) for k,m in [('claro',claro),('almo',almo)]})
_c1={}
def pintar1(P,key,n,n0=.5):   # lo que se ve de una sola vista, proyectado derechito
  kk=(n,n0,len(P),float(P.sum()))
  if kk not in _c1:
    cam,sd=VIEW[n]; N=nrm(P); i=np.where(N@cam>.05)[0]
    if len(_c1)>6: _c1.clear()
    _c1[kk]=(i,a_px(n,P[i]),np.minimum(N[i]@cam-n0,0)*.2)
  i,(u,v),caida=_c1[kk]; out=np.full(len(P),-1.); out[i]=ndi.map_coordinates(VIEW[n][1][key],[v,u],order=1,mode='nearest')+caida; return out   # (se angosta donde la tela da vuelta)
def fClaro(P):   # la pancita (de frente y de los lados) y lo de adentro de las orejas
  c=np.maximum(pintar1(P,'claro','frente',.3),np.maximum(pintar1(P,'claro','perfil_der',.3),pintar1(P,'claro','perfil_izq',.3)))
  c=np.minimum(c,np.minimum(-isPart(P,['cabeza','cachete','oreja','brazo','pierna','pie','collar','placa','antena','nariz'])*30,(P[:,2]-.0)*20+.4))
  p2,zl=oreja_loc(np.c_[np.abs(P[:,0]),P[:,1:]]); ins=np.minimum(-(tri2d(p2,*OIN)-.001),zl+.016)   # lo de adentro de la oreja (el hundidito)
  return np.maximum(c,np.minimum(ins,isPart(P,['oreja'])*20))
_TRI=np.array([[-NRX,NTOP],[NRX,NTOP],[0,NTOP-2*NRY]])
c_pie,r_pie,R_pie=hb('pie')
def fOscuro(P):   # la naricita (triángulo redondito), las almohaditas de las manitas (del mapa, de frente) y las de los pies (abajo: una grande y 3 deditos)
  N_=nrm(P); n_=np.minimum(-tri2d(np.stack([np.abs(P[:,0]),P[:,1]],1),_TRI[0],_TRI[1],_TRI[2])+.004,np.minimum(N_[:,2]-.3,isPart(P,['nariz','cabeza','cachete'])*20+.01))
  a_=np.minimum(pintar1(P,'almo','frente',.2),isPart(P,['brazo'])*20)
  q=(np.c_[np.abs(P[:,0]),P[:,1:]]-c_pie)@R_pie; sx,sz=r_pie[0],r_pie[2]
  pad=np.maximum(1-np.sqrt((q[:,0]/(sx*.5))**2+((q[:,2]+sz*.18)/(sz*.4))**2),-1)*.02
  for dx,dz in [(-.42,.5),(0,.62),(.42,.5)]: pad=np.maximum(pad,(1-np.sqrt((q[:,0]-dx*sx)**2+(q[:,2]-dz*sz)**2)/(sx*.2))*.01)
  pad=np.minimum(pad,np.minimum(-N_[:,1]-.6,isPart(P,['pie'])*20))
  return np.maximum(np.maximum(n_,a_),pad)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fClaro,fOscuro,fEstrella]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fClaro')]=1; role[TV('fOscuro')]=2; role[TV('fEstrella')]=4
NR=5
# islitas sueltas de color (puntitos): vuelven al verde
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
for ro,amin in [(1,.002),(2,.00015)]:
  _isl_i=np.where(role==ro)[0]
  if not len(_isl_i): continue
  _isl_e=np.sort(np.concatenate([F[_isl_i][:,[0,1]],F[_isl_i][:,[1,2]],F[_isl_i][:,[2,0]]]),1); _isl_k=_isl_e[:,0]*len(V)+_isl_e[:,1]; _isl_t=np.tile(_isl_i,3)
  _isl_o=np.argsort(_isl_k); _isl_k=_isl_k[_isl_o]; _isl_t=_isl_t[_isl_o]; _isl_s=np.where(_isl_k[1:]==_isl_k[:-1])[0]
  _isl_n,_isl_lab=connected_components(coo_matrix((np.ones(len(_isl_s)),(np.searchsorted(_isl_i,_isl_t[_isl_s]),np.searchsorted(_isl_i,_isl_t[_isl_s+1]))),shape=(len(_isl_i),len(_isl_i))),directed=False)
  _isl_ar=np.linalg.norm(np.cross(V[F[_isl_i,1]]-V[F[_isl_i,0]],V[F[_isl_i,2]]-V[F[_isl_i,0]]),axis=1)/2; _isl_A=np.bincount(_isl_lab,_isl_ar)
  role[_isl_i[_isl_A[_isl_lab]<amin]]=0; print('islitas quitadas (color',ro,')',int((_isl_A<amin).sum()),'de',_isl_n)
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las partecitas chiquitas (naricita, almohaditas, estrellitas, collar) con más detalle
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])   # (igual de los dos lados)
N=nrm(P)
# costura del centro: de la frente a la naricita, de la barbilla por la pancita, y por la nuca y la espalda (no por el collar, la plaquita ni el sol)
ys2=np.arange(lo[1],hi[1],.004); zs2=np.arange(lo[2],hi[2],.004); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.004,lo[2]+cs[:,1]*.004],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
_sol=(pts[:,2]<0)&(np.abs(pts[:,1]-SUNY)<SUNR*1.15)
_hh=(pts[:,1]-(_A[0]*pts[:,2]+_A[1]))*np.sqrt(1/(1+_A[0]**2)); _pl=np.linalg.norm(np.stack([pts[:,0],(pts-TC)@T_V],1),axis=1)<TR*1.1   # (sin pasar por debajo del collar ni de la estrellita)
keep=(isPart(pts,['nariz','antena','pierna','pie'])<-.012)&(pts[:,1]>.12)&~_sol&(np.abs(pts[:,1]-NY)>NRY*1.6)&(np.abs(_hh)>CHW*1.2)&~(_pl&(pts[:,2]>0))
runs=[];cur=[]
for i in range(len(pts)):
  if keep[i]: cur.append(i)
  elif cur: runs.append(cur); cur=[]
if cur:
  if runs and keep[0] and runs[0][0]==0: runs[0]=cur+runs[0]
  else: runs.append(cur)
seams=[pts[r][::3][:,[2,1]].round(3).tolist() for r in sorted(runs,key=len,reverse=True) if len(r)>12]
print('costuras',[len(s) for s in seams])
# ---------- el collar: por dónde va la banda (alrededor del cuello, en su plano inclinado), pegadita a la tela ----------
_C0=np.array([0,_A[0]*CZC+_A[1],CZC]); _EZ=np.array([0,_A[0],1.])/np.sqrt(1+_A[0]**2); CP_=[];CT_=[]
for ph in np.linspace(0,2*np.pi,48,endpoint=False):
  d=np.cos(ph)*np.array([1.,0,0])+np.sin(ph)*_EZ; ps=rayo(_C0+d*.6,-d); g_=nrm(ps[None])[0]; t_=g_-_PN*(g_@_PN); t_/=np.linalg.norm(t_)
  CP_.append(ps+t_*(CT/2-.0025)); CT_.append(t_)
COLLAR={'p':np.round(CP_,4).ravel().tolist(),'t':np.round(CT_,3).ravel().tolist(),'u':_PN.round(4).tolist(),'h':[round(CT/2,4),round(float(CHW),4)]}
PLACA={'c':TC.round(4).tolist(),'r':round(float(TR*.92),4),'g':round(TTH,4),'rx':round(float(-np.arcsin(TN[1])),4)}
# ---------- lo que brilla: las bolitas de las antenas y el sol azul (Galeia en chiquito) pegado a la espalda ----------
def atras_en_tela(x,y,off):   # un puntito de la espalda (vista de atrás) pegado a la tela, un poquito afuera
  p=rayo([x,y,-1.2],[0,0,1]); n_=nrm(p[None])[0]; return p+n_*off
SV=[];SC_=[];SF=[]   # el sol: centro blanco azulado, anillo azul clarito y 12 rayitos azules (largos y cortos)
def sv(x,y,c,off=.0045): SV.append(atras_en_tela(x,y,off)); SC_.append(c); return len(SV)-1
RC,RR_=SUNR*.42,SUNR*.6; NA=24
c0=sv(0,SUNY,0); ring1=[sv(RC*np.cos(a),SUNY+RC*np.sin(a),0) for a in np.linspace(0,2*np.pi,NA,endpoint=False)]; ring2=[sv(RR_*np.cos(a),SUNY+RR_*np.sin(a),1) for a in np.linspace(0,2*np.pi,NA,endpoint=False)]
for i in range(NA):
  j=(i+1)%NA; SF+= [[c0,ring1[j],ring1[i]],[ring1[i],ring1[j],ring2[j]],[ring1[i],ring2[j],ring2[i]]]
for k in range(12):
  a=np.pi/2+k*2*np.pi/12; L_=SUNR if k%2==0 else SUNR*.82; w=.2 if k%2==0 else .15
  b1=sv(RR_*.92*np.cos(a-w),SUNY+RR_*.92*np.sin(a-w),1,.0038); b2=sv(RR_*.92*np.cos(a+w),SUNY+RR_*.92*np.sin(a+w),1,.0038); tp=sv(L_*np.cos(a),SUNY+L_*np.sin(a),2,.0038); SF.append([b1,tp,b2])
SV=np.array(SV); SF=np.array(SF)
_nf=np.cross(SV[SF[:,1]]-SV[SF[:,0]],SV[SF[:,2]]-SV[SF[:,0]]); SF[(_nf[:,2]>0)]=SF[(_nf[:,2]>0)][:,::-1]   # (que miren hacia atrás)
BRILLO={'bola':[*BC.round(4).tolist(),round(float(RBO),4)],'sol':{'p':SV.round(4).ravel().tolist(),'c':SC_,'f':SF.ravel().tolist()}}
# los hilitos que unen cada estrellita con el sol: rayitas de hilo amarillo (del lado derecho; el juego pone el espejo)
HIL=[]
for x_,y_,r_ in ESTR:
  A=np.array([x_,y_]); B=np.array([0,SUNY]); d=B-A; Ld=np.linalg.norm(d); d/=Ld; t=r_*.8
  while t<Ld-SUNR*1.05-.008:
    t1=min(t+.016,Ld-SUNR*1.05); HIL.append([atras_en_tela(*(A+d*s),.0025).round(4).tolist() for s in (t,(t+t1)/2,t1)]); t=t1+.01
print('hilitos',len(HIL))
# ---------- la colita (de cola_michi.py): un tubito por su curva, verde con la puntita verde clarito, sin espejo ----------
CO=json.load(open('out/cola.json')); CP=np.array(CO['p']); CR=CO['r']; TIP=CO['tip']
def curva(P,n=60):
  P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
  for i in range(1,len(P)-2):
    a,b,c_,d=P[i-1],P[i],P[i+1],P[i+2]
    for t in np.linspace(0,1,n//(len(P)-3),endpoint=False):
      t2,t3=t*t,t*t*t; out.append(.5*((2*b)+(-a+c_)*t+(2*a-5*b+4*c_-d)*t2+(-a+3*b-3*c_+d)*t3))
  out.append(P[-2]); return np.array(out)
Cc=curva(CP,80); tl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Cc,axis=0),axis=1))]; tl/=tl[-1]
TG_=np.gradient(Cc,axis=0); TG_/=np.linalg.norm(TG_,axis=1,keepdims=True)
NRA=10; up=np.array([0,1.,0]); TVt=[];TNt=[];TRo=[]
n0=np.cross(TG_[0],up); n0/=np.linalg.norm(n0); fr=n0
for i,(c_,t_) in enumerate(zip(Cc,TG_)):
  fr=fr-t_*(fr@t_); fr/=np.linalg.norm(fr); b_=np.cross(t_,fr); s=tl[i]
  r_=CR*(1+.22*np.sin(np.clip((s-.72)/.28,0,1)*np.pi*.85))   # (la puntita un poquito esponjada)
  for k in range(NRA):
    a=2*np.pi*k/NRA; nn=np.cos(a)*fr+np.sin(a)*b_; TVt.append(c_+nn*r_); TNt.append(nn); TRo.append(1 if s>TIP else 0)
TF_=[]
for i in range(len(Cc)-1):
  for k in range(NRA):
    a,b,c_,d=i*NRA+k,i*NRA+(k+1)%NRA,(i+1)*NRA+k,(i+1)*NRA+(k+1)%NRA; TF_+= [[a,c_,b],[b,c_,d]]
# la punta: una tapita redonda
e0=len(TVt); last=(len(Cc)-1)*NRA; tipc=Cc[-1]; tt=TG_[-1]; rl=np.linalg.norm(TVt[last]-tipc)
for j,ph in enumerate([.45,.8]):
  for k in range(NRA): q=TVt[last+k]-tipc; TVt.append(tipc+q*np.cos(ph)+tt*rl*np.sin(ph)); nn=(q/rl)*np.cos(ph)+tt*np.sin(ph); TNt.append(nn); TRo.append(1)
TVt.append(tipc+tt*rl); TNt.append(tt); TRo.append(1)
for k in range(NRA):
  k2=(k+1)%NRA; TF_+= [[last+k,e0+k,last+k2],[last+k2,e0+k,e0+k2],[e0+k,e0+NRA+k,e0+k2],[e0+k2,e0+NRA+k,e0+NRA+k2],[e0+NRA+k,e0+2*NRA,e0+NRA+k2]]
TVt=np.array(TVt); TNt=np.array(TNt); TF_=np.array(TF_)
_nf=np.cross(TVt[TF_[:,1]]-TVt[TF_[:,0]],TVt[TF_[:,2]]-TVt[TF_[:,0]]); _cen=TVt[TF_].mean(1)
if (np.einsum('ij,ij->i',_nf,TNt[TF_].mean(1))<0).mean()>.5: TF_=TF_[:,::-1]
NP0=len(P); P=np.vstack([P,TVt]); N=np.vstack([N,TNt]); RB=np.concatenate([RB,np.array(TRo,np.uint8)]); NF=np.vstack([NF,TF_+NP0])
json.dump({'c':[round(float(v),4) for v in Cc[0]],'pts':Cc[::8].round(4).tolist(),'r':round(float(CR),4)},open('out/cola_huesos.json','w'))   # (para los huesitos de la colita)
_QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/_QS*32767)*_QS/32767   # (se revisa ya empacado: al redondear, un triangulito muy chiquito puede quedar sin área)
_ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
_ok=(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2]); print('triangulitos sin área quitados',int((~_ok).sum()))
NF=NF[_ok]
print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR),'alto',round(float(max(P[:,1].max(),BC[1]+RBO)),3))
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
json.dump({'collar':COLLAR,'placa':PLACA,'aro':ARO,'brillo':BRILLO,'hilitos':HIL,'bigotitos':BIG,'alto':round(float(max(P[:,1].max(),BC[1]+RBO)),4),'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf))
# para ver las 6 vistas (ver_malla.py out/vista.npz): con las bolitas (color 5) y el sol (colores 6, 7, 8) pegados
bs=trimesh.creation.icosphere(2,RBO); VV=[P];FF=[NF];RR=[RB]; o=len(P)
for sx in (1,-1):
  VV.append(bs.vertices+BC*[sx,1,1]); FF.append(bs.faces+o); RR.append(np.full(len(bs.vertices),5,np.uint8)); o+=len(bs.vertices)
VV.append(SV); FF.append(SF+o); RR.append(np.array(SC_,np.uint8)+6)
np.savez('out/vista.npz',P=np.vstack(VV),F=np.vstack(FF),R=np.concatenate(RR))
