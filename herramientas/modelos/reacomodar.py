# Cuando la IA no acomoda las 6 vistas en su cuadrícula (una vista se pasa al cuadrito de junto), esto las encuentra en el mapa
# y pone cada una, igual en la foto y en el mapa, en su cuadrito de una cuadrícula pareja de 3 x 2 (orden: arriba de izquierda a derecha, luego abajo).
# Uso: python3 reacomodar.py ref.jpg mapa.jpg ref_ok.png mapa_ok.png
import sys,cv2,numpy as np
from scipy import ndimage as ndi
ref=cv2.imread(sys.argv[1]); mapa=cv2.imread(sys.argv[2]); g=mapa.astype(int)
fg=~((g[:,:,1]>150)&(g[:,:,1]>g[:,:,0]+60)&(g[:,:,1]>g[:,:,2]+60)); fg=ndi.binary_opening(fg,iterations=2)
big=ndi.binary_dilation(fg,iterations=30); l,n=ndi.label(big); s=ndi.sum(big,l,range(1,n+1))
ids=[i+1 for i in np.argsort(-s)[:6]]; cajas=[]
for i in ids:
  ys,xs=np.where(fg&(l==i)); cajas.append((ys.min(),ys.max(),xs.min(),xs.max()))
cy=np.median([(a+b)/2 for a,b,_,_ in cajas]); arriba=sorted([c for c in cajas if (c[0]+c[1])/2<cy],key=lambda c:c[2]); abajo=sorted([c for c in cajas if (c[0]+c[1])/2>=cy],key=lambda c:c[2])
assert len(arriba)==3 and len(abajo)==3,(len(arriba),len(abajo))
H=max(b-a for a,b,_,_ in cajas)+80; W=max(d-c for _,_,c,d in cajas)+80
def lienzo(im): return np.tile(np.array([0,255,0],np.uint8),(2*H,3*W,1))
R=lienzo(ref); M=lienzo(mapa)
for k,(a,b,c,d) in enumerate(arriba+abajo):
  r0=(k//3)*H+(H-(b-a))//2; c0=(k%3)*W+(W-(d-c))//2
  M[r0:r0+b-a+1,c0:c0+d-c+1]=mapa[a:b+1,c:d+1]; R[r0:r0+b-a+1,c0:c0+d-c+1]=ref[a:b+1,c:d+1]
cv2.imwrite(sys.argv[3],R); cv2.imwrite(sys.argv[4],M); print('listo',[(int(a),int(b),int(c),int(d)) for a,b,c,d in arriba+abajo])
