# Mete el monito nuevo al juego: python3 meter_mono_al_juego.py juego.html out/piel.json
# Los monitos de la isla (en los árboles grandes y por la selva): una sola pieza con un color por punto y su costura (solo brincan y giran).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
a=s.index("      { const m=new THREE.Mesh(desMerge([[sphJ,0,.45,0,.32,.4,.28,0,0,0,BR]")
fin="   // v295b: brazos y piernas, colita curva de una pieza, orejas con interior y pancita clara (sin boca)"
b=s.index(fin,a)+len(fin)
s=s[:a]+"      { const m=new THREE.Mesh(jiMonoGeo(),DES_FVC); m.castShadow=true; G.add(m); }   // v313: el monito nuevo (ver jiMonoGeo)"+s[b:]
e=D['eyes']; ojo="googlyEyes(G,%s,%s,%s,%s,{dir:[%s]})"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7]))
viejo="googlyEyes(G,.09,1.04,.25,.07,{dir:[.15,.12,1]})"; assert s.count(viejo)==2,s.count(viejo); s=s.replace(viejo,ojo)
viejo="    const monoTail=new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,0,0],[0,-.12,-.2],[0,-.05,-.42],[0,.2,-.55],[0,.45,-.5],[0,.55,-.36]].map(a=>new THREE.Vector3(...a))),24,.035,6,false), BR='#8a5a34', TN='#e8c08a';\n"
assert s.count(viejo)==1; s=s.replace(viejo,"")
k=s.index("const JI2={")
s=s[:k]+'''// v313: el monito nuevo de la isla (#24 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_mono.py).
// Una sola piel suave paradito en dos patitas: cabeza grande con la carita de corazón y el hocico clarito con sus 2 naricitas, orejitas redondas,
// pancita, bracitos largos con su manita, pies ovalados y la colita con su espiral. Sin boca. Ligerito porque son 25
const MN_PIEL=%s;
let JI_MONO=null;
function jiMonoGeo(){ if(JI_MONO) return JI_MONO; const D=MN_PIEL, g=desPielVC(D,['#8a5a34','#e8c08a','#d29b62','#3a2518']);
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0045,3,false),0,0,0,1,1,1,0,0,0,'#6a4224']);
  return JI_MONO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
