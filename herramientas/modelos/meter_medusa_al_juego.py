# Mete la medusa nueva al juego: python3 meter_medusa_al_juego.py juego.html out/piel.json
# Las medusas del mar (UWA.G.jelly) eran media bolita con tentáculos de palitos: ahora tienen su campana con olitas, su panza, 4 bracitos y 10 tentáculos.
# El juego le sigue poniendo su color a cada una, brillando y medio transparente; la campana sigue latiendo y lo de abajo meciéndose (aw).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.jelly=(()=>{ const P=[[new THREE.SphereGeometry(1,lo?8:12,6"); fin="return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.jelly=uwMedusaGeo();   // v313: la medusa nueva (ver uwMedusaGeo)"+s[b:]
e=D['eyes']; rp("jelly:[.17,.16,.52,.09,[.3,.1,1]]","jelly:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: la medusa nueva (#33 de los animalitos): hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_medusa.py).
// Campana redondita con la orilla en 12 olitas, panza planita, 4 bracitos en tira con ondita y 10 tentáculos delgaditos con curvita. Sin boca.
// Tonitos claros (el juego le pone su color encima): campana, orilla y panza un poquito más oscuritas, bracitos y tentáculos más claritos
const MD_PIEL=%s;
function uwMedusaGeo(){ const g=desMerge([[desPielVC(MD_PIEL,['#f4f0f6','#ddd6e2','#cbc3d2','#ffffff','#ffffff']),0,0,0,1,1,1,0,0,0,'vc']]); g.deleteAttribute('uv');
  const C=g.attributes.color, P=g.attributes.position, c=new THREE.Color(), aw=new Float32Array(C.count); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); aw[i]=P.getY(i)<-.04?1:0; }
  g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }   // (aw: lo de abajo de la campana se mece, como antes)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
