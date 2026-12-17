import json,numpy as np
from scipy.spatial.transform import Rotation as Rot
d=json.load(open('fit.json'))
P=[]
def add(name,c,r,e,col,mirror=False):
  P.append((name,np.array(c,float),np.array(r,float),np.array(e,float),col))
  if mirror: P.append((name,np.array(c)*[-1,1,1],np.array(r,float),np.array(e)*[1,-1,-1],col))
PAIR={'anca','pata_atras','pata_adelante','cachete'}
for n,v in d.items():
  col='#ffffff' if n=='cola' else 'A'
  add(n,v['c'],v['r'],v['e'],col,n in PAIR)
body=[p for p in P]
def inside(pt):
  for n,c,r,e,col in body:
    q=Rot.from_euler('XYZ',e).as_matrix().T@(pt-c)/r
    if q@q<=1: return True
  return False
def inside_many(pts):
  ok=np.zeros(len(pts),bool)
  for n,c,r,e,col in body:
    if n in ('oreja','oreja_doblada','punta_doblada'): continue
    Rm=Rot.from_euler('XYZ',e).as_matrix(); q=(pts-c)@Rm/r; ok|=(q*q).sum(1)<=1
  return ok
# piso: lo más bajo de la unión
lo=min(c[1]-np.abs(Rot.from_euler('XYZ',e).as_matrix()@np.diag(r)).max(0)[1]*0+0 for n,c,r,e,col in body)  # aproximado abajo
ys=np.linspace(-.1,.3,401); minY=None
for y in ys:
  g=np.stack(np.meshgrid(np.linspace(-.4,.4,81),[y],np.linspace(-.5,.5,101),indexing='ij'),-1).reshape(-1,3)
  if inside_many(g).any(): minY=y; break
print('piso en y',minY)
shift=np.array([0,-minY,0])
def surf_z(x,y):
  for z in np.linspace(.7,-.2,901):
    if inside_many(np.array([[x,y,z]]))[0]: return z
ex,ey=.12,.55; ez=surf_z(ex,ey-shift[1]*0+minY*0)
# ojo y nariz (coordenadas antes de bajar), luego se bajan junto con todo
ez=surf_z(ex,ey+minY); nz=surf_z(0,.51+minY)
print('cara z ojo',ez,'nariz',nz)
# costura: el contorno exacto del corte en x=0 (marching squares), empujado tantito hacia afuera
from skimage import measure
zz=np.linspace(-.6,.6,481); yy=np.linspace(-.05,1.0,421); Zg,Yg=np.meshgrid(zz,yy)
pts=np.stack([np.zeros(Zg.size),Yg.ravel(),Zg.ravel()],1); occ=inside_many(pts).reshape(Zg.shape).astype(float)
from scipy import ndimage
occ=ndimage.gaussian_filter(occ,1)
cs=measure.find_contours(occ,.5); C=max(cs,key=len)
yv=np.interp(C[:,0],np.arange(len(yy)),yy); zv=np.interp(C[:,1],np.arange(len(zz)),zz)
P2=np.stack([zv,yv],1); n=len(P2); out=[]
for k in range(n):
  t=P2[(k+2)%n]-P2[(k-2)%n]; nr=np.array([t[1],-t[0]]); nr/=np.linalg.norm(nr)+1e-9
  # hacia afuera: el punto empujado debe quedar fuera
  q=P2[k]+nr*.006; qq=P2[k]-nr*.006
  if inside_many(np.array([[0,q[1],q[0]]]))[0] and not inside_many(np.array([[0,qq[1],qq[0]]]))[0]: nr=-nr
  out.append(P2[k]+nr*.004)
out=np.array(out); pieces=[];cur=[]
for p in out:
  if p[1]-minY>.13: cur.append(p)
  elif cur: pieces.append(cur); cur=[]
if cur: pieces.append(cur)
if len(pieces)>1 and out[0][1]-minY>.13 and out[-1][1]-minY>.13: pieces[0]=pieces[-1]+pieces[0]; pieces.pop()
seamJS=[[[round(float(p[0]),3),round(float(p[1]-minY),3)] for p in pc[::4]] for pc in pieces if len(pc)>8]
f=lambda v:','.join(('%.3f'%x).rstrip('0').rstrip('.').replace('0.','.',1) if abs(x)<1 else ('%.3f'%x) for x in v)
def fmt(v): return ','.join(('%.3f'%x).replace('-0.','-.').replace('0.','.') if abs(x)<1 else '%.3f'%x for x in v)
parts=[]
for n,c,r,e,col in P:
  c=c+shift; cc="'#ffffff'" if col=='#ffffff' else 'A'
  parts.append("['s',%s,%s,%s,%s]"%(cc,fmt(c),fmt(r),fmt(e)))
  if n in ('oreja','oreja_doblada','punta_doblada'):
    Rm=Rot.from_euler('XYZ',e).as_matrix(); zl=Rm[:,2]; sgn=1 if n!='punta_doblada' else (-1 if zl[1]>0 else 1)
    pc=c+Rm@np.array([0,-.01,sgn*r[2]*.7]); parts.append("['s',B,%s,%s,%s]"%(fmt(pc),fmt([r[0]*.62,r[1]*.74,r[2]*.35]),fmt(e)))
  if n in ('pata_atras','pata_adelante'):
    Rm=Rot.from_euler('XYZ',e).as_matrix(); ext=np.abs(Rm@np.diag(r)).max(1)
    # planta: un disquito rosa pegado al piso, debajo de la patita
    parts.append("['s',B,%s,%s]"%(fmt([c[0],max(.006,c[1]-ext[1]+.008),c[2]]),fmt([ext[0]*.78,.01,ext[2]*.72])))
parts.append("['c',B,0,%s,%s,.03,.032,.017,3.142,0,0]"%(fmt([.51]),fmt([nz+.004])))
print('partes',len(parts))
js={'parts':'['+','.join(parts)+']','eyes':[ex,round(.55,3),round(float(ez-.008),3),.055],'seam':seamJS}
json.dump(js,open('js.json','w')); print(js['eyes']); print([len(p) for p in seamJS])
