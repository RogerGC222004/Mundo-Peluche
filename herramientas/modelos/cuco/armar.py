# Arma las piezas de Cuco (caparazón, panza, piel con cuello+cabeza, patas, colita, garritas, sonrisa) como mallas suaves con sus UV y sus «huesos».
# Uso: python3 armar.py  → out/cuco.npz
import sys,os,time; sys.path.insert(0,'/tmp/cuco')
import numpy as np
from scipy import ndimage as ndi
from skimage import measure
import pyfqmr
from formas import *
OUT='/tmp/cuco/out'; os.makedirs(OUT,exist_ok=True)
T0=time.time()
def log(*a): print('%5.1fs'%(time.time()-T0),*a,flush=True)

from armar_util import *
P={}   # piezas: nombre -> dict(v,f,n,uv[,bi,bw])
# ---------------- caparazón ----------------
R=Rejilla((-6.0,2.3,-7.4),(6.0,7.2,7.4),.05); X,Y,Z=R.mesh()
hw=HW(Z); ye=Ye_s(Z); top=capa_top(X,Z)
occ=(np.abs(X)<hw)&(Z>Z0)&(Z<Z1)&(Y>=ye)&(Y<=top)
Ccap=Campo(R,sdf_suave(occ,R.h,r=.16,sig=1.2)); del X,Y,Z,occ
v,f,n=malla(Ccap,2000); log('caparazón',len(v),len(f))
# UV: desde la punta del caparazón, por largo de camino sobre la tela hasta la orilla (así las placas de la orilla no se aplastan)
ZA=float(np.linspace(-2,2,81)[np.argmax(Ytop_s(np.linspace(-2,2,81)))])
UVC=(.5,.472); RING=(.438,.455)   # centro y radio de la orillita amarilla en la imagen del caparazón (la de IA; la de siempre se dibuja igual)
def borde(th):   # distancia del centro a la orilla en la dirección th (en el plano x-z)
  lo_,hi_=np.zeros_like(th),np.full_like(th,9.)
  for _ in range(40):
    m=(lo_+hi_)/2; x=m*np.sin(th); z=ZA+m*np.cos(th); ins=(np.abs(x)<HW(z))&(z>Z0)&(z<Z1)
    lo_=np.where(ins,m,lo_); hi_=np.where(ins,hi_,m)
  return lo_
def arco(th,d):
  t=np.linspace(0,1,120)[None,:]*d[:,None]; x=t*np.sin(th)[:,None]; z=ZA+t*np.cos(th)[:,None]; y=capa_top(x,z)
  seg=np.sqrt(np.diff(t,axis=1)**2+np.diff(y,axis=1)**2); return seg.sum(1)
dx=v[:,0]; dz=v[:,2]-ZA; th=np.arctan2(dx,dz); d=np.hypot(dx,dz); Rb=borde(th)
sv=np.clip(arco(th,np.minimum(d,Rb))/np.maximum(arco(th,Rb),1e-6),0,1)
abajo=(n[:,1]<-.25)|(v[:,1]<Ye_s(v[:,2])+.06); sv=np.where(abajo,.985,sv)
# dirección en la imagen: como antes (la cabeza hacia abajo de la imagen, x hacia la derecha)
q=np.stack([np.sin(th),np.cos(th)],1)
uv=np.stack([UVC[0]+sv*RING[0]*q[:,0], UVC[1]-sv*RING[1]*q[:,1]],1)
P['caparazon']=dict(v=v,f=f,n=n,uv=uv)
# ---------------- panza ----------------
R=Rejilla((-5.0,1.2,-6.7),(5.0,4.3,7.3),.05); X,Y,Z=R.mesh()
occ=(panza_rho(X,Z)<1)&(Y>=panza_bot(X,Z))&(Y<=panza_top(Z))
Cpan=Campo(R,sdf_suave(occ,R.h,r=.12,sig=1.2)); del X,Y,Z,occ
v,f,n=malla(Cpan,700); log('panza',len(v),len(f))
uv=np.stack([.5+v[:,0]/(2*PW*1.03), .5+v[:,2]/(2*PF*1.03)],1)
P['panza']=dict(v=v,f=f,n=n,uv=uv)

