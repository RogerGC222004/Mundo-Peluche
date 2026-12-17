# La piel de Cuco: UV (en una sola imagen: cuello+cabeza, patas, colita y una franjita para garritas e hilo), «huesos» y pesos,
# garritas, naricitas y la sonrisa de hilo. Uso: python3 piel.py → out/cuco_piel.npz
import sys,pickle,json; sys.path.insert(0,'/tmp/cuco')
import numpy as np, cv2
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from skimage import measure
from formas import *
from armar_util import Campo, Rejilla, R_from
P=pickle.load(open('/tmp/cuco/out/piezas.pkl','rb')); CA=pickle.load(open('/tmp/cuco/out/campos.pkl','rb'))
C={k:R_from(*v) for k,v in CA.items()}
S_TEX=12.5   # unidades de largo por toda la imagen (alto): la misma densidad en cuello, cabeza, patas y colita
STRIP=(.25,.03),(.75,.03)   # garritas (beige) e hilo (café oscuro) en la franjita de abajo
BONES=['raiz','cuello','cabeza','pata0','pata1','pata2','pata3','cola']   # patas en el orden del juego: (-x adelante), (+x adelante), (-x atrás), (+x atrás)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))

# ---------- cuello + cabeza ----------
N=P['cuello']; v,f,n=N['v'],N['f'],N['n']
yc=(LO(v[:,2])+HI(v[:,2]))/2; th=np.arctan2(v[:,0],v[:,1]-yc); u=.5+th/(2*np.pi)
# largo de camino desde la punta de la nariz (sobre la malla fina del campo, para que salga parejito)
Cn=C['Cneck']; mv,mf,_,_=measure.marching_cubes(Cn.d,0.,spacing=(Cn.R.h,)*3); mv=mv+Cn.R.lo
e=np.vstack([mf[:,[0,1]],mf[:,[1,2]],mf[:,[2,0]]]); w=np.linalg.norm(mv[e[:,0]]-mv[e[:,1]],axis=1)
G=coo_matrix((w,(e[:,0],e[:,1])),shape=(len(mv),)*2).tocsr(); G=G.maximum(G.T)
tip=np.argmax(mv[:,2]-3*np.abs(mv[:,0])-3*np.abs(mv[:,1]-(LO(NZ1)+HI(NZ1))/2))
dist=dijkstra(G,indices=tip,directed=False)
from scipy.spatial import cKDTree
_,nn=cKDTree(mv).query(v); s=dist[nn]
vv=1-s/S_TEX
print('cuello+cabeza v de %.3f a %.3f'%(vv.min(),vv.max()))
ZJ=8.8; ZN=6.4
wn=ss(5.9,7.0,v[:,2]); wh=ss(ZJ-.65,ZJ+.65,v[:,2])
# pesos: raíz→cuello en la salida del caparazón, cuello→cabeza en la nuca
bi=np.where(wh[:,None]>0,np.stack([np.full(len(v),1),np.full(len(v),2)],1),np.stack([np.full(len(v),0),np.full(len(v),1)],1))
bw=np.where(wh>0,wh,wn)
pivN=np.array([0,(LO(ZN)+HI(ZN))/2,ZN]); pivH=np.array([0,(LO(ZJ)+HI(ZJ))/2,ZJ])
piezas=[dict(v=v,f=f,n=n,uv=np.stack([u,vv],1),bi=bi,bw=bw,seam=True)]
# la mancha roja: los puntos de la piel que de lado caen en la mancha del mapa → su elipse en la imagen
Ms=(np.load('/tmp/cuco/seg/C_perfil_der.npy')==2)
uS=np.round(v[:,2]/(14/504.)+304).astype(int); vS=np.round(246-v[:,1]/(14/504.)).astype(int)
ok=(n[:,0]>.2)&(uS>=0)&(uS<Ms.shape[1])&(vS>=0)&(vS<Ms.shape[0])
inm=np.zeros(len(v),bool); inm[ok]=Ms[vS[ok],uS[ok]]
# para que salga parejito: muestrea la superficie fina (más puntos)
_,nnf=cKDTree(v).query(mv)
fu=.5+np.arctan2(mv[:,0],mv[:,1]-(LO(mv[:,2])+HI(mv[:,2]))/2)/(2*np.pi); fv=1-dist/S_TEX
uS2=np.round(mv[:,2]/(14/504.)+304).astype(int); vS2=np.round(246-mv[:,1]/(14/504.)).astype(int)
fn_=Cn.normal(mv); ok2=(fn_[:,0]>.2)&(uS2>=0)&(uS2<Ms.shape[1])&(vS2>=0)&(vS2<Ms.shape[0])
sel=np.zeros(len(mv),bool); sel[ok2]=Ms[vS2[ok2],uS2[ok2]]
pts=np.stack([fu[sel],fv[sel]],1); c0=pts.mean(0); cov=np.cov((pts-c0).T); ev,evec=np.linalg.eigh(cov)
MANCHA_UV=dict(u=float(c0[0]),v=float(c0[1]),a=float(2*np.sqrt(ev[1])),b=float(2*np.sqrt(ev[0])),ang=float(np.arctan2(evec[1,1],evec[0,1])),n=int(sel.sum()))
px=np.stack([fu[sel]*512,(1-fv[sel])*1024],1); c1=px.mean(0); ev2,evec2=np.linalg.eigh(np.cov((px-c1).T))
MANCHA_PX=dict(cx=float(c1[0]),cy=float(c1[1]),a=float(2*np.sqrt(ev2[1])),b=float(2*np.sqrt(ev2[0])),ang=float(np.degrees(np.arctan2(evec2[1,1],evec2[0,1]))))
print('mancha',MANCHA_UV,MANCHA_PX)

