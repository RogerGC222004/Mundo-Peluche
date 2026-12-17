# encima la silueta de la referencia (rojo) sobre la foto del modelo; python3 encima2.py prefijo_mascara prefijo_foto salida
import cv2,numpy as np,sys
pm,pf,out=sys.argv[1:4]; tiles=[]
for name,ref in [('1_frente','frente'),('3_lado','perfil_der'),('4_atras','atras'),('6_arriba','arriba')]:
  im=cv2.imread(pm+name+'.png'); show=cv2.imread(pf+name+'.png'); bgc=im[2,2].astype(int); mm=((np.abs(im.astype(int)-bgc).max(2))>10).astype(np.uint8)*255; mm=cv2.morphologyEx(mm,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
  ys,xs=np.where(mm>0); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
  R=cv2.imread('/tmp/cj2/m_'+ref+'.png',0); sc=(y1-y0+1)/R.shape[0]; R2=cv2.resize(R,(max(1,int(round(R.shape[1]*sc))),y1-y0+1),interpolation=cv2.INTER_NEAREST)
  canvas=np.zeros_like(mm); cx=(x0+x1)/2; ox=int(round(cx-R2.shape[1]/2))
  for yy in range(R2.shape[0]):
    xx=np.arange(R2.shape[1])+ox; ok=(xx>=0)&(xx<canvas.shape[1]); canvas[y0+yy,xx[ok]]=R2[yy,ok]
  iou=((canvas>0)&(mm>0)).sum()/max(1,((canvas>0)|(mm>0)).sum())
  vis=show.copy(); c1,_=cv2.findContours(canvas,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(vis,c1,-1,(40,40,230),2)
  cv2.putText(vis,'%s %d%%'%(name[2:],round(iou*100)),(10,26),cv2.FONT_HERSHEY_SIMPLEX,.8,(60,60,60),2); tiles.append(vis)
cv2.imwrite(out,np.hstack(tiles)); print('ok')
