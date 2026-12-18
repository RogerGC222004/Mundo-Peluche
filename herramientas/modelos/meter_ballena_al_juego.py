# Mete la ballena nueva al juego: python3 meter_ballena_al_juego.py juego.html out/piel.json
# Las ballenas del mar (las de la superficie que echan agua y las de abajo del agua) usan la misma figura UWA.G.whale: ahora una sola piel
# con un color por punto y su costura. Las aletas de los lados (colores 2 y 3) llevan peso 1 en «aw»: el juego las hace aletear como antes.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.whale=(()=>{ const body=new THREE.LatheGeometry("); fin="// aletita de arriba, aletas de los lados y cola"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.whale=uwBallenaGeo();   // v313: la ballena nueva (ver uwBallenaGeo)"+s[b:]
e=D['eyes']; rp("whale:[.36,.05,1.0,.085,[1,.1,.5]]","whale:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: la ballena nueva del mar (#28 de los animalitos): hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_ballena.py).
// Una sola piel suave gordita y derechita: cabeza grande y redonda, aletita de arriba, 2 aletas largas (azules arriba y clarito abajo) y la cola.
// La pancita clarita empieza abajo y atrás de los ojos (de frente no parece boca). Sin boca
const BL_PIEL=%s;
function uwBallenaGeo(){ const D=BL_PIEL, u=Uint8Array.from(atob(D.b),ch=>ch.charCodeAt(0)), R=new Uint8Array(u.buffer,D.n*9,D.n);
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.008,3,false),0,0,0,1,1,1,0,0,0,'#3f5973']);
  const nb=D.n, g=desMerge([[desPielVC(D,['#4e6a86','#e3e9ed','#4e6a86','#e3e9ed']),0,0,0,1,1,1,0,0,0,'vc'], ...seams]); g.deleteAttribute('uv');
  const C=g.attributes.color, c=new THREE.Color(); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  const aw=new Float32Array(C.count); for(let i=0;i<nb;i++) aw[i]=R[i]>=2?1:0; g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }   // (las aletas de los lados aletean: peso 1)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
