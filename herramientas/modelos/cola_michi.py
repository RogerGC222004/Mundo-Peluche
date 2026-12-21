# La colita del Michi galáctico (v315): va de un solo lado (se enrosca hacia la derecha del Michi), así que no puede ir en la piel de espejo.
# Aquí se busca la curva 3D (6 puntitos) y su grosor para que su tubito coincida con lo gris y azul clarito del mapa visto de atrás, de los dos lados y
# desde arriba (lo que tapa el cuerpo no cuenta). Uso (en la carpeta del ajuste, con seg/ y huesos.json): python3 cola_michi.py → out/cola.json
import numpy as np,json,os,sys,cv2
from scipy.optimize import minimize
from skimage.morphology import skeletonize
from collections import deque
AQUI=os.path.dirname(os.path.abspath(__file__)); os.makedirs('out',exist_ok=True)
_src=open(os.path.join(AQUI,'ajustar_huesos_michi.py')).read().split("if __name__")[0]; _g={'__file__':os.path.join(AQUI,'ajustar_huesos_michi.py')}; _a=sys.argv; sys.argv=['x']; exec(_src,_g); sys.argv=_a
SC=_g['SC']; L=_g['L']; TB=_g['TB']; HZ0=_g['HZ0']; cx=_g['cx']
RAW={n:np.load(f'seg/C_{n}.npy').astype(int) for n in _g['VN']}
H={p['n']:p for p in json.load(open('huesos.json'))}
def a_px(n,P):   # de 3D a la foto de cada vista (igual que en el ajuste)
  M=RAW[n]; h,w=M.shape
  if n=='atras': return cx(L['atras'])-P[:,0]/SC['atras'], h-P[:,1]/SC['atras']
  if n=='perfil_der': return P[:,2]/SC['perfil_der']+w/2, h-P[:,1]/SC['perfil_der']
  if n=='perfil_izq': return w/2-P[:,2]/SC['perfil_izq'], h-P[:,1]/SC['perfil_izq']
  k,_,ux,vz=TB[n]; sg=-1 if n=='arriba' else 1
  return ux+sg*P[:,0]/k, vz-(P[:,2]-HZ0)/k
def escala(n): return SC[n] if n in SC else TB[n][0]
DS=4; VW={'atras':1.,'perfil_der':.35,'perfil_izq':.35,'arriba':.6}   # (las vistas no coinciden del todo: de lado la cola sube detrás de la espalda y de atrás va bajita hacia un lado. Manda la de atrás: así no tapa las estrellitas ni el sol)
TG={}
for n in VW:
  M=RAW[n][::DS,::DS]; T=np.isin(M,[12,13]); Ig=(M!=0)&~T; TG[n]=(T,Ig)
def camino(m):   # el camino más largo del esqueleto de una mancha (de punta a punta)
  k_,cc_,st_,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),8); m=cc_==1+int(np.argmax(st_[1:,4]))   # (solo la mancha más grande: en las orillas de otros colores salen puntitos grises)
  sk=skeletonize(m); pts=set(zip(*np.where(sk)))
  def bfs(s):
    D={s:0}; Pp={s:None}; q=deque([s]); far=s
    while q:
      p=q.popleft()
      for dy in (-1,0,1):
        for dx in (-1,0,1):
          r=(p[0]+dy,p[1]+dx)
          if r in pts and r not in D: D[r]=D[p]+1; Pp[r]=p; q.append(r); far=r if D[r]>D[far] else far
    return far,Pp
  a,_=bfs(next(iter(pts))); b,Pp=bfs(a); out=[b]
  while Pp[out[-1]] is not None: out.append(Pp[out[-1]])
  return np.array(out,float)   # (fila, columna)
def muestras(c,k):
  d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; t=np.linspace(0,d[-1],k); return np.stack([np.interp(t,d,c[:,0]),np.interp(t,d,c[:,1])],1)
