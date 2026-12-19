# Serpiente de gomita (#42, 18 dic 2026): de la hoja de 6 vistas y el mapa de partes de Roger saca la línea del centro (desde arriba), el ancho y el alto a lo largo del cuerpo,
# dónde cambian las bandas y los ojitos. El juego arma la piel con esto (sgGeo): anillos a lo largo del cuerpo, dos anillos en cada orilla de color (derechita) y huesitos cada 12 cm.
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_serpiente_gomita.py → perfil.json y sg_piel.json (lo que va en SG_PIEL)
import numpy as np, cv2, json, sys
from scipy import ndimage as ndi
from scipy.interpolate import splprep, splev
from skimage.morphology import skeletonize
CU=[1,4,6,7,12,13,16]
Lt=np.load('seg/C_arriba.npy').astype(int); Ls=np.load('seg/C_perfil_der.npy').astype(int)
M=np.isin(Lt,CU); M=ndi.binary_fill_holes(M)
sk=skeletonize(M)
ys,xs=np.where(sk); P=set(zip(ys,xs))
def nb(p): return [(p[0]+a,p[1]+b) for a in (-1,0,1) for b in (-1,0,1) if (a or b) and (p[0]+a,p[1]+b) in P]
ends=[p for p in P if len(nb(p))==1]
# el camino más largo entre dos puntas
def bfs(s):
  D={s:0}; Q=[s]; par={s:None}
  for p in Q:
    for q in nb(p):
      if q not in D: D[q]=D[p]+1; par[q]=p; Q.append(q)
  far=max(D,key=D.get); return far,D,par
a,_,_=bfs(ends[0]); b,D,par=bfs(a)
path=[]; p=b
while p is not None: path.append(p); p=par[p]
path=np.array(path,float)
if path[0,0]>path[-1,0]: path=path[::-1]   # de la nariz (arriba) a la colita
# suave, cada pixel
tck,_=splprep([path[:,1],path[:,0]],s=len(path)*2.0); u=np.linspace(0,1,4000); X,Y=splev(u,tck)
C=np.stack([X,Y],1)
def alarga(C,rev):
  if rev: C=C[::-1]
  t=C[-1]-C[-8]; t/=np.linalg.norm(t); ext=[]; q=C[-1].copy()
  while True:
    q=q+t*.5; r,c=int(round(q[1])),int(round(q[0]))
    if r<0 or c<0 or r>=M.shape[0] or c>=M.shape[1] or not M[r,c]: break
    ext.append(q.copy())
  C=np.vstack([C,ext]) if ext else C
  return C[::-1] if rev else C
C=alarga(C,True); C=alarga(C,False)
d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; Lpx=d[-1]
S=np.linspace(0,Lpx,int(Lpx)); C=np.stack([np.interp(S,d,C[:,0]),np.interp(S,d,C[:,1])],1)
T=np.gradient(C,axis=0); T=ndi.gaussian_filter1d(T,6,axis=0,mode='nearest'); T/=np.linalg.norm(T,axis=1,keepdims=True); Nn=np.stack([-T[:,1],T[:,0]],1)
def rayo(p,dv):
  k=0.
  while True:
    q=p+dv*k; r,c=int(round(q[1])),int(round(q[0]))
    if r<0 or c<0 or r>=M.shape[0] or c>=M.shape[1] or not M[r,c]: return k
    k+=.5
wl=np.array([rayo(C[i],Nn[i]) for i in range(len(C))]); wr=np.array([rayo(C[i],-Nn[i]) for i in range(len(C))])
W=wl+wr
lab=np.array([Lt[int(round(c[1])),int(round(c[0]))] for c in C])
r0,r1=np.where(M.any(1))[0][[0,-1]]; ZPX=r1-r0
print('largo de la S (px)',round(Lpx),'alto de la foto (px)',ZPX,'razón',round(Lpx/ZPX,3),'ancho máx',W.max()/ZPX)
# de lado: alto (sin los ojitos)
Ms=np.isin(Ls,[1,6,7,12,13,16]); c0,c1=np.where(np.isin(Ls,CU).any(0))[0][[0,-1]]; SPX=c1-c0
top=np.full(Ls.shape[1],np.nan); bot=np.full(Ls.shape[1],np.nan)
for c in range(Ls.shape[1]):
  q=np.where(Ms[:,c])[0]
  if len(q): top[c]=q.min(); bot[c]=q.max()
