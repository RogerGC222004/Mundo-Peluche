# recorta las 6 vistas de la hoja de referencia (fondo verde de pantalla, 3 columnas x 2 renglones):
# frente, atrás, perfil derecho (cara a la derecha), perfil izquierdo, desde arriba (nariz arriba) y desde abajo.
# uso: python3 recortar_verde.py referencia.jpg carpeta_salida   -> m_<vista>.png (silueta) y c_<vista>.png (recorte a color)
import cv2,numpy as np,sys,os
im=cv2.imread(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True); H,W=im.shape[:2]
b,g,r=[im[:,:,i].astype(int) for i in range(3)]
m=(~((g>150)&(g-r>60)&(g-b>60))).astype(np.uint8)*255; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
for k,n in enumerate(['frente','atras','perfil_der','perfil_izq','arriba','abajo']):
  x0,x1=(k%3)*W//3,(k%3+1)*W//3; y0,y1=(k//3)*H//2,(k//3+1)*H//2; c=m[y0:y1,x0:x1]
  nl,lab,st,_=cv2.connectedComponentsWithStats(c); i=1+np.argmax(st[1:,4]); c=(lab==i).astype(np.uint8)*255
  cn,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros_like(c); cv2.drawContours(f,cn,-1,255,-1)
  ys,xs=np.where(f>0); cv2.imwrite(f'{out}/m_{n}.png',f[ys.min():ys.max()+1,xs.min():xs.max()+1]); cv2.imwrite(f'{out}/c_{n}.png',im[y0:y1,x0:x1][ys.min():ys.max()+1,xs.min():xs.max()+1])
print('listo')
