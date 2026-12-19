# Mete el pez de la lucecita nuevo al juego: python3 meter_lucecita_al_juego.py juego.html out/piel.json
# Los peces de la lucecita de la Fosa Brillante (UWA.G.angler) ahora son una sola piel suave redondita (morado con pancita lavanda) con su labio,
# sus 4 colmillitos (se mueven despacito como antes), sus aletas y su antena; el foquito que brilla (G.lure) va en la punta de la antena nueva.
# La colita se sigue meneando igual. Los ojitos saltones van aparte (EY.angler).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.angler=(()=>{ const D='#574d82'"); fin="    return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.angler=uwLucecitaGeo();   // v313: el pez de la lucecita nuevo (ver uwLucecitaGeo)"+s[b:]
L=D['lure']; rp("G.lure=new THREE.SphereGeometry(.11,10,8);","G.lure=new THREE.SphereGeometry(%s,10,8);   // v313: del tamaño del foquito de la hoja"%L[2])
rp("_uaL.set(0,.68,.6).applyMatrix4(_uaM)","_uaL.set(0,%s,%s).applyMatrix4(_uaM)"%(L[0],L[1]))
e=D['eyes']; rp("angler:[.22,.25,.44,.1,[.6,.15,1]]","angler:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el pez de la lucecita nuevo de la Fosa Brillante (#41 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_lucecita.py).
// Una sola piel suave redondita, morado oscuro con la pancita lavanda, sus aletas, su antena curva y su boquita cerrada con 4 colmillitos (Roger pidió
// conservarlos). El labio y los colmillitos se mueven despacito (aw=2). El foquito que brilla va aparte (G.lure). Los ojitos saltones van aparte (EY.angler)
const LU_PIEL=%s;
function uwLucecitaGeo(){ const g=desPielVC(LU_PIEL,['#574d82','#8a7fb3','#4a4176','#574d82','#fbfbf6']); const C=g.attributes.color, c=new THREE.Color();
  const s=atob(LU_PIEL.b), n=LU_PIEL.n, aw=new Float32Array(n);
  for(let i=0;i<n;i++){ const r=s.charCodeAt(n*9+i); if(r===3||r===4) aw[i]=2; }
  for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }   // (colores en lineal como los demás del mar)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4],'foquito',L)