# ---------- patas ----------
def pata_piel(N,PT,bone,lado_z):
  v,f,n=N['v'],N['f'],N['n']; (fx0,fx1,fz0,fz1),y0,y1=PT
  yy=np.clip(v[:,1],y0,y1); cx=(fx0(yy)+fx1(yy))/2; cz=(fz0(yy)+fz1(yy))/2
  th=np.arctan2(v[:,0]-cx,v[:,2]-cz); u=((th+np.pi/2)/(2*np.pi))%1.0   # la costura mira hacia el cuerpo (-x)
  vv=.07+np.maximum(v[:,1],0)/S_TEX   # el pie cae en la franja lisa de abajo (sin rayitas, como la referencia)
  w=ss(2.25,3.0,v[:,1])   # arriba (bajo la orilla) se queda pegada al cuerpo
  bi=np.stack([np.full(len(v),bone),np.zeros(len(v),int)],1)
  yp=min(2.75,y1); piv=np.array([(fx0(yp)+fx1(yp))/2,yp,(fz0(yp)+fz1(yp))/2])
  return dict(v=v,f=f,n=n,uv=np.stack([u,vv],1),bi=bi,bw=w,seam=True,uesc=.5),piv   # (uesc: media vuelta de la imagen alrededor de la pata = menos rayitas, como la referencia)
pd,pivD=pata_piel(P['pata_del'],PATA_DEL,4,1); pt,pivT=pata_piel(P['pata_tras'],PATA_TRAS,6,-1)
def espejo(p,bone):
  q=dict(p); q['v']=p['v']*[-1,1,1]; q['n']=p['n']*[-1,1,1]; q['f']=p['f'][:,::-1].copy(); q['bi']=np.where(p['bi']==p['bi'][0,0],bone,p['bi']); return q
piezas+=[espejo(pd,3),pd,espejo(pt,5),pt]
# ---------- colita ----------
N=P['cola']; v,f,n=N['v'],N['f'],N['n']; zz=np.clip(v[:,2],TZ0,-6.6); yct=(TLO(zz)+THI(zz))/2
u=.5+np.arctan2(v[:,0],v[:,1]-yct)/(2*np.pi); vv=.15+(-5.5-v[:,2])/S_TEX
w=ss(-6.9,-6.3,v[:,2]); bi=np.stack([np.full(len(v),7),np.zeros(len(v),int)],1)   # adentro del caparazón se queda pegada al cuerpo
pivC=np.array([0,(TLO(-6.9)+THI(-6.9))/2,-6.8])
piezas.append(dict(v=v,f=f,n=n,uv=np.stack([u,vv],1),bi=bi,bw=w,seam=True))

