# La piel nueva de la medusa del mar (#33), hecha con la hoja de 6 vistas y el mapa de partes de Roger (18 dic 2026).
# Como es redondita (igual por todos lados), se arma con medidas de la hoja en lugar de bolitas: la campana dando vueltas con la forma de frente,
# su orilla en 12 olitas (desde abajo) que cuelgan un poquito, su panza planita, 4 bracitos en tira con ondita y la puntita en pico,
# y 10 tentáculos delgaditos con una curvita (donde salen desde abajo). Muy ligerita: hay unas 225 en el mar.
# Colores (el juego le pone su color encima a cada una): campana clarita, orilla y panza un poquito más oscuritas, bracitos y tentáculos más claritos.
# El juego la dibuja brillando y sin sombras: los tonitos son los que dejan ver las partes. Sin boca. Los ojitos van aparte (los del mar).
# Uso (en la carpeta con seg/ de mapa_partes.py): python3 piel_medusa.py → out/piel.json
import numpy as np,json,os,base64,trimesh
from scipy import ndimage as ndi
os.makedirs('out',exist_ok=True)
Lf=np.load('seg/C_frente.npy').astype(int); Lb=np.load('seg/C_abajo.npy').astype(int)
RIM=.6   # de la orilla al centro (como la de antes)
_ys,_xs=np.where(np.isin(Lf,[1,2])); W=_xs.max()-_xs.min(); E=2*RIM/W; CX=(_xs.min()+_xs.max())/2
_ys6,_=np.where(Lf==6); R0=int(np.median(_ys6))   # la panza: ahí es y=0
def yF(r): return (R0-r)*E
def mitad_ancho(r,partes): c=np.where(np.isin(Lf[r],partes))[0]; return (c.max()-c.min())/2*E if len(c) else 0.
_r1=np.where((Lf==1).any(1))[0]; TOPR=_r1.min(); RIMR=np.where((Lf==2).any(1))[0].min()
# ---------- la campana: (radio, alto) de arriba a abajo ----------
DOMO=[(0.,yF(TOPR))]+[(mitad_ancho(r,[1]),yF(r)) for r in np.linspace(TOPR+(RIMR-TOPR)*.12,RIMR,5).astype(int)]
_ro=np.where(np.isin(Lb,[2]).any(0))[0]; _ri=np.where((Lb==6).any(0))[0]; RIN=(_ri.max()-_ri.min())/2/((_ro.max()-_ro.min())/2)*RIM   # la panza planita (desde abajo)
YR=yF(np.where((Lf==2).any(1))[0].max())   # hasta dónde cuelgan las olitas
ORILLA=[(RIM*.985,DOMO[-1][1]-.03),(RIM,(DOMO[-1][1]+YR)/2),(RIM*.96,YR*.6+.0),(RIN,.0)]
OLAS=12; AO=.035   # olitas de la orilla: cuántas y qué tanto salen
def anillo(r,y,n,ola=0.):
  t=np.arange(n)/n*2*np.pi+np.pi/n; rr=r*(1+ola*AO/RIM*np.cos(OLAS*t)); yy=y-ola*.022*(1+np.cos(OLAS*t))/2
  return np.stack([rr*np.sin(t),yy,rr*np.cos(t)],1)
def puente(a0,na,b0,nb):   # une un anillo de na puntos con el siguiente de nb (nb = na, 2·na o na/2)
  F=[]
  if 2*nb==na: return [f[::-1] for f in puente(b0,nb,a0,na)]   # (de muchos a pocos: el mismo puente al revés)
  if nb==na:
    for i in range(na): j=(i+1)%na; F+=[[a0+i,b0+i,b0+j],[a0+i,b0+j,a0+j]]
  else:
    for i in range(na): j=(i+1)%na; F+=[[a0+i,b0+2*i,b0+2*i+1],[a0+i,b0+2*i+1,a0+j],[a0+j,b0+2*i+1,b0+(2*i+2)%nb]]
  return F
