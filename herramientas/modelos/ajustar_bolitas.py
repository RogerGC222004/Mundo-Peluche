# ajusta un conejito hecho de bolitas (elipsoides) para que sus siluetas de frente, perfil y arriba coincidan con la referencia
import cv2,numpy as np,json,time
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
M=json.load(open('/tmp/cj2/meta.json')); HW=1.15
F=cv2.imread('/tmp/cj2/m_frente.png',0)>0; S=cv2.imread('/tmp/cj2/m_perfil_der.png',0)>0; T=cv2.imread('/tmp/cj2/m_arriba.png',0)>0
sF,sS,cxF,cxT,Fh,Sh,Sw,Th,L=M['sF'],M['sS'],M['cxF'],M['cxT'],M['Fh'],M['Sh'],M['Sw'],M['Th'],M['L']; sTz=L/Th
g=.009
xs=np.arange(-.38,.38,g); ys=np.arange(0,1.16,g); zs=np.arange(-.52,.52,g)
def samp(Mk,u,v):
  u=np.round(u).astype(int); v=np.round(v).astype(int); ok=(u>=0)&(u<Mk.shape[1])&(v>=0)&(v<Mk.shape[0]); o=np.zeros(u.shape,bool); o[ok]=Mk[v[ok],u[ok]]; return o
XF,YF=np.meshgrid(xs,ys); RF=samp(F,XF/sF+cxF,Fh-YF/sF)
ZS,YS=np.meshgrid(zs,ys); RS=samp(S,ZS/sS+Sw/2,Sh-YS/sS)
XT,ZT=np.meshgrid(xs,zs); RT=samp(T,-XT/sF+cxT,Th-(ZT/sTz+Th/2))
# vistas: puntos de inicio de los rayos y dirección
VIEWS=[(np.stack([XF,YF,np.full_like(XF,5)],-1),np.array([0,0,-1.]),RF),(np.stack([np.full_like(ZS,-5),YS,ZS],-1),np.array([1.,0,0]),RS),(np.stack([XT,np.full_like(XT,5),ZT],-1),np.array([0,-1.,0]),RT)]
NAMES=['cabeza','cuerpo','pecho','cola','anca','pata_atras','pata_adelante','cachete','oreja','oreja_doblada','punta_doblada']
CEN={'cabeza','cuerpo','pecho','cola'}; PAIR={'anca','pata_atras','pata_adelante','cachete'}; EAR={'oreja','oreja_doblada','punta_doblada'}
init={'cabeza':[.56,.28,.22,.23,.2,0],'cuerpo':[.3,-.06,.2,.21,.32,0],'pecho':[.33,.17,.15,.18,.14,0],'cola':[.36,-.43,.07,.07,.07,0],
 'anca':[.16,.23,-.2,.11,.17,.2,0,0,0],'pata_atras':[.2,.05,-.17,.07,.05,.13,0,0,0],'pata_adelante':[.1,.12,.2,.06,.13,.06,0,0,0],'cachete':[.1,.5,.32,.12,.12,.12,0,0,0],
 'oreja':[-.14,.96,.19,.075,.2,.032,0,0,.1],'oreja_doblada':[.12,.88,.19,.07,.13,.032,0,0,-.1],'punta_doblada':[.2,.965,.295,.07,.123,.03,-1.336,.169,-2.527]}
SZ={n:len(init[n]) for n in NAMES}; OFF={}; o=0
for n in NAMES: OFF[n]=o; o+=SZ[n]
x0=np.array(sum([init[n] for n in NAMES],[]),float)
def part(n,x):
  p=x[OFF[n]:OFF[n]+SZ[n]]
  if n in CEN: return np.array([0,p[0],p[1]]),np.abs(p[2:5])+.01,np.array([p[5],0,0])
  return p[:3],np.abs(p[3:6])+.01,p[6:9]
def parts(x):
  out=[]
  for n in NAMES:
    c,r,e=part(n,x); out.append((c,r,e))
    if n in PAIR: out.append((c*np.array([-1,1,1]),r,e*np.array([1,-1,-1])))
  return out
def reg(x):
  pen=0
  for n in NAMES:
    c,r,e=part(n,x)
    if n in EAR: continue
    pen+=.02*max(0,r.max()/r.min()-2.2)**2
    if n in PAIR: pen+=.004*(e[1]**2+e[2]**2)+.002*e[0]**2
    if n=='cabeza': pen+=.05*max(0,.17-r.min())**2*100
  return pen
def render(x,k=10.):
  res=[]
  for P0,d,R in VIEWS:
    acc=np.zeros(P0.shape[:2])
    for c,r,e in parts(x):
      Rm=Rot.from_euler('XYZ',e).as_matrix(); A=(Rm.T)/r[:,None]
      o=(P0-c)@A.T; u=A@d; uu=u@u
      d2=(o*o).sum(-1)-((o@u)**2)/uu
      acc=np.maximum(acc,1/(1+np.exp(np.clip(-k*(1-d2),-50,50))))
    res.append((acc,R))
  return res
def loss(x):
  l=0
  for acc,R in render(x):
    inter=(acc*R).sum(); uni=(acc+R-acc*R).sum(); l+=1-inter/uni
  return l/3+reg(x)
def iou(x):
  return [round(float(((acc>.5)&R).sum()/(((acc>.5)|R).sum())),3) for acc,R in render(x,40)]
print('inicio',round(loss(x0),4),iou(x0)); t=time.time()
best=x0
for it in range(3):
  r=minimize(loss,best,method='Powell',options={'maxfev':12000,'xtol':1e-3,'ftol':1e-5}); best=r.x
  print('vuelta',it,round(r.fun,4),iou(best),round(time.time()-t),'s')
json.dump({n:{'c':[round(float(v),4) for v in part(n,best)[0]],'r':[round(float(v),4) for v in part(n,best)[1]],'e':[round(float(v),4) for v in part(n,best)[2]]} for n in NAMES},open('fit.json','w'),indent=0)
for (acc,R),nm in zip(render(best,40),['frente','lado','arriba']):
  vis=np.zeros(R.shape+(3,),np.uint8); vis[R]=(0,0,200); vis[acc>.5]+=np.array([0,180,0],np.uint8); cv2.imwrite('fit_'+nm+'.png',cv2.resize(vis[::-1] if nm!='arriba' else vis[::-1],None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST))
