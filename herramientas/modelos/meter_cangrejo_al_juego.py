# Mete el cangrejo nuevo al juego: python3 meter_cangrejo_al_juego.py juego.html out/piel.json
# Los cangrejos del mar (UWA.G.crab) ahora son una sola piel suave con un color por punto: todo de un tono, la pancita más clarita solo por abajo,
# y patitas y pinzas marcadas para que se muevan (aw=1). El juego les sigue poniendo su color. Los ojitos saltones van aparte (EY.crab), encima de sus palitos.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.crab=(()=>{"); fin="    return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.crab=uwCangrejoGeo();   // v313: el cangrejo nuevo (ver uwCangrejoGeo)"+s[b:]
e=D['eyes']; rp("crab:[.11,.6,.25,.06,[.2,.3,1]]","crab:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el cangrejo nuevo (#37 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_cangrejo.py).
// Una sola piel suave: caparazón redondito con su orillita, 2 palitos con bolita para los ojitos, 2 pinzas grandes abiertitas y 3 patitas de cada lado
// dobladas. La pancita más clarita solo por abajo (de frente no parece sonrisa). Sin boca. Los ojitos saltones van aparte (EY.crab)
const CG_PIEL=%s;
function uwCangrejoGeo(){ const D=CG_PIEL, g=desPielVC(D,['#e6e6e6','#ffffff','#e6e6e6']), s=atob(D.b), R=new Uint8Array(D.n); for(let i=0;i<D.n;i++) R[i]=s.charCodeAt(D.n*9+i);
  const C=g.attributes.color, c=new THREE.Color(), aw=new Float32Array(C.count); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); aw[i]=R[i]===2?1:0; }
  g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }   // (aw: patitas y pinzas se mueven al caminar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
