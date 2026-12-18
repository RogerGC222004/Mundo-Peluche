# Mete el calamar nuevo al juego: python3 meter_calamar_al_juego.py juego.html out/piel.json
# Los calamares del mar (UWA.G.squid) ahora son una sola piel suave con un color por punto. Brillan sin sombras, así que la sombrita
# va pintada (más oscuro abajo, como el de antes). El juego le sigue poniendo su color a cada uno; los bracitos se mecen (aw).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.squid=(()=>{ const ex=(A,B)=>"); fin="    return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.squid=uwCalamarGeo();   // v313: el calamar nuevo (ver uwCalamarGeo)"+s[b:]
e=D['eyes']; rp("squid:[.2,.07,-.32,.08,[1,.1,.1]]","squid:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el calamar nuevo (#34 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_calamar.py).
// Una sola piel suave: capucha gordita con 2 aletitas de diamante en la punta, cabeza, 8 bracitos juntitos (sin hueco en medio) y 2 tentáculos con paletita.
// Capucha y cabeza de un tono, bracitos y tentáculos más claritos. Sin boca. Los ojitos saltones van aparte (EY.squid)
const CL_PIEL=%s;
function uwCalamarGeo(){ const g=desMerge([[desPielVC(CL_PIEL,['#e6e6e6','#ffffff']),0,0,0,1,1,1,0,0,0,'vc']]); g.deleteAttribute('uv');
  const C=g.attributes.color, P=g.attributes.position, c=new THREE.Color(), aw=new Float32Array(C.count);
  for(let i=0;i<C.count;i++){ const y=P.getY(i), z=P.getZ(i), t=Math.max(0,Math.min(1,(y+.28)/.5)); c.fromBufferAttribute(C,i); aw[i]=c.r>.95?Math.max(0,Math.min(1,(-z-.2)/.8)):0;
    c.multiplyScalar(.74+.26*t).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }   // (la sombrita pintada: más oscuro abajo, porque brilla parejo. aw: lo clarito se mece, más hacia la puntita)
  g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
