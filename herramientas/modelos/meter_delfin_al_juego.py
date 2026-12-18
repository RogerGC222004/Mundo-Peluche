# Mete el delfín nuevo al juego: python3 meter_delfin_al_juego.py juego.html out/piel.json
# Los delfines del mar (los que saltan en la superficie, los de abajo del agua y los del tubo) usan la misma figura UWA.G.dolphin:
# ahora es una sola piel con un color por punto y su costura. La ondita de la cola la sigue haciendo el juego (sin cambios).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.dolphin=merge([[sphZ,(x,y,z)=>y<-.08?'#d9e3ea':'#7f97ab'"); fin="...eyes(.2,.06,.75,.05)]);"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.dolphin=uwDelfinGeo();   // v313: el delfín nuevo (ver uwDelfinGeo)"+s[b:]
e=D['eyes']; rp("dolphin:[.22,.09,.75,.08,[1,.15,.3]]","dolphin:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el delfín nuevo del mar (#27 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_delfin.py).
// Una sola piel suave gordita y derechita: hocico corto, frente redondita, aleta de arriba curvita, 2 aletitas y la cola con sus 2 aletas planas.
// La pancita clarita empieza debajo de los ojos (el hocico va todo azul, para que no parezca sonrisa). Sin boca
const DL_PIEL=%s;
function uwDelfinGeo(){ const D=DL_PIEL, seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.008,3,false),0,0,0,1,1,1,0,0,0,'#5f7d99']);
  const g=desMerge([[desPielVC(D,['#7896b2','#dfe7ec']),0,0,0,1,1,1,0,0,0,'vc'], ...seams]); g.deleteAttribute('uv'); const C=g.attributes.color, c=new THREE.Color(); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); } g.setAttribute('aw',new THREE.BufferAttribute(new Float32Array(g.attributes.position.count),1)); g.computeBoundingSphere(); return g; }   // (sin uv: uvBox le pone las suyas, y los colores en lineal como hexLin, igual que los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