# ---------- garritas (conitos suaves, de la foto) ----------
def cono(base,tip,R0,seg=8,anillos=4,uvp=(.25,.03),domo=False):
  ax=tip-base; L=np.linalg.norm(ax); ax/=L; a=np.cross(ax,[0,1,0]);
  if np.linalg.norm(a)<1e-3: a=np.cross(ax,[1,0,0])
  a/=np.linalg.norm(a); b=np.cross(ax,a)
  V=[];Nn=[]
  for i in range(anillos):
    t=i/anillos; r=R0*np.sqrt(1-t*t) if domo else R0*(1-t**1.7)**.55
    for k in range(seg):
      ang=2*np.pi*k/seg; d=np.cos(ang)*a+np.sin(ang)*b; V.append(base+ax*L*t+d*r); Nn.append(d*.85+ax*.5)
  V.append(tip); Nn.append(ax)
  F=[]
  for i in range(anillos-1):
    for k in range(seg):
      a0=i*seg+k; a1=i*seg+(k+1)%seg; b0=a0+seg; b1=a1+seg; F+= [[a0,a1,b1],[a0,b1,b0]]
  tp=len(V)-1
  for k in range(seg): F.append([(anillos-1)*seg+k,(anillos-1)*seg+(k+1)%seg,tp])
  V=np.array(V); Nn=np.array(Nn); Nn/=np.linalg.norm(Nn,axis=1)[:,None]
  return dict(v=V,f=np.array(F),n=Nn,uv=np.tile(uvp,(len(V),1)))
def garras(lista,PT,bone):
  out=[]
  for gg in lista:
    # uñita redondita (media bolita) en la punta de cada dedito, en la orilla del pie, bajita y hacia el frente
    c,dh,_=garra_pos(PT,gg); d=np.array([dh[0],-.3,dh[1]]); d/=np.linalg.norm(d)
    base=c-d*.2; tip=c+d*.24; g=cono(base,tip,.27,seg=10,anillos=4,domo=True); g['bi']=np.stack([np.full(len(g['v']),bone),np.zeros(len(g['v']),int)],1); g['bw']=np.zeros(len(g['v'])); g['seam']=False; out.append(g)
  return out
fdc=(float((PATA_DEL[0][0](.5)+PATA_DEL[0][1](.5))/2),float((PATA_DEL[0][2](.5)+PATA_DEL[0][3](.5))/2))
ftc=(float((PATA_TRAS[0][0](.5)+PATA_TRAS[0][1](.5))/2),float((PATA_TRAS[0][2](.5)+PATA_TRAS[0][3](.5))/2))
gd=garras(GARRAS_DEL,PATA_DEL,4); gt=garras(GARRAS_TRAS,PATA_TRAS,6)
for g in gd: piezas+=[espejo(g,3),g]
for g in gt: piezas+=[espejo(g,5),g]

# ---------- naricitas y sonrisa de hilo ----------
def al_frente(x,y):   # punto de la cara de enfrente (viniendo desde adelante)
  z=NZ1+.6
  while Cn.val(np.array([[x,y,z]]))[0]>0 and z>8: z-=.01
  return np.array([x,y,z])
def al_lado(z,y,sd=1):
  x=sd*3.
  while Cn.val(np.array([[x,y,z]]))[0]>0 and abs(x)>0: x-=sd*.01
  return np.array([x,y,z])
def bolita(c,nrm,r,rn,seg=8,uvp=(.75,.03)):
  a=np.cross(nrm,[0,1,0]); a/=np.linalg.norm(a); b=np.cross(nrm,a); V=[];Nn=[]
  for i in range(1,seg//2):
    ph=np.pi*i/(seg//2)
    for k in range(seg):
      t=2*np.pi*k/seg; d=np.cos(ph)*nrm*rn+np.sin(ph)*(np.cos(t)*a+np.sin(t)*b)*r; V.append(c+d); q=np.cos(ph)*nrm/rn+np.sin(ph)*(np.cos(t)*a+np.sin(t)*b)/r; Nn.append(q/np.linalg.norm(q))
  V+= [c+nrm*rn,c-nrm*rn]; Nn+=[nrm,-nrm]; F=[]; m=seg//2-1
  for i in range(m-1):
    for k in range(seg):
      a0=i*seg+k; a1=i*seg+(k+1)%seg; F+=[[a0,a1+seg,a1],[a0,a0+seg,a1+seg]]
  t0=len(V)-2; t1=len(V)-1
  for k in range(seg): F.append([k,(k+1)%seg,t0]); F.append([(m-1)*seg+k,t1,(m-1)*seg+(k+1)%seg])
  V=np.array(V); F=np.array(F)
  fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);
  if (fn*(V[F].mean(1)-c)).sum()<0: F=F[:,::-1]
  return dict(v=V,f=F,n=np.array(Nn),uv=np.tile(uvp,(len(V),1)))
extra=[]
for sd in (-1,1):
  p=al_frente(sd*.26,4.93); nr=Cn.normal(p[None])[0]; extra.append(bolita(p-nr*.01,nr,.085,.045))
FR=[(0,4.08),(.25,4.07),(.5,4.04),(.75,4.04),(.95,4.1),(1.12,4.24)]
front=[al_frente(x,y) for x,y in FR]
side=[al_lado(z,y) for z,y in ((10.95,4.4),(10.72,4.52),(10.55,4.6))]
pts=np.array([al_lado(z,y,-1) for z,y in ((10.55,4.6),(10.72,4.52),(10.95,4.4))]+[al_frente(-x,y) for x,y in FR[:0:-1]]+front+side)
# curvita suave y pareja, pegada a la cara
def catmull(P,k=8):
  P=np.vstack([P[0],P,P[-1]]); out=[]
  for i in range(1,len(P)-2):
    for t in np.linspace(0,1,k,endpoint=False):
      p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]; out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
  out.append(P[-2]); return np.array(out)
