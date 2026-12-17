# el ala abierta de la gaviota, sacada de la hoja volando (vuelo.jpg: vista de arriba a la izquierda y de frente a la derecha)
# toma el ala izquierda de la vista de arriba (lo que sale del cuerpo), la voltea para que salga hacia +x y guarda su silueta y la escala → ala2d.npz
import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1] if len(sys.argv)>1 else 'vuelo.jpg'); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(int)
verde=(hsv[:,:,0]>35)&(hsv[:,:,0]<85)&(hsv[:,:,1]>120); obj=cv2.morphologyEx((~verde).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0
mitad=im.shape[1]//2; L=obj[:,:mitad]; R=obj[:,mitad:]
sp=[]
for y in range(L.shape[0]):
  xs=np.where(L[y])[0]; sp.append((xs.min(),xs.max()) if len(xs) else None)
width=np.array([s[1]-s[0] if s else 0 for s in sp]); rows=np.where(width>0)[0]
wr=np.where(width>width[rows].max()*.55)[0]; y0,y1=wr.min()-8,wr.max()+8; a0,a1=sp[y0][0],sp[y1][0]   # filas con alas y la orilla del cuerpo arriba y abajo de ellas
wing=np.zeros_like(L)
for y in range(wr.min(),wr.max()+1):
  t=(y-y0)/(y1-y0); aL=a0+(a1-a0)*t-6; xs=np.where(L[y])[0]; xs=xs[xs<aL]; wing[y,xs]=1
k,cc,st,cen=cv2.connectedComponentsWithStats(wing.astype(np.uint8),8); wing=cc==(1+np.argmax(st[1:,4])); wing=wing[:,::-1].copy()
cab=max((s[1]-s[0]) for s in [ (np.where(R[y])[0].min(),np.where(R[y])[0].max()) for y in range(R.shape[0]//5,R.shape[0]*2//5) if R[y].any()])   # ancho de la cabeza de frente
kk=.395/cab   # la cabeza mide .395 de ancho en la hoja paradita (mismas medidas que el ajuste)
ys,xs=np.where(wing); W=wing[ys.min()-6:ys.max()+7, xs.min()-6:xs.max()+7]
np.savez_compressed('ala2d.npz',wing=W,k=kk,pad=6); print('ala: largo',round((xs.max()-xs.min())*kk,3),'ancho',round((ys.max()-ys.min())*kk,3))