eyec=np.isin(Ls,[4]).any(0)
ok=np.isfinite(top); cc=np.arange(len(top))
top=np.interp(cc,cc[ok],top[ok]); bot=np.interp(cc,cc[ok],bot[ok])
# el ojito tapa lo de arriba de la cabeza: ahí se toma la curva de alrededor
bad=ndi.binary_dilation(eyec,iterations=4); topI=top.copy(); topI[bad]=np.nan; ok2=np.isfinite(topI); topI=np.interp(cc,cc[ok2],topI[ok2])
GROUND=np.percentile(bot[np.isfinite(bot)],95)
H_side=(GROUND-topI)/SPX   # en unidades de «largo de la foto»
zcol=(c1-cc)/SPX   # 0 en la nariz (a la derecha), 1 en la colita
zs=(C[:,1]-r0)/ZPX
o=np.argsort(zcol); Hs=np.interp(zs,zcol[o],H_side[o])
print('alto máx',Hs.max(),'ancho máx',W.max()/ZPX)
# bandas: dónde cambia la parte, a lo largo
lab2=lab.copy(); lab2[lab2==4]=1; lab2[lab2==13]=1; lab2[lab2==16]=0
# limpiar: modo en ventana
from scipy.stats import mode
lab3=np.array([np.bincount(lab2[max(0,i-6):i+7],minlength=17)[1:].argmax()+1 for i in range(len(lab2))])
cuts=[i for i in range(1,len(lab3)) if lab3[i]!=lab3[i-1]]
print('cortes',[(round(i/len(lab3),3),int(lab3[i-1]),int(lab3[i])) for i in cuts])
# ojitos desde arriba
k,cc_,st,ce=cv2.connectedComponentsWithStats((Lt==4).astype(np.uint8)); js=sorted([i for i in range(1,k) if st[i,4]>60],key=lambda i:-st[i,4])[:2]
E=[]
for j in js:
  p=np.array(ce[j]); i=np.argmin(np.linalg.norm(C-p,axis=1)); E.append((i/len(C), float(np.dot(p-C[i],Nn[i]))/ZPX, np.sqrt(st[j,4]/np.pi)/ZPX))
# ojitos de lado: alto
k,cc_,st,ce=cv2.connectedComponentsWithStats((Ls==4).astype(np.uint8)); j=1+int(np.argmax(st[1:,4])); eyH=(GROUND-ce[j][1])/SPX; eyTop=(GROUND-(st[j,1]))/SPX
print('ojos',E,'alto del ojito',eyH,eyTop)
n=240; sN=np.linspace(0,1,n); idx=(sN*(len(C)-1)).astype(int)
out={'L':Lpx/ZPX,'s':sN.round(4).tolist(),'w':(ndi.gaussian_filter1d(W,3,mode='nearest')[idx]/ZPX).round(4).tolist(),'h':(ndi.gaussian_filter1d(Hs,3,mode='nearest')[idx]).round(4).tolist(),
 'cortes':[[round(i/len(lab3),4),int(lab3[i-1]),int(lab3[i])] for i in cuts],'ojos':E,'ojoY':eyH,
 'centro':(C[::8]-[np.mean(C[:,0]),r0]).round(1).tolist(),'zpx':int(ZPX)}
json.dump(out,open('perfil.json','w'))
# ---------- en metros, para el juego ----------
LM=2.8; k=LM/out['L']   # z-unidades → metros (largo de la nariz a la colita, siguiendo la S)
s=np.array(out['s'])*LM; w=np.array(out['w'])*k; h=np.array(out['h'])*k
def tapa(v,i0,i1,rev):   # puntitas redondas (de un cuarto de elipse)
  n=len(v); idx=np.arange(n)
  if not rev:
    a=v[i1]; u=(i1-idx[:i1+1])/i1; v[:i1+1]=a*np.sqrt(np.clip(1-u**2,0,1))
  else:
    a=v[i0]; u=(idx[i0:]-i0)/(n-1-i0); v[i0:]=a*np.sqrt(np.clip(1-u**2,0,1))
  return v
_sf=np.array(out['s']); h=np.where(_sf>.6,np.minimum(h,w*1.1),h)   # la colita: de lado se encima con la vuelta de la S, así que el alto sigue al ancho (como en medio del cuerpo)
n=len(s); i_n=int(.03*n); i_t=int(.955*n)
w=tapa(w,0,i_n,False); h=tapa(h,0,i_n,False); w=tapa(w,i_t,0,True); h=tapa(h,i_t,0,True)
h[:i_n+1]=np.maximum(h[:i_n+1],w[:i_n+1]*.6); h[i_t:]=np.maximum(h[i_t:],w[i_t:]*.6)
sel=np.r_[np.arange(0,n,2),n-1]
E=out['ojos']; ex=np.mean([abs(e[1]) for e in E])*k; ed=np.mean([e[0] for e in E])*LM; er=np.mean([e[2] for e in E])*k; ey=out['ojoY']*k
SG={'s':s[sel].round(4).tolist(),'w':w[sel].round(4).tolist(),'h':h[sel].round(4).tolist(),'cortes':[round(c[0]*LM,4) for c in out['cortes']],'ojos':[round(ex,4),round(ey,4),round(ed,4),round(er,4)]}
print('SG',len(SG['s']),'cortes',SG['cortes'],'ojos',SG['ojos'],'ancho cabeza',w.max().round(3),'alto',h.max().round(3),'cuerpo',w[int(.5*n)].round(3),h[int(.5*n)].round(3))
json.dump(SG,open('sg_piel.json','w'),separators=(',',':'))
