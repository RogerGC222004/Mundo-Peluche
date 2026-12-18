# La piel nueva de la tortuga marina (#29), hecha con la hoja de 6 vistas (fondo magenta) y el mapa de partes de Roger (18 dic 2026).
# Nadando planita y derechita, de una sola pieza (el aleteo lo hace el juego: las aletas van marcadas con su propio color).
# El caparazón con la pancita sale rebanada por rebanada a lo largo: de lado arriba (el domo), la orilla y abajo; de arriba el ancho.
# Arriba de la orilla es domo y abajo es pancita, cada uno con su propio alto. La cabeza con su cuellito igual, más angostita.
# Las 4 aletas y la colita son bolitas aplanadas por el centro de su forma desde arriba (de lado la IA dibujó las aletas de adelante
# pegadas abajo del caparazón: van abiertas, como de frente y desde arriba).
# Colores: piel verde clarito, caparazón verde olivo con sus 13 placas más oscuras (donde las pone el mapa), pancita amarillita.
# Sin boca (la foto traía una rayita como sonrisa). Igual de los dos lados.
# Uso (en la carpeta con seg/ de mapa_partes.py; el mapa se pasa antes con el fondo magenta cambiado a verde): python3 piel_tortuga_marina.py 4000 16000
import numpy as np,json,sys,base64,os,cv2
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
from skimage.morphology import medial_axis
import pyfqmr,trimesh
TRI=int(sys.argv[1]) if len(sys.argv)>1 else 4000; MID=int(sys.argv[2]) if len(sys.argv)>2 else 16000
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
LARGO=2.1   # de la nariz a la punta de la colita (como la tortuga de antes)
def mayor(M): l,n=ndi.label(M); return l==(1+int(np.argmax(ndi.sum(M,l,range(1,n+1))))) if n else M
Ls,Lf,Lt,Lb=[np.load(f'seg/C_{n}.npy').astype(int) for n in ['perfil_der','frente','arriba','abajo']]
Ls,Lf,Lt,Lb=[np.where(mayor(L>0),L,0) for L in (Ls,Lf,Lt,Lb)]
def suave(a,s): return ndi.gaussian_filter1d(a,s,mode='nearest')
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
def ext(M): ys,xs=np.where(M); return ys.min(),ys.max(),xs.min(),xs.max()
# ---------- escalas ----------
rs0,rs1,cs0,cs1=ext(Ls>0); ss=LARGO/(cs1-cs0)
rt0,rt1,_,_=ext(Lt>0); st=LARGO/(rt1-rt0); rb0,rb1,_,_=ext(Lb>0); sb=LARGO/(rb1-rb0)
_,_,a,b=ext(np.isin(Lt,[7,16])); cxt=(a+b)/2; _,_,a,b=ext(np.isin(Lb,[6,7,16])); cxb=(a+b)/2; _,_,a,b=ext(np.isin(Lf,[7,16])); cxf=(a+b)/2
rf0,rf1,_,_=ext(Lf>0); fx=ss*(rs1-rs0)/(rf1-rf0)
def zS(c): return (c-(cs0+cs1)/2)*ss
def yS(r): return (rs1-r)*ss   # y=0 en lo más bajo de lado
def zT(r): return LARGO/2-(r-rt0)*st
def zB(r): return LARGO/2-(r-rb0)*sb
def xT(c): return (c-cxt)*st
def yF(r): return (rf1-r)*fx
print('escalas lado %.5f arriba %.5f abajo %.5f frente %.5f'%(ss,st,sb,fx))
# ---------- rejilla ----------
_,_,a,b=ext(Lt>0); XM=max(abs(xT(a)),abs(xT(b)))+.08
h=.007; xs_=np.arange(-XM,XM+h/2,h); ys_=np.arange(-.05,yS(rs0)+.06,h); zs_=np.arange(-LARGO/2-.05,LARGO/2+.05,h); lo=np.array([xs_[0],ys_[0],zs_[0]])   # (las aletas abiertas llegan lejos)
X,Y,Z=np.meshgrid(xs_,ys_,zs_,indexing='ij')
def con_signo(M): return ((ndi.distance_transform_edt(~M)-ndi.distance_transform_edt(M))*h).astype(np.float32)
def perfil(labs_lado,labs_arriba,abajo_labs=None):   # de lado arriba y abajo en cada z, de arriba el ancho (el tramo pegado al centro)
  yt=np.full(Ls.shape[1],np.nan); yb=np.full(Ls.shape[1],np.nan)
  for c in range(Ls.shape[1]):
    t=np.where(np.isin(Ls[:,c],labs_lado))[0]
    if len(t): yt[c]=yS(t.min()); yb[c]=yS(t.max())
  ok=np.isfinite(yt); cz=zS(np.arange(Ls.shape[1])); yt[ok]=suave(yt[ok],3); yb[ok]=suave(yb[ok],3)
  wt=np.full(Lt.shape[0],np.nan)
  for r in range(Lt.shape[0]):
    m=np.isin(Lt[r],labs_arriba); c=int(round(cxt))
    if not m[c]: continue
    a=c
    while a>0 and m[a-1]: a-=1
    wt[r]=(cxt-a)*st
  okt=np.isfinite(wt); zt=zT(np.arange(Lt.shape[0]))
  WT=np.interp(zs_,zt[okt][::-1],suave(wt[okt],3)[::-1],left=0,right=0); _g=ndi.gaussian_filter1d(WT,8); WT=np.where(WT>0,np.maximum(WT,_g),WT)
  YT=np.interp(zs_,cz[ok],yt[ok],left=np.nan,right=np.nan); YB=np.interp(zs_,cz[ok],yb[ok],left=np.nan,right=np.nan)
  fu=~np.isfinite(YT); YT[fu]=0; YB[fu]=0; return YT,YB,WT,~fu&(WT>.005)&(YT-YB>.01)
