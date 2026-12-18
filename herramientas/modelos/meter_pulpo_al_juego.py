# Mete el pulpo nuevo al juego: python3 meter_pulpo_al_juego.py juego.html out/piel.json
# Los pulpos del mar (UWA.G.octo) ahora son una sola piel suave con sus ventositas de botón. El juego les sigue poniendo su color
# y meciendo los tentáculos (aw: de 0 en la cabeza a 1 en la puntita).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("  G.octo=(()=>{ const P=[[sph,'#ffffff',M(0,.78,-.08,.5,.58,.55)]"); fin="    return merge(P); })();"; b=s.index(fin,a)+len(fin)
s=s[:a]+"  G.octo=uwPulpoGeo();   // v313: el pulpo nuevo (ver uwPulpoGeo)"+s[b:]
e=D['eyes']; rp("octo:[.2,.84,.38,.11,[.4,.1,1]]","octo:[%s,%s,%s,%s,[%s]]"%(e[0],e[1],e[2],e[3],','.join(str(round(v,2)) for v in e[4:7])))
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: el pulpo nuevo (#35 de los animalitos): hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_pulpo.py).
// Una sola piel suave sentadita: cabeza redondita con su faldita y 8 tentáculos iguales que van por el piso con la puntita enrollada hacia arriba,
// con ventositas de botón clarititas. Sin boca. Los ojitos saltones van aparte (EY.octo)
const PU_PIEL=%s;
function uwPulpoGeo(){ const g=desMerge([[desPielVC(PU_PIEL,['#ffffff','#ffd6df']),0,0,0,1,1,1,0,0,0,'vc']]); g.deleteAttribute('uv');
  const C=g.attributes.color, P=g.attributes.position, c=new THREE.Color(), aw=new Float32Array(C.count);
  for(let i=0;i<C.count;i++){ c.fromBufferAttribute(C,i).convertSRGBToLinear(); C.setXYZ(i,c.r,c.g,c.b); aw[i]=Math.max(0,Math.min(1,(Math.hypot(P.getX(i),P.getZ(i))-.3)/.7)); }
  g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }   // (aw: los tentáculos se mecen más hacia la puntita)
'''%json.dumps(D,separators=(',',':'))+s[k:]
open(HTML,'w').write(s); print('listo, ojos',e[:4])