K=6
# de lado (derecho): z y y; la raíz es la punta del camino más cerca del cuerpo (más a la derecha en la foto)
M=RAW['perfil_der']; c=camino(np.isin(M,[12,13]))
if c[0,1]<c[-1,1]: c=c[::-1]
s=muestras(c,K); h,w=M.shape; Zs=(s[:,1]-w/2)*SC['perfil_der']; Ys=(h-s[:,0])*SC['perfil_der']
M=RAW['perfil_izq']; c=camino(np.isin(M,[12,13]))
if c[0,1]>c[-1,1]: c=c[::-1]
s=muestras(c,K); h,w=M.shape; Zs=(Zs-(s[:,1]-w/2)*SC['perfil_izq'])/2; Ys=(Ys+(h-s[:,0])*SC['perfil_izq'])/2   # (el promedio de los dos lados)
# de atrás: x; la raíz es la punta más cerca del centro
M=RAW['atras']; c=camino(np.isin(M,[12,13])); ca=cx(L['atras'])
if abs(c[0,1]-ca)>abs(c[-1,1]-ca): c=c[::-1]
s=muestras(c,K); h,w=M.shape; Xs=-(s[:,1]-ca)*SC['atras']; Ya=(h-s[:,0])*SC['atras']
P0=np.stack([Xs,Ya,Zs],1)   # (la altura, como de atrás)
RAIZ=np.array([float(v) for v in os.environ.get('RAIZ','-.045,.165,-.1').split(',')]); P0[0]=RAIZ   # (Roger: que empiece más abajito y hacia su derecha: así queda centradita con el cuerpo y no tapa el sol de la espalda); P0[0]+=[0,0,.06]   # (la raíz un poquito metida en el cuerpo)
dt=cv2.distanceTransform(np.isin(RAW['perfil_der'],[12]).astype(np.uint8),cv2.DIST_L2,5); R0=float(np.percentile(dt[dt>0],90))*SC['perfil_der']
print('inicio',P0.round(3).tolist(),'grosor',round(R0,3))
def curva(P,n=60):   # Catmull-Rom por los puntitos
  P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
  for i in range(1,len(P)-2):
    a,b,c_,d=P[i-1],P[i],P[i+1],P[i+2]
    for t in np.linspace(0,1,n//(len(P)-3),endpoint=False):
      t2,t3=t*t,t*t*t; out.append(.5*((2*b)+(-a+c_)*t+(2*a-5*b+4*c_-d)*t2+(-a+3*b-3*c_+d)*t3))
  out.append(P[-2]); return np.array(out)
cP,rP,_=[np.array(H['panza'][k],float) for k in ('c','r','e')]
def dentro(p): return np.linalg.norm((p-cP)/rP)-1   # (<0: dentro de la pancita)
def perdida(x,ver=False):
  P=x[:K*3].reshape(K,3).copy(); P[0]=RAIZ; r=R0; C=curva(P); tot=0; out={}   # (el grosor no se ajusta: si no, engorda para tapar más)
  for n,wv in VW.items():
    T,Ig=TG[n]; u,v=a_px(n,C); pr=np.zeros(T.shape,np.uint8); th=max(1,int(round(2*r/escala(n)/DS)))
    cv2.polylines(pr,[np.stack([u/DS,v/DS],1).round().astype(np.int32)],False,1,th); pr=pr>0
    inter=(pr&T).sum(); uni=((pr&~Ig)|T).sum(); iou=inter/max(uni,1); out[n]=round(float(iou),3); tot+=wv*(1-iou)
  pen=20*max(0,dentro(P[0])+.15)**2+2*np.linalg.norm(np.diff(P,axis=0),axis=1).std()**2+3*(np.diff(P,2,axis=0)**2).sum()   # la raíz dentro del cuerpo, los puntitos parejos y sin zigzag
  if ver: return out
  return tot/sum(VW.values())+pen
x0=np.r_[P0.ravel(),R0]; print('antes',perdida(x0,True))
best=x0
for _ in range(2):
  r=minimize(perdida,best,method='Powell',options={'maxfev':6000,'xtol':1e-4,'ftol':1e-6}); best=r.x
print('después',perdida(best,True))
P=best[:K*3].reshape(K,3).copy(); P[0]=RAIZ; R=R0
# dónde empieza la puntita clarita: lo azul clarito del mapa, de lado (qué parte del largo de la cola es)
M=RAW['perfil_der']; c=camino(np.isin(M,[12,13]))
if c[0,1]<c[-1,1]: c=c[::-1]
lab=M[c[:,0].astype(int),c[:,1].astype(int)]; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; TIP=float(d[np.argmax(lab==13)]/d[-1]) if (lab==13).any() else .8
print('cola',P.round(3).tolist(),'grosor',round(R,4),'puntita desde',round(TIP,2))
json.dump({'p':P.round(4).tolist(),'r':round(float(R),4),'tip':round(TIP,3)},open('out/cola.json','w'))
# para revisar: la colita dibujada encima del mapa en cada vista
ims=[]
for n in VW:
  M=RAW[n]; im=np.zeros(M.shape+(3,),np.uint8); im[M!=0]=90; im[np.isin(M,[12,13])]=(0,200,255); u,v=a_px(n,curva(P))
  cv2.polylines(im,[np.stack([u,v],1).round().astype(np.int32)],False,(0,0,255),max(1,int(round(2*R/escala(n)))//3)); ims.append(cv2.resize(im,(im.shape[1]//2,im.shape[0]//2)))
hh=max(i.shape[0] for i in ims); cv2.imwrite('out/cola_revisar.jpg',np.concatenate([np.pad(i,((0,hh-i.shape[0]),(0,0),(0,0))) for i in ims],1))
