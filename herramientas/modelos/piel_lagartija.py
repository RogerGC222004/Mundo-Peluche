# Una sola piel suave para la lagartija del desierto (#18), hecha con la hoja de 6 vistas y el mapa de partes de Roger (17 dic 2026).
# La lagartija es larga y bajita, así que no se arma con bolitas: el cuerpo, la cabeza y la cola salen por rebanadas (de lado sale el alto
# y desde arriba el ancho de cada rebanada) y las patitas con sus 4 deditos salen de lo que coincide en las vistas de arriba, de lado y de frente,
# con las orillas redondeadas como tela rellena. Colores: verde, pancita verde clarito (con la orilla derechita, sin la curva que parecía sonrisa),
# manchitas verde oscuro dibujadas a propósito (dónde y de qué tamaño sale del mapa) y dos naricitas. Costura al centro de la cabeza, el lomo y la cola.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_lagartija.py 5000 24000 → out/piel.json y out/huesos.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes,find_contours
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 5000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 24000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LT=1.28; ZN=.42   # largo de la nariz a la puntita de la cola y dónde queda la nariz (como la lagartija de antes)
Ls=np.load('seg/C_perfil_der.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int); Lf=np.load('seg/C_frente.npy').astype(int)
TRONCO=[1,4,5,6,7,12,16]; PATAS=[8,9,10]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def rellenar(v,malo):   # donde no se ve bien (una patita tapa la orilla), se une derechito con lo de los lados
  i=np.arange(len(v)); ok=~malo&np.isfinite(v); return np.interp(i,i[ok],v[ok])
# ---------- de lado: alto de cada rebanada ----------
Hs,Ws=Ls.shape; ss=LT/(Ws-1)
cz=ZN-(Ws-1-np.arange(Ws))*ss   # la cabeza va a la derecha
yt=np.full(Ws,np.nan); yb=np.full(Ws,np.nan); yo=np.full(Ws,np.nan); malo=np.zeros(Ws,bool)
for c in range(Ws):
  col=Ls[:,c]; t=np.where(np.isin(col,TRONCO))[0]
  if not len(t): malo[c]=True; continue
  yt[c]=(Hs-1-t.min())*ss; yb[c]=(Hs-1-t.max())*ss
  if np.isin(col[t.min():min(Hs,t.max()+4)],PATAS).any() or np.isin(col[t.max()+1:],PATAS).any(): malo[c]=True   # la patita tapa la pancita
  o=np.where(col==6)[0]
  if len(o): yo[c]=(Hs-1-o.min())*ss
yt=suave(rellenar(yt,np.isnan(yt)),4); yb=suave(rellenar(yb,malo),4)
_tieneo=np.isfinite(yo); _zo=cz[_tieneo]; ZO0,ZO1=_zo.min(),_zo.max()   # dónde empieza y acaba la pancita (de la barbilla al inicio de la cola)
_mo=np.zeros(Ws,bool); _mo[_tieneo]=False
for c in range(Ws):
  if not _tieneo[c] and ZO0<cz[c]<ZO1: _mo[c]=True
  elif _tieneo[c] and np.isin(Ls[:,c],PATAS).any(): _mo[c]=True   # junto a las patitas la orilla de la pancita no se ve bien
yo=suave(rellenar(np.where(_tieneo,yo,np.nan),_mo|~_tieneo),6)
# ---------- desde arriba: ancho de cada rebanada ----------
Ht,Wt=Lt.shape; st=LT/(Ht-1)
TA=[1,7,12,16]; _cx=[]
for r in range(Ht):
  q=np.where(np.isin(Lt[r],TA))[0]
  if len(q): _cx.append((q.min()+q.max())/2)
cxt=float(np.median(_cx))
wt=np.full(Ht,np.nan); mt=np.zeros(Ht,bool)
for r in range(Ht):
  row=Lt[r]; q=np.where(np.isin(row,TA))[0]
  if not len(q): mt[r]=True; continue
  wt[r]=max(q.max()-cxt,cxt-q.min())*st
  a,b=q.min(),q.max()
  if np.isin(row[max(0,a-4):a],PATAS+[4]).any() or np.isin(row[b+1:b+5],PATAS+[4]).any(): mt[r]=True   # una patita o un ojito tapa la orilla
wt=suave(rellenar(wt,mt),4)
zr=ZN-np.arange(Ht)*st
# ---------- de frente ----------
Hf,Wf=Lf.shape; fy=(Hs-1)*ss/(Hf-1); fx=(Wt-1)*st/(Wf-1)
_q=np.where((Lf==1).any(0))[0]; cxf=(_q.min()+_q.max())/2
print('escalas: lado',round(ss,5),'arriba',round(st,5),'frente',round(fx,5),round(fy,5))
# ---------- volumen ----------
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
h=.004; lo=np.array([-.4,-.012,ZN-LT-.03]); hi=np.array([.4,(Hs-1)*ss+.03,ZN+.03])
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def deZ(z,arr,zarr): o=np.argsort(zarr); return np.interp(z,zarr[o],arr[o],left=0,right=0)
YT=deZ(zs_,yt,cz); YB=deZ(zs_,yb,cz); WW=deZ(zs_,wt,zr)
YT[(zs_<cz.min())|(zs_>cz.max())]=0; YB[(zs_<cz.min())|(zs_>cz.max())]=0
YC=(YT+YB)/2; RY=np.maximum((YT-YB)/2,1e-4); RX=np.maximum(WW,1e-4); vivo=(YT-YB>.004)&(WW>.003)
PE=2.3
u=(np.abs(X)/RX[None,None,:])**PE+(np.abs(Y-YC[None,None,:])/RY[None,None,:])**PE
tronco=(u<=1)&vivo[None,None,:]
# patitas: salen de lo que se ve desde arriba (patita y piecito con sus 4 deditos), infladitas como tela rellena: cada punto es tan gordito
# como lejos está de la orilla (redondito como tubito). La patita baja del hombro (a media rebanada) hasta el piecito, que va apoyado en el piso.
# (de frente la IA la dibujó un poquito desde arriba y de lado las patitas se enciman, así que la altura no sale de esas vistas)
def muestra(L,ri,ci):
  ri=np.round(ri).astype(int); ci=np.round(ci).astype(int); ok=(ri>=0)&(ri<L.shape[0])&(ci>=0)&(ci<L.shape[1]); out=np.zeros(ri.shape,int); out[ok]=L[ri[ok],ci[ok]]; return out
xx2,zz2=np.meshgrid(xs_,zs_,indexing='ij'); T_=muestra(Lt,(ZN-zz2)/st,cxt+np.abs(xx2)/st)
etq=np.where(np.isin(T_,PATAS),T_,0)   # de qué es cada pedacito visto desde arriba (8 patita de adelante, 9 de atrás, 10 piecito)
dentro_t=(np.abs(xx2)/np.maximum(WW[None,:],1e-4))<.98
huella=np.isin(T_,PATAS)&~dentro_t   # lo que sale del cuerpo
huella=ndi.binary_opening(huella,iterations=1)
d2=ndi.distance_transform_edt(huella)*h; Rl=ndi.maximum_filter(d2,size=int(.05/h)); grosor=np.sqrt(np.maximum(d2*(2*Rl-d2),0))
cc2,k2=ndi.label(huella)
YCm=np.zeros_like(d2); GR=grosor.copy()
for i in range(1,k2+1):
  m=cc2==i
  if m.sum()<30: huella[m]=False; continue
  pie=m&(etq==10)
  if not pie.any(): continue
  zc_=zz2[m].mean(); xb=float(deZ(zc_,wt,zr)); xf=np.percentile(np.abs(xx2[pie]),10)
  ysh=float(deZ(zc_,(yt+yb)/2,cz))-.01
  t=np.clip((np.abs(xx2)-xb)/max(xf-xb,.02),0,1); t=np.clip((t-.3)/.7,0,1); sm=t*t*(3-2*t)   # como la foto: el bracito sale casi derechito hacia afuera y del codo baja al piecito
  pg=np.where(pie,grosor*.6,grosor*np.maximum(.036/np.maximum(Rl,1e-4),1)); GR[m]=pg[m]   # las patitas gorditas de arriba a abajo (desde arriba se ven delgaditas, de frente gorditas)
  yf=pg   # el piecito apoyado en el piso
  YCm[m]=np.where(pie,yf,ysh*(1-sm)+.03*sm)[m]
  print('patita',i,'z %.2f'%zc_,'del cuerpo %.3f al pie %.3f'%(xb,xf),'hombro y %.3f'%ysh,'gordito máx %.3f'%grosor[m].max())
# las orillas entre la patita y el piecito: alto suavecito
w_=ndi.gaussian_filter(huella.astype(float),2); YCm=np.where(huella,ndi.gaussian_filter(YCm*huella,2)/np.maximum(w_,1e-6),0); GR=np.where(huella,GR,0)
pies=(huella&(etq==10))[:,None,:]&(np.abs(Y-YCm[:,None,:])<=GR[:,None,:])
def con_signo(M): return (ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h
# los bracitos y las piernitas (lo amarillo y lo morado): lo que coincide de arriba, de lado y de frente (así salen gorditos como en la foto),
# con las orillas bien redondeadas (se adelgaza y se vuelve a engordar con una bolita), y se juntan suavecito con su piecito
zz3,yy3=np.meshgrid(zs_,ys_,indexing='ij'); S_=muestra(Ls,(Hs-1)-yy3/ss,(Ws-1)-(ZN-zz3)/ss)
xx4,yy4=np.meshgrid(xs_,ys_,indexing='ij'); F_=muestra(Lf,(Hf-1)-yy4/fy,cxf+np.abs(xx4)/fx)
brazos=(np.isin(T_,[8,9])&~dentro_t)[:,None,:]&np.isin(S_,PATAS).T[None,:,:]&np.isin(F_,PATAS)[:,:,None]
brazos|=(np.isin(T_,[8,9])&~dentro_t)[:,None,:]&(np.abs(Y-YCm[:,None,:])<=GR[:,None,:])   # (y lo inflado, para que no queden huequitos)
RB_=.016; Db=con_signo(con_signo(brazos)< -RB_)-RB_
Dp=smin(Db,con_signo(pies),.02)
Dt=con_signo(tronco)
D=smin(Dt,Dp,.03); D=ndi.gaussian_filter(D,1.2); D=np.maximum(D,-Y)   # piso plano
D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
print('volumen',D.shape,'tronco',int(tronco.sum()),'patitas',int(brazos.sum()),'pies',int(pies.sum()),flush=True)
def _mc(G,P):
  q=(P-lo)/h; return ndi.map_coordinates(G,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def sdf(P): return _mc(D,P)
def esPata(P): return _mc(Dt,P)-_mc(Dp,P)   # positivo en las patitas
def grad(P,eps=1e-3):
  g=np.zeros_like(P)
  for a in range(3):
    dp=np.zeros(3); dp[a]=eps; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*eps)
  return g
def nrm(P): g=grad(P); return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
V,F,_,_=marching_cubes(D,0,spacing=(h,h,h)); V+=lo
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
print('cubitos',len(V),len(F),flush=True)
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
print('mediana',len(V),len(F),flush=True)
def rayo(P0,d):
  P=np.array(P0,float)[None]
  for _ in range(600):
    dd=sdf(P)[0]
    if dd<1e-4: break
    P=P+np.array(d)*max(dd,5e-4)
  return P[0]
# ---------- ojitos saltones: de lado, dónde y qué tan grandes; desde arriba, qué tan afuera ----------
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Ls==4).astype(np.uint8),8); j=1+int(np.argmax(st_[1:,4]))
ez=ZN-(Ws-1-cen_[j][0])*ss; ey=(Hs-1-cen_[j][1])*ss; er=np.sqrt(st_[j,4]/np.pi)*ss
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lt==4).astype(np.uint8),8); js=[i for i in range(1,k_) if cen_[i][0]>cxt and st_[i,4]>40]; j=max(js,key=lambda i:st_[i,4])
ex=(cen_[j][0]-cxt)*st
Pe=proj(rayo([.5,ey,ez],[-1,0,0])[None],6)[0]
ne=nrm(Pe[None])[0]*[.55,1,1]+[0,.15,.8]; ne/=np.linalg.norm(ne)   # como la foto: miran hacia adelante (de frente se ven las dos pupilas)
ex2,ey2,ez2=Pe; print('ojos: mapa',round(ex,3),round(ey,3),round(ez,3),'en la tela',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
ex,ey,zc=Pe[0],Pe[1],Pe[2]-.004
# ---------- colores ----------
# pancita: todo lo de abajo de la orilla clarita que se ve de lado (derechita a lo largo, así de frente no hace curva de sonrisa)
def fPanza(P):
  y0=deZ(P[:,2],yo,cz); f=np.maximum((y0-P[:,1])*8,(-nrm(P)[:,1]-.6)*.3)   # y todo lo que mira hacia el piso (desde abajo la pancita es ancha, como el mapa)
  f=np.where((P[:,2]>ZO0)&(P[:,2]<ZO1),f,-1.)
  return np.minimum(f,-esPata(P)*20)
# manchitas: círculos dibujados donde el mapa trae lo azul marino (desde arriba y de lado). Las que se repiten en las dos vistas se cuentan una vez
SPOTS=[]
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lt==16).astype(np.uint8),8)
for i in range(1,k_):
  if st_[i,4]<60 or cen_[i][0]<cxt-3: continue
  x=(cen_[i][0]-cxt)*st; z=ZN-cen_[i][1]*st; r=np.sqrt(st_[i,4]/np.pi)*st
  P0=rayo([max(x,0),.6,z],[0,-1,0]); SPOTS.append((P0,r,'arriba'))
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Ls==16).astype(np.uint8),8)
for i in range(1,k_):
  if st_[i,4]<40: continue
  z=ZN-(Ws-1-cen_[i][0])*ss; y=(Hs-1-cen_[i][1])*ss; r=np.sqrt(st_[i,4]/np.pi)*ss
  P0=rayo([.5,y,z],[-1,0,0])
  dmin=min([(np.linalg.norm(P0-q)/max(r,rq)) for q,rq,_ in SPOTS]+[9]); print('  manchita de lado z %.2f y %.2f r %.3f, la de arriba más cerca a %.1f radios'%(z,y,r,dmin))
  if dmin<1.7: continue   # es la misma que ya se ve desde arriba (si no, se juntan en una mancha grande)
  SPOTS.append((P0,r,'lado'))
