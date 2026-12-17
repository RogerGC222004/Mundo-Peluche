# Gaviota de la isla: 3 pieles ligeras (son muchas: 75 caminando y 75 volando), cada una de una sola pieza con su color por punto:
#  camina: cuerpo con las alas dobladas pegadas y patitas largas con patas palmeadas; vuela: cuerpo sin alas con las patitas recogidas;
#  ala: el ala abierta (sale de la hoja volando), aparte para que aletee. Ojitos saltones dentro de la misma pieza (se dibujan en copias).
# Colores (rol): 0 blanco, 1 gris, 2 negro, 3 pico amarillo, 4 naranja, 5 blanco del ojito, 6 negrito del ojito
# Uso (en la carpeta del ajuste, con mapa.jpg y ala2d.npz de ala_gaviota.py; aquí guardado como gaviota_ala2d.npz): python3 piel_gaviota.py huesos.json → out/gaviota.json
import numpy as np,json,sys,base64,os,cv2
from scipy.spatial.transform import Rotation as Rot
from scipy.ndimage import distance_transform_edt,map_coordinates
from skimage.measure import marching_cubes
import pyfqmr
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'huesos.json')); HB={p['n']:p for p in H}
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
_src=open(os.path.join(AQUI,'ajustar_huesos_gaviota.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_gaviota.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; cxf=_g['cx']
TRI=int(os.environ.get('TRI','1800'))   # con menos la cabeza sale picuda (se probó 900 a 6000)
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def cono(P,A,B,ra,rb):
  ab=B-A; t=np.clip(((P-A)@ab)/(ab@ab),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def elip(PZ,n,col,k=.05,esc=(1,1,1),solo=None):
  p=HB[n]; c=np.array(p['c']); r=np.array(p['r'])*esc; Rm=Rot.from_euler('XYZ',p['e']).as_matrix()
  if solo!='b': PZ.append((n,col,lambda P,c=c,r=r,Rm=Rm:ell((P-c)@Rm,r),k))
  if p['t']=='p': Rm2=Rot.from_euler('XYZ',np.array(p['e'])*[1,-1,-1]).as_matrix(); PZ.append((n+'_b',col,lambda P,c=c*[-1,1,1],r=r,Rm=Rm2:ell((P-c)@Rm,r),k))
def piezas(vuela):
  PZ=[]
  for n in ['cabeza','pecho','panza']: elip(PZ,n,0)
  elip(PZ,'pico',3,.02,(1,.9,1))
  # colita planita con 3 plumitas en la orilla de atrás
  elip(PZ,'cola',1,.03,(1,.8,1)); c=np.array(HB['cola']['c']); r=np.array(HB['cola']['r'])
  for dx in (-.065,0,.065): PZ.append(('plumita',1,lambda P,o=c+[dx,0,-r[2]*.8]:ell(P-o,np.array([.05,.03,.06])),.02))
  if not vuela:
    elip(PZ,'ala',1,.012); elip(PZ,'punta',2,.012)
    pi=HB['pierna']; pe=HB['pie']; lx=pi['c'][0]; lz=pi['c'][2]
    for sg in (1,-1):
      x=lx*sg; PZ.append(('pierna',4,lambda P,x=x:cono(P,np.array([x,.03,lz]),np.array([x,.3,lz]),.022,.026),.02))
      A=np.array([x,.016,lz+.005]); PZ.append(('pie',4,lambda P,A=A:ell(P-A-[0,0,.02],np.array([.05,.016,.05])),.02))
      for a in (-.6,0,.6):
        d=np.array([np.sin(a)*sg,0,np.cos(a)]); B=A+[0,0,.015]+d*.085
        PZ.append(('dedo',4,lambda P,A=A+[0,0,.015],B=B:cono((P-A)*[1,1.8,1]+A,A,B,.024,.02)/1.8,.012))
  else:   # volando: las patitas recogidas pegaditas a la pancita
    pz=HB['panza']; y=pz['c'][1]-pz['r'][1]*.85
    for sg in (1,-1): PZ.append(('pie',4,lambda P,x=.08*sg:ell(P-np.array([x,y,.0]),np.array([.045,.025,.06])),.02))
  return PZ
def malla(sdf,lo,hi,h):
  xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
  G=np.stack(np.meshgrid(xs_,ys_,zs_,indexing='ij'),-1).reshape(-1,3); vol=np.concatenate([sdf(G[i:i+300000]) for i in range(0,len(G),300000)]).reshape(len(xs_),len(ys_),len(zs_))
  V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
  if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
  return V,F
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas; from orillas import alisar
def pintar_y_juntar(V,F,sdf,campos,proj,tri,espejo=True):
  # corta por las orillas de color (mitad derecha si hay espejo), simplifica cada color aparte sin mover su orilla y (si hay espejo) arma la otra mitad
  g={'np':np,'sdf':sdf}; exec(open(os.path.join(AQUI,'cortes.py')).read(),g); split=g['split']; mitad=g['mitad']
  if espejo: V,F=mitad(V,F)
  V,F=afinar(V,F,campos,proj,int(os.environ.get('AFINA','1'))); VAL={}
  for f in campos: V,F=split(V,F,f,VAL)
  role=np.zeros(len(F),int)
  for i,f in enumerate(campos): role[VAL[f.__name__][F].mean(1)>0]=f.rol
  V,F,role=juntar_orillas(V,F,role,tol=.004,lmax=.05)
  area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
  for ro in np.unique(role):
    Fr=F[role==ro]; u,inv=np.unique(Fr,return_inverse=True); Vr=V[u]; Fr=inv.reshape(-1,3)
    T_=max(24,int(tri*(.5 if espejo else 1)*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))
    S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
    Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro)); print('  color',ro,'meta',T_,'quedó',len(Fr))
  _pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
  P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); R=np.concatenate(Rs).astype(np.uint8)
  if espejo:
    P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
    mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); R=np.concatenate([R,R[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
  return P,NF,R
def herramientas(sdf):
  def grad(P,eps=1e-3):
    g=np.zeros_like(P)
    for a in range(3):
      dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
    return g
  def nrm(P): g=grad(P); return g/np.linalg.norm(g,axis=1,keepdims=True)
  def proj(V,n=3):
    for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
    return V
  return nrm,proj
def ojito(P,n,r):   # un ojito saltón (blanco con su negrito) mirando hacia n, pegado en P
  n=n/np.linalg.norm(n); a=np.cross(n,[0,1,0]); a=a/np.linalg.norm(a); b=np.cross(a,n); Vs=[];Fs=[];Rs=[];Ns=[]
  for (rr,dz,hz,rol) in [(r,r*.05,r*.42,5),(r*.58,r*.38,r*.2,6)]:
    nu,nv=8,3; V=[];F=[]
    for i in range(nv+1):
      th=i/nv*np.pi/2
      for j in range(nu): ph=j/nu*2*np.pi; V.append(P+n*(dz+hz*np.cos(th))+(a*np.cos(ph)+b*np.sin(ph))*rr*np.sin(th))
    for i in range(nv):
      for j in range(nu):
        p0=i*nu+j; p1=i*nu+(j+1)%nu; p2=p0+nu; p3=p1+nu
        if i==0: F.append([p0,p3,p2])
        else: F+= [[p0,p1,p3],[p0,p3,p2]]
    V=np.array(V); Nn=V-(P+n*dz-n*hz*.0); Nn=Nn/np.maximum(np.linalg.norm(Nn,axis=1,keepdims=True),1e-9)
    Rr=np.full(len(V),rol)
    if rol==5: Rr[-nu:]=1   # la orillita del ojito gris (si no, el blanco del ojito se pierde en la cabeza blanca)
    Vs.append(V); Fs.append(np.array(F)); Rs.append(Rr); Ns.append(Nn)
  return Vs,Fs,Rs,Ns
def empaca(P,F,R,N):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+R.astype(np.uint8).tobytes(); buf+=b'\0'*(len(buf)%2); buf+=F.astype('<u2').tobytes()
  return {'n':len(P),'f':len(F),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
OUT={}
# ojitos: de la mancha negra del mapa de frente (1.25 veces: en la foto el ojito saltón trae su orilla blanca)
Lf=np.load('seg/C_frente.npy').astype(int); hF=Lf.shape[0]; sF=SC['frente']; cF=cxf(Lf)
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8),8); j=max([j for j in range(1,k_) if cen_[j][0]>cF],key=lambda j:st_[j,4]); yy,xx=np.where(cc_==j)
EX=((xx-cF)*sF).mean(); EY=(hF-yy.mean())*sF; ER=np.sqrt(len(xx)/np.pi)*sF*1.45   # ojitos saltones grandes (en la foto traen su orilla blanca)
for nombre,vuela in [('camina',False),('vuela',True)]:
  PZ=piezas(vuela); COL=np.array([z[1] for z in PZ])
  def todas(P,PZ=PZ): return np.stack([z[2](P) for z in PZ],1)
  def sdf(P,PZ=PZ):
    D=todas(P); d=D[:,0]
    for i in range(1,len(PZ)): d=smin(d,D[:,i],PZ[i][3])
    return np.maximum(d,-P[:,1])
  nrm,proj=herramientas(sdf)
  V,F=malla(sdf,np.array([-.4,-.01,-.55]),np.array([.4,.95,.55]),.006)
  S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=int(os.environ.get('MID','4500')),aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)   # pocos puntos en la línea del centro (ahí se pega el espejo y esa orilla no se simplifica)
  campos=[]
  for rol in sorted(set(COL)-{0}):
    ids=[i for i in range(len(PZ)) if COL[i]==rol]
    def f(P,ids=ids): D=todas(P); m=np.zeros(len(PZ),bool); m[ids]=True; return D[:,~m].min(1)-D[:,m].min(1)
    f.__name__=f'color{rol}'; f.rol=rol; campos.append(f)
  P,NF,R=pintar_y_juntar(V,F,sdf,campos,proj,TRI)
  N=nrm(P)
  # ojitos: se pegan en la cabeza donde caen viendo desde el frente, mirando hacia afuera de la piel
  Pe=np.array([[EX,EY,1.]]);
  for _ in range(300):
    d=sdf(Pe)[0]
    if d<1e-4: break
    Pe[0,2]-=max(d,1e-4)
  ne=nrm(Pe)[0]; ne=ne+np.array([0,0,1.])*.9; ne=ne/np.linalg.norm(ne)   # los ojitos miran más hacia el frente (como en la foto), no tanto a los lados
  for sg in (1,-1):
    Vs,Fs,Rs,Ns=ojito(Pe[0]*[sg,1,1]+ne*[sg,1,1]*ER*.08,ne*[sg,1,1],ER)
    for v,f_,r_,n_ in zip(Vs,Fs,Rs,Ns):
      NF=np.vstack([NF,f_+len(P)]); P=np.vstack([P,v]); R=np.concatenate([R,r_]).astype(np.uint8); N=np.vstack([N,n_])
  print(nombre,'puntos',len(P),'triángulos',len(NF),'por color',np.bincount(R[NF[:,0]],minlength=7))
  OUT[nombre]=empaca(P,NF,R,N); np.savez(f'out/{nombre}.npz',P=P,F=NF,R=R)
# el ala abierta: la silueta de la hoja volando, planita y más gordita junto al hombro; puntita negra con orilla derecha
A2=np.load('ala2d.npz'); W=np.pad(A2['wing'],60); kk=float(A2['k']); hh,ww=W.shape   # con margen: fuera del dibujo la distancia sigue creciendo
sdw=distance_transform_edt(~W)-distance_transform_edt(W)   # en pixeles, negativo adentro
ys,xs=np.where(W); x0=xs.min(); L=xs.max()-x0; zc=(ys.min()+ys.max())/2
def d2(x,z):   # distancia (unidades) a la silueta, con el hombro metido 3 cm en el cuerpo
  u=x/kk+x0; v=zc-z/kk; d=map_coordinates(sdw,[v,np.maximum(u,x0+2)],order=1,mode='nearest')*kk
  return np.where(x<0,np.maximum(d,-x-.03),d)
def sdf_ala(P):
  x,y,z=P[:,0],P[:,1],P[:,2]; t=.04-.018*np.clip(x/(L*kk),0,1); rr=.014   # rellenita como de fieltro, más delgadita en la punta
  a=d2(x,z)+rr; b=np.abs(y)-t+rr
  return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)+np.minimum(np.maximum(a,b),0)-rr