# caparazón con pancita: domo arriba de la orilla y pancita abajo, cada uno con su alto
YT,YB,WT,vale=perfil([7,16,6],[7,16])
yo=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  t=np.where(np.isin(Ls[:,c],[7,16]))[0]
  if len(t): yo[c]=yS(t.max())   # la orilla: donde termina lo azul de lado
_ok=np.isfinite(yo); YO=np.interp(zs_,zS(np.arange(Ls.shape[1]))[_ok],suave(yo[_ok],4)); YO=np.clip(YO,YB+.02,YT-.02)
RA=np.maximum(YT-YO,1e-3); RB_=np.maximum(YO-YB,1e-3); RX=np.maximum(WT,1e-3)
_ry=np.where(Y>=YO[None,None,:],RA[None,None,:],RB_[None,None,:])
Dcap=con_signo(((np.abs(X)/RX[None,None,:])**2+((Y-YO[None,None,:])/_ry)**2<=1)&vale[None,None,:]); del _ry
print('caparazón: largo %.3f, alto %.3f, ancho %.3f'%(np.ptp(zs_[vale]),np.max((YT-YB)[vale]),WT.max()*2),flush=True)
# cabeza con su cuellito
YTc,YBc,WTc,valec=perfil([1,4],[1,4])
# el cuellito sigue hacia adentro del caparazón (si no, entre la cabeza y el caparazón quedaba una rendija)
_j0=np.where(valec)[0].min(); _n=int(.3/h)
for _k in range(max(0,_j0-_n),_j0): YTc[_k]=YTc[_j0]; YBc[_k]=YBc[_j0]; WTc[_k]=WTc[_j0]
valec[max(0,_j0-_n):_j0]=True
YCc=(YTc+YBc)/2; RYc=np.maximum((YTc-YBc)/2,1e-3)
Dcab=con_signo(((np.abs(X)/np.maximum(WTc,1e-3)[None,None,:])**2+((Y-YCc[None,None,:])/RYc[None,None,:])**2<=1)&valec[None,None,:])
# aletas y colita: bolitas aplanadas por el centro de su forma desde arriba
def planas(M,grosor,y_de,esc=st,a_x=xT,a_z=zT):
  sk,dist=medial_axis(M,return_distance=True); ys,xs=np.where(sk); k_=dist[ys,xs]>1.2
  D=np.full(X.shape,.1,np.float32)
  for u,v,r in zip(a_x(xs[k_]),a_z(ys[k_]),dist[ys[k_],xs[k_]]*esc*1.05):
    c=np.array([u,y_de(u,v),v]); f=min(1.,grosor/2/max(r,1e-3)); m=r+.03
    i0,i1=np.searchsorted(xs_,[c[0]-m,c[0]+m]); j0,j1=np.searchsorted(ys_,[c[1]-m,c[1]+m]); k0,k1=np.searchsorted(zs_,[c[2]-m,c[2]+m])
    d=(np.sqrt((X[i0:i1,j0:j1,k0:k1]-c[0])**2+((Y[i0:i1,j0:j1,k0:k1]-c[1])/f)**2+(Z[i0:i1,j0:j1,k0:k1]-c[2])**2)-r)*f
    D[i0:i1,j0:j1,k0:k1]=np.minimum(D[i0:i1,j0:j1,k0:k1],d)
  return np.minimum(D,D[::-1])
