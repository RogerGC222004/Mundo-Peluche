# Pájaro de las bandadas (#43, 18 dic 2026): una piel suave para el cuerpo (cabeza, cuerpo, pancita, pico, colita y patitas recogidas) y otra para el ala abierta
# (la izquierda es la derecha en espejo), hechas con la hoja de 6 vistas y el mapa de partes de Roger. Se dibujan en copias (los 14 pájaros de un jalón), así que los
# ojitos saltones van dentro de la misma pieza. De frente y de atrás la IA lo dibujó paradito: el cuerpo sale por rebanadas de las vistas de lado (alto) y de arriba (ancho);
# el ala sale de la vista de arriba (su forma, con las plumitas de la punta) y de lado (a qué altura va).
# Colores (rol): 0 cuerpo, 1 pancita, 2 pico y patitas, 3 blanco del ojito, 4 negrito del ojito, 5 orillita del ojito, 6 ala
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_pajaro.py → out/pajaro.json
import numpy as np, json, os, base64, cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
import pyfqmr
os.makedirs('out',exist_ok=True)
LM=.95   # del pico a la puntita de la cola (metros)
Ls=np.load('seg/C_perfil_der.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int); Lb=np.load('seg/C_abajo.npy').astype(int)
CUE=[1,4,6,7,12,13,16]   # todo menos alas y patitas (los ojitos cuentan como cabeza)
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def rell(v,malo): i=np.arange(len(v)); ok=~malo&np.isfinite(v); return np.interp(i,i[ok],v[ok])
# ---------- por partes: cabeza, pico y cuerpo (con la colita), cada una por rebanadas: el ancho de arriba y el alto de lado ----------
Ht,Wt=Lt.shape; Mt=np.isin(Lt,CUE); r0,r1=np.where(Mt.any(1))[0][[0,-1]]; kt=LM/(r1-r0)   # metros por pixel
xct=[(np.where(Mt[r])[0].min()+np.where(Mt[r])[0].max())/2 for r in range(r0,r1) if Mt[r].any()]; X0=float(np.median(xct))
def zt(r): return -(r-r0)*kt   # el pico en z=0, la cola hacia -z
Hs,Ws=Ls.shape; Ms=np.isin(Ls,CUE); c0,c1=np.where(Ms.any(0))[0][[0,-1]]; ks=LM/(c1-c0)
G=np.where((Ms|np.isin(Ls,[10])).any(1))[0].max()   # el piso de la foto (lo más bajo, con las patitas)
def zs(c): return -(c1-c)*ks   # de lado: el pico a la derecha
h=.004; zz=np.arange(-LM-.01,.012,h)
def rebanadas(labT,labS,tapa=False):
  wt=np.zeros(Ht)
  for r in range(Ht):
    q=np.where(np.isin(Lt[r],labT))[0]
    if len(q): wt[r]=(q.max()-q.min()+1)*kt
  top=np.full(Ws,np.nan); bot=np.full(Ws,np.nan); tap=np.zeros(Ws,bool); M=np.isin(Ls,labS)
  for c in range(Ws):
    q=np.where(M[:,c])[0]
    if not len(q): continue
    top[c]=q.min(); bot[c]=q.max()
    if tapa and q.min()>0 and Ls[q.min()-1,c]==8: tap[c]=True   # el ala tapa el lomo: ahí se toma la curva de alrededor
    if tapa and q.min()>0 and Ls[q.min()-1,c] in (1,4): top[c]-=.05/ks   # debajo de la cabeza el cuerpo sube un poquito (se juntan sin rayita)
  ok=np.isfinite(top); has=ok.copy(); t2=top.copy(); t2[tap]=np.nan; i=np.arange(Ws); good=np.isfinite(t2)
  t2=np.interp(i,i[good],t2[good]); b2=np.interp(i,i[ok],bot[ok])
  W=np.interp(-zz,(np.arange(Ht)-r0)*kt,wt); zc=((c1-i)*ks)[::-1]
  yT=np.interp(-zz,zc,((G-t2)*ks)[::-1]); yB=np.interp(-zz,zc,((G-b2)*ks)[::-1]); H_=np.interp(-zz,zc,has[::-1].astype(float))>.5
  if tapa:   # lo que la cabeza tapa desde arriba (el pecho debajo de ella): el ancho de la orilla que sí se ve
    vis=W>.01; idx=np.where(vis)[0]
    for k in np.where(H_&~vis)[0]: W[k]=W[idx[np.argmin(np.abs(idx-k))]]
  W=ndi.gaussian_filter1d(W,1.5); yT=ndi.gaussian_filter1d(yT,1.5); yB=ndi.gaussian_filter1d(yB,1.5); W[~H_]=0
  return W,yT,yB
PARTES=[None, rebanadas([13],[13]), rebanadas([7,6,12,16],[7,6,12,16],True)]
# la cabeza: una bola (de lado su tamaño y dónde va; de arriba qué tan ancha)
_hy,_hx=np.where(np.isin(Ls,[1,4])); _tw=max((np.ptp(np.where(np.isin(Lt[r],[1,4]))[0])+1) for r in range(Ht) if np.isin(Lt[r],[1,4]).any())*kt
CAB=np.array([0.,(G-(_hy.min()+_hy.max())/2)*ks,-(c1-(_hx.min()+_hx.max())/2)*ks]); RCAB=np.array([_tw/2,(np.ptp(_hy)+1)/2*ks,(np.ptp(_hx)+1)/2*ks])
print('cabeza',CAB.round(3),RCAB.round(3))
_W=np.zeros(len(zz)); _T=np.zeros(len(zz)); _B=np.zeros(len(zz))
for k,z in enumerate(zz):
  u=1-((z-CAB[2])/RCAB[2])**2
  if u>0: _W[k]=2*RCAB[0]*np.sqrt(u); _T[k]=CAB[1]+RCAB[1]*np.sqrt(u); _B[k]=CAB[1]-RCAB[1]*np.sqrt(u)
PARTES[0]=(_W,_T,_B)
Wmax=max(p[0].max() for p in PARTES); Ymax=max(p[1].max() for p in PARTES)
lo=np.array([-Wmax/2-.03,-.02,zz[0]]); hi=np.array([Wmax/2+.03,Ymax+.03,zz[-1]])
xs=np.arange(lo[0],hi[0]+h,h); ys=np.arange(lo[1],hi[1]+h,h); X,Y=np.meshgrid(xs,ys,indexing='ij')
def vol(W,yT,yB):
  OC=np.zeros((len(xs),len(ys),len(zz)),bool)
  for k in range(len(zz)):
    w=W[k]/2; a=(yT[k]-yB[k])/2
    if w<.002 or a<.002: continue
    OC[:,:,k]=(X/w)**2+((Y-(yT[k]+yB[k])/2)/a)**2<=1
  return ndi.gaussian_filter((ndi.distance_transform_edt(~OC)-ndi.distance_transform_edt(OC))*h,1.2)
DS=[vol(*p) for p in PARTES]
def _m(D,P): q=(P-[lo[0],lo[1],zz[0]])/h; return ndi.map_coordinates(D,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def sdf0(P): return smin(smin(_m(DS[0],P),_m(DS[1],P),.015),_m(DS[2],P),.05)
Wb_,yTb,yBb=PARTES[2]
def anchoZ(z): return np.interp(z,zz,np.maximum(PARTES[0][0],PARTES[2][0]))/2
print('ancho máx %.3f alto máx %.3f escalas %.5f %.5f'%(Wmax,Ymax,kt,ks))
# patitas recogidas: dos bolitas planas debajo de la pancita (de abajo: dónde; de lado: qué tan abajo)
Hb,Wb=Lb.shape; Mb=np.isin(Lb,CUE); b0,b1=np.where(Mb.any(1))[0][[0,-1]]; kb=LM/(b1-b0); XB=np.nanmedian([(np.where(Mb[r])[0].min()+np.where(Mb[r])[0].max())/2 for r in range(b0,b1) if Mb[r].any()])
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lb==10).astype(np.uint8)); PIES=[]
for j in range(1,k_):
  if st_[j,4]<150: continue
  px=(ce_[j][0]-XB)*kb; pz=-(ce_[j][1]-b0)*kb; ln=st_[j,3]*kb
  PIES.append((px,pz,ln))
