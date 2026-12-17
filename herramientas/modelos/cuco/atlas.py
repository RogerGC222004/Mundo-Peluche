# La imagen de la piel de Cuco (512 x 1024) como la dibuja el juego, para revisar: python3 atlas.py ia|clasica salida.png
import sys,json,numpy as np,cv2
modo=sys.argv[1]; out=sys.argv[2]
I=json.load(open('/tmp/cuco/out/cuco_info.json')); M=I['mancha_px']
W,H=512,1024
if modo=='ia':
  sk=cv2.imread('/tmp/cuco/tex/tortu_piel.jpg'); c=cv2.resize(sk,(W,H),interpolation=cv2.INTER_AREA)
else:
  c=np.zeros((H,W,3),np.uint8); c[:]=(0x27,0x49,0x3a)
  for k in range(26):
    u=(k+.5)/26; col=(96,212,222) if k%3==0 else (84,196,190); lw=3 if k%3==0 else 2
    pts=[(int((u+.008*np.sin(v*11*2+k*1.7))*W),int(v*H)) for v in np.arange(0,1.001,.02)]
    cv2.polylines(c,[np.array(pts)],False,col,lw,cv2.LINE_AA)
# mancha roja (los dos lados)
pt=cv2.imread('/tmp/cuco/tex/tortu_mancha.jpg')
for sd in (1,-1):
  cx=M['cx'] if sd>0 else W-M['cx']; ang=M['ang'] if sd>0 else 180-M['ang']
  if modo=='ia':   # como texIADecal del juego: la imagen entera, con la orilla difuminada, girada
    w,h=int(2*M['b']*1.15/.31),int(2*M['a']*1.15/.71); d=cv2.resize(pt,(w,h)).astype(np.float32)
    yy,xx=np.mgrid[0:h,0:w]; rr=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2)); mask=np.clip((1-rr)/(1-.62),0,1).astype(np.float32)
    A=cv2.getRotationMatrix2D((w/2,h/2),-(ang-90),1); A[0,2]+=cx-w/2; A[1,2]+=M['cy']-h/2
    big=cv2.warpAffine(d,A,(W,H)); bm=cv2.warpAffine(mask,A,(W,H))
    c=(c*(1-bm[:,:,None])+big*bm[:,:,None]).astype(np.uint8)
  else:
    cv2.ellipse(c,(int(cx),int(M['cy'])),(int(M['a']*1.1),int(M['b']*1.1)),ang,0,360,(43,64,217),-1,cv2.LINE_AA)
# la punta de la nariz lisita (ahí se juntan todas las rayitas)
avg=np.array((40,86,77) if modo=='ia' else (0x27,0x49,0x3a),float)
for y in range(0,215):   # punta de la nariz
  a=np.clip(1-(y-120)/95,0,1)*.94; c[y]=(c[y]*(1-a)+avg*a).astype(np.uint8)
for y in range(850,960):   # los pies
  a=np.clip((y-860)/61,0,1)*.92; c[y]=(c[y]*(1-a)+avg*a).astype(np.uint8)
# franjita de abajo: garritas (beige) e hilo (café oscuro)
c[H-64:,:W//2]=(166,207,217); c[H-64:,W//2:]=(16,28,42)
cv2.imwrite(out,c)
