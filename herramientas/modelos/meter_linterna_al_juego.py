# Mete el pez linterna nuevo al juego: python3 meter_linterna_al_juego.py juego.html out/piel.json
# Los peces linterna de la Fosa Brillante (UWA.G.lantern) ahora son una sola piel suave gris clarito con 6 puntitos blancos de cada lado;
# el juego los sigue pintando del color brillante de cada banco. La colita se sigue meneando igual. Los ojitos saltones van aparte (EY.lantern).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.lantern=(()=>{ const zs=[-.62"); fin="    return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.lantern=uwLinternaGeo();   // v313: el pez linterna nuevo (ver uwLinternaGeo)"+s[b:]
e=D['eyes']; rp("lantern:[.085,.05,.35,.09,[1,.12,.7]]","lantern:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el pez linterna nuevo de la Fosa Brillante (#40 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_linterna.py).
// Una sola piel suave alargadita con la cabeza grande, gris clarito con 6 puntitos blancos de cada lado (el juego la pinta del color brillante de cada banco),
// con sus aletas y la cola en V. Sin boca. Los ojitos saltones van aparte (EY.lantern)
const LN_PIEL=%s;
function uwLinternaGeo(){ const g=desPielVC(LN_PIEL,['#d4d4e2','#ffffff']); const C=g.attributes.color, c=new THREE.Color();
  for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aw',new THREE.BufferAttribute(new Float32Array(C.count),1)); g.computeBoundingSphere(); return g; }   // (colores en lineal como los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