yP=float(np.mean([np.interp(pz,zz,yBb) for _,pz,_ in PIES]))+.012   # pegaditas a la pancita
print('patitas',[(round(a,3),round(b,3),round(c,3)) for a,b,c in PIES],'alto',round(yP,3))
def ellsdf(P,c,r):
  q=(P-c)/r; k0=np.linalg.norm(q,axis=1); k1=np.linalg.norm(q/r,axis=1); return k0*(k0-1)/np.maximum(k1,1e-9)
def sdf(P):
  d=sdf0(P)
  for px,pz,ln in PIES: d=smin(d,ellsdf(P,np.array([px,yP,pz]),np.array([.03,.016,max(.04,ln/2)])),.015)
  return d
def grad(P,e=1e-3):
  g=np.zeros_like(P)
  for a in range(3): dp=np.zeros(3); dp[a]=e; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*e)
  return g
def nrm(P): g=grad(P); return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
# malla
lo2=lo-.04; hi2=hi+.04; h2=.004
gx,gy,gz=[np.arange(lo2[a],hi2[a]+h2,h2) for a in range(3)]
GP=np.stack(np.meshgrid(gx,gy,gz,indexing='ij'),-1).reshape(-1,3); VOL=np.concatenate([sdf(GP[i:i+400000]) for i in range(0,len(GP),400000)]).reshape(len(gx),len(gy),len(gz))
V,F,_,_=marching_cubes(VOL,0,spacing=(h2,h2,h2)); V+=lo2
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=9000,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)); F=F.astype(int)
# ---------- colores: de lado (pancita y pico) con orillas derechitas ----------
def campo(mask,k,z0fun):   # distancia con signo (metros) de una parte vista de lado, en el punto (z,y)
  m=ndi.gaussian_filter(mask.astype(float),2)>.5; d=(ndi.distance_transform_edt(m)-ndi.distance_transform_edt(~m))*k
  def f(P):
    c=c1+P[:,2]/ks; r=G-P[:,1]/ks; return ndi.map_coordinates(d,[r,c],order=1,mode='nearest')
  return f
