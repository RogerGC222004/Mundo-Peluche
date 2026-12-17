# Dibuja, vista por vista, el mapa de partes (izquierda) junto a lo que dan los huesos (derecha): ver.png. Uso: python3 ver_huesos.py best3.npy
import sys,numpy as np,cv2
ARG=sys.argv[1] if len(sys.argv)>1 else 'best3.npy'; sys.argv=['x','4']; import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ajustar_huesos.py')).read().split("if __name__")[0])
x=np.load(ARG)
set_ds(4); sc,pred=score(x); print(sc)
PAL={-1:(0,255,0),-2:(128,64,0)}; cols=[(255,0,0),(255,0,255),(255,128,0),(0,0,255),(255,255,0),(128,0,255),(0,255,255),(128,128,128)]
for i,c in enumerate(cols): PAL[i]=c
o=0; tiles=[]
for (P,d,R),n_ in zip(VIEWS,NPX):
  r=RR[o:o+n_].reshape(R.shape); p=pred[o:o+n_].reshape(R.shape); o+=n_
  a=np.zeros(R.shape+(3,),np.uint8); b=a.copy()
  for k,c in PAL.items(): a[r==k]=c; b[p==k]=c
  t=np.concatenate([a,np.full((R.shape[0],4,3),255,np.uint8),b],1); t=cv2.resize(t,(t.shape[1]*190//t.shape[0],190),interpolation=cv2.INTER_NEAREST); tiles.append(t)
W=max(t.shape[1] for t in tiles); tiles=[np.pad(t,((0,6),(0,W-t.shape[1]),(0,0)),constant_values=255) for t in tiles]
cv2.imwrite('ver.png',np.concatenate([np.concatenate(tiles[:3],0),np.concatenate(tiles[3:],0)],1)[:,:,::-1])
