# Huesos (bolitas) ajustados al mapa de partes por color en las 6 vistas. Se corre en la carpeta donde mapa_partes.py dejó los C_<vista>.npy:
#   gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o librl.so pintor_partes.c   (una vez, junto a este archivo)
#   OMP_NUM_THREADS=2 python3 ajustar_huesos.py 8     → huesos.json (y best3.npy para seguir después con RESUME=best3.npy)
# Las partes (PARTS) y su arranque son las del conejito: para otro animal se cambian.
import numpy as np,json,time,ctypes as ct,sys,os
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
HW=1.15; DS=int(sys.argv[1]) if len(sys.argv)>1 else 4
MAP={0:0,1:1,2:2,3:2,4:1,5:1,6:6,7:7,8:8,9:9,10:10,11:-1,12:12}
lut=np.zeros(13,int)
for k,v in MAP.items(): lut[k]=v
L={n:lut[np.load(f'C_{n}.npy').astype(int)] for n in ['frente','atras','perfil_der','perfil_izq','arriba','abajo']}
Lf,Ls=L['frente'],L['perfil_der']; s=HW/Lf.shape[0]; sS=HW/Ls.shape[0]; LEN=Ls.shape[1]*sS
def cx(M):
  rows=M[int(M.shape[0]*.45):]; xs=np.where((rows!=0).any(0))[0]; return (xs.min()+xs.max())/2
PARTS=[('cabeza',1,'c'),('cachete',1,'p'),('frente_cab',1,'c'),('pecho',6,'c'),('cuerpo',7,'c'),('lomo',7,'c'),('cola',12,'c'),('anca',9,'p'),('pata_del',8,'p'),('mano',8,'p'),('pie_tras',10,'p'),
       ('oreja',2,'e'),('oreja_doblada',2,'e'),('punta_doblada',2,'e')]
LABS=[1,2,6,7,8,9,10,12]; LI={l:i for i,l in enumerate(LABS)}
def set_ds(ds):
  global DS,VIEWS,P0,Dd,RR,NPX
  DS=ds; VIEWS=[]
  def view(M,fn,d):
    h,w=M.shape; vv,uu=np.mgrid[0:h:DS,0:w:DS]; VIEWS.append((fn(uu.astype(float),vv.astype(float),h,w),np.array(d,float),M[::DS,::DS]))
  c1=cx(L['frente']); view(L['frente'],lambda u,v,h,w:np.stack([(u-c1)*s,(h-v)*s,np.full(u.shape,5.)],-1),[0,0,-1])
  c2=cx(L['atras']); view(L['atras'],lambda u,v,h,w:np.stack([-(u-c2)*s,(h-v)*s,np.full(u.shape,-5.)],-1),[0,0,1])
  view(L['perfil_der'],lambda u,v,h,w:np.stack([np.full(u.shape,-5.),(h-v)*HW/h,(u-w/2)*HW/h],-1),[1,0,0])
  view(L['perfil_izq'],lambda u,v,h,w:np.stack([np.full(u.shape,5.),(h-v)*HW/h,-(u-w/2)*HW/h],-1),[-1,0,0])
  c5=cx(L['arriba']); view(L['arriba'],lambda u,v,h,w:np.stack([-(u-c5)*s,np.full(u.shape,5.),(h/2-v)*LEN/h],-1),[0,-1,0])
  c6=cx(L['abajo']); view(L['abajo'],lambda u,v,h,w:np.stack([(u-c6)*s,np.full(u.shape,-5.),(h/2-v)*LEN/h],-1),[0,1,0])
  # datos para C
  P0=np.ascontiguousarray(np.concatenate([P.reshape(-1,3) for P,_,_ in VIEWS]),float)
  Dd=np.ascontiguousarray(np.stack([d for _,d,_ in VIEWS]),float)
  def rl(R):
    R=R.ravel(); out=np.full(R.shape,-1,np.int32); out[R==-1]=-2
    for l,i in LI.items(): out[R==l]=i
    return out
  RR=np.ascontiguousarray(np.concatenate([rl(R) for _,_,R in VIEWS]),np.int32)
  NPX=np.array([R.size for _,_,R in VIEWS],np.int32)
  o=int(NPX[:4].sum()); seg=RR[o:]; seg[seg==LI[2]]=-3
set_ds(DS)
lib=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'librl.so')); lib.render_loss.restype=ct.c_double
dp=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_double)); ip=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_int))
def ext(M,lab,half=None):
  m=(M==lab)
  if half is not None: m=m&((np.arange(M.shape[1])>cx(M))[None,:])
  ys,xs=np.where(m); return xs.min(),xs.max(),ys.min(),ys.max()
init={}
for n,lab,t in PARTS:
  if t=='e': continue
  src=L['frente'] if (L['frente']==lab).any() else L['atras']; h=src.shape[0]
  a,b,_,_=ext(src,lab,1 if t=='p' else None); x0,x1=(a-cx(src))*s,(b-cx(src))*s
  if src is L['atras']: x0,x1=-x1,-x0
  a,b,yt,yb=ext(Ls,lab); z0,z1=(a-Ls.shape[1]/2)*sS,(b-Ls.shape[1]/2)*sS; ya,yb2=(Ls.shape[0]-yb)*sS,(Ls.shape[0]-yt)*sS
  cxx=(x0+x1)/2; rx=(x1-x0)/2 if t=='p' else max(abs(x0),abs(x1))
  cyy=(ya+yb2)/2; ry=(yb2-ya)/2; czz=(z0+z1)/2; rz=(z1-z0)/2
  init[n]=[cyy,czz,rx,ry,rz,0] if t=='c' else [cxx,cyy,czz,rx,ry,rz,0,0,0]