fPanzaL=campo((Ls==6)|(Ls==10),ks,None)   # (las patitas de lado tapan la pancita)
fPanzaL0=None; fPicoL=campo(Ls==13,ks,None)
def fPanza(P): return np.minimum(fPanzaL(P),(anchoZ(P[:,2])*.78-np.abs(P[:,0]))*1.)
def fPico(P): return fPicoL(P)
def fPies(P): return np.max([ .012-np.linalg.norm((P-[px,yP,pz])/[.04,.03,max(.05,ln/2+.012)],axis=1)*.012 for px,pz,ln in PIES],0)*4
fPanza.rol=1; fPico.rol=2; fPies.rol=2
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from afinar import afinar,juntar_orillas
g={'np':np}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cortes.py')).read(),g); split=g['split']
CAMPOS=[fPanza,fPico,fPies]
V,F=afinar(V,F,CAMPOS,proj,1); VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL)
role=np.zeros(len(F),int)
for f in CAMPOS: role[VAL[f.__name__][F].mean(1)>0]=f.rol
V,F,role=juntar_orillas(V,F,role,tol=.003,lmax=.03)
# islitas de color (unos cuantos triángulos sueltos): se quedan del color de alrededor
import scipy.sparse as sp_
def sin_islitas(F,role,mn=14):
  nF=len(F); e={}
  for fi,t in enumerate(F):
    for a_,b_ in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): e.setdefault((min(a_,b_),max(a_,b_)),[]).append(fi)
  A=[];B=[]
  for fs in e.values():
    if len(fs)==2: A.append(fs[0]); B.append(fs[1])
  A=np.array(A); B=np.array(B); same=role[A]==role[B]
  M=sp_.coo_matrix((np.ones(same.sum()),(A[same],B[same])),shape=(nF,nF)); n_,lab=sp_.csgraph.connected_components(M,directed=False); cnt=np.bincount(lab)
  for comp in np.where(cnt<mn)[0]:
    fs=np.where(lab==comp)[0]; nb=np.concatenate([B[np.isin(A,fs)],A[np.isin(B,fs)]]); nb=nb[~np.isin(nb,fs)]
    if len(nb): role[fs]=np.bincount(role[nb]).argmax()
  return role
