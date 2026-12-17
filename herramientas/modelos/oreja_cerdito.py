# orejitas del cerdito: flapita con base ancha pegada al lado de la cabeza, que sale hacia afuera y adelante y se dobla hacia abajo (medidas del mapa)
import numpy as np
from scipy.spatial.transform import Rotation as Rot
from scipy.spatial import cKDTree
OREJA=dict(base=(.2,.85,.15), tip=(.45,.9,.36), basedir=(.15,-.25,-.07), ancho=.125, grosor=.028, adentro=.45, doblez_s=.07, doblez_l=.07, doblez_ang=45)
def oreja_marco(O):
  base=np.array(O['base']); tip=np.array(O['tip']); u0=tip-base; L=np.linalg.norm(u0); u0/=L
  b=np.array(O['basedir'],float); b/=np.linalg.norm(b); v0=b-(b@u0)*u0; v0/=np.linalg.norm(v0); n0=np.cross(u0,v0)
  if n0[2]-n0[1]<0: v0=-v0; n0=-n0   # la cara de adentro (rosa) mira al frente y hacia abajo
  a=L/2*(1+O['adentro'])/1.0; c=tip-u0*a   # el centro: la punta queda en la punta; la base se mete un poquito en la cabeza
  return c,np.array([O['ancho'],a,O['grosor']]),np.stack([v0,u0,n0],1)
def cadena(c,r,Rm,O,M=200):
  v0,u0,n0=Rm[:,0],Rm[:,1],Rm[:,2]; a=r[1]; ss=np.linspace(-a,a,M); ds=ss[1]-ss[0]; th=np.radians(O['doblez_ang'])
  S=[];V=[];U=[];NN=[]; p=c-u0*a
  for s in ss:
    t=np.clip((s-(O['doblez_s']-O['doblez_l']/2))/O['doblez_l'],0,1); t=t*t*(3-2*t); Rb=Rot.from_rotvec(v0*th*t).as_matrix()
    v,u,n=Rb@v0,Rb@u0,Rb@n0; S.append(p.copy()); V.append(v); U.append(u); NN.append(n); p=p+u*ds
  S,V,U,NN=map(np.array,(S,V,U,NN)); return (S,V,U,NN,ss,a)
def hacer(O=OREJA):
  c,r,R=oreja_marco(O); Mx=np.diag([-1.,1,1]); out={}
  for nm,cc,RR in [('oreja',c,R),('oreja_b',c*[-1,1,1],Mx@R@Mx)]:
    sp=cadena(cc,r,RR,O)
    # el doblez debe ir hacia abajo: si la punta subió, se dobla al revés
    if sp[2][-1][1]>sp[2][0][1]: O2=dict(O); O2['doblez_ang']=-O['doblez_ang']; sp=cadena(cc,r,RR,O2)
    out[nm]=(cc,r,RR,sp,cKDTree(sp[0]))
  return out
def bent(P,e):
  S,V,U,NN,ss,a=e[3]; j=e[4].query(P)[1]; D=P-S[j]
  return np.stack([(D*V[j]).sum(1),ss[j]+(D*U[j]).sum(1),(D*NN[j]).sum(1)],1)