DER=(np.arange(Lt.shape[1])>cxt)[None,:]
_yf=Lf==8; _r=np.where(_yf.any(1))[0]; YAD=float(yF(np.mean(_r)))   # la altura de las aletas de adelante (de frente)
_zad=zT(ext(mayor((Lt==8)&DER))[0]); _ja=np.argmin(np.abs(zs_-_zad)); YAD=float(np.clip(YAD,YO[_ja]-.06,YO[_ja]+.02))   # pegadas a la orilla
Dade=planas(mayor((Lt==8)&DER),.07,lambda u,v:YAD-max(0,abs(u)-WT.max())*.12)   # (bajan poquito hacia la punta)
_yp=float(yS(np.mean(np.where((Ls==9).any(1))[0]))); _jp=np.argmin(np.abs(zs_-zT(ext(mayor((Lt==9)&DER))[0]))); _yp=float(YO[_jp]-.03)   # a la altura de la orilla (más abajo quedaban sueltas, flotando debajo del caparazón)
_ma=mayor((Lt==9)&DER); _dxa=max(0.,xT(ext(_ma)[2])-WT[_jp]*.75)   # y su raíz se mete un poquito debajo de la orilla
Datr=ndi.gaussian_filter(planas(_ma,.09,lambda u,v:_yp,a_x=lambda c:xT(c)-_dxa),1.2)   # más gorditas y suaves (eran una laminita con picos: Roger, 18 dic)
_ys,_xs=np.where(_ma); _ci=_xs.min(); _zr=float(zT(np.mean(_ys[_xs<=_ci+3]))); _xr=float(xT(_ci)-_dxa)
def _ell(P,C,R): q=(P-C)/R; k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/R,axis=-1); return (k0*(k0-1)/np.maximum(k1,1e-9)).astype(np.float32)
_P3=np.stack([np.abs(X),Y,Z],-1); Datr=smin(Datr,_ell(_P3,np.array([_xr*.8,_yp,_zr]),np.array([_xr*.45,.055,.11])),.06)   # su raíz: entra por debajo de la orilla
_yc=float(yS(np.mean(np.where((Ls==12).any(1))[0]))); _jc=np.where(vale)[0].min(); _yc=float(np.clip(_yc,YB[_jc+3]+.03,YO[_jc+3]))
_mcl=mayor(Lt==12); _mcl[max(0,ext(_mcl)[0]-int(.12/st)):ext(_mcl)[0]+1,int(cxt)-3:int(cxt)+4]=True   # la colita empieza un poquito adentro del caparazón (si no, quedaba suelta)
Dcol=ndi.gaussian_filter(planas(_mcl,.07,lambda u,v:_yc),1.)
print('aletas: adelante a %.3f, atrás a %.3f, colita a %.3f'%(YAD,_yp,_yc),flush=True)
D=smin(Dcap,Dcab,.06); D=smin(D,Dade,.07); D=smin(D,Datr,.1); D=smin(D,Dcol,.08)   # (uniones suavecitas)
D=ndi.gaussian_filter(D,1.); D[0]=D[-1]=h; D[:,0]=D[:,-1]=h; D[:,:,0]=D[:,:,-1]=h
PARTES=[Dcap,Dcab,Dade,Datr,Dcol]   # 0 caparazón, 1 cabeza, 2 aletas de adelante, 3 de atrás, 4 colita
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
# ---------- ojitos: dónde están de lado y de arriba; pegaditos a la piel y mirando por donde mira la piel ----------
_a,_b,_c,_d=ext(mayor(Ls==4)); EZ=zS((_c+_d)/2); EY=yS((_a+_b)/2)
_e=mayor((Lt==4)&DER); _a2,_b2,_c2,_d2=ext(_e); EX=xT((_c2+_d2)/2); er=(_d-_c)/2*ss*1.1
d0=np.array([EX,EY,EZ])
Pe=proj(rayo(d0+np.array([1.,.3,.2]),-np.array([1.,.3,.2])/np.linalg.norm([1.,.3,.2]))[None],6)[0]; ne=nrm(Pe[None])[0]; Pe=Pe+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
# ---------- colores ----------
def distancia(M,esc,sig):
  M=cv2.GaussianBlur(M.astype(np.float32),(0,0),sig)>.5; return ((ndi.distance_transform_edt(M)-ndi.distance_transform_edt(~M))*esc).astype(np.float32)