hc=init['cabeza']; init['cachete']=[.12,hc[0]-.07,hc[1]+.1,.12,.1,.11,0,0,0]; init['frente_cab']=[hc[0]+.03,hc[1]+.05,hc[2]*.8,hc[3]*.8,hc[4]*.8,0]
lc=init['cuerpo']; init['lomo']=[lc[0]+.03,lc[1]-.12,lc[2]*.9,lc[3]*.9,lc[4]*.6,0]
pd=init['pata_del']; init['mano']=[pd[0],pd[1]-pd[4]*.6,pd[2]+.02,pd[3]*.8,pd[4]*.45,pd[5]*.8,0,0,0]; init['pata_del']=[pd[0],pd[1]+pd[4]*.2,pd[2]-.01,pd[3]*.7,pd[4]*.75,pd[5]*.6,0,0,0]
init['oreja']=[-.14,.95,.22,.08,.2,.045,0,0,.25]; init['oreja_doblada']=[.1,.86,.22,.07,.12,.045,0,0,-.3]; init['punta_doblada']=[.2,1.0,.22,.06,.09,.04,0,0,-1.3]
OFF={};o=0
for n,_,t in PARTS: OFF[n]=o; o+=len(init[n])
def part(n,t,x):
  p=x[OFF[n]:OFF[n]+len(init[n])]
  if t=='c': return np.array([0,p[0],p[1]]),np.abs(p[2:5])+.01,np.array([p[5],0,0])
  return p[:3].copy(),np.abs(p[3:6])+.01,p[6:9].copy()
def allparts(x):
  out=[]
  for n,lab,t in PARTS:
    c_,r,e=part(n,t,x); out.append((n,lab,c_,r,e))
    if t=='p': out.append((n+'_b',lab,c_*np.array([-1,1,1]),r,e*np.array([1,-1,-1])))
  return out
def pack(x):
  ps=allparts(x); C=np.array([p[2] for p in ps]); A=np.array([(Rot.from_euler('XYZ',p[4]).as_matrix().T/p[3][:,None]) for p in ps]); li=np.array([LI[p[1]] for p in ps],np.int32)
  return np.ascontiguousarray(C,float),np.ascontiguousarray(A,float),li,len(ps)
INIT0={}
def reg(x):
  pen=0
  for n,lab,t in PARTS:
    c_,r,e=part(n,t,x)
    if lab!=2: pen+=.02*max(0,r.max()/r.min()-2.8)**2
    if t=='p': pen+=.003*(e[1]**2+e[2]**2)
    Rm=Rot.from_euler('XYZ',e).as_matrix(); ext=np.sqrt(((Rm*r[None,:])**2).sum(1))
    pen+=20*max(0,ext[1]-c_[1]-.01)**2+20*sum(max(0,v)**2 for v in [abs(c_[0])-.4,c_[1]-1.2,-c_[1],abs(c_[2])-.6])+20*max(0,r.max()-.45)**2
    if n in INIT0: pen+=.3*((c_-INIT0[n])**2).sum()
  return pen
def loss(x,k=12.,tau=.015,pred=None,pv=None):
  C,A,li,ne=pack(x)
  return lib.render_loss(ne,dp(C),dp(A),ip(li),len(LABS),len(VIEWS),ip(NPX),dp(P0),dp(Dd),ip(RR),ct.c_double(k),ct.c_double(tau),ip(pred) if pred is not None else None,dp(pv) if pv is not None else None)
def score(x):
  pred=np.zeros(RR.size,np.int32); loss(x,40,.004,pred); out=[];o=0
  for n_ in NPX:
    p=pred[o:o+n_]; r=RR[o:o+n_]; ok=((r==-2)&(p>=0))|(p==r); u=(r!=-1)|(p!=-1); out.append(round(float(ok[u].mean()),3)); o+=n_
  return out,pred
if __name__=='__main__':
  import os
  if os.environ.get('RESUME'):
    old=[p for p in PARTS if p[0]!='mano']; v=np.load(os.environ['RESUME']); o=0
    for n,_,t in old:
      k=len(init[n])
      if n!='pata_del': init[n]=list(v[o:o+k])
      o+=k
  x0=np.array(sum([init[n] for n,_,_ in PARTS],[]),float)
  for n,_,t in PARTS: INIT0[n]=part(n,t,x0)[0]
  f=lambda x:loss(x)+reg(x)
  t0=time.time(); f(x0); print('una evaluación',round((time.time()-t0)*1000,1),'ms')
  print('inicio',round(f(x0),4),score(x0)[0],flush=True); best=x0
  for it,ds in enumerate([8,6,4]):
    set_ds(ds)
    r=minimize(f,best,method='Powell',options={'maxfev':20000,'xtol':1e-4,'ftol':1e-6}); best=r.x
    print('vuelta',it,round(r.fun,4),score(best)[0],round(time.time()-t0),'s',flush=True); np.save('best3.npy',best)
  out=[]
  for n,lab,t in PARTS:
    c_,r,e=part(n,t,best); out.append({'n':n,'lab':lab,'t':t,'c':c_.round(4).tolist(),'r':r.round(4).tolist(),'e':e.round(4).tolist()})
  json.dump(out,open('huesos.json','w'),indent=0)
