# Ratoncito (v315): en el mapa los bigotitos salieron blancos, como lo de adentro de las orejas. Este paso los separa (después de mapa_partes.py):
# lo blanco que toca lo magenta de la oreja se queda como oreja; lo demás son bigotitos: se guardan en seg/B_<vista>.npy y su lugar toma la parte de junto.
# Uso: python3 bigotes_mapa.py seg
import sys, numpy as np, cv2
from scipy import ndimage as ndi
D=sys.argv[1] if len(sys.argv)>1 else 'seg'
for v in ['frente','atras','perfil_der','perfil_izq','arriba','abajo']:
  L=np.load('%s/C_%s.npy'%(D,v)); W=(L==3); n,cc=cv2.connectedComponents(W.astype(np.uint8),connectivity=8); oreja=cv2.dilate((L==2).astype(np.uint8),np.ones((7,7),np.uint8))>0
  big=np.zeros_like(W)
  for j in range(1,n):
    m=cc==j
    if not (m&oreja).any(): big|=m
  big=cv2.dilate(big.astype(np.uint8),np.ones((3,3),np.uint8))>0; big&=~(L==2)&~(cv2.dilate(((L==3)&~big).astype(np.uint8),np.ones((3,3),np.uint8))>0)   # (un poquito más ancho para llevarse la orillita mezclada)
  _,ind=ndi.distance_transform_edt(big,return_indices=True); L2=L[ind[0],ind[1]]   # cada puntito de bigote toma la parte más cercana que no es bigote
  np.save('%s/B_%s.npy'%(D,v),big); np.save('%s/C_%s.npy'%(D,v),L2.astype(L.dtype)); print(v,'bigotes',int(big.sum()),'puntitos')