import scipy.sparse.csgraph
role=sin_islitas(F,role)
def por_color(V,F,role,TRI):
  area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[];o=0
  for ro in np.unique(role):
    Fr=F[role==ro]; u_,inv=np.unique(Fr,return_inverse=True); Vr=V[u_]; Fr=inv.reshape(-1,3)
    T_=max(40,int(TRI*area[role==ro].sum()/area.sum()*(3 if ro==2 else 1)))   # (el pico y las patitas con más detalle: si no, el pico sale planito)
    S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
    Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)+o); Rs.append(np.full(len(Vr),ro)); o+=len(Vr)
  return np.concatenate(Ps),np.concatenate(Fs),np.concatenate(Rs)
P,NF,R=por_color(V,F,role,int(os.environ.get('TRI','950')))
P=proj(P,2); N=nrm(P)
# ---------- ojitos saltones (dentro de la pieza): de lado dónde y de qué tamaño; pegados a la cabeza ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Ls==4).astype(np.uint8)); j=1+int(np.argmax(st_[1:,4]))
ez=-(c1-ce_[j][0])*ks; ey=(G-ce_[j][1])*ks; er=np.sqrt(st_[j,4]/np.pi)*ks*1.25
x=0.
for _ in range(200):
  if sdf(np.array([[x,ey,ez]]))[0]>0: break
  x+=.002
Pe=proj(np.array([[x,ey,ez]]),6)[0]; ne=nrm(Pe[None])[0]; ne=ne+[0,0,.35]; ne/=np.linalg.norm(ne)
print('ojito',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
def esfera(c,r,ax,n=10,m=14):
  # una bolita achatada a lo largo de ax (r = [ancho, ancho, grueso])
  a=np.cross(ax,[0,1,0]); a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-6 else np.array([1.,0,0]); b=np.cross(ax,a)
  vs=[];fs=[]
  for i in range(n+1):
    th=np.pi*i/n
    for k in range(m): ph=2*np.pi*k/m; vs.append(c+a*np.sin(th)*np.cos(ph)*r[0]+b*np.sin(th)*np.sin(ph)*r[1]+ax*np.cos(th)*r[2])
  for i in range(n):
    for k in range(m):
      p0=i*m+k; p1=i*m+(k+1)%m; p2=p0+m; p3=p1+m; fs+=[[p0,p2,p1],[p1,p2,p3]]
  vs=np.array(vs); nn=(vs-c); nn=nn/np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9); return vs,np.array(fs),nn
OJ=[]
for sg in (1,-1):
  c=Pe*[sg,1,1]; ax=ne*[sg,1,1]
  for (cc2,rr,ro) in [(c+ax*er*.2,[er,er,er*.42],3),(c+ax*er*.5+np.array([0,-er*.22,er*.12]),[er*.55,er*.55,er*.16],4)]:   # (sin orillita: la cabeza no es blanca)
    v,f,nn=esfera(cc2,rr,ax,6,10); OJ.append((v,f,nn,ro))
for v,f,nn,ro in OJ:
  NF=np.vstack([NF,f+len(P)]); P=np.vstack([P,v]); N=np.vstack([N,nn]); R=np.concatenate([R,np.full(len(v),ro)])
