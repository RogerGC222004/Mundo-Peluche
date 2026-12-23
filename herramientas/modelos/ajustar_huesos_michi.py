# Huesos del Michi galáctico (el que atiende la tienda de la estación, v315, parado en 2 patitas) ajustados a su mapa de partes (6 vistas), con el pintor en C
# (librl.so junto a este archivo). Hecho de Topo. Antes: mapa_partes.py mapa.jpg seg. PASOS=8,6. Cabeza roja (con los ojos y la nariz), orejas magenta (con
# su blanco adentro), cuerpo azul (con la pancita naranja, el collar verde oscuro y las estrellitas azul marino), brazos amarillos, piernas moradas y pies
# cian. Las almohaditas café cuentan para cualquiera. La cola (gris y su puntita azul clarito) no cuenta: va de un solo lado y se arma aparte. Las antenitas
# (verde olivo y verde azulado) no cuentan, pero sí para el alto.
import numpy as np,json,time,ctypes as ct,sys,os
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
HW=1.0
MAP={0:0,1:1,2:2,3:2,4:1,5:1,6:7,7:7,8:8,9:9,10:10,11:-1,12:-3,13:-3,14:-4,15:-4,16:7,17:7}   # los ojos y la nariz con la cabeza, lo de adentro de las orejas con la oreja, la pancita, el collar y las estrellitas con el cuerpo
lut=np.zeros(18,int)
for k,v in MAP.items(): lut[k]=v
VN=['frente','atras','perfil_der','perfil_izq','arriba','abajo']; WV=np.array([1,1,1,1,.15,.04])   # arriba y abajo cuentan menos (la IA las dibuja menos parejas). Michi: abajo la IA lo dibujó como acostado y en perspectiva, casi no cuenta
L={n:lut[np.load(f'seg/C_{n}.npy').astype(int)] for n in VN}
Lf,Ls=L['frente'],L['perfil_der']
# cada vista con su propia escala: la IA dibujó unas vistas más chicas. El frente mide HW de alto (con orejas); las demás se igualan por el alto SIN orejas
def hsin(M): m=(M!=0)&(M!=2)&(M!=-3)&(M!=-4); ys=np.where(m.any(1))[0]; return M.shape[0]-ys.min()   # (sin orejas, antenitas ni cola)
SC={'frente':HW/Lf.shape[0]}
for n in ['atras','perfil_der','perfil_izq']: SC[n]=hsin(Lf)*SC['frente']/hsin(L[n])
s=SC['frente']; sS=SC['perfil_der']; LEN=Ls.shape[1]*sS
print('escalas',{k:round(v/s,3) for k,v in SC.items()})
def cx(M):
  rows=M[int(M.shape[0]*.3):int(M.shape[0]*.85)]; xs=np.where(((rows!=0)&(rows!=8)&(rows!=-1)&(rows!=-3)).any(0))[0]; return (xs.min()+xs.max())/2   # sin los brazos ni la cola
def headbox(M):
  m=np.isin(M,[1]); ys,xs=np.where(m); return xs.min(),xs.max(),ys.min(),ys.max()   # (la cabeza)
# arriba y abajo: la escala sale de la cabeza (ancho como de frente, largo como de perfil)
a,b,_,_=headbox(Lf); HWID=(b-a)*s; a,b,_,_=headbox(Ls); HLEN=(b-a)*sS; HZ0=((a+b)/2-Ls.shape[1]/2)*sS
TB={}
_ys,_xs=np.where(Ls==1); HZF=float(((_xs-Ls.shape[1]/2)*sS).max())   # lo de más adelante de la cabeza (la naricita), de lado
for n in ['arriba','abajo']:   # (Michi) abajo la cabeza se ve tapada por el cuerpo: la misma escala para los dos lados (por lo ancho de la cabeza) y lo de arriba de la cabeza en la foto es la naricita
  M=L[n]; a,b,c_,d=headbox(M); k_=HWID/(b-a); TB[n]=(k_, k_, (a+b)/2, c_+(HZF-HZ0)/k_)
def set_ds(ds):
  global DS,VIEWS,P0,Dd,RR,NPX
  DS=ds; VIEWS=[]
  def view(M,fn,d):
    h,w=M.shape; vv,uu=np.mgrid[0:h:DS,0:w:DS]; VIEWS.append((fn(uu.astype(float),vv.astype(float),h,w),np.array(d,float),M[::DS,::DS]))
  c1=cx(L['frente']); view(L['frente'],lambda u,v,h,w:np.stack([(u-c1)*SC['frente'],(h-v)*SC['frente'],np.full(u.shape,5.)],-1),[0,0,-1])
  c2=cx(L['atras']); view(L['atras'],lambda u,v,h,w:np.stack([-(u-c2)*SC['atras'],(h-v)*SC['atras'],np.full(u.shape,-5.)],-1),[0,0,1])
  view(L['perfil_der'],lambda u,v,h,w:np.stack([np.full(u.shape,-5.),(h-v)*SC['perfil_der'],(u-w/2)*SC['perfil_der']],-1),[1,0,0])
  view(L['perfil_izq'],lambda u,v,h,w:np.stack([np.full(u.shape,5.),(h-v)*SC['perfil_izq'],-(u-w/2)*SC['perfil_izq']],-1),[-1,0,0])
  kx,kz,ux,vz=TB['arriba']; view(L['arriba'],lambda u,v,h,w:np.stack([-(u-ux)*kx,np.full(u.shape,5.),(vz-v)*kz+HZ0],-1),[0,-1,0])
  kx,kz,ux,vz=TB['abajo']; view(L['abajo'],lambda u,v,h,w:np.stack([(u-ux)*kx,np.full(u.shape,-5.),(vz-v)*kz+HZ0],-1),[0,1,0])
  P0=np.ascontiguousarray(np.concatenate([P.reshape(-1,3) for P,_,_ in VIEWS]),float)
  Dd=np.ascontiguousarray(np.stack([d for _,d,_ in VIEWS]),float)
  def rl(R):
    R=R.ravel(); out=np.full(R.shape,-1,np.int32); out[R==-1]=-2
    for l,i in LI.items(): out[R==l]=i
    return out
  RR=np.ascontiguousarray(np.concatenate([rl(R) for _,_,R in VIEWS]),np.int32); RR[np.isin(np.concatenate([R.ravel() for _,_,R in VIEWS]),[-3,-4])]=-3   # (-4: no cuenta, como -3, pero sí para el alto)
  NPX=np.array([R.size for _,_,R in VIEWS],np.int32)
