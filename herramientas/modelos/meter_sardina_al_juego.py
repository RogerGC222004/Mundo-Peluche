# Mete la sardina nueva al juego: python3 meter_sardina_al_juego.py juego.html out/piel.json
# Los bancos de sardinas del mar abierto usaban la figura del pececito de los bancos del arrecife: ahora tienen la suya (UWA.G.sardine),
# una sola piel con un color por punto y sus botoncitos. Los ojitos saltones van aparte, como los de los demás animales del mar (EY.sardine).
# Los 3 tonos de cada banco ahora son casi blancos (si no, teñían toda la sardina de gris azulado). El pececito del arrecife sigue igual.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.fish=merge([[fishB,"); b=s.index("\n",a)+1
s=s[:b]+"  G.sardine=uwSardinaGeo();   // v313: la sardina con su propia figura (ver uwSardinaGeo)\n"+s[b:]
rp("    fish:anim(std(),WAG), clown:anim(std(),WAG),","    fish:anim(std(),WAG), sardine:anim(std(),WAG), clown:anim(std(),WAG),")
e=D['eyes']; rp("  const EY={fish:[.12,.08,.3,.075,[1,.1,.6]],","  const EY={fish:[.12,.08,.3,.075,[1,.1,.6]], sardine:[%s,%s,%s,%s,[%s]],"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
rp("function school(x,z,y0,n,r,col,s,cl=1.5){ const C=circ(x,z,y0,r,.05+.05*rnd(),1.5,cl+1); for(let i=0;i<n;i++) add('fish',",
   "function school(x,z,y0,n,r,col,s,cl=1.5,kk='fish'){ const C=circ(x,z,y0,r,.05+.05*rnd(),1.5,cl+1); for(let i=0;i<n;i++) add(kk,")
rp("pick(['#9fb7c9','#c8d6e0','#7fa3bf']),.8); }   // sardinas en mar abierto (v296: más del doble)",
   "pick(['#ffffff','#e6eef5','#d6e3ee']),.8,1.5,'sardine'); }   // sardinas en mar abierto (v296: más del doble, v313: con su propia figura y sus colores, cada banco con un tono apenitas distinto)")
rp("const K={fish:'e', clown:'e',","const K={fish:'e', sardine:'e', clown:'e',")
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: la sardina nueva (#31 de los animalitos): hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_sardina.py).
// Una sola piel suave muy ligerita (hay cientos a la vez): lomo azul, costados plateados, pancita crema que empieza atrás de los ojitos,
// aletitas y cola de tijerita, y 6 botoncitos de fieltro de cada lado. Sin boca. Los ojitos saltones van aparte (EY.sardine)
const SD_PIEL=%s;
function uwSardinaGeo(){ const g=desMerge([[desPielVC(SD_PIEL,['#bcc8d4','#2f5a8c','#efe7d4','#bcc8d4','#efe7d4','#263a5e']),0,0,0,1,1,1,0,0,0,'vc']]); g.deleteAttribute('uv');
  const C=g.attributes.color, c=new THREE.Color(); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aw',new THREE.BufferAttribute(new Float32Array(C.count),1)); g.computeBoundingSphere(); return g; }   // (sin uv: uvBox le pone las suyas, y los colores en lineal como los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
