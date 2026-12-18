# Mete el halcón nuevo al juego: python3 meter_halcon_al_juego.py juego.html out/piel.json
# desHawkParts arma el cuerpo (un color por punto, con su costura) y desAnimalWing el ala abierta, que el juego pone dos veces (una en espejo)
# en su raíz (pv) para que aletee girando ahí. La piel ya sale del tamaño del halcón de antes.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
s=open(HTML).read()
def rp(o,n,c=1):
  global s; assert s.count(o)==c,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index("    halcon:[[sph,0,0,0,.2,.16,.4"); b=s.index("\n",a)
s=s[:a]+"    halcon:desHawkParts() };   // v313: halcón nuevo (ver desHawkParts)"+s[b:]
o=s[s.index("function desAnimalWing(){"):s.index("\n",s.index("function desAnimalWing(){"))]
s=s.replace(o,'''// v313: el halcón nuevo (#22 de los animalitos): hecho con la hoja de 6 vistas volando y el mapa de partes de Roger (herramientas/modelos/piel_halcon.py).
// El cuerpo es una sola piel suave: cabeza blanca, pico amarillo curvito, babero con piquitos, lomo café, pancita café clarito, cola de abanico con
// puntitas oscuras y patitas recogidas. El ala va aparte porque aletea: café con la última fila de plumitas café oscuro
const HK_PIEL=%s;
function desPielVC(D,COL){ const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const C=COL.map(h=>new THREE.Color(h)), pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=C[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1)); return g; }
function desHawkParts(){ const D=HK_PIEL, g=desPielVC(D,['#8a5a36','#efe2c8','#b98a5e','#f2c23a','#5e3a22']);
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0042,3,false),0,0,0,1,1,1,0,0,0,'#6e4428']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
let DES_ALA=null;
function desAnimalWing(){ return DES_ALA||(DES_ALA=desPielVC(HK_PIEL.ala,['#7a4e2e','#4e3018'])); }   // el ala del halcón (sale desde su raíz hacia +x)'''%json.dumps(D,separators=(',',':')))
rp("  if(kind==='halcon'){ wings=[-1,1].map(s=>{ const w=new THREE.Mesh(desAnimalWing(),DES_FVC); w.scale.x=s; g.add(w); return w; }); }",
   "  if(kind==='halcon'){ const pv=HK_PIEL.ala.pv; wings=[-1,1].map(s=>{ const w=new THREE.Mesh(desAnimalWing(),DES_FVC); w.scale.x=s; w.position.set(s*pv[0],pv[1],pv[2]); g.add(w); return w; }); }   // v313: cada ala gira en su raíz")
e=D['eyes']; k=s.index("const DESA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
import re
m=re.search(r"halcon:\[[^\]]*\],?",lin); assert m, 'sin ojos del halcón'
lin=lin.replace(m.group(0),"halcon:[0,%s,[%s]]%s" % (','.join(str(round(v,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7]),',' if m.group(0).endswith(',') else ''))
lin=lin.replace("(v313: los del fénec, la liebre, la lagartija, la serpiente, el escorpión y la tortuguita nuevos salen de su mapa)","(v313: los del fénec, la liebre, la lagartija, la serpiente, el escorpión, la tortuguita y el halcón nuevos salen de su mapa)")
s=s[:k]+lin+s[k2:]
open(HTML,'w').write(s); print('listo, ojos',e[:4],'ala raíz',D['ala']['pv'])
