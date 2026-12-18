# Mete el pez volador nuevo al juego: python3 meter_volador_al_juego.py juego.html out/piel.json
# Los peces voladores que brincan junto a ti en el mar usaban la figura del pececito de los bancos: ahora tienen la suya (UWA.G.flyfish),
# una sola piel con un color por punto y sus ojitos saltones pegados a la figura (los de la superficie no llevan ojitos aparte).
# Los 3 tonos de cada pez ahora son casi blancos (si no, teñían todo el pez de azul clarito).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
rp("  const dFin=(()=>{ const S=new THREE.Shape();","  G.flyfish=uwVoladorGeo();   // v313: el pez volador con su propia figura (ver uwVoladorGeo)\n  const dFin=(()=>{ const S=new THREE.Shape();")
rp("uvBox(G.dolphin,1); uvBox(G.whale,1); uvBox(G.turtle,2); uvBox(G.fish,3);","uvBox(G.dolphin,1); uvBox(G.whale,1); uvBox(G.turtle,2); uvBox(G.fish,3); uvBox(G.flyfish,2);")
rp("ff:mk(G.fish,SEAL.ff.length)","ff:mk(G.flyfish||G.fish,SEAL.ff.length)")
rp("const _slC=['#9fd0ff','#c8e6ff','#7fb8e8'].map(h=>new THREE.Color(h))","const _slC=['#ffffff','#eef6ff','#f4f1ff'].map(h=>new THREE.Color(h))")
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el pez volador nuevo (#30 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_volador.py).
// Una sola piel suave delgadita: espalda azul, pancita clarita (empieza atrás de los ojitos), 2 alas grandes abiertas, aletitas y cola de tijerita.
// Sin boca. Sus ojitos saltones van en la misma figura (los peces de la superficie se dibujan todos de un jalón y no llevan ojitos aparte)
const PV_PIEL=%s;
function uwVoladorGeo(){ const D=PV_PIEL, E=D.eyes, r=E[3], parts=[[desPielVC(D,['#2f6fa8','#e8eef3','#9cc8ea']),0,0,0,1,1,1,0,0,0,'vc']];
  for(const s of [1,-1]){ const d=new THREE.Vector3(s*E[4],E[5],E[6]).normalize(), q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,0,1),d), e=new THREE.Euler().setFromQuaternion(q), p=new THREE.Vector3(0,-r*.38,r*.3).applyQuaternion(q);
    parts.push([sphereG,s*E[0],E[1],E[2],r,r,r*.42,e.x,e.y,e.z,'#f4f4f2'],[sphereLo,s*E[0]+p.x,E[1]+p.y,E[2]+p.z,r*.56,r*.56,r*.56,0,0,0,'#141414']); }   // lo blanco y la pupila, como los ojitos saltones
  const g=desMerge(parts); g.deleteAttribute('uv'); const C=g.attributes.color, c=new THREE.Color(); for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aw',new THREE.BufferAttribute(new Float32Array(C.count),1)); g.computeBoundingSphere(); return g; }   // (colores en lineal como los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',D['eyes'][:4])
