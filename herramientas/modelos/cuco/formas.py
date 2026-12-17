# Formas de Cuco sacadas del mapa de partes (unidades del juego; el caparazón mide 14 de largo, el piso en y=0, la cabeza hacia +z)
import sys; sys.path.insert(0,'/tmp/cuco')
import numpy as np
from scipy.ndimage import gaussian_filter1d, median_filter
from medidas import *

def suave(x,y,sig,n=None):
  """perfil parejito: interpola en una malla fina y suaviza (sig en unidades)"""
  x=np.asarray(x,float); y=np.asarray(y,float); o=np.argsort(x); x,y=x[o],y[o]
  g=np.linspace(x.min(),x.max(),n or 400); yy=np.interp(g,x,y); d=g[1]-g[0]
  if sig>0: yy=gaussian_filter1d(yy,sig/d,mode='nearest')
  return lambda q:np.interp(q,g,yy)

# ---------- caparazón ----------
c=cols(S,SH); us=np.array(sorted(c)); zs=zS(us)
Ytop_s=suave(zs,[yS(c[u][0]) for u in us],.25)
Ye_s=suave(zs,[yS(c[u][1]) for u in us],.35)
r=rows(T,SH); vs=np.array(sorted(r)); zt=zT(vs)
HW=suave(zt,[(r[v][1]-r[v][0])/2*kx for v in vs],.2)
Z0,Z1=zt.min(),zt.max()   # atrás, adelante
cf=cols(F,SH); uf=np.array(sorted(cf)); xf=xF(uf); yt_f=np.array([yF(cf[u][0]) for u in uf])
# perfil de lado a lado (de frente), normalizado: 1 en medio, ~0.12 en la orilla
Yt_f=suave(np.abs(xf),yt_f,.15)
YE0=float(Ye_s(0.)); TOP0=float(Ytop_s(0.))
def G(t):
  t=np.clip(t,0,1); return np.clip((Yt_f(t*HW(0.))-YE0)/(TOP0-YE0),0,1)
LABIO=.38
def capa_top(x,z):
  hw=np.maximum(HW(z),1e-3); t=np.abs(x)/hw; ye=Ye_s(z)
  return ye+np.maximum(LABIO,(Ytop_s(z)-ye)*G(t))

# ---------- panza (plastrón) ----------
PW,PF,PB,PN=4.79,6.6,6.4,2.2   # medio ancho, largo adelante y atrás, redondez de la orilla
PBOT,PSIDE=1.33,2.7
def panza_rho(x,z):
  L_=np.where(z>=0,PF,PB); return ((np.abs(x)/PW)**PN+(np.abs(z)/L_)**PN)**(1/PN)
def panza_bot(x,z):
  L_=np.where(z>=0,PF,PB); q=np.clip((np.abs(x)/PW)**2+(np.abs(z)/L_)**3.5,0,1)   # plana abajo; de lado se curva como de frente, a lo largo más tarde
  return np.minimum(PBOT+(PSIDE-PBOT)*(1-np.sqrt(1-q)),panza_top(x,z)-.5)   # nunca más delgadita que medio (si no, la orilla de enfrente y la de atrás salen deshilachadas)
def panza_top(x,z):
  # tapada por el caparazón en medio. Adelante baja solo donde sale el cuello (a los lados sube hasta la orilla: así no queda una repisa)
  ye=Ye_s(z); mid=ye+.6
  fr=np.clip((z-3.6)/1.4,0,1); fr=fr*fr*(3-2*fr)
  ca=np.clip((np.abs(x)-1.5)/1.1,0,1); ca=ca*ca*(3-2*ca); low=2.62+(ye+.15-2.62)*ca
  bk=np.clip((-z-4.2)/1.2,0,1); bk=bk*bk*(3-2*bk)
  return mid*(1-fr)+low*fr - (mid-np.maximum(3.0,ye+.2))*bk

# ---------- cuello y cabeza (a lo largo de z) ----------
ZTIP_T=11.76; ZTIP_S=float(zS(max(cols(S,[1,2,4,6]))))
def zt_head(v):   # z de la vista de arriba, estirada para que la punta de la nariz caiga igual que de lado
  z=zT(v); return np.where(z>7,7+(z-7)*(ZTIP_S-7)/(ZTIP_T-7),z)
