# Mete la mantarraya nueva al juego: python3 meter_manta_al_juego.py juego.html out/piel.json
# Las mantarrayas del mar (UWA.G.manta) eran un plato de 10 esquinas con la cabecita encima: ahora son una sola piel suave con un color por punto.
# Los ojitos saltones van aparte, como los de los demás del mar (EY.manta). El aleteo lo sigue haciendo el juego (sin cambios).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.manta=merge([[sph,"); fin="...eyes(.3,.08,.55,.04)]);"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.manta=uwMantaGeo();   // v313: la mantarraya nueva (ver uwMantaGeo)"+s[b:]
e=D['eyes']; rp("manta:[.27,.11,.56,.06,[1,.5,.4]]","manta:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: la mantarraya nueva (#32 de los animalitos): hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_manta.py).
// Una sola piel suave: cuerpo abultadito en medio, alas en triángulo planitas, 2 aletitas de la cabeza enrolladitas, colita delgadita con su aletita.
// Azul oscuro por arriba y blanco por abajo, partido por la orilla. Sin boca. Los ojitos saltones van aparte (EY.manta)
const MT_PIEL=%s;
function uwMantaGeo(){ const g=desMerge([[desPielVC(MT_PIEL,['#eef1f5','#34425e']),0,0,0,1,1,1,0,0,0,'vc']]); g.deleteAttribute('uv');
  const C=g.attributes.color, c=new THREE.Color(); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aw',new THREE.BufferAttribute(new Float32Array(C.count),1)); g.computeBoundingSphere(); return g; }   // (sin uv: uvBox le pone las suyas, y los colores en lineal como los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
