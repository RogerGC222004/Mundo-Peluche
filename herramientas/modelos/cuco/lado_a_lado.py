# referencia (arriba) y modelo (abajo) en las 6 vistas, cada una recortada a su silueta y del mismo alto
import sys,cv2,numpy as np
ref=cv2.imread(sys.argv[1]); mod=cv2.imread(sys.argv[2]); out=sys.argv[3]
def cells(im):
  h,w=im.shape[:2]; return [im[r*h//2:(r+1)*h//2, c*w//3:(c+1)*w//3] for r in (0,1) for c in (0,1,2)]
def crop(c,H):
  g=c.astype(int); m=~((g[:,:,1]>150)&(g[:,:,1]>g[:,:,0]+60)&(g[:,:,1]>g[:,:,2]+60)); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
  ys,xs=np.where(m); c=c[ys.min()-4:ys.max()+5,xs.min()-4:xs.max()+5]; return cv2.resize(c,(int(c.shape[1]*H/c.shape[0]),H),interpolation=cv2.INTER_AREA)
rows=[]
for sel,H in (([0,2,1],220),([4,5],420)):
  top=[crop(cells(ref)[i],H) for i in sel]; bot=[crop(cells(mod)[i],H) for i in sel]
  col=[np.vstack([a,np.full((6,a.shape[1],3),255,np.uint8),cv2.resize(b,(a.shape[1],H))]) for a,b in zip(top,bot)]
  r=np.hstack(sum([[c,np.full((c.shape[0],10,3),255,np.uint8)] for c in col],[]));rows.append(r)
W=max(r.shape[1] for r in rows); rows=[np.pad(r,((0,10),(0,W-r.shape[1]),(0,0)),constant_values=255) for r in rows]
cv2.imwrite(out,np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,88])
