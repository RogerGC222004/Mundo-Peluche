# Mete el venado nuevo al juego: python3 meter_venado_al_juego.py juego.html out/piel.json
# forDeerParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del bosque (desMerge, la misma tela DES_FVC).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=round(1.62/float(sys.argv[3]) if len(sys.argv)>3 else 1.837,4)   # el alto de la cabeza (sin orejas ni cuernitos) queda como el del venado de antes
D['k']=K
s=open(HTML).read()
a=s.index('// v295c: el venado rehecho: cuello liso de una sola pieza'); b=s.index('function forAnimalGeo(kind){')
NEW='''// v313: el venado nuevo (#10 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_venado.py).
// Caramelo con hocico, pechito y pancita crema, manchitas crema dibujadas a propósito, cuernitos de fieltro, orejas con su rosita, pezuñas y naricita café,
// colita blanca por abajo y costura al centro. Cada punto trae su color y se junta como las demás piezas de los animalitos del bosque
const VN_PIEL=%s;
function forDeerParts(){ const D=VN_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#b5835a','#f0dcc0','#4a3424','#3a2a24','#f2b8b0','#d9b98a','#f6ead8','#ffffff'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#93683f']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
assert s.count('// v295c: el venado rehecho: cuello liso de una sola pieza')==1
s=s[:a]+NEW+s[b:]
e=D['eyes']; k=s.index("const FORA_EYE={venado:[.1,1.5,.74,.06],"); k2=s.index("\n",k)
lin=s[k:k2].replace("venado:[.1,1.5,.74,.06]","venado:[%s,[%s]]" % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))+"   // v313: los ojitos del venado nuevo salen de su mapa (a los lados de la cabeza, con hacia dónde miran)"
o2="googlyEyes(ey,E[0],E[1],E[2],E[3],{dir:[.4,.15,1], key:'for:'+kind});"; assert s.count(o2)==1
s=s.replace(o2,"googlyEyes(ey,E[0],E[1],E[2],E[3],{dir:E[4]||[.4,.15,1], key:'for:'+kind});")
s=s[:k]+lin+s[k2:]
# la novedad de la 313 también nombra al venado
for a_,b_ in (("las gaviotas de la playa y Cuco son nuevos","las gaviotas de la playa, Cuco y el venado del bosque son nuevos"),
              ("the beach seagulls and Cuco are brand new","the beach seagulls, Cuco and the forest deer are brand new")):
  if a_ in s: s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
