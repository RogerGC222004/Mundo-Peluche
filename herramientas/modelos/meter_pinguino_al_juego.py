# Mete el pingüino nuevo al juego: python3 meter_pinguino_al_juego.py juego.html out/piel.json
# Los 50 pingüinos de la Isla Invierno: el cuerpo de una sola pieza (un color por punto, con su costura) y las aletas aparte, que aletean
# hacia afuera girando en su hombro cuando te acercas. Con «Peluche mejorado» llevan sus plumitas de siempre (cuerpo y aletas).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ)); A=D.pop('ala')
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("    const bodyG=desMerge([[sp,0,.6,0,.38,.6,.34,0,0,0,K]"); fin="// cuerpo, pancita, cabeza, carita, colita, pico y patitas con deditos"; b=s.index(fin,a)+len(fin)
s=s[:a]+"    const bodyG=wiPingGeo(), alaG=wiPingAla();   // v313: el pingüino nuevo (ver wiPingGeo)"+s[b:]
e=D['eyes']; rp("const ey=googlyEyes(G,.1,1.29,.27,.09,{dir:[.35,.1,1]});","const ey=googlyEyes(G,%s,%s,%s,%s,{dir:[%s]});"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
pv=A['pv']
rp("const fl=[-1,1].map(e=>{ const f=new THREE.Group(); f.position.set(e*.36,.85,0); G.add(f); wiAdd(f,sphereG,black,0,-.28,0,.07,.3,.14); return f; });",
   "const fl=[-1,1].map(e=>{ const f=new THREE.Group(); f.position.set(e*%s,%s,%s); G.add(f); const w=new THREE.Mesh(alaG,TEX_IA_ON?pgM:DES_FVC); w.scale.x=e; pgL.push(w); f.add(w); return f; });   // v313: las aletas nuevas, colgando un poquito abiertas"%(pv[0],pv[1],pv[2]))
rp("q.fl.forEach((f,i)=>{ f.rotation.z=(i?-1:1)*(.15+q.flap*(.6+.5*Math.sin(t*14))); });","q.fl.forEach((f,i)=>{ f.rotation.z=(i?1:-1)*q.flap*(.5+.4*Math.sin(t*14)); });")
rp("  // pingüinos: caminan despacito cerca de su lugar, y aletean si te acercas","  // pingüinos: caminan despacito cerca de su lugar, y aletean si te acercas (v313: las aletas se abren hacia afuera)")
k=s.index("const WI_PENG={")
s=s[:k]+'''// v313: el pingüino nuevo de la Isla Invierno (#26 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_pinguino.py).
// El cuerpo es un huevito de una sola piel suave: carita de corazón y pancita blancas, pico redondito, colita y patitas de 3 deditos. Sin boca.
// Las aletas van aparte (una paleta plana suave que cuelga un poquito abierta). Ligerito porque son 50
const PG_PIEL=%s, PG_ALA=%s;
let WI_PING=null, WI_PALA=null;
function wiPingGeo(){ if(WI_PING) return WI_PING; const D=PG_PIEL, g=desPielVC(D,['#2a2d36','#fbfbfd','#f28c28']);
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.006,3,false),0,0,0,1,1,1,0,0,0,'#1c1e25']);
  return WI_PING=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
function wiPingAla(){ return WI_PALA||(WI_PALA=desMerge([[desPielVC(PG_ALA,['#2a2d36']),0,0,0,1,1,1,0,0,0,'vc']])); }   // (desMerge le pone sus uv: las plumitas de «Peluche mejorado» las necesitan)
'''%(json.dumps(D,separators=(',',':')),json.dumps(A,separators=(',',':')))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4],'hombro',pv)
