# Una sola piel suave para la serpiente del desierto (#19), hecha con la hoja de 6 vistas y el mapa de partes de Roger (17 dic 2026).
# Acostada en S con la cabecita un poco levantada: el cuerpo sigue la S vista desde arriba (el centro y el ancho de cada renglón) y el alto sale de lado.
# No va en espejo (la S no es igual de los dos lados). Colores: naranja, pancita crema (orilla derechita a lo largo, así de frente no parece quijada),
# rombos café con su orillita crema dibujados a propósito sobre el lomo (dónde, de qué tamaño y hacia dónde, del mapa) y dos naricitas.
# Costura al centro de la cabeza. La lengüita no va aquí: es una pieza aparte que el juego saca y hace vibrar.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_serpiente.py 5000 24000 → out/piel.json
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 5000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 24000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LZ=1.05; ZN=.72   # de la nariz a la colita (de frente a atrás) y dónde queda la nariz (como la serpiente de antes)
Ls=np.load('seg/C_perfil_der.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int); Lf=np.load('seg/C_frente.npy').astype(int)
CU=[1,3,5,6,7,12,16]   # todo lo del cuerpo menos los ojitos (desde arriba se salen de la cabeza)
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def rellenar(v,malo):
  i=np.arange(len(v)); ok=~malo&np.isfinite(v); return np.interp(i,i[ok],v[ok])
# ---------- de lado: alto ----------
Hs,Ws=Ls.shape; ss=LZ/(Ws-1); cz=ZN-(Ws-1-np.arange(Ws))*ss
yt=np.full(Ws,np.nan); yb=np.full(Ws,np.nan); yo=np.full(Ws,np.nan)
for c in range(Ws):
  t=np.where(np.isin(Ls[:,c],CU+[4]))[0]
  if len(t): yt[c]=(Hs-1-t.min())*ss; yb[c]=(Hs-1-t.max())*ss
  o=np.where(Ls[:,c]==6)[0]
  if len(o): yo[c]=(Hs-1-o.min())*ss
yt=suave(rellenar(yt,np.isnan(yt)),3); yb=suave(rellenar(yb,np.isnan(yb)),3)
_to=np.isfinite(yo); ZO0,ZO1=cz[_to].min(),cz[_to].max(); yo=suave(rellenar(yo,~_to),5)
# ---------- desde arriba: la S (centro y ancho de cada renglón) ----------
Ht,Wt=Lt.shape; st=LZ/(Ht-1); zr=ZN-np.arange(Ht)*st
xc=np.full(Ht,np.nan); wh=np.full(Ht,np.nan); malo=np.zeros(Ht,bool)
for r in range(Ht):
  q=np.where(np.isin(Lt[r],CU))[0]
  if not len(q): malo[r]=True; continue
  xc[r]=(q.min()+q.max())/2; wh[r]=(q.max()-q.min()+1)/2
  if (Lt[r]==4).any(): malo[r]=True   # un ojito tapa la orilla de la cabeza
ojo_r=np.where((Lt==4).any(1))[0]
xc=suave(rellenar(xc,np.isnan(xc)),4); wh=suave(rellenar(wh,malo),3)
_k,_cc,_st,_ce=cv2.connectedComponentsWithStats((Lt==4).astype(np.uint8)); _js=sorted([i for i in range(1,_k) if _st[i,4]>60],key=lambda i:-_st[i,4])[:2]
X0=np.mean([_ce[i][0] for i in _js])   # el centro de la cabeza: entre los dos ojitos
def xm(col): return -(col-X0)*st   # desde arriba con la nariz hacia arriba, lo de la derecha de la foto es el lado derecho de la serpiente (x negativa)
XC=xm(xc); pend=np.gradient(XC,zr); WP=wh*st/np.sqrt(1+pend**2)   # el ancho de verdad (de lado a lado de la S, no del renglón)
def deZ(z,arr,zarr): o=np.argsort(zarr); return np.interp(z,zarr[o],arr[o],left=np.nan,right=np.nan)
print('escala',round(ss,5),round(st,5),'ancho máx %.3f'%WP.max(),'alto máx %.3f'%(yt-yb).max())
# ---------- volumen: bolitas aplanadas a lo largo de la S ----------
h=.004; lo=np.array([np.nanmin(XC-WP)-.05,-.012,ZN-LZ-.03]); hi=np.array([np.nanmax(XC+WP)+.05,np.nanmax(yt)+.03,ZN+.05])
xs_,ys_,zs_=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij'); OC=np.zeros(X.shape,bool)
zz=np.arange(ZN-LZ,ZN+1e-6,h*.5)
for z in zz:
  x0=deZ(z,XC,zr); w=deZ(z,WP,zr); a_=deZ(z,yt,cz); b_=deZ(z,yb,cz)
  if not np.isfinite([x0,w,a_,b_]).all() or w<.002 or a_-b_<.003: continue
  y0=(a_+b_)/2; ry=(a_-b_)/2; rz=max(min(w,ZN-z,z-(ZN-LZ)),.004)   # en la nariz y en la colita la bolita se aplana: no pasa de donde acaba la foto
  i0,i1=np.searchsorted(xs_,[x0-w-h,x0+w+h]); j0,j1=np.searchsorted(ys_,[y0-ry-h,y0+ry+h]); k0,k1=np.searchsorted(zs_,[z-rz-h,z+rz+h])
  q=((X[i0:i1,j0:j1,k0:k1]-x0)/w)**2+((Y[i0:i1,j0:j1,k0:k1]-y0)/ry)**2+((Z[i0:i1,j0:j1,k0:k1]-z)/rz)**2
  OC[i0:i1,j0:j1,k0:k1]|=q<=1
def con_signo(M): return (ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h
D=ndi.gaussian_filter(con_signo(OC),1.2); D=np.maximum(D,-Y); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
def sdf(P):
  q=(P-lo)/h; return ndi.map_coordinates(D,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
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
c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=proj(V.astype(float)+c0); F=F.astype(int)
print('mediana',len(V),len(F),flush=True)
def rayo(P0,d):
  P=np.array(P0,float)[None]
  for _ in range(800):
    dd=sdf(P)[0]
    if dd<1e-4: break
    P=P+np.array(d)*max(dd,5e-4)
  return P[0]
def YC(z): return (deZ(z,yt,cz)+deZ(z,yb,cz))/2
# ---------- ojitos (de lado: alto y tamaño; desde arriba: qué tan adelante) ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Ls==4).astype(np.uint8)); j=1+int(np.argmax(st_[1:,4]))
ey=(Hs-1-ce_[j][1])*ss; er=np.sqrt(st_[j,4]/np.pi)*ss*1.45   # en el mapa lo negro es más chico que el ojito saltón con su blanco (en la foto son grandotes)
ez=ZN-np.mean([_ce[i][1] for i in _js])*st
Pe=proj(rayo([.5,ey,ez],[-1,0,0])[None],6)[0]
ne=nrm(Pe[None])[0]*[.55,1,1]+[0,.15,.8]; ne/=np.linalg.norm(ne)
Pi=rayo([-.5,Pe[1],Pe[2]],[1,0,0]); XS=(Pe[0]+Pi[0])/2   # la cabeza no queda justo en x=0: al final todo se corre para que los dos ojitos queden iguales
ex,ey,zc=Pe[0]-XS,Pe[1],Pe[2]-.004; print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores ----------
def fPanza(P):
  y0=deZ(P[:,2],yo,cz); y0=np.where(np.isfinite(y0),y0,-1); f=np.maximum((y0-P[:,1])*8,(-nrm(P)[:,1]-.6)*.3)
  return np.where((P[:,2]>ZO0-.01)&(P[:,2]<ZO1+.01),f,-1.)
# rombos: cada mancha azul marino de arriba, con su largo a lo largo de la S y su ancho de lado a lado; la orillita crema alrededor
ROM=[]
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lt==16).astype(np.uint8))
for i in range(1,k_):
  if st_[i,4]<80: continue
  ys,xs=np.where(cc_==i); px=xm(xs); pz=ZN-ys*st; cx_,cz_=px.mean(),pz.mean()
  if abs(cx_-np.interp(cz_,zr[::-1],XC[::-1]))>.4*np.interp(cz_,zr[::-1],WP[::-1]): continue   # pedacitos en la orilla: son el lado de un rombo que da vuelta (ya sale solo)
  s_=np.interp(cz_,zr[::-1],pend[::-1]); t=np.array([s_,1.]); t/=np.linalg.norm(t); n=np.array([t[1],-t[0]])
  dt=(px-cx_)*t[0]+(pz-cz_)*t[1]; dn=(px-cx_)*n[0]+(pz-cz_)*n[1]
  ROM.append((cx_,cz_,t,n,np.percentile(np.abs(dt),99)+st,np.percentile(np.abs(dn),99)+st))
_blanco=(Lt==3).sum()*st*st; _per=sum(4*np.hypot(a,b) for *_,a,b in ROM); BW=.007   # la orillita crema delgadita, como la foto (lo blanco del mapa incluye las orillas de los lados)
print('rombos',len(ROM),'orillita %.4f'%BW)
def rombo(P,ext):
  best=np.full(len(P),-9.)
  for cx_,cz_,t,n,a,b in ROM:
    dx=P[:,0]-cx_; dz=P[:,2]-cz_; dt=np.abs(dx*t[0]+dz*t[1]); dn=np.abs(dx*n[0]+dz*n[1])
    A=a+ext*1.4; B=b+ext*1.4; best=np.maximum(best,(1-dt/A-dn/B)*A*B/np.hypot(A,B))
  return best
def arriba(P): return (P[:,1]-np.nan_to_num(YC(P[:,2]),nan=9.))*20+.3   # solo en el lomo (de lado se ven como triangulitos)
def fRombo(P): return np.minimum(rombo(P,0),arriba(P))
def fOrilla(P): return np.minimum(np.minimum(rombo(P,BW),-fRombo(P)),arriba(P))
# naricitas: las dos manchitas rosas de frente
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==5).astype(np.uint8)); js=[i for i in range(1,k_) if st_[i,4]>20]
Hf,Wf=Lf.shape; fx=(np.nanmax(WP[zr>ZN-.25])*2)/max(1,np.ptp(np.where((Lf==1).any(0))[0])); _qf=np.where((Lf==1).any(0))[0]; cxf=(_qf.min()+_qf.max())/2
NAR=[]
for i in js:
  nx=-(ce_[i][0]-cxf)*fx; ny=(Hf-1-ce_[i][1])*(np.nanmax(yt[cz>ZN-.25])/(Hf-1-np.where((Lf==1).any(1))[0].min())); NAR.append(rayo([nx,ny,ZN+.2],[0,0,-1]))
