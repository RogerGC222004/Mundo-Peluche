# Mete el fénec nuevo al juego: python3 meter_fenec_al_juego.py juego.html out/piel.json ALTO_CABEZA
# desFennecParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del desierto (desMerge, la misma tela DES_FVC).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=round(.63/float(sys.argv[3]),4)   # el alto de la cabeza (sin orejas) queda como el del fénec de antes
D['k']=K
s=open(HTML).read()
a=s.index('function desAnimalGeo(kind){')
NEW='''// v313: el fénec nuevo (#16 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_fenec.py).
// En 4 patitas, color arena con cachetes, hocico y pechito crema, orejotas con lo de adentro rosita, naricita negra, plantitas
// y la cola esponjada con la puntita crema. Cada punto trae su color y se junta como las demás piezas de los animalitos del desierto
const FN_PIEL=%s;
function desFennecParts(){ const D=FN_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#e2c08e','#f6e6cc','#fbf0dc','#f3b9b5','#2a2226','#d2ad7c'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#c9a77a']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[a:]
c0=s.index("    fenec:[[sph,0,.32,0"); c1=s.index("\n",c0)
s=s[:c0]+"    fenec:desFennecParts(),"+s[c1:]
e=D['eyes']; k=s.index("const DESA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o=" fenec:[0,.1,.53,.44,.058],"; assert lin.count(o)==1
lin=lin.replace(o," fenec:[0,%s,[%s]]," % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("// [centro x, separación, y, z, tamaño]","// [centro x, separación, y, z, tamaño, (hacia dónde miran)] (v313: los del fénec nuevo salen de su mapa)")
s=s[:k]+lin+s[k2:]
o2="googlyEyes(ey,E[1],E[2],E[3],E[4],{dir:[.45,.2,1], key:'des:'+kind});"; assert s.count(o2)==1; s=s.replace(o2,"googlyEyes(ey,E[1],E[2],E[3],E[4],{dir:E[5]||[.45,.2,1], key:'des:'+kind});")
s=s.replace("ey.visible=false;   // ojitos saltones (como los ositos de gomita); solo de cerca","ey.visible=false;   // ojitos saltones (como los ositos de gomita, solo de cerca)")
for a_,b_ in (("y el camello del desierto son nuevos","y el camello y el fénec del desierto son nuevos"),("and the desert camel are brand new","and the desert camel and fennec fox are brand new")):
  if a_ in s: s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
