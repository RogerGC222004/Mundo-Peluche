# Lee el «mapa de partes» de Roger: la misma hoja de 6 vistas, pero cada parte del peluche pintada de un color plano.
# Uso: python3 mapa_partes.py mapa.jpg carpeta   → carpeta/C_<vista>.npy (un número de parte por pixel) y carpeta/partes.jpg (para revisar)
import sys,os,numpy as np,cv2
from scipy import ndimage as ndi
# colores del mapa (en el orden de los números de parte). 0 es el fondo verde.
PALETA=[('fondo',(0,255,0)),('cabeza',(255,0,0)),('oreja',(255,0,255)),('oreja_in',(255,255,255)),('ojo',(0,0,0)),('nariz',(255,128,192)),('pecho',(255,128,0)),
        ('cuerpo',(0,0,255)),('pata_del',(255,255,0)),('anca',(128,0,255)),('pie_tras',(0,255,255)),('planta',(128,64,0)),('cola',(128,128,128)),
        ('hocico',(128,192,255)),('copete',(0,128,128)),('cuerno',(128,128,0)),('mancha',(0,0,128)),('collar',(0,128,0))]   # partes nuevas van al final (así los números de las de antes no cambian). Venado: cuernitos verde olivo, manchitas azul marino. Perrito: collar verde oscuro (y su parche del ojo usa el verde olivo)
VISTAS=['frente','atras','perfil_der','perfil_izq','arriba','abajo']   # cuadrícula de 3 x 2, en este orden
src,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True)
im=cv2.imread(src)[:,:,::-1].astype(np.int32); H,W=im.shape[:2]
pal=np.array([c for _,c in PALETA],np.int32)
lab=np.argmin(((im[:,:,None,:]-pal[None,None])**2).sum(-1),-1).astype(np.int32)   # cada pixel: el color del mapa más parecido
fg=lab!=0; fg=ndi.binary_opening(fg,iterations=2); fg=ndi.binary_fill_holes(fg)
bad=fg&(lab==0); lab[~fg]=0
# las orillas entre dos colores se mezclan y salen grises o cafés (magenta+verde, amarillo+azul…): esas rayitas delgadas no son colita ni almohadita
for nombre,rad in (('cola',3),('planta',2),('copete',3),('anca',2),('cuerno',3),('nariz',3)):   # azul+verde da verde azulado (copete), magenta+azul da morado (anca) rojo+verde da verde olivo (cuerno) y magenta+blanco da rosita (nariz) en la orilla de las orejas
  lb=[n for n,_ in PALETA].index(nombre); m=lab==lb
  k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rad+1,2*rad+1)); bad|=m&(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,k)==0)
idx=ndi.distance_transform_edt(bad,return_distances=False,return_indices=True); lab=lab[idx[0],idx[1]]   # huequitos de fondo dentro del peluche: la parte de al lado
vis=[]
for k,n in enumerate(VISTAS):
  x0,x1=(k%3)*W//3,(k%3+1)*W//3; y0,y1=(k//3)*H//2,(k//3+1)*H//2; L=lab[y0:y1,x0:x1].copy()
  ys,xs=np.where(L!=0); L=L[ys.min():ys.max()+1,xs.min():xs.max()+1]
  bad=np.zeros(L.shape,bool)   # manchitas sueltas (orillas mezcladas entre dos colores): se van con la parte de al lado
  for lb in range(1,len(PALETA)):
    m=(L==lb).astype(np.uint8)
    if not m.any(): continue
    k2,cc,st,_=cv2.connectedComponentsWithStats(m,8); mn=40 if PALETA[lb][0] in ('ojo','nariz','planta') else 25 if PALETA[lb][0]=='mancha' else 300
    for j in range(1,k2):
      if st[j,4]<mn: bad|=cc==j
  idx=ndi.distance_transform_edt(bad,return_distances=False,return_indices=True); L=L[idx[0],idx[1]]
  np.save(f'{out}/C_{n}.npy',L.astype(np.int8)); vis.append(cv2.resize(pal[L].astype(np.uint8),(300,int(300*L.shape[0]/L.shape[1]))))
hm=max(v.shape[0] for v in vis); vis=[np.pad(v,((0,hm-v.shape[0]),(0,4),(0,0)),constant_values=255) for v in vis]
cv2.imwrite(f'{out}/partes.jpg',np.concatenate(vis,1)[:,:,::-1]); print('listo:',', '.join(f'{n}' for n in VISTAS))
