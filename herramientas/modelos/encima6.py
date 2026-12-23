# Pone la orilla de la referencia (rojo) encima de las 6 vistas del modelo y dice qué tanto coinciden. Uso: python3 encima6.py referencia.jpg modelo_6_vistas.png salida.jpg
import sys,cv2,numpy as np
ref=cv2.imread(sys.argv[1]); mod=cv2.imread(sys.argv[2]); OUT=sys.argv[3]; HW,R2=(list(map(float,sys.argv[4].split(':')))+[0])[:2] if len(sys.argv)>4 else (0,0); R2=R2 or HW*.62; MAPA=cv2.imread(sys.argv[5]) if len(sys.argv)>5 else None   # con HW: el modelo se fotografió con el marco fijo (FIX=HW) y la referencia se pone igual que en el ajuste
import os
MAG=os.environ.get('FONDO')=='magenta'; LARGO=bool(os.environ.get('LARGO')); ANCHO=bool(os.environ.get('ANCHO'))   # FONDO=magenta: la referencia y las fotos del modelo con fondo magenta
NOM=['Frente','Atrás','Perfil der.','Perfil izq.','Arriba','Abajo']
def cells(im):
  h,w=im.shape[:2]; return [im[r*h//2:(r+1)*h//2, c*w//3:(c+1)*w//3] for r in (0,1) for c in (0,1,2)]
def mask(im):
  g=im.astype(int)
  if MAG: m=~((g[:,:,2]>150)&(g[:,:,0]>150)&(g[:,:,1]<g[:,:,2]-60)&(g[:,:,1]<g[:,:,0]-60))   # fondo magenta (para los animalitos verdes, como la lagartija)
  else: m=~((g[:,:,1]>150)&(g[:,:,1]>g[:,:,0]+60)&(g[:,:,1]>g[:,:,2]+60))
  m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
  k,cc,st,_=cv2.connectedComponentsWithStats(m,8); keep=np.zeros_like(m)
  for j in range(1,k):
    if st[j,4]>st[1:,4].max()*.02: keep[cc==j]=1
  return keep
def hsin(c):
  g=c.astype(int); fg=mask(c)>0; ear=((g[:,:,2]>200)&(g[:,:,1]<90)&(g[:,:,0]>200))|((g>215).all(2)); m=fg&~ear; ys=np.where(m.any(1))[0]; ys2=np.where(fg.any(1))[0]; return ys2.max()-ys.min(), ys2.max()-ys2.min()
tiles=[];res=[]
for n,(rc,mc) in enumerate(zip(cells(ref),cells(mod))):
  mr=mask(rc); mm=mask(mc); ys,xs=np.where(mr); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); Y,X=np.where(mm); Y0,Y1,X0,X1=Y.min(),Y.max(),X.min(),X.max()
  if os.environ.get('PIES') and n<4:   # PIES=mapa.jpg: el piso son los pies, sin la cola (gris en el mapa), cuando la cola cuelga más abajo
    g_=cells(cv2.imread(os.environ['PIES']))[n].astype(int); b_=mr>0; b_&=~((abs(g_[:,:,0]-128)<45)&(abs(g_[:,:,1]-128)<45)&(abs(g_[:,:,2]-128)<45)); b_=cv2.morphologyEx(b_.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); y1=np.where(b_.any(1))[0].max()
  k=(Y1-Y0)/(y1-y0) if n<4 else ((Y1-Y0)/(y1-y0)+(X1-X0)/(x1-x0))/2   # mismo alto (en arriba y abajo: el promedio de alto y ancho)
  if LARGO and n in (2,3): k=(X1-X0)/(x1-x0)
  if ANCHO: k=(X1-X0)/(x1-x0)   # ANCHO=1: todas las vistas se igualan por lo ancho (cuando lo alto cambia a propósito, como las antenas de la mariposa)   # LARGO=1: los perfiles se igualan por lo largo (animales largos y bajitos, como la serpiente de gomita)
  M=np.float32([[k,0,(X0+X1)/2-k*(x0+x1)/2],[0,k,(Y0+Y1)/2-k*(y0+y1)/2]])
  if HW and n<4:
    S=mc.shape[0]; ppu=(S/2)/R2; k=HW*ppu/(y1-y0)
    if MAPA is not None and n>0:   # como en el ajuste: cada vista se iguala al frente por su alto SIN orejas (la IA dibuja unas vistas más chicas)
      hf,tf=hsin(cells(MAPA)[0]); hv,_=hsin(cells(MAPA)[n]); k=hf*HW/tf*ppu/hv
    low=mr[int(y0+(y1-y0)*.45):]; xx=np.where(low.any(0))[0]; cxr=(xx.min()+xx.max())/2 if n<2 else (x0+x1)/2
    M=np.float32([[k,0,S/2-k*cxr],[0,k,S/2+HW/2*ppu-k*y1]])
  mr2=cv2.warpAffine(mr,M,(mc.shape[1],mc.shape[0]),flags=cv2.INTER_NEAREST)
  iou=(mr2&mm).sum()/max(1,(mr2|mm).sum()); res.append(iou)
  t=mc.copy(); cs,_=cv2.findContours(mr2,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(t,cs,-1,(0,0,255),3)
  band=np.full((40,t.shape[1],3),255,np.uint8); cv2.putText(band,f'{NOM[n]}: {iou*100:.0f} %',(10,29),cv2.FONT_HERSHEY_SIMPLEX,.9,(40,40,40),2,cv2.LINE_AA)
  tiles.append(np.concatenate([band,t],0))
cv2.imwrite(OUT,np.concatenate([np.concatenate(tiles[:3],1),np.concatenate(tiles[3:],1)],0),[cv2.IMWRITE_JPEG_QUALITY,88])
print(' '.join(f'{NOM[i]} {r*100:.0f}%' for i,r in enumerate(res)))
