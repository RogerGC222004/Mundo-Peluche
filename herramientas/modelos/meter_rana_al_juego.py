# Mete la ranita nueva al juego: python3 meter_rana_al_juego.py juego.html out/piel.json
# Las 25 ranitas de la isla (en la laguna y a la orilla del río): una sola pieza con un color por punto, su costura y sus ojitos saltones (brincan completas).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
a=s.index("      i++; const G=new THREE.Group(), FG='#5fd04a'; { const m=new THREE.Mesh(desMerge([[sphJ,0,.12,0,.18,.12,.22")
fin="   // v295b: patitas (las de atrás dobladas), pancita clara y manchitas (sin boca)"
b=s.index(fin,a)+len(fin)
e=D['eyes']
s=s[:a]+"      i++; const G=new THREE.Group(); { const m=new THREE.Mesh(jiRanaGeo(),DES_FVC); m.castShadow=true; G.add(m); } googlyEyes(G,%s,%s,%s,%s,{dir:[%s]}); G.userData.noBatch=true; scene.add(G);   // v313: la ranita nueva (ver jiRanaGeo)"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7]))+s[b:]
k=s.index("const JI2={")
s=s[:k]+'''// v313: la ranita nueva de la isla (#25 de los animalitos): hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_rana.py).
// Una sola piel suave sentadita: cuerpo redondito con las 2 bolitas de los ojos, garganta y pancita clarito, patitas de adelante con su manita,
// muslos doblados y patas palmeadas planitas con 4 deditos, y 6 manchitas en el lomo. Sin boca. Ligerita porque son 25
const RN_PIEL=%s;
let JI_RANA=null;
function jiRanaGeo(){ if(JI_RANA) return JI_RANA; const D=RN_PIEL, g=desPielVC(D,['#5fc84a','#d6ec9a','#2f9a3c']);
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0032,3,false),0,0,0,1,1,1,0,0,0,'#3f9a34']);
  return JI_RANA=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
