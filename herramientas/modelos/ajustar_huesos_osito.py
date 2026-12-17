# Huesos del osito ajustados a su mapa de partes (6 vistas), con el pintor en C (librl.so junto a este archivo, ver ajustar_huesos.py).
# Se corre en la carpeta donde quedó seg/C_<vista>.npy (mapa_partes.py mapa.jpg seg). PASOS=8,6,4 (tamaños), RESUME=best.npy para seguir.
import numpy as np,json,time,ctypes as ct,sys,os
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
HW=1.2
MAP={0:0,1:1,2:2,3:2,4:1,5:13,6:6,7:7,8:8,9:9,10:-1,11:-1,12:12,13:13}
lut=np.zeros(14,int)
for k,v in MAP.items(): lut[k]=v
VN=['frente','atras','perfil_der','perfil_izq','arriba','abajo']; WV=np.array([1,1,1,1,.15,.15])   # arriba y abajo cuentan la mitad (la IA las dibuja menos parejas)
L={n:lut[np.load(f'seg/C_{n}.npy').astype(int)] for n in VN}
Lf,Ls=L['frente'],L['perfil_der']; s=HW/Lf.shape[0]; sS=HW/Ls.shape[0]; LEN=Ls.shape[1]*sS
def cx(M):
  rows=M[int(M.shape[0]*.45):]; xs=np.where((rows!=0).any(0))[0]; return (xs.min()+xs.max())/2
def headbox(M):
  m=(M==1)|(M==13); ys,xs=np.where(m); return xs.min(),xs.max(),ys.min(),ys.max()
# arriba y abajo: la escala sale de la cabeza (ancho como de frente, largo como de perfil)
a,b,_,_=headbox(Lf); HWID=(b-a)*s; a,b,_,_=headbox(Ls); HLEN=(b-a)*sS; HZ0=((a+b)/2-Ls.shape[1]/2)*sS
TB={}
for n in ['arriba','abajo']:
  M=L[n]; a,b,c_,d=headbox(M); TB[n]=(HWID/(b-a), HLEN/(d-c_), (a+b)/2, (c_+d)/2)
def set_ds(ds):
  global DS,VIEWS,P0,Dd,RR,NPX
  DS=ds; VIEWS=[]
  def view(M,fn,d):
    h,w=M.shape; vv,uu=np.mgrid[0:h:DS,0:w:DS]; VIEWS.append((fn(uu.astype(float),vv.astype(float),h,w),np.array(d,float),M[::DS,::DS]))
  c1=cx(L['frente']); view(L['frente'],lambda u,v,h,w:np.stack([(u-c1)*s,(h-v)*s,np.full(u.shape,5.)],-1),[0,0,-1])
  c2=cx(L['atras']); view(L['atras'],lambda u,v,h,w:np.stack([-(u-c2)*s,(h-v)*s,np.full(u.shape,-5.)],-1),[0,0,1])
  view(L['perfil_der'],lambda u,v,h,w:np.stack([np.full(u.shape,-5.),(h-v)*HW/h,(u-w/2)*HW/h],-1),[1,0,0])
  view(L['perfil_izq'],lambda u,v,h,w:np.stack([np.full(u.shape,5.),(h-v)*HW/h,-(u-w/2)*HW/h],-1),[-1,0,0])
  kx,kz,ux,vz=TB['arriba']; view(L['arriba'],lambda u,v,h,w:np.stack([-(u-ux)*kx,np.full(u.shape,5.),(vz-v)*kz+HZ0],-1),[0,-1,0])
  kx,kz,ux,vz=TB['abajo']; view(L['abajo'],lambda u,v,h,w:np.stack([(u-ux)*kx,np.full(u.shape,-5.),(vz-v)*kz+HZ0],-1),[0,1,0])
  P0=np.ascontiguousarray(np.concatenate([P.reshape(-1,3) for P,_,_ in VIEWS]),float)
  Dd=np.ascontiguousarray(np.stack([d for _,d,_ in VIEWS]),float)
  def rl(R):
    R=R.ravel(); out=np.full(R.shape,-1,np.int32); out[R==-1]=-2
    for l,i in LI.items(): out[R==l]=i
    return out
  RR=np.ascontiguousarray(np.concatenate([rl(R) for _,_,R in VIEWS]),np.int32)
  NPX=np.array([R.size for _,_,R in VIEWS],np.int32)
PARTS=[('cabeza',1,'c'),('cachete',1,'p'),('hocico',13,'c'),('oreja',2,'p'),('cuerpo',7,'c'),('cadera',7,'c'),('pancita',6,'c'),
       ('brazo',8,'p'),('mano',8,'p'),('pierna',9,'p'),('pie',9,'p'),('cola',12,'c')]
LABS=[1,2,6,7,8,9,12,13]; LI={l:i for i,l in enumerate(LABS)}
set_ds(8)
lib=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'librl.so')); lib.render_loss.restype=ct.c_double
dp=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_double)); ip=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_int))
def ext(M,lab,half=None,sel=None):
  m=(M==lab) if sel is None else sel
  if half is not None: m=m&((np.arange(M.shape[1])>cx(M))[None,:])
  ys,xs=np.where(m); return xs.min(),xs.max(),ys.min(),ys.max()