NR_=.007; print('naricitas',[n.round(3) for n in NAR])
def fNariz(P): return NR_-np.min([np.linalg.norm(P-c,axis=1) for c in NAR],0)
exec(open(os.path.join(AQUI,'cortes.py')).read())
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
CAMPOS=[fPanza,fOrilla,fRombo,fNariz]
V,F=afinar(V,F,CAMPOS,proj,2); print('afinada',len(V),len(F),flush=True)
VAL={}
for f in CAMPOS: V,F=split(V,F,f,VAL); print(f.__name__,len(F),flush=True)
role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
role[TV('fPanza')]=1; role[TV('fOrilla')]=3; role[TV('fRombo')]=2; role[TV('fNariz')]=4
NR=5
V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2; Ps=[];Fs=[];Rs=[]
for ro in range(NR):
  Fr=F[role==ro]
  if not len(Fr): continue
  u_,inv=np.unique(Fr,return_inverse=True); Vr=V[u_]; Fr=inv.reshape(-1,3)
  T_=max(24,int(TRI*area[role==ro].sum()/area.sum()*(1 if ro in (0,1,3) else 1.6)))   # los rombos, su orillita y las naricitas con más detalle (orillas derechitas)
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)); Rs.append(np.full(len(Vr),ro))
from orillas import alisar
_pp=alisar(list(zip(Ps,Fs)),proj); Ps=[v for v,_ in _pp]; _o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); Fs=[f_+o_ for (_,f_),o_ in zip(_pp,_o)]
P=proj(np.concatenate(Ps)); NF=np.concatenate(Fs); RB=np.concatenate(Rs).astype(np.uint8)
_QS=float(np.abs(P).max())*1.002; _Pq=np.round(P/_QS*32767)*_QS/32767
_ar=np.linalg.norm(np.cross(_Pq[NF[:,1]]-_Pq[NF[:,0]],_Pq[NF[:,2]]-_Pq[NF[:,0]]),axis=1)/2
_ok=(_ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2]); print('triangulitos sin área quitados',int((~_ok).sum())); NF=NF[_ok]
N=nrm(P); print('final',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=NR))
# costura: al centro de la cabeza, de las naricitas a la nuca (pegadita a la tela)
zh=np.arange(ZN-.05,ZN-.05-(ojo_r.max()-ojo_r.min()+30)*st,-.006); _xs=ndi.uniform_filter1d(np.array([float(deZ(z,XC,zr)) for z in zh]),7,mode='nearest')   # derechita (sin piquitos)
pts=np.array([rayo([x_,.6,z],[0,-1,0]) for x_,z in zip(_xs,zh)])
TM=trimesh.Trimesh(P,NF,process=False); cp_,_,tid=TM.nearest.on_surface(pts); pts=cp_+TM.face_normals[tid]*.0028
seams=[pts.round(3).tolist()]
P=P-[XS,0,0]; seams=[[[round(a-XS,3),b,c] for a,b,c in S_] for S_ in seams]
QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
# la lengüita sale de abajo de la puntita del hocico
_zt=P[:,2].max(); _pt=P[P[:,2]>_zt-.01]; LENG=[round(float(_pt[:,0].mean()),3),round(float(_pt[:,1].min()+.35*np.ptp(_pt[:,1])),3),round(float(_zt-.006),3)]
json.dump({'n':len(P),'f':len(NF),'q':round(QS,5),'eyes':[round(float(v),3) for v in [ex,ey,zc+.004,er,*ne]],'costura':seams,'lengua':LENG,'b':base64.b64encode(buf).decode()},open('out/piel.json','w'))
np.savez('out/malla.npz',P=P,F=NF,R=RB); print('bytes',len(buf),'lengüita',LENG)
col=[[round(float(deZ(z,XC,zr))-XS,3),round(float(YC(z)),3),round(float(z),3)] for z in np.linspace(ZN-.02,ZN-LZ+.02,40)]
json.dump({'columna':col,'nota':'serpiente #19: la columna de la nariz a la colita (x, y, z), para ondularla más adelante'},open('out/huesos.json','w'),indent=1)
