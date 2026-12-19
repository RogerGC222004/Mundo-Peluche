# Mete el pez payaso nuevo al juego: python3 meter_payaso_al_juego.py juego.html out/piel.json
# Los peces payaso de las anémonas (UWA.G.clown) ahora son una sola piel suave con sus propios colores (naranja, rayas blancas con orillita negra
# y la orillita negra de las aletas). La colita se sigue meneando igual. Los ojitos saltones van aparte (EY.clown).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.clown=(()=>{ const O='#ff7a1a'"); fin="    return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.clown=uwPayasoGeo();   // v313: el pez payaso nuevo (ver uwPayasoGeo)"+s[b:]
e=D['eyes']; rp("clown:[.12,.08,.3,.08,[1,.1,.6]]","clown:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el pez payaso nuevo (#38 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_payaso.py).
// Una sola piel suave gordita con la nariz lisita, 3 rayas blancas con su orillita negra (dibujadas a propósito) y sus aletas redonditas con la orillita negra.
// Sin boca. Los ojitos saltones van aparte (EY.clown)
const PY_PIEL=%s;
function uwPayasoGeo(){ const g=desPielVC(PY_PIEL,['#ff7a1a','#ffffff','#1b1b22']); const C=g.attributes.color, c=new THREE.Color();
  for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aw',new THREE.BufferAttribute(new Float32Array(C.count),1)); g.computeBoundingSphere(); return g; }   // (colores en lineal como los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