cur=catmull(pts); cur=Cn.pegar(cur)
seg=np.linalg.norm(np.diff(cur,axis=0),axis=1); acc=np.r_[0,np.cumsum(seg)]; L=acc[-1]; m=int(L/.11)
cur=np.stack([np.interp(np.linspace(0,L,m),acc,cur[:,i]) for i in range(3)],1); cur=Cn.pegar(cur)
def tubo(cur,r,lados=6,uvp=(.75,.03)):
  nr=Cn.normal(cur); c=cur-nr*.012; V=[];Nn=[]
  for i in range(len(c)):
    t=c[min(i+1,len(c)-1)]-c[max(i-1,0)]; t/=np.linalg.norm(t); a=np.cross(t,nr[i]); a/=np.linalg.norm(a); b=np.cross(a,t)
    rr=r*(.55+.45*np.sin(np.pi*min(1,i/3,(len(c)-1-i)/3)))
    for k in range(lados):
      ang=2*np.pi*k/lados; d=np.cos(ang)*a+np.sin(ang)*b; V.append(c[i]+d*rr); Nn.append(d)
  F=[]
  for i in range(len(c)-1):
    for k in range(lados):
      a0=i*lados+k; a1=i*lados+(k+1)%lados; F+=[[a0,a1,a1+lados],[a0,a1+lados,a0+lados]]
  V=np.array(V); F=np.array(F); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
  if (fn*np.array(Nn)[F].mean(1)).sum()<0: F=F[:,::-1]
  return dict(v=V,f=F,n=np.array(Nn),uv=np.tile(uvp,(len(V),1)))
extra.append(tubo(cur,.055,lados=5))
for g in extra: g['bi']=np.stack([np.full(len(g['v']),2),np.zeros(len(g['v']),int)],1); g['bw']=np.zeros(len(g['v'])); g['seam']=False
piezas+=extra

# ---------- juntar y cortar la costura de la U (abajo) ----------
V=[];Nn=[];UV=[];BI=[];BW=[];F=[];o=0
for p in piezas:
  v,f,n,uv,bi,bw=p['v'],p['f'],p['n'],p['uv'].copy(),p['bi'],p['bw']
  if p['seam']:
    du=uv[f,0]; cr=(du.max(1)-du.min(1))>.5; dup={}
    v=list(v);n=list(n);uv=list(uv);bi=list(bi);bw=list(bw); f=f.copy()
    for t in np.where(cr)[0]:
      for j in range(3):
        k=f[t,j]
        if uv[k][0]<.5:
          if k not in dup: dup[k]=len(v); v.append(v[k]); n.append(n[k]); uv.append(uv[k]+[1,0]); bi.append(bi[k]); bw.append(bw[k])
          f[t,j]=dup[k]
    v,n,uv,bi,bw=map(np.array,(v,n,uv,bi,bw))
  if p.get('uesc'): uv=uv*[p['uesc'],1]
  V.append(v);Nn.append(n);UV.append(uv);BI.append(bi);BW.append(bw);F.append(f+o);o+=len(v)
V,Nn,UV,BI,BW,F=[np.concatenate(q) for q in (V,Nn,UV,BI,BW,F)]
print('piel:',len(V),'puntos',len(F),'triángulos')
piv=dict(cuello=pivN.tolist(),cabeza=pivH.tolist(),pata_del=pivD.tolist(),pata_tras=pivT.tolist(),cola=pivC.tolist())
np.savez('/tmp/cuco/out/cuco_piel.npz',v=V,n=Nn,uv=UV,bi=BI,bw=BW,f=F)
json.dump(dict(piv=piv,mancha=MANCHA_UV,mancha_px=MANCHA_PX,ojo=OJO),open('/tmp/cuco/out/cuco_info.json','w'),indent=1)
print(json.dumps(piv))