cn=cols(S,[1,2,4,6]); un=np.array([u for u in sorted(cn) if zS(u)>=7.1]); zn=zS(un)
lo=[yS(cn[u][1]) for u in un]; hi=[yS(cn[u][0]) for u in un]
rn=rows(T,[1,2,4,6]); vn=np.array([v for v in sorted(rn) if v<=176]); zn2=zt_head(vn); hwn=[(rn[v][1]-rn[v][0])/2*kx for v in vn]
# hacia adentro del caparazón: la base del cuello se abre (llena el hueco bajo la orilla de enfrente)
zin=np.array([4.5,5.0,5.5,6.0,6.3,6.6,6.9])
lo_in=np.full(len(zin),2.52); hi_in=4.94-.4*(7.11-zin)
hw_in=np.array([2.9,2.95,2.95,2.65,2.15,1.6,1.36])
LO=suave(np.r_[zin,zn],np.r_[lo_in,lo],.12); HI=suave(np.r_[zin,zn],np.r_[hi_in,hi],.12)
HWN=suave(np.r_[zin,zn2[zn2>7.0]],np.r_[hw_in,np.array(hwn)[zn2>7.0]],.12)
NZ0,NZ1=4.5,ZTIP_S
def NEXP(z): return 2.0+.8*np.clip((z-8.3)/1.0,0,1)   # cuello redondo, cabeza un poco más cuadradita
# ojos (de frente, de lado y de arriba) y la mancha roja (de lado)
OJO=dict(x=1.35,y=5.17,z=10.65,r=.42,ang=45.)
MANCHA=dict(z=9.47,y=5.28)

# ---------- patas (a lo largo de y) ----------
def pata(vista_x,conv_x,lab,mask_side):
  M=vista_x.copy(); mask_side(M); r=rows(M,[lab]); rs=rows(S,[lab])
  ys=[];x0=[];x1=[];z0=[];z1=[]
  for v in sorted(set(r)&set(rs)):
    ys.append(yF(v)); a,b=conv_x(r[v][0]),conv_x(r[v][1]); x0.append(min(a,b)); x1.append(max(a,b)); z0.append(zS(rs[v][0])); z1.append(zS(rs[v][1]))
  ys=np.array(ys); x0,x1,z0,z1=[median_filter(np.array(q),5,mode='nearest') for q in (x0,x1,z0,z1)]
  f=[suave(ys,q,.12) for q in (x0,x1,z0,z1)]
  return f,ys.min(),ys.max()
def _mF(M): M[:,:231]=0
def _mA(M): M[:,229:]=0
PATA_DEL=pata(F,xF,8,_mF); PATA_TRAS=pata(A,xA,9,_mA)

# ---------- colita (a lo largo de z) ----------
ct=cols(S,[12]); ut=np.array(sorted(ct)); ztl=zS(ut)
TLO=suave(ztl,[yS(ct[u][1]) for u in ut],.08); THI=suave(ztl,[yS(ct[u][0]) for u in ut],.08)
rt=rows(T,[12]); vt=np.array(sorted(rt)); _thw=np.array([(rt[v][1]-rt[v][0])/2*kx for v in vt]); _zt=zT(vt); _thw=np.where(_zt>-7.35,np.maximum(_thw,.5),_thw)
THW=suave(_zt,_thw,.08)
TZ0,TZ1=float(ztl.min()),-6.1

# ---------- garritas (de la foto: vista de arriba/abajo para x,z; de frente/atrás para y) ----------
GARRAS_DEL=[(4.67,.47,6.40),(5.69,.59,6.36),(6.51,.70,5.75)]
GARRAS_TRAS=[(4.85,.50,-3.36),(5.85,.58,-3.30),(6.62,.67,-3.91)]

def garra_pos(PT,g):
  """uña en la orilla del pie (en la dirección de la uña de la foto): centro de la uña, dirección y centro del dedito"""
  (fx0,fx1,fz0,fz1),y0,y1=PT; gx,gy,gz=g; y=max(.34,gy-.1)
  cx,cz=(fx0(y)+fx1(y))/2,(fz0(y)+fz1(y))/2; rx,rz=(fx1(y)-fx0(y))/2,(fz1(y)-fz0(y))/2
  d=np.array([gx-cx,gz-cz]); d/=np.linalg.norm(d)
  rb=1/((abs(d[0])/rx)**2.3+(abs(d[1])/rz)**2.3)**(1/2.3)
  c=np.array([cx+d[0]*(rb+.16),y,cz+d[1]*(rb+.16)]); t=np.array([cx+d[0]*(rb-.2),y-.02,cz+d[1]*(rb-.2)])
  return c,d,t
