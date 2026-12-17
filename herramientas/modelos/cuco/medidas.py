# medidas de Cuco sacadas del mapa de partes (unidades del juego: el caparazón mide 14 de largo)
import numpy as np
L={n:np.load(f'/tmp/cuco/seg/C_{n}.npy').astype(int) for n in ['frente','atras','perfil_der','perfil_izq','arriba','abajo']}
S,F,A,T,B=L['perfil_der'],L['frente'],L['atras'],L['arriba'],L['abajo']
s=14/504.
zS=lambda u:(u-304)*s; yS=lambda v:(246-v)*s
xF=lambda u:(u-231)*s; yF=yS
xA=lambda u:-(u-229)*s
kx=(199*s)/189; kz=14/509.
xT=lambda u:-(u-235)*kx; zT=lambda v:(427.5-v)*kz
kxb=(199*s)/190; kzb=14/499.
xB=lambda u:(u-236)*kxb; zB=lambda v:(429.5-v)*kzb
SH=[7,14]
def cols(M,labs):
  m=np.isin(M,labs); out={}
  for u in np.where(m.any(0))[0]:
    vv=np.where(m[:,u])[0]; out[u]=(vv.min(),vv.max())
  return out
def rows(M,labs):
  m=np.isin(M,labs); out={}
  for v in np.where(m.any(1))[0]:
    uu=np.where(m[v])[0]; out[v]=(uu.min(),uu.max())
  return out