V=[];F=[];R=[];REF=[]   # REF: un punto de adentro de cada pieza (para que todos los triangulitos miren hacia afuera)
def pieza(rings,rol,polo=None,centro=None):   # rings: lista de (puntos); polo arriba y centro abajo (opcionales)
  global V,F,R,REF
  b=len(V); idx=[]
  if polo is not None: V.append(polo); R.append(rol); REF.append([0,.3,0]); p=len(V)-1
  for pts in rings: idx.append((len(V),len(pts))); V+=list(pts); R+=[rol]*len(pts); REF+=[[0,.3,0]]*len(pts)
  if polo is not None:
    a0,n=idx[0]; F+=[[p,a0+(i+1)%n,a0+i] for i in range(n)]
  for (a0,na),(b0,nb) in zip(idx[:-1],idx[1:]): F+=puente(a0,na,b0,nb)
  if centro is not None:
    V.append(centro); R.append(rol); REF.append([0,.3,0]); c=len(V)-1; a0,n=idx[-1]; F+=[[c,a0+i,a0+(i+1)%n] for i in range(n)]
N1,N2=18,36
dom=[anillo(r,y,N1) for r,y in DOMO[1:-1]]+[anillo(*DOMO[-1],N2,.3)]
pieza(dom,0,polo=[0,DOMO[0][1],0])
ori=[anillo(*DOMO[-1],N2,.3),anillo(*ORILLA[0],N2,.6),anillo(*ORILLA[1],N2,1.),anillo(*ORILLA[2],N2,1.)]
pieza(ori,1)
pan=[anillo(*ORILLA[2],N2,1.),anillo(RIN,ORILLA[3][1],N2,.4),anillo(RIN*.5,.01,N1)]
pieza(pan,2,centro=[0,.02,0])
BELL=len(V)
# ---------- tentáculos: donde salen desde abajo, delgaditos, con una curvita, hasta lo de frente ----------
_l,_n=ndi.label(Lb==10); cy,cx=(np.array(Lb.shape)-1)/2.; RT=np.median([np.hypot(*(np.array(ndi.center_of_mass(Lb==10,_l,i))-[cy,cx])) for i in range(1,_n+1)])/((_ro.max()-_ro.min())/2)*RIM
YT=yF(np.where((Lf==10).any(1))[0].max()); NT=_n; print('tentáculos',NT,'a',round(RT,3),'hasta',round(YT,3))
def tubo(pts,radios,lados,rol,aplana=1.,ang=0.):
  global V,F,R,REF
  ini=len(V); n=len(pts)
  for k in range(n):
    d=pts[min(k+1,n-1)]-pts[max(k-1,0)]; d/=np.linalg.norm(d); a=np.array([np.cos(ang),0,np.sin(ang)]); a-=d*np.dot(a,d); a/=np.linalg.norm(a); b=np.cross(d,a)
    for s in range(lados): t=s/lados*2*np.pi; V.append(pts[k]+radios[k]*(np.cos(t)*a+np.sin(t)*b*aplana)); R.append(rol); REF.append(pts[k])
  for k in range(n-1):
    for s in range(lados):
      i=ini+k*lados+s; j=ini+k*lados+(s+1)%lados; F+=[[i,i+lados,j+lados],[i,j+lados,j]]
  V.append(pts[-1]+(pts[-1]-pts[-2])*.3); R.append(rol); REF.append(pts[-1]); c=len(V)-1; last=ini+(n-1)*lados
  F+=[[last+s,c,last+(s+1)%lados] for s in range(lados)]
  V.append(pts[0]+(pts[0]-pts[1])*.3); R.append(rol); REF.append(pts[0]); c0=len(V)-1
  F+=[[ini+(s+1)%lados,c0,ini+s] for s in range(lados)]