def arriba(G,P): return ndi.map_coordinates(G,[rt0+(LARGO/2-P[:,2])/st,cxt+np.abs(P[:,0])/st],order=1,mode='nearest')
def lado(G,P): return ndi.map_coordinates(G,[rs1-P[:,1]/ss,(cs0+cs1)/2+P[:,2]/ss],order=1,mode='nearest')
_dPlT=distancia(Lt==16,st,2); _dPlS=distancia(Ls==16,ss,2)
def yo_de(P): return np.interp(P[:,2],zs_,YO)
def fCapa(P): q=queParte(P); return np.where(q==0,P[:,1]-yo_de(P)+.004,-1.)   # el caparazón: arriba de la orilla
def fPlaca(P):   # las placas: desde arriba en el domo y de lado en las orillas del domo
  n=nrm(P); q=queParte(P); f=arriba(_dPlT,P)   # solo desde arriba (de lado quedaban pedacitos que parecían boquitas)
  return np.where((q==0)&(P[:,1]>yo_de(P)+.03),f,-1.)
def fPanza(P): q=queParte(P); return np.where(q==0,yo_de(P)-P[:,1]+.004,-1.)
def fAde(P): return np.where(queParte(P)==2,.05,-1.)
def fAtr(P): return np.where(queParte(P)==3,.05,-1.)
exec(open(os.path.join(AQUI,'cortes.py')).read())
V,F=mitad(V,F); print('mitad',len(V),len(F),flush=True)
sys.path.insert(0,AQUI); from afinar import afinar,juntar_orillas
from orillas import alisar
def sin_islitas(F,role,mini=40):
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
  V,F=afinar(V,F,CAMPOS,prj,1); VAL={}
  for f in CAMPOS: V,F=split(V,F,f,VAL)
  role=np.zeros(len(F),int); TV=lambda n:VAL[n][F].mean(1)>0
  for nom,ro in orden: role[TV(nom)]=ro
  role=sin_islitas(F,role)
  V,F,role=juntar_orillas(V,F,role,tol=.003,lmax=.04)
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
# 0 piel, 1 caparazón, 2 placas, 3 pancita, 4 aletas de adelante, 5 aletas de atrás (las dos últimas con el color de la piel: el juego las hace aletear)
P,NF,RB=colorear(V,F,[fCapa,fPlaca,fPanza,fAde,fAtr],[('fCapa',1),('fPlaca',2),('fPanza',3),('fAde',4),('fAtr',5)],6,TRI/2,{0:1.8,1:1,2:1.2,3:1,4:1.3,5:3},proj)
P[np.abs(P[:,0])<1e-7,0]=0.; cen=P[:,0]==0.; idx=np.arange(len(P)); m2=np.where(~cen)[0]; nuevo=np.full(len(P),-1); nuevo[m2]=len(P)+np.arange(len(m2))
mir=np.where(cen,idx,nuevo); P=np.vstack([P,P[m2]*[-1,1,1]]); RB=np.concatenate([RB,RB[m2]]); NF=np.vstack([NF,mir[NF][:,::-1]])
def limpiar(P,NF):
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767
  ar=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2
  return NF[(ar>2e-8)&(NF[:,0]!=NF[:,1])&(NF[:,1]!=NF[:,2])&(NF[:,0]!=NF[:,2])]
NF=limpiar(P,NF); N=nrm(P)
C0=np.array([0,float(np.interp(0.,zs_,YO)),float((P[:,2].max()+P[:,2].min())/2)])   # el centro: a la altura de la orilla y a medio largo
print('cuerpo',len(P),'puntos',len(NF),'triángulos','por color',np.bincount(RB[NF[:,0]],minlength=6),'centro',C0.round(3))
def empacar(P,N,RB,NF):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
CUERPO=empacar(P-C0,N,RB,NF); Pe2=Pe-C0; CUERPO['eyes']=[round(float(v),3) for v in [Pe2[0],Pe2[1],Pe2[2],er,*ne]]; CUERPO['costura']=[]
np.savez('out/malla.npz',P=P-C0,F=NF,R=RB)
json.dump(CUERPO,open('out/piel.json','w'))
json.dump({'nota':'tortuga marina #29: una sola pieza (el aleteo lo hace el juego; aletas de adelante color 4, de atrás 5)','largo':LARGO},open('out/huesos.json','w'))