# ---------------- piel: cuello + cabeza ----------------
R=Rejilla((-3.2,2.2,NZ0-.3),(3.2,6.5,NZ1+.25),.04); X,Y,Z=R.mesh()
yc=(LO(Z)+HI(Z))/2; ry=(HI(Z)-LO(Z))/2; rx=HWN(Z); ne=NEXP(Z)
occ=(superel(X,Y-yc,rx,ry,ne)<=1)&(Z>=NZ0)&(Z<=NZ1)
# chichoncitos donde van los ojos (el párpado de peluche alrededor del ojo)
for sd in (-1,1):
  a=np.radians(OJO['ang']); d=np.array([sd*np.sin(a),0,np.cos(a)]); c=np.array([sd*OJO['x'],OJO['y'],OJO['z']])-d*.45
  occ|=((X-c[0])**2+(Y-c[1])**2+(Z-c[2])**2)<.56**2
Cneck=Campo(R,sdf_suave(occ,R.h,r=.2,sig=1.3)); del X,Y,Z,occ
v,f,n=malla(Cneck,2100); log('cuello+cabeza',len(v),len(f))
P['cuello']=dict(v=v,f=f,n=n)
# ---------------- patas ----------------
def pata_campo(PT,zmin,zmax):
  (fx0,fx1,fz0,fz1),y0,y1=PT
  R=Rejilla((2.2,-.2,zmin),(6.9,3.75,zmax),.04); X,Y,Z=R.mesh()
  yy=np.clip(Y,y0,y1); cx=(fx0(yy)+fx1(yy))/2; cz=(fz0(yy)+fz1(yy))/2; rx=(fx1(yy)-fx0(yy))/2; rz=(fz1(yy)-fz0(yy))/2
  k=np.sqrt(np.clip(1-((Y-y1)/.55)**2,0,1)); k=np.where(Y>y1,k,1.)   # arriba se cierra redondito (queda bajo la orilla)
  cx=np.where(Y>y1,cx-.25*(Y-y1)/.55,cx)
  occ=(superel(X-cx,Z-cz,rx*k,rz*k,2.3)<=1)&(Y>=0)&(Y<=y1+.55)
  return Campo(R,sdf_suave(occ,R.h,r=.18,sig=1.3)),(y0,y1)
Cpd,(pd0,pd1)=pata_campo(PATA_DEL,2.4,7.0); v,f,n=malla(Cpd,520); P['pata_del']=dict(v=v,f=f,n=n); log('pata del',len(v),len(f))
Cpt,(pt0,pt1)=pata_campo(PATA_TRAS,-6.7,-2.0); v,f,n=malla(Cpt,520); P['pata_tras']=dict(v=v,f=f,n=n); log('pata tras',len(v),len(f))
# ---------------- colita ----------------
R=Rejilla((-1.0,1.6,-8.8),(1.0,3.7,-5.6),.03); X,Y,Z=R.mesh()
zz=np.clip(Z,TZ0,-6.6); yc=(TLO(zz)+THI(zz))/2; ry=(THI(zz)-TLO(zz))/2; rx=THW(zz)
occ=(superel(X,Y-yc,rx,ry,2.)<=1)&(Z>=TZ0)&(Z<=-5.9)
Ccol=Campo(R,sdf_suave(occ,R.h,r=.06,sig=1.2)); del X,Y,Z,occ
v,f,n=malla(Ccol,220); P['cola']=dict(v=v,f=f,n=n); log('colita',len(v),len(f))
np.savez(f'{OUT}/campos.npz',ZA=ZA)
import pickle; pickle.dump({k:{kk:np.asarray(vv) for kk,vv in d.items()} for k,d in P.items()},open(f'{OUT}/piezas.pkl','wb'))
pickle.dump(dict(Cneck=(Cneck.R.lo,Cneck.R.h,Cneck.d),Cpd=(Cpd.R.lo,Cpd.R.h,Cpd.d),Cpt=(Cpt.R.lo,Cpt.R.h,Cpt.d),Ccap=(Ccap.R.lo,Ccap.R.h,Ccap.d),Cpan=(Cpan.R.lo,Cpan.R.h,Cpan.d)),open(f'{OUT}/campos.pkl','wb'))
log('listo')
