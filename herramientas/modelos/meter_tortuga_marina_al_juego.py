# Mete la tortuga marina nueva al juego: python3 meter_tortuga_marina_al_juego.py juego.html out/piel.json
# Las tortugas del mar (las de la superficie y las de abajo del agua) usan la misma figura UWA.G.turtle: ahora una sola piel con un color
# por punto. Las aletas de adelante (color 4) llevan peso 1 en «aw» y las de atrás (color 5) 0.6: el juego las hace aletear como antes.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.turtle=merge([[sph,(x,y,z)=>y>.12&&"); fin="...eyes(.13,.1,1.05,.045)]);"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.turtle=uwTortugaGeo();   // v313: la tortuga marina nueva (ver uwTortugaGeo)"+s[b:]
e=D['eyes']; rp("turtle:[.12,.13,1.04,.065,[1,.25,.8]]","turtle:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: la tortuga marina nueva (#29 de los animalitos): hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_tortuga_marina.py).
// Una sola piel suave nadando planita: caparazón en domo con su orilla y sus 13 placas, pancita amarillita, cabeza con su cuellito,
// 2 aletas grandes abiertas, 2 aletitas de atrás y la colita. Sin boca
const TM_PIEL=%s;
function uwTortugaGeo(){ const D=TM_PIEL, u=Uint8Array.from(atob(D.b),ch=>ch.charCodeAt(0)), R=new Uint8Array(u.buffer,D.n*9,D.n);
  const g=desMerge([[desPielVC(D,['#a9ba5e','#7e8d3c','#64722d','#e6d08a','#a9ba5e','#a9ba5e']),0,0,0,1,1,1,0,0,0,'vc']]); g.deleteAttribute('uv');
  const C=g.attributes.color, c=new THREE.Color(); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  const aw=new Float32Array(C.count); for(let i=0;i<D.n;i++) aw[i]=R[i]===4?1:R[i]===5?.6:0; g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }   // (las aletas aletean: adelante 1, atrás 0.6)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
