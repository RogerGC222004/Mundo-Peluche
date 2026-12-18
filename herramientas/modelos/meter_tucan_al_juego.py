# Mete el tucán nuevo al juego: python3 meter_tucan_al_juego.py juego.html out/piel.json
# Los 25 tucanes de la isla: el cuerpo (un color por punto, con su costura) y el ala que se pone dos veces (una en espejo) en su raíz y aletea ahí.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n,c=1):
  global s; assert s.count(o)==c,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("    for(let i=0;i<NJ;i++){ const G=new THREE.Group(); { const m=new THREE.Mesh(desMerge([[sphJ,0,0,0,.28,.26,.45")
b=s.index("googlyEyes(G,.15,.12,.33,.065,{dir:[1,.15,.7]});   // v295b: como el Tucán del puesto (pico curvo, borde rojo, colita de abanico)",a)
b2=b+len("googlyEyes(G,.15,.12,.33,.065,{dir:[1,.15,.7]});   // v295b: como el Tucán del puesto (pico curvo, borde rojo, colita de abanico)")
e=D['eyes']
s=s[:a]+"    for(let i=0;i<NJ;i++){ const G=new THREE.Group(); { const m=new THREE.Mesh(jiTucanGeo(),DES_FVC); m.castShadow=true; G.add(m); } googlyEyes(G,%s,%s,%s,%s,{dir:[%s]});   // v313: el tucán nuevo (ver jiTucanGeo)"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7]))+s[b2:]
rp("      const wl=[-1,1].map(e=>{ const w=new THREE.Group(); w.position.set(e*.22,.05,0); G.add(w); const m=new THREE.Mesh(birdWingGeo('#22252c','#2c3038','#14161a'),DES_FVC); m.scale.set(e*.8,.8,.8); w.add(m); return w; });   // (v295c: alas anchas con plumitas, antes como hélice)",
   "      const wl=[-1,1].map(e=>{ const pv=TC_PIEL.ala.pv, w=new THREE.Group(); w.position.set(e*pv[0],pv[1],pv[2]); G.add(w); const m=new THREE.Mesh(jiTucanAla(),DES_FVC); m.scale.x=e; w.add(m); return w; });   // (v313: el ala nueva gira en su raíz)")
k=s.index("const JI2={")
s=s[:k]+'''// v313: el tucán nuevo de la isla (#23 de los animalitos): hecho con la hoja de 6 vistas volando y el mapa de partes de Roger (herramientas/modelos/piel_tucan.py).
// Cuerpo de una sola piel suave (cabeza redondita, pico grandote curvito naranja con la puntita negra, babero amarillo con su rayita roja, cola y
// patitas grises recogidas) y el ala aparte porque aletea. Ligerito porque son 25
const TC_PIEL=%s;
let JI_TUCAN=null, JI_TUCAN_ALA=null;
function jiTucanGeo(){ if(JI_TUCAN) return JI_TUCAN; const D=TC_PIEL, g=desPielVC(D,['#22252c','#ffd23f','#e8453c','#ff8a2a','#2a221c','#8d9096']);
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0045,3,false),0,0,0,1,1,1,0,0,0,'#3a3e46']);
  return JI_TUCAN=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
function jiTucanAla(){ return JI_TUCAN_ALA||(JI_TUCAN_ALA=desPielVC(TC_PIEL.ala,['#22252c','#14161a'])); }
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4],'ala raíz',D['ala']['pv'])
