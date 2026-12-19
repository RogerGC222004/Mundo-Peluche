# Mete el pececito nuevo al juego: python3 meter_pececito_al_juego.py juego.html out/piel.json
# Los pececitos de los bancos del arrecife (UWA.G.fish) ahora son una sola piel suave blanca con 2 rayas gris clarito; el juego los sigue
# pintando del color de cada banco. La colita se sigue meneando igual. Los ojitos saltones van aparte (EY.fish).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  const fishB=(()=>{ const zs=[-.55"); b=s.index("\n",s.index("  G.fish=merge([[fishB,",a))
s=s[:a]+"  G.fish=uwPececitoGeo();   // v313: el pececito nuevo (ver uwPececitoGeo)"+s[b:]
e=D['eyes']; rp("fish:[.12,.08,.3,.075,[1,.1,.6]]","fish:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el pececito nuevo de los bancos del arrecife (#39 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_pececito.py).
// Una sola piel suave gordita con la nariz lisita, blanca con 2 rayas gris clarito (el juego la pinta del color de cada banco), con sus aletas y la cola en V.
// Sin boca. Los ojitos saltones van aparte (EY.fish)
const PC_PIEL=%s;
function uwPececitoGeo(){ const g=desPielVC(PC_PIEL,['#ffffff','#c4c4d6']); const C=g.attributes.color, c=new THREE.Color();
  for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aw',new THREE.BufferAttribute(new Float32Array(C.count),1)); g.computeBoundingSphere(); return g; }   // (colores en lineal como los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
