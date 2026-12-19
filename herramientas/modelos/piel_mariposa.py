# Mariposa (#44, 18 dic 2026): el cuerpo (cabeza redonda, pechito y colita en segmentos, antenas con bolita y ojitos saltones) y el ala de un lado
# (la de arriba y la de abajo juntas, acolchaditas pero delgadas, con su manchita redonda solo arriba), con la hoja de 6 vistas y el mapa de partes de Roger.
# Fallos de la hoja que aquí se corrigen (Roger, 18 dic): de lado y de frente las alas salen como cojines gordotes (aquí son delgadas); de lado sale una manchita
# debajo del ala (no va); desde arriba la carita mira hacia arriba (aquí mira derecho al frente: ojitos y antenas salen de las vistas de lado y de frente).
# Colores (rol): 0 cuerpo, 3 blanco del ojito, 4 negrito del ojito, 6 ala (blanco: el juego le pone el color de cada mariposa), 7 manchita (un tono más oscuro)
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_mariposa.py → out/mariposa.json
import numpy as np, json, os, base64, cv2, sys
from scipy import ndimage as ndi
from skimage.measure import marching_cubes
import pyfqmr, trimesh
os.makedirs('out',exist_ok=True); AQUI=os.path.dirname(os.path.abspath(__file__))
SPAN=.8   # de punta a punta de las alas (metros)
Lf=np.load('seg/C_frente.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int); Lt=np.load('seg/C_arriba.npy').astype(int)
CUE=[1,4,7]
# ---------- escalas: de arriba y de frente por lo ancho de las alas; de lado por lo largo del cuerpo (igual que de arriba) ----------
Ht,Wt=Lt.shape; wx=np.where(np.isin(Lt,[8,9]).any(0))[0]; kt=SPAN/(wx[-1]-wx[0]); X0=(wx[-1]+wx[0])/2
Mt=np.isin(Lt,CUE); tr=np.where(Mt.any(1))[0]; r0,r1=tr[0],tr[-1]; LZ=(r1-r0)*kt   # de la frente de la cabeza a la colita
Hs,Ws=Ls.shape; sc=np.where(np.isin(Ls,CUE).any(0))[0]; c0,c1=sc[0],sc[-1]; ks=LZ/(c1-c0)
Hf,Wf=Lf.shape; fx=np.where(np.isin(Lf,[8,9]).any(0))[0]; kf=SPAN/(fx[-1]-fx[0]); XF=(fx[-1]+fx[0])/2
G=np.where(np.isin(Ls,CUE).any(1))[0].max()   # lo más bajo del cuerpo de lado: y=0
def zt(r): return -(r-r0)*kt
def xt(c): return -(c-X0)*kt   # desde arriba con la cabeza hacia arriba, lo de la izquierda de la foto es +x
def zsd(c): return -(c1-c)*ks
def ysd(r): return (G-r)*ks
print('escalas arriba %.5f lado %.5f frente %.5f, largo del cuerpo %.3f'%(kt,ks,kf,LZ))
h=.003; zz=np.arange(-LZ-.01,.01,h)
# ---------- la cabeza: una bola (de lado su tamaño y dónde; de frente qué tan ancha) ----------
def mayor(M):
  k_,cc_,st_,_=cv2.connectedComponentsWithStats(M.astype(np.uint8)); return cc_==1+int(np.argmax(st_[1:,4]))
hy,hx=np.where(mayor(np.isin(Ls,[1,4]))); CAB=np.array([0.,ysd((hy.min()+hy.max())/2),zsd((hx.min()+hx.max())/2)])
fy_,fx_=np.where(mayor(np.isin(Lf,[1,4]))); RCAB=np.array([(np.ptp(fx_)+1)/2*kf,(np.ptp(hy)+1)/2*ks,(np.ptp(hx)+1)/2*ks])
YF0=(fy_.min()+fy_.max())/2   # el centro de la cabeza de frente (para pasar alturas de frente a lado)
def yfr(r): return CAB[1]+(YF0-r)*kf
print('cabeza',CAB.round(3),RCAB.round(3))
# ---------- el cuerpo (pechito y colita en segmentos): rebanadas, el ancho de arriba y el alto de lado (las alas tapan el lomo) ----------
wt=np.zeros(Ht)
for r in range(Ht):
  q=np.where(Lt[r]==7)[0]
  if len(q): wt[r]=(q.max()-q.min()+1)*kt
top=np.full(Ws,np.nan); bot=np.full(Ws,np.nan); tap=np.zeros(Ws,bool)
for c in range(Ws):
  q=np.where(Ls[:,c]==7)[0]
  if not len(q): continue
  top[c]=q.min(); bot[c]=q.max()
  if q.min()>0 and Ls[q.min()-1,c] in (8,9,16): tap[c]=True
i_=np.arange(Ws); ok=np.isfinite(top); t2=top.copy(); t2[tap]=np.nan; g2=np.isfinite(t2)
t2=np.interp(i_,i_[g2],t2[g2]); b2=np.interp(i_,i_[ok],bot[ok])
zc=zsd(i_); W=np.interp(zz,zt(np.arange(Ht))[::-1],wt[::-1]); yT=np.interp(zz,zc,ysd(t2)); yB=np.interp(zz,zc,ysd(b2)); has=np.interp(zz,zc,ok.astype(float))>.5
vis=W>.005; idx=np.where(vis)[0]
for k in np.where(has&~vis)[0]: W[k]=W[idx[np.argmin(np.abs(idx-k))]]   # lo que la cabeza tapa desde arriba
tz_=np.interp(zz,zc,tap.astype(float))>.5   # de lado las alas tapan todo el lomo: ahí el cuerpo es redondito (tan alto como ancho)
yT=np.where(tz_,np.maximum(yB+W*.95,yB+.01),yT)
W=ndi.gaussian_filter1d(W,3); yT=ndi.gaussian_filter1d(yT,3); yB=ndi.gaussian_filter1d(yB,3); W[~has]=0   # (liso: las ranuritas van aparte)
a_=np.minimum((yT-yB)/2,W*.6); c_=yB+a_; yT=c_+a_   # las puntitas (la colita) redondas, no cortadas
# los segmentos: donde el cuerpo se angosta desde arriba, una ranurita alrededor (como la costura entre segmentos)
from scipy.signal import argrelextrema
_ws=ndi.gaussian_filter1d(wt,2); RAN=[zt(r) for r in argrelextrema(_ws,np.less,order=6)[0] if _ws[r]>0]
print('ranuras',np.round(RAN,3))
for zg in RAN:
  f=1-.14*np.exp(-((zz-zg)/.008)**2); cm=(yT+yB)/2; am=(yT-yB)/2*f; W=W*f; yT=cm+am; yB=np.minimum(yB,cm-am*.9) if False else cm-am
lo=np.array([-max(W.max(),2*RCAB[0])/2-.04,-.02,zz[0]]); hi=np.array([-lo[0],max(yT.max(),CAB[1]+RCAB[1])+.04,zz[-1]])
xs=np.arange(lo[0],hi[0]+h,h); ys=np.arange(lo[1],hi[1]+h,h); X,Y=np.meshgrid(xs,ys,indexing='ij'); OC=np.zeros((len(xs),len(ys),len(zz)),bool)
for k in range(len(zz)):
  w=W[k]/2; a=(yT[k]-yB[k])/2
  if w<.002 or a<.002: continue
  OC[:,:,k]=(X/w)**2+((Y-(yT[k]+yB[k])/2)/a)**2<=1
DC=ndi.gaussian_filter((ndi.distance_transform_edt(~OC)-ndi.distance_transform_edt(OC))*h,1.3)
def _m(P): q=(P-[lo[0],lo[1],zz[0]])/h; return ndi.map_coordinates(DC,[q[:,0],q[:,1],q[:,2]],order=1,mode='nearest')
def ellsdf(P,c,r):
  q=(P-c)/r; k0=np.linalg.norm(q,axis=1); k1=np.linalg.norm(q/r,axis=1); return k0*(k0-1)/np.maximum(k1,1e-9)
def smin(a,b,k): hh=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-hh*hh*k*.25
# ---------- antenas: de frente (x con la altura) y de lado (z con la altura); tubito delgado con su bolita ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==15).astype(np.uint8)); js=sorted([j for j in range(1,k_) if st_[j,4]>200],key=lambda j:ce_[j][0])
jA=js[0]   # la de la izquierda de la foto (de frente, la izquierda de la foto es +x de la mariposa)
ay,ax=np.where(cc_==jA); rows=np.arange(ay.min(),ay.max()+1); axc=np.array([ax[ay==r].mean() for r in rows]); awd=np.array([np.ptp(ax[ay==r])+1 for r in rows])
sy,sx=np.where(Ls==15); srows=np.arange(sy.min(),sy.max()+1); szc=np.array([sx[sy==r].mean() if (sy==r).any() else np.nan for r in srows]); szc=np.interp(srows,srows[np.isfinite(szc)],szc[np.isfinite(szc)])
ytop_f=yfr(ay.min()); ybot_f=yfr(ay.max())
nb=int(len(rows)*.22)   # la bolita: el primer 22 % de arriba
RB=awd[:nb].max()/2*kf*1.05; RT=np.median(awd[nb+5:-5])/2*kf*.9
YA=np.linspace(ybot_f,ytop_f-RB,24)   # el tubito, de la cabeza hacia arriba
def ant_x(y): return -(np.interp(-y,-yfr(rows),axc)-XF)*kf
def ant_z(y): return zsd(np.interp(-y,-ysd(srows),szc))
PA=np.array([[ant_x(y),y,ant_z(y)] for y in YA]); PA=ndi.gaussian_filter1d(PA,1.5,axis=0,mode='nearest')
TIP=np.array([ant_x(ytop_f-RB),ytop_f-RB,ant_z(ytop_f-RB)])
# la antena nace dentro de la cabeza (Roger, 18 dic: no estaban unidas): un tramito hacia abajo, hasta adentro de la bola de la cabeza
def _dentro(p): return (((p-CAB)/RCAB)**2).sum()<.8
_b=PA[0].copy(); _ext=[]
while not _dentro(_b) and len(_ext)<40: _b=_b+np.array([0,-.004,0])-(_b-CAB)*[.02,0,.02]; _ext.append(_b.copy())
_ANTB=PA[0].copy()   # donde sale de la cabeza (ahí se mece)
PA=np.vstack([np.array(_ext[::-1]),PA]) if _ext else PA
print('antena: base',PA[0].round(3),'punta',TIP.round(3),'tubito',round(RT,4),'bolita',round(RB,4))
def segsdf(P,A,B,r):
  ab=B-A; t=np.clip(((P-A)@ab)/(ab@ab),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-r
def antena(P,sg):
  d=np.full(len(P),9.); S=np.array([sg,1,1])
  for a,b in zip(PA[:-1],PA[1:]): d=np.minimum(d,segsdf(P,a*S,b*S,RT))
  return np.minimum(d,np.linalg.norm(P-TIP*S,axis=1)-RB)
def sdf(P):
  d=smin(_m(P),ellsdf(P,CAB,RCAB),.02)
  return smin(d,np.minimum(antena(P,1),antena(P,-1)),.014)   # (se juntan suavecito con la cabeza)
def grad(P,e=8e-4):
  g=np.zeros_like(P)
  for a in range(3): dp=np.zeros(3); dp[a]=e; g[:,a]=(sdf(P+dp)-sdf(P-dp))/(2*e)
  return g
def nrm(P): g=grad(P); return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(V,n=3):
  for _ in range(n): d=sdf(V); g=grad(V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
lo2=np.minimum(lo,[TIP[0]*-1-RB,0,0])-.02; lo2[1]=lo[1]; lo2[2]=lo[2]; hi2=np.maximum(hi,[abs(TIP[0])+RB+.02,TIP[1]+RB+.02,max(hi[2],TIP[2]+RB+.02)]); h2=.0025
gx,gy,gz=[np.arange(lo2[a],hi2[a]+h2,h2) for a in range(3)]
GP=np.stack(np.meshgrid(gx,gy,gz,indexing='ij'),-1).reshape(-1,3); VOL=np.concatenate([sdf(GP[i:i+400000]) for i in range(0,len(GP),400000)]).reshape(len(gx),len(gy),len(gz))
V,F,_,_=marching_cubes(VOL,0,spacing=(h2,h2,h2)); V+=lo2
if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
S=pyfqmr.Simplify(); S.setMesh(V,F); S.simplify_mesh(target_count=int(os.environ.get('TRI','1700')),aggressiveness=7,preserve_border=False,verbose=0); V,F,_=S.getMesh(); P=proj(V.astype(float)); NF=F.astype(int)
N=nrm(P); R=np.zeros(len(P),int)
# ---------- ojitos saltones al frente de la cabeza (de frente: dónde y de qué tamaño) ----------
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats((Lf==4).astype(np.uint8)); je=sorted([j for j in range(1,k_) if st_[j,4]>300],key=lambda j:-st_[j,4])[:2]; je=min(je,key=lambda j:ce_[j][0])
ex=-(ce_[je][0]-XF)*kf; ey=yfr(ce_[je][1]); er=np.sqrt(st_[je,4]/np.pi)*kf
z=CAB[2]+RCAB[2]+.05
for _ in range(400):
  if sdf(np.array([[ex,ey,z]]))[0]<0: break
  z-=.001
Pe=proj(np.array([[ex,ey,z]]),6)[0]; ne=nrm(Pe[None])[0]; ne=ne+[0,0,.4]; ne/=np.linalg.norm(ne)
print('ojito',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
def esfera(c,r,ax,n=6,m=10):
  a=np.cross(ax,[0,1,0]); a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-6 else np.array([1.,0,0]); b=np.cross(ax,a); vs=[];fs=[]
  for i in range(n+1):
    th=np.pi*i/n
    for k in range(m): ph=2*np.pi*k/m; vs.append(c+a*np.sin(th)*np.cos(ph)*r[0]+b*np.sin(th)*np.sin(ph)*r[1]+ax*np.cos(th)*r[2])
  for i in range(n):
    for k in range(m): p0=i*m+k; p1=i*m+(k+1)%m; fs+=[[p0,p0+m,p1],[p1,p0+m,p1+m]]
  vs=np.array(vs); nn=vs-c; nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9); return vs,np.array(fs),nn
for sg in (1,-1):
  c=Pe*[sg,1,1]; ax=ne*[sg,1,1]
  for (cc2,rr,ro) in [(c+ax*er*.2,[er,er,er*.42],3),(c+ax*er*.5+np.array([0,-er*.2,0]),[er*.55,er*.55,er*.16],4)]:
    v,f,nn=esfera(cc2,rr,ax); NF=np.vstack([NF,f+len(P)]); P=np.vstack([P,v]); N=np.vstack([N,nn]); R=np.concatenate([R,np.full(len(v),ro)])
print('cuerpo',len(P),'puntos',len(NF),'triángulos')
# ---------- las alas del lado +x: la de arriba y la de abajo (forma de la vista de arriba), su altura de frente ----------
def lado(lab):
  m=(Lt==lab); m[:, int(X0):]=False; k_,cc_,st_,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); j=1+int(np.argmax(st_[1:,4])); return cc_==j
AU=lado(8)|((Lt==16)&ndi.binary_fill_holes(lado(8)|(Lt==16)&(np.arange(Wt)[None,:]<X0))); AL=lado(9)
AU=ndi.binary_fill_holes(AU|ndi.binary_closing(AU|(Lt==16),iterations=3)&(np.arange(Wt)[None,:]<X0-5)); AU&=~AL
def alto_frente(lab):
  y_,x_=np.where(Lf==lab); sel=x_<XF-(fx[-1]-fx[0])*.12; return float(np.median(yfr(y_[sel])))
YU=alto_frente(8); YL=YU   # las dos alas a la misma altura en el cuerpo (Roger, 18 dic: de frente la IA dibujó la de abajo más abajo)
print('alas: arriba a %.3f, abajo a %.3f'%(YU,YL))
# manchita: el círculo azul marino dentro del ala de arriba
k_,cc_,st_,ce_=cv2.connectedComponentsWithStats(((Lt==16)&(np.arange(Wt)[None,:]<X0-20)).astype(np.uint8)); js=[j for j in range(1,k_) if st_[j,4]>500]; jm=max(js,key=lambda j:st_[j,4])
MAN=np.array([xt(ce_[jm][0]),zt(ce_[jm][1])]); RMAN=np.sqrt(st_[jm,4]/np.pi)*kt
# raíz del ala: pegada al cuerpo (un poquito adentro)
ys_,xs_=np.where(AU|AL); za_=zt(ys_)
zr=float(np.median(za_)); xroot=float(np.interp(zr,zz,W))/2
HOMBRO=np.array([xroot*.6,YU,zr]); print('W en la raíz',np.interp(zr,zz,W),'zr',zr,'W máx',W.max()); print('manchita',MAN.round(3),round(RMAN,3),'bisagra',HOMBRO.round(3))
hw=.003; ax_=np.arange(xroot*.4,xt(np.where((AU|AL).any(0))[0].min())+.02,hw); az_=np.arange(za_.min()-.02,za_.max()+.02,hw)
AX,AZ=np.meshgrid(ax_,az_,indexing='ij'); col=X0-AX/kt; row=r0-AZ/kt
def placa(M):
  S2=ndi.map_coordinates(M.astype(float),[row,col],order=1)>.5
  S2|=(AX<xroot+.012)&(AX>xroot*.4)&ndi.map_coordinates(M.astype(float),[row,np.full_like(col,X0-(xroot+.015)/kt)],order=1).astype(bool)   # la raíz metida en el cuerpo
  return (ndi.distance_transform_edt(S2)-ndi.distance_transform_edt(~S2))*hw
DU=placa(AU); DL=placa(AL)
ayy=np.arange(min(YU,YL)-.03,max(YU,YL)+.03+hw,hw); VW=np.zeros((len(ax_),len(ayy),len(az_)))
for j,yv in enumerate(ayy):
  a=np.where(DU>0,np.abs(yv-YU)-np.minimum(DU*.5,.009)-.0025,np.maximum(-DU,np.abs(yv-YU)-.0025))
  b=np.where(DL>0,np.abs(yv-YL)-np.minimum(DL*.5,.008)-.0025,np.maximum(-DL,np.abs(yv-YL)-.0025))
  VW[:,j,:]=np.minimum(a,b)
VW=ndi.gaussian_filter(VW,.7)
Vw,Fw,_,_=marching_cubes(VW,0,spacing=(hw,hw,hw)); Vw+=[ax_[0],ayy[0],az_[0]]
if np.einsum('ij,ij->i',np.cross(Vw[Fw[:,1]]-Vw[Fw[:,0]],Vw[Fw[:,2]]-Vw[Fw[:,0]]),Vw[Fw[:,0]]-Vw.mean(0)).sum()<0: Fw=Fw[:,::-1]
S=pyfqmr.Simplify(); S.setMesh(Vw,Fw); S.simplify_mesh(target_count=3000,aggressiveness=7,preserve_border=False,verbose=0); Vw,Fw,_=S.getMesh(); Vw=Vw.astype(float); Fw=Fw.astype(int)
# la manchita: solo arriba del ala de arriba, con su orilla derechita
g={'np':np}; exec(open(os.path.join(AQUI,'cortes.py')).read(),g); split=g['split']
def fMan(Q): return np.minimum(RMAN-np.hypot(Q[:,0]-MAN[0],Q[:,2]-MAN[1]),(Q[:,1]-YU)*3)
VAL={}; Vw,Fw=split(Vw,Fw,fMan,VAL); rw=np.where(VAL['fMan'][Fw].mean(1)>0,7,6)
Ps=[];Fs=[];Rs=[];o=0
area=np.linalg.norm(np.cross(Vw[Fw[:,1]]-Vw[Fw[:,0]],Vw[Fw[:,2]]-Vw[Fw[:,0]]),axis=1)/2
for ro in (6,7):
  Fr=Fw[rw==ro]; u_,inv=np.unique(Fr,return_inverse=True); Vr=Vw[u_]; Fr=inv.reshape(-1,3)
  T_=max(60,int(int(os.environ.get('TRIA','520'))*area[rw==ro].sum()/area.sum()*(2.5 if ro==7 else 1)))
  S=pyfqmr.Simplify(); S.setMesh(Vr,Fr); S.simplify_mesh(target_count=T_,aggressiveness=7,preserve_border=True,verbose=0); Vr,Fr,_=S.getMesh()
  Ps.append(Vr.astype(float)); Fs.append(Fr.astype(int)+o); Rs.append(np.full(len(Vr),ro)); o+=len(Vr)
Vw=np.concatenate(Ps); Fw=np.concatenate(Fs); Rw=np.concatenate(Rs)
Nw=trimesh.Trimesh(Vw,Fw,process=False).vertex_normals.copy()
Vw=Vw-HOMBRO   # el ala gira desde la bisagra (pegada al cuerpo)
print('ala',len(Vw),'puntos',len(Fw),'triángulos, manchita',int((Rw[Fw[:,0]]==7).sum()))
def empaca(P,N,R,F):
  QS=float(np.abs(P).max())*1.002; buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(np.clip(N,-1,1)*127).astype('i1').tobytes()+R.astype(np.uint8).tobytes()
  buf+=b'\0'*(len(buf)%2); buf+=F.astype('<u2').tobytes(); return {'n':len(P),'f':len(F),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
out={'cuerpo':empaca(P,N,R,NF),'ala':empaca(Vw,Nw,Rw,Fw),'bisagra':HOMBRO.round(4).tolist(),'largo':round(float(Vw[:,0].max()),3),'antena':[round(float(_ANTB[1]),3),round(float(_ANTB[2]),3)]}
json.dump(out,open('out/mariposa.json','w')); print('bytes',len(out['cuerpo']['b'])+len(out['ala']['b']))