PARTS=[('cabeza',1,'c'),('cachete',1,'p'),('oreja',2,'p'),('pecho',7,'c'),('panza',7,'c'),('brazo',8,'p'),('pierna',9,'p'),('pie',10,'p')]
LABS=[1,2,7,8,9,10]; LI={l:i for i,l in enumerate(LABS)}
set_ds(8)
lib=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'librl.so')); lib.render_loss.restype=ct.c_double
dp=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_double)); ip=lambda a:a.ctypes.data_as(ct.POINTER(ct.c_int))
h=Lf.shape[0]; cf=cx(Lf); W2=Ls.shape[1]/2; La=L['atras']; ca=cx(La)
def fx(u): return (u-cf)*s
def fy(v): return (Ls.shape[0]-v)*sS
def fz(u): return (u-W2)*sS
def lado(labs,zsel=None,ysel=None):
  m=np.isin(Ls,labs); ys,xs=np.where(m); z=fz(xs); y=fy(ys); k=np.ones(len(z),bool)
  if zsel is not None: k&=zsel(z)
  if ysel is not None: k&=ysel(y)
  z,y=z[k],y[k]; return z.min(),z.max(),y.min(),y.max()
def anchoX(labs,vista='frente',ysel=None):   # x del lado +x (en la vista de atrás el lado +x queda a la izquierda)
  M=Lf if vista=='frente' else La; m=np.isin(M,labs); ys,xs=np.where(m)
  if vista=='frente': x=fx(xs); y=(M.shape[0]-ys)*s
  else: x=-(xs-ca)*SC['atras']; y=(M.shape[0]-ys)*SC['atras']
  k=x>0
  if ysel is not None: k&=ysel(y)
  return x[k].min(),x[k].max()
def caja(labs,t,zsel=None,ysel=None,vista='frente'):
  z0,z1,y0,y1=lado(labs,zsel,ysel)
  if t=='p': x0,x1=anchoX(labs,vista,ysel); cxx,rx=(x0+x1)/2,(x1-x0)/2
  else: x0,x1=anchoX(labs,vista,ysel); cxx,rx=0,x1
  return [cxx,(y0+y1)/2,(z0+z1)/2,rx,(y1-y0)/2,(z1-z0)/2]
def C(v,ex=0): return [v[1],v[2],v[3],v[4],v[5],ex]
def Pp(v,e=(0,0,0)): return v+list(e)
init={}
hd=caja([1],'c'); init['cabeza']=C([hd[0],hd[1]+hd[4]*.08,hd[2],hd[3]*.85,hd[4]*.88,hd[5]*.92])
init['cachete']=Pp([hd[3]*.45,hd[1]-hd[4]*.3,hd[2]+hd[5]*.2,hd[3]*.5,hd[4]*.5,hd[5]*.55])   # (cachetitos gorditos: la cabeza es más ancha abajo)
init['oreja']=Pp(caja([2],'p'),(0,0,-.25))
bd=caja([7],'c',ysel=lambda y:y<hd[1]-hd[4]*.7); init['pecho']=C([0,bd[1]+bd[4]*.3,bd[2],bd[3]*.85,bd[4]*.7,bd[5]*.85]); init['panza']=C([0,bd[1]-bd[4]*.15,bd[2],bd[3],bd[4]*.85,bd[5]])
init['brazo']=Pp(caja([8],'p'),(0,0,.35)); init['pierna']=Pp(caja([9],'p')); init['pie']=Pp(caja([10],'p'))
for k,v in init.items(): print(k,[round(q,3) for q in v])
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
    pen+=.02*max(0,r.max()/r.min()-(12 if lab==2 else 4 if lab in (8,9,10) else 2.8))**2   # las orejas son delgaditas, los brazos, piernas y pies largos
    if t=='p': pen+=.003*(e[1]**2)
    Rm=Rot.from_euler('XYZ',e).as_matrix(); ex=np.sqrt(((Rm*r[None,:])**2).sum(1))
    pen+=20*max(0,ex[1]-c_[1]-.01)**2+20*sum(max(0,v)**2 for v in [abs(c_[0])-.5,c_[1]-1.25,-c_[1],abs(c_[2])-.6])+20*max(0,r.max()-.45)**2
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