print('manchitas',len(SPOTS),'(arriba',sum(s[2]=='arriba' for s in SPOTS),', de lado',sum(s[2]=='lado' for s in SPOTS),')')
SC_=np.array([s[0] for s in SPOTS]); SR_=np.array([s[1] for s in SPOTS])
def fMancha(P):
  Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); d=np.linalg.norm(Q[:,None,:]-SC_[None],axis=2); f=(SR_[None]-d).max(1)
  return np.minimum(np.minimum(f,-esPata(P)*20),-fPanza(P))
# naricitas: las dos manchitas rosas del mapa de frente (en la foto son dos puntitos oscuros)
k_,cc_,st_,cen_=cv2.connectedComponentsWithStats((Lf==5).astype(np.uint8),8); js=[i for i in range(1,k_) if cen_[i][0]>cxf]; j=max(js,key=lambda i:st_[i,4])
nx=(cen_[j][0]-cxf)*fx; ny=(Hf-1-cen_[j][1])*fy; NR_=max(np.sqrt(st_[j,4]/np.pi)*fx,.008); NC=rayo([nx,ny,ZN+.2],[0,0,-1])
print('naricita',NC.round(3),round(NR_,3))
def fNariz(P): Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); return NR_-np.linalg.norm(Q-NC,axis=1)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fPanza,fMancha,fNariz]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fPanza')]=1; role[TV('fMancha')]=2; role[TV('fNariz')]=3
NR=4
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u_,inv=np.unique(Fr,return_inverse=True); Vr=V[u_]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI/2*area[role==ro].sum()/area.sum()*(1 if ro in (0,1) else 2.5)))   # las manchitas y naricitas con más detalle (redonditas)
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
NF=NF[_ok]
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR))
# costura del centro: de la frente por el lomo hasta la puntita de la cola (no por el hocico ni la pancita)
ys2=np.arange(lo[1],hi[1],.003); zs2=np.arange(lo[2],hi[2],.003); YY,ZZ=np.meshgrid(ys2,zs2,indexing='ij'); P2=np.stack([np.zeros(YY.size),YY.ravel(),ZZ.ravel()],1)
sl=sdf(P2).reshape(YY.shape); cs=max(find_contours(sl,0),key=len); pts=np.stack([np.zeros(len(cs)),lo[1]+cs[:,0]*.003,lo[2]+cs[:,1]*.003],1)
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
keep=(nrm(pts)[:,1]>.35)&(pts[:,2]<ZN-.07)&(fPanza(pts)<-.01)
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
# huesitos para animarla más adelante: la columna (centro de cada rebanada, de la nariz a la cola) y dónde quedan hombro, codo y piecito de cada patita
_zz=np.linspace(ZN-.02,ZN-LT+.02,40); col=[[0,round(float(deZ(z,(yt+yb)/2,cz)),3),round(float(z),3)] for z in _zz]
pat={}
for nom,lb in (('adelante',8),('atras',9)):
  m=(etq==lb)&(xx2>0); xs,zs=xx2[m],zz2[m]; o=np.argsort(xs); a=o[:max(1,len(o)//5)]; b=o[-max(1,len(o)//5):]
  pie=(etq==10)&(xx2>0)&(np.abs(zz2-zs.mean())<.12)
  pat[nom]={'hombro':[round(float(xs[a].mean()),3),round(float(deZ(zs[a].mean(),(yt+yb)/2,cz)),3),round(float(zs[a].mean()),3)],
            'codo':[round(float(xs[b].mean()),3),.05,round(float(zs[b].mean()),3)],
            'pie':[round(float(xx2[pie].mean()),3),.012,round(float(zz2[pie].mean()),3)]}
json.dump({'columna':col,'patas':pat,'nota':'lagartija #18: espejo en x para el lado izquierdo'},open('out/huesos.json','w'),indent=1)
print('huesos',pat)
