# utilidades de voxeles para armar las piezas de Cuco
import numpy as np
from scipy import ndimage as ndi
from skimage import measure
import pyfqmr
# ---------------- utilidades de voxeles ----------------
class Rejilla:
  def __init__(s,lo,hi,h):
    s.lo=np.array(lo,float); s.h=h; s.n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1
    s.ax=[s.lo[i]+np.arange(s.n[i])*h for i in range(3)]
  def mesh(s): return np.meshgrid(*s.ax,indexing='ij')
def sdf_occ(occ,h):
  din=ndi.distance_transform_edt(occ); dout=ndi.distance_transform_edt(~occ)
  return np.where(occ,-(din-.5),dout-.5).astype(np.float32)*h
def sdf_suave(occ,h,r=0.,cierre=0.,sig=1.):
  if cierre>0: occ=sdf_occ(occ,h)<cierre; occ=~(sdf_occ(~occ,h)<cierre)   # rellena rinconcitos (curvita entre piezas)
  d=sdf_occ(occ,h)
  if r>0: d=sdf_occ(d<-r,h)-r   # orillas redonditas (radio r)
  return ndi.gaussian_filter(d,sig).astype(np.float32)
class Campo:
  def __init__(s,R,d):
    s.R=R; s.d=d; s.g=np.gradient(d,R.h)
  def _ix(s,P): return ((P-s.R.lo)/s.R.h).T
  def val(s,P): return ndi.map_coordinates(s.d,s._ix(P),order=1,mode='nearest')
  def grad(s,P): return np.stack([ndi.map_coordinates(g,s._ix(P),order=1,mode='nearest') for g in s.g],-1)
  def pegar(s,P,it=3):
    for _ in range(it):
      g=s.grad(P); d=s.val(P); P=P-(d/np.maximum((g*g).sum(1),1e-6))[:,None]*g
    return P
  def normal(s,P):
    g=s.grad(P); return g/np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]
def malla(C,tri):
  v,f,_,_=measure.marching_cubes(C.d,0.,spacing=(C.R.h,)*3); v=v+C.R.lo
  import fast_simplification as fs
  c0=v.mean(0); v,f=fs.simplify(((v-c0)*.2).astype(np.float32),f.astype(np.int32),target_count=tri); v=C.pegar(v.astype(float)/.2+c0); n=C.normal(v)   # (centrada y chiquita: el simplificador usa errores fijos y con piezas grandes se detiene antes)
  fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
  if (fn*n[f].mean(1)).sum()<0: f=f[:,::-1]   # que los triángulos miren hacia afuera
  return v,f.astype(np.int64),n
def superel(a,b,ra,rb,n): return (np.abs(a)/np.maximum(ra,1e-4))**n+(np.abs(b)/np.maximum(rb,1e-4))**n

def R_from(lo,h,d):
  R=Rejilla.__new__(Rejilla); R.lo=np.array(lo,float); R.h=h; R.n=np.array(d.shape); R.ax=[R.lo[i]+np.arange(R.n[i])*h for i in range(3)]; return Campo(R,d)