init={}
h=Lf.shape[0]; cf=cx(Lf); W2=Ls.shape[1]/2
def fx(u): return (u-cf)*s
def fy(v,M=Lf): return (M.shape[0]-v)*(HW/M.shape[0])
def fz(u): return (u-W2)*sS
for n,lab,t in PARTS:
  if n in ('cachete','cadera','mano','pie'): continue
  src=L['frente'] if (L['frente']==lab).any() else L['atras']
  a,b,_,_=ext(src,lab,1 if t=='p' else None); x0,x1=(a-cx(src))*s,(b-cx(src))*s
  if src is L['atras']: x0,x1=-x1,-x0
  a,b,yt,yb=ext(Ls,lab); z0,z1=fz(a),fz(b); ya,yb2=fy(yb,Ls),fy(yt,Ls)
  cxx=(x0+x1)/2; rx=(x1-x0)/2 if t=='p' else max(abs(x0),abs(x1))
  init[n]=[(ya+yb2)/2,(z0+z1)/2,rx,(yb2-ya)/2,(z1-z0)/2,0] if t=='c' else [cxx,(ya+yb2)/2,(z0+z1)/2,rx,(yb2-ya)/2,(z1-z0)/2,0,0,0]
hc=init['cabeza']; init['cachete']=[.13,hc[0]-.08,hc[1]+.08,.14,.12,.12,0,0,0]
bc=init['cuerpo']; init['cadera']=[bc[0]-bc[3]*.35,bc[1]-.02,bc[2]*1.05,bc[3]*.6,bc[4]*.9,0]; init['cuerpo']=[bc[0]+bc[3]*.15,bc[1],bc[2]*.9,bc[3]*.8,bc[4]*.85,0]
ar=init['brazo']; init['mano']=[ar[0]+ar[3]*.25,ar[1]-ar[4]*.7,ar[2]+.02,ar[3]*.8,ar[4]*.35,ar[5]*.9,0,0,0]; init['brazo']=[ar[0]-ar[3]*.15,ar[1]+ar[4]*.15,ar[2],ar[3]*.8,ar[4]*.7,ar[5]*.8,0,0,.35]
pl=init['pierna']; init['pie']=[pl[0],pl[1]-pl[4]*.6,pl[2]+.05,pl[3],pl[4]*.4,pl[5]*1.3,0,0,0]; init['pierna']=[pl[0],pl[1]+pl[4]*.2,pl[2]-.02,pl[3]*.95,pl[4]*.75,pl[5]*.9,0,0,0]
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
    pen+=.02*max(0,r.max()/r.min()-(4 if lab==2 else 2.8))**2
    if n=='cola': pen+=2*max(0,r.max()/r.min()-1.25)**2   # la colita es una bolita redonda
    if t=='p': pen+=.003*(e[1]**2)
    Rm=Rot.from_euler('XYZ',e).as_matrix(); ex=np.sqrt(((Rm*r[None,:])**2).sum(1))
    pen+=20*max(0,ex[1]-c_[1]-.01)**2+20*sum(max(0,v)**2 for v in [abs(c_[0])-.5,c_[1]-1.25,-c_[1],abs(c_[2])-.5])+20*max(0,r.max()-.45)**2
    if n in INIT0: pen+=.3*((c_-INIT0[n])**2).sum()
  return pen
PV=np.zeros(6)
def loss(x,k=12.,tau=.015,pred=None):
  C,A,li,ne=pack(x)
  lib.render_loss(ne,dp(C),dp(A),ip(li),len(LABS),len(VIEWS),ip(NPX),dp(P0),dp(Dd),ip(RR),ct.c_double(k),ct.c_double(tau),ip(pred) if pred is not None else None,dp(PV))
  return float((PV*WV).sum()/WV.sum())
def score(x):
  pred=np.zeros(RR.size,np.int32); loss(x,40,.004,pred); out=[];o=0
  for n_ in NPX:
    p=pred[o:o+n_]; r=RR[o:o+n_]; ok=((r==-2)&(p>=0))|(p==r); u=(r!=-1)|(p!=-1); out.append(round(float(ok[u].mean()),3)); o+=n_
  return out,pred
if __name__=='__main__':
  x0=np.array(sum([init[n] for n,_,_ in PARTS],[]),float)
  if os.environ.get('RESUME'): x0=np.load(os.environ['RESUME'])
  for n,_,t in PARTS: INIT0[n]=part(n,t,x0)[0]
  f=lambda x:loss(x)+reg(x)
  t0=time.time(); f(x0); print('una evaluación',round((time.time()-t0)*1000,1),'ms')
  print('inicio',round(f(x0),4),score(x0)[0],flush=True); best=x0
  for it,ds in enumerate([int(v) for v in os.environ.get('PASOS','8,6,4').split(',')]):
    set_ds(ds)
    r=minimize(f,best,method='Powell',options={'maxfev':20000,'xtol':1e-4,'ftol':1e-6}); best=r.x
    print('vuelta',it,round(r.fun,4),score(best)[0],round(time.time()-t0),'s',flush=True); np.save('best.npy',best)
  out=[]
  for n,lab,t in PARTS:
    c_,r,e=part(n,t,best); out.append({'n':n,'lab':lab,'t':t,'c':c_.round(4).tolist(),'r':r.round(4).tolist(),'e':e.round(4).tolist()})
  json.dump(out,open('huesos.json','w'),indent=0)