nrm,proj=herramientas(sdf_ala)
V,F=malla(sdf_ala,np.array([-.05,-.05,-(hh-zc)*kk]),np.array([L*kk+.05,.05,zc*kk]),.005)
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=int(os.environ.get('TRIALA','300')),aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)
# la orilla de la puntita negra es una línea derecha (un poco chueca, como en la foto): se corta exacto sin agregar casi nada
X0=(x0-0.)*kk; ZC=zc*kk; HZ=(ys.max()-ys.min())*kk
def colorNegro(P): u=P[:,0]/(L*kk); v=(ZC-(zc-ys.min())*kk-P[:,2])/HZ; return u-(.72-.1*np.clip(-v,0,1))
g_={'np':np}; exec(open(os.path.join(AQUI,'cortes.py')).read(),g_); VAL={}; P,NF=g_['split'](V,F,colorNegro,VAL)
R=np.where(VAL['colorNegro'][NF].mean(1)>0,2,1); Rv=np.ones(len(P),np.uint8)
# cada punto toma el color de sus triángulos: los de la orilla se duplican para que la orilla quede limpia
NP=[];NR=[];FF=NF.copy(); usado={}
for t in range(len(NF)):
  for k in range(3):
    key=(NF[t,k],R[t])
    if key not in usado: usado[key]=len(NP); NP.append(P[NF[t,k]]); NR.append(R[t])
    FF[t,k]=usado[key]
P=np.array(NP); NF=FF; R=np.array(NR,np.uint8)
N=nrm(P); print('ala puntos',len(P),'triángulos',len(NF))
OUT['ala']=empaca(P,NF,R,N); np.savez('out/ala.npz',P=P,F=NF,R=R)
OUT['hombro']=[round(float(HB['pecho']['r'][0])*.92,3),round(float(HB['ala']['c'][1])+.03,3),round(float(HB['ala']['c'][2])+.02,3)]
json.dump(OUT,open('out/gaviota.json','w')); print('listo; hombro',OUT['hombro'])
