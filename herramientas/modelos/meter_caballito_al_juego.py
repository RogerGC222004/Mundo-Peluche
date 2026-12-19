# Mete el caballito de mar nuevo al juego: python3 meter_caballito_al_juego.py juego.html out/piel.json
# Los caballitos del arrecife (UWA.G.seahorse) ahora son una sola piel suave con un color por punto: cuerpo, pancita con sus rayitas y la aletita
# (que se mueve: aw=1 en esos puntos). El juego les sigue poniendo su color. Los ojitos saltones van aparte (EY.seahorse).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.seahorse=(()=>{ const pts=[[0,1,.1]"); fin="    return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.seahorse=uwCaballitoGeo();   // v313: el caballito de mar nuevo (ver uwCaballitoGeo)"+s[b:]
e=D['eyes']; rp("seahorse:[.1,1.07,.25,.06,[1,.1,.4]]","seahorse:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el caballito de mar nuevo (#36 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_caballito.py).
// Una sola piel suave en S: cabeza redondita con su coronita, hocico de tubito (cerradito), pancita más clarita con 5 rayitas de anillitos,
// aletita de abanico en la espalda y la colita enroscada hacia atrás. Sin boca. Los ojitos saltones van aparte (EY.seahorse)
const HP_PIEL=%s;
function uwCaballitoGeo(){ const D=HP_PIEL, g=desPielVC(D,['#f0f0f0','#ffffff','#d2d2d2','#f0f0f0']), s=atob(D.b), R=new Uint8Array(D.n); for(let i=0;i<D.n;i++) R[i]=s.charCodeAt(D.n*9+i);
  const C=g.attributes.color, c=new THREE.Color(), aw=new Float32Array(C.count); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); aw[i]=R[i]===3?1:0; }
  g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }   // (aw: solo la aletita se mueve, como antes)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
