# Huesos de la ovejita ajustados a su mapa de partes (6 vistas), con el pintor en C (librl.so junto a este archivo).
# Antes: mapa_partes.py mapa.jpg seg (ya trae el color del copete). PASOS=8,6,4
import numpy as np,json,time,ctypes as ct,sys,os
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
HW=.95
MAP={0:0,1:1,2:2,3:2,4:1,5:13,6:7,7:7,8:8,9:9,10:10,11:7,12:12,13:13,14:7}   # el copete (verde azulado) es lana, igual que el cuerpo; ojos van con la carita y la naricita con el hocico
lut=np.zeros(15,int)
for k,v in MAP.items(): lut[k]=v
VN=['frente','atras','perfil_der','perfil_izq','arriba','abajo']; WV=np.array([1,1,1,1,.15,.15])   # arriba y abajo cuentan poco (la IA las dibuja menos parejas)
L={n:lut[np.load(f'seg/C_{n}.npy').astype(int)] for n in VN}
Lf,Ls=L['frente'],L['perfil_der']
# cada vista con su propia escala: el frente mide HW de alto; las demás se igualan por el alto SIN orejas
def hsin(M): m=(M!=0)&(M!=2); ys=np.where(m.any(1))[0]; return M.shape[0]-ys.min()
SC={'frente':HW/Lf.shape[0]}
for n in ['atras','perfil_der','perfil_izq']: SC[n]=hsin(Lf)*SC['frente']/hsin(L[n])
s=SC['frente']; sS=SC['perfil_der']
print('escalas',{k:round(v/s,3) for k,v in SC.items()})
def cx(M):
  rows=M[int(M.shape[0]*.45):]; xs=np.where((rows!=0).any(0))[0]; return (xs.min()+xs.max())/2
# arriba y abajo: la escala sale de la silueta sin orejas ni colita (largo como de perfil, ancho como de frente)
sinOC=lambda M:(M!=0)&(M!=2)&(M!=12)
xs=np.where(sinOC(Ls).any(0))[0]; ZMIN,ZMAX=(xs.min()-Ls.shape[1]/2)*sS,(xs.max()-Ls.shape[1]/2)*sS
xs=np.where(sinOC(Lf).any(0))[0]; XW=(xs.max()-xs.min())*s
TB={}
for n in ['arriba','abajo']:
  M=L[n]; vv=np.where(sinOC(M).any(1))[0]; uu=np.where(sinOC(M).any(0))[0]; TB[n]=(XW/(uu.max()-uu.min()),(ZMAX-ZMIN)/(vv.max()-vv.min()),(uu.min()+uu.max())/2,vv.min())
def set_ds(ds):
  global DS,VIEWS,P0,Dd,RR,NPX
  DS=ds; VIEWS=[]
  def view(M,fn,d):
    h,w=M.shape; vv,uu=np.mgrid[0:h:DS,0:w:DS]; VIEWS.append((fn(uu.astype(float),vv.astype(float),h,w),np.array(d,float),M[::DS,::DS]))
  c1=cx(L['frente']); view(L['frente'],lambda u,v,h,w:np.stack([(u-c1)*SC['frente'],(h-v)*SC['frente'],np.full(u.shape,5.)],-1),[0,0,-1])
  c2=cx(L['atras']); view(L['atras'],lambda u,v,h,w:np.stack([-(u-c2)*SC['atras'],(h-v)*SC['atras'],np.full(u.shape,-5.)],-1),[0,0,1])
  view(L['perfil_der'],lambda u,v,h,w:np.stack([np.full(u.shape,-5.),(h-v)*SC['perfil_der'],(u-w/2)*SC['perfil_der']],-1),[1,0,0])
  view(L['perfil_izq'],lambda u,v,h,w:np.stack([np.full(u.shape,5.),(h-v)*SC['perfil_izq'],-(u-w/2)*SC['perfil_izq']],-1),[-1,0,0])
  kx,kz,ux,v0=TB['arriba']; view(L['arriba'],lambda u,v,h,w:np.stack([-(u-ux)*kx,np.full(u.shape,5.),ZMAX-(v-v0)*kz],-1),[0,-1,0])
  kx,kz,ux,v0=TB['abajo']; view(L['abajo'],lambda u,v,h,w:np.stack([(u-ux)*kx,np.full(u.shape,-5.),ZMAX-(v-v0)*kz],-1),[0,1,0])
  P0=np.ascontiguousarray(np.concatenate([P.reshape(-1,3) for P,_,_ in VIEWS]),float)
  Dd=np.ascontiguousarray(np.stack([d for _,d,_ in VIEWS]),float)
  def rl(R):
    R=R.ravel(); out=np.full(R.shape,-1,np.int32); out[R==-1]=-2
    for l,i in LI.items(): out[R==l]=i
    return out
  RR=np.ascontiguousarray(np.concatenate([rl(R) for _,_,R in VIEWS]),np.int32); RR[np.concatenate([R.ravel() for _,_,R in VIEWS])==-3]=-3
  NPX=np.array([R.size for _,_,R in VIEWS],np.int32)
PARTS=[('cara',1,'c'),('hocico',13,'c'),('oreja',2,'p'),('gorro',7,'c'),('copete',7,'c'),('pecho',7,'c'),('panza',7,'c'),('cadera',7,'c'),
       ('pata_del',8,'p'),('pata_tras',9,'p'),('pie_del',10,'p'),('pie_tras',10,'p'),('cola',12,'c')]
LABS=[1,2,7,8,9,10,12,13]; LI={l:i for i,l in enumerate(LABS)}
set_ds(8)
lib=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'librl.so')); lib.render_loss.restype=ct.c_double
dp=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_double)); ip=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_int))
init={}
def C(c,r,ex=0): return [c[1],c[2],r[0],r[1],r[2],ex]
def Pp(c,r,e=(0,0,0)): return list(c)+list(r)+list(e)
init['cara']=C((0,.595,.35),(.18,.155,.11))
init['hocico']=C((0,.54,.43),(.118,.1,.06))
init['oreja']=Pp((.30,.69,.12),(.11,.07,.03),(0,0,-.3))
init['gorro']=C((0,.70,.22),(.24,.21,.20))
init['copete']=C((0,.86,.25),(.18,.09,.19))
init['pecho']=C((0,.46,.14),(.30,.26,.19)); init['panza']=C((0,.45,-.08),(.33,.28,.22)); init['cadera']=C((0,.46,-.26),(.30,.25,.17))
init['pata_del']=Pp((.197,.16,.13),(.05,.085,.07)); init['pata_tras']=Pp((.21,.17,-.23),(.05,.08,.07))
init['pie_del']=Pp((.2,.06,.14),(.07,.06,.08)); init['pie_tras']=Pp((.21,.06,-.23),(.07,.06,.08))
init['cola']=C((0,.506,-.43),(.08,.09,.07))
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
    pen+=.02*max(0,r.max()/r.min()-(7 if lab==2 else 2.8))**2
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