print('cuerpo',len(P),'puntos',len(NF),'triángulos')
# ---------- el ala (sale de la vista de arriba: el ala de la izquierda de la foto, que es el lado +x) ----------
A=(Lt==8); k_,cc_,st_,ce_=cv2.connectedComponentsWithStats(A.astype(np.uint8)); js=[i for i in range(1,k_) if st_[i,4]>2000]; jl=min(js,key=lambda i:ce_[i][0]); A=cc_==jl
ys_,xs_=np.where(A); xa=-(xs_-X0)*kt; za=zt(ys_)
# a qué altura va: la banda amarilla de lado, en cada z
Ay=np.where(Ls==8)
ywc=float(np.median((G-Ay[0])*ks)); print('ala: de %.3f a %.3f (x), z %.3f..%.3f, alto %.3f'%(xa.min(),xa.max(),za.min(),za.max(),ywc))
xroot=float(anchoZ(np.median(za)))
HOMBRO=np.array([xroot*.8,ywc,float(np.median(za))])
# la placa: la silueta (con su raíz metida en el cuerpo) en una rejilla de 4 mm, gordita en el hombro y delgadita en las plumas
hw=.004; ax_=np.arange(xroot*.55,xa.max()+.02,hw); az_=np.arange(za.min()-.02,za.max()+.02,hw)
AX,AZ=np.meshgrid(ax_,az_,indexing='ij'); col=X0-AX/kt; row=r0-AZ/kt
S2=ndi.map_coordinates(A.astype(float),[row,col],order=1)>.5
S2|=(AX<xroot+.01)&ndi.binary_dilation(S2,iterations=2).any(0)[None,:]&(AX>xroot*.55)&ndi.map_coordinates(A.astype(float),[row,np.full_like(col,X0-(xroot+.02)/kt)],order=1).astype(bool)
d2=(ndi.distance_transform_edt(S2)-ndi.distance_transform_edt(~S2))*hw
span=(AX-xroot)/(xa.max()-xroot)
T=np.clip(d2*.55,0,1)*1; T=np.minimum(T,.022*(1-.6*np.clip(span,0,1)))+.0035
ayy=np.arange(-.05,.05+hw,hw)
VW=np.zeros((len(ax_),len(ayy),len(az_)))
for j,yv in enumerate(ayy): VW[:,j,:]=np.where(d2>0,np.abs(yv)-T,np.maximum(-d2,np.abs(yv)-T))
VW=ndi.gaussian_filter(VW,.8)
Vw,Fw,_,_=marching_cubes(VW,0,spacing=(hw,hw,hw)); Vw+=[ax_[0],ayy[0],az_[0]]
if np.einsum('ij,ij->i',np.cross(Vw[Fw[:,1]]-Vw[Fw[:,0]],Vw[Fw[:,2]]-Vw[Fw[:,0]]),Vw[Fw[:,0]]-Vw.mean(0)).sum()<0: Fw=Fw[:,::-1]
S=pyfqmr.Simplify(); S.setMesh(Vw,Fw); S.simplify_mesh(target_count=int(os.environ.get('TRIA','420')),aggressiveness=7,preserve_border=False,verbose=0); Vw,Fw,_=S.getMesh(); Vw=Vw.astype(float); Fw=Fw.astype(int)
# un poquito de curva (como el ala de verdad): la orilla de enfrente más alta y las puntas un poco abajo
zc=(za.min()+za.max())/2
Vw[:,1]+=ywc+np.clip((Vw[:,2]-zc)/(za.max()-za.min()),-.5,.5)*.03-np.clip((Vw[:,0]-xroot)/(xa.max()-xroot),0,1)**2*.03
import trimesh
tm=trimesh.Trimesh(Vw,Fw,process=False); Nw=tm.vertex_normals.copy()
Vw=Vw-HOMBRO   # el ala gira desde el hombro: su origen ahí
print('ala',len(Vw),'puntos',len(Fw),'triángulos','hombro',HOMBRO.round(3))
def empaca(P,N,R,F):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(np.clip(N,-1,1)*127).astype('i1').tobytes()+R.astype(np.uint8).tobytes()
  buf+=b'\0'*(len(buf)%2); buf+=F.astype('<u2').tobytes(); return {'n':len(P),'f':len(F),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
out={'cuerpo':empaca(P,N,R,NF),'ala':empaca(Vw,Nw,np.full(len(Vw),6),Fw),'hombro':HOMBRO.round(4).tolist(),'largo':round(float(xa.max()-HOMBRO[0]),3),
     'cola':[0,0]}
# dónde empieza la colita (para moverla): lo gris de lado
cz=(c1-np.where(Ls==12)[1])*ks; out['cola']=[round(-float(cz.min()),3),round(float((G-np.where(Ls==12)[0].mean())*ks),3)]
json.dump(out,open('out/pajaro.json','w')); np.savez('out/pajaro.npz',P=P,F=NF,R=R,Vw=Vw,Fw=Fw)
print('bytes',sum(len(v['b']) for v in [out['cuerpo'],out['ala']]),'cola',out['cola'])