for i in range(NT):
  a=(i+.5)/NT*2*np.pi; u=np.array([np.sin(a),0,np.cos(a)]); w=np.array([np.cos(a),0,-np.sin(a)])
  s=np.linspace(0,1,6); y=.03+(YT-.03)*s; off=.05*np.sin(s*np.pi*1.4+i*1.7)
  pts=np.array([u*RT*(1+.08*k)+w*o+[0,yy,0] for k,yy,o in zip(s,y,off)])
  tubo(pts,np.full(6,.017),4,4,ang=a)
# ---------- bracitos: 4 tiras con ondita, la puntita en pico ----------
_ya=np.where((Lf==8).any(1))[0]; YA=yF(_ya.max()); _c=np.where((Lf==8).any(0))[0]; WA=(_c.max()-_c.min())*E
for i in range(4):
  a=np.pi/4+i*np.pi/2; u=np.array([np.sin(a),0,np.cos(a)]); w=np.array([np.cos(a),0,-np.sin(a)])
  s=np.linspace(0,1,6); y=.02+(YA-.02)*s; off=.035*np.sin(s*np.pi*2+i)
  pts=np.array([u*(WA*.28+.03*k)+w*o+[0,yy,0] for k,yy,o in zip(s,y,off)])   # (de canto hacia afuera, como una crucecita desde abajo, ondeando de lado)
  rad=WA*.26*np.array([.7,1,1,.95,.8,.35]); tubo(pts,rad,5,3,aplana=.3,ang=a)
V=np.array(V,float); F=np.array(F,int); R=np.array(R,np.uint8); REF=np.array(REF,float)
_n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); _o=V[F].mean(1)-REF[F].mean(1); _mal=(_n*_o).sum(1)<0; F[_mal]=F[_mal][:,::-1]   # todos hacia afuera
print('volteados',int(_mal.sum()))
# luz: lisita en cada pieza (los puntos repetidos de las orillas de color toman la misma luz)
q=np.round(V,5); _,inv=np.unique(q,axis=0,return_inverse=True); inv=inv.ravel()
T=trimesh.Trimesh(np.array([V[inv==k][0] for k in range(inv.max()+1)]),inv[F],process=False); N=T.vertex_normals[inv]
# los ojitos: de frente dónde están, encima de la piel de la campana
_l,_n=ndi.label(Lf==4); cs=[ndi.center_of_mass(Lf==4,_l,i) for i in range(1,_n+1)]; ey,ex=max(cs,key=lambda c:c[1])
_e=_l==(1+int(np.argmax([c[1] for c in cs]))); er=np.sqrt(_e.sum()/np.pi)*E*1.1
xe=(ex-CX)*E; ye=yF(ey); rr=np.interp(ye,[p[1] for p in DOMO[::-1]],[p[0] for p in DOMO[::-1]]); ze=np.sqrt(max(rr*rr-xe*xe,1e-4))
P0=np.array([xe,ye,ze]); i=np.argmin(np.linalg.norm(V[:BELL]-P0,axis=1)); ne=N[i]/np.linalg.norm(N[i]); Pe=P0+ne*er*.14
print('ojos',Pe.round(3),'radio',round(er,3),'mira',ne.round(2))
print('medusa',len(V),'puntos',len(F),'triángulos','por color',np.bincount(R[F[:,0]],minlength=5))
QS=float(np.abs(V).max())*1.002; buf=np.round(V/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+R.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=F.astype('<u2').tobytes()
D={'n':len(V),'f':len(F),'q':round(QS,5),'b':base64.b64encode(buf).decode(),'eyes':[round(float(v),3) for v in [*Pe,er,*ne]]}
np.savez('out/malla.npz',P=V,F=F,R=R); json.dump(D,open('out/piel.json','w'))
json.dump({'nota':'medusa #33: la campana late (y > -0.05) y los bracitos y tentáculos se mecen (aw=1, más abajo más)','orilla':RIM,'tentaculos':int(NT),'largo_tentaculos':round(-YT,3),'bracitos':4},open('out/huesos.json','w'))
