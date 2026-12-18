# Mete el búho nuevo al juego: python3 meter_buho_al_juego.py juego.html out/piel.json ALTO_CABEZA
# forOwlParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del bosque (desMerge, la misma tela DES_FVC).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=round(.87/float(sys.argv[3]),4)   # el alto de la cabeza (sin orejitas) queda como el del búho de antes
D['k']=K
s=open(HTML).read()
a=s.index('function forAnimalGeo(kind){')
NEW='''// v313: el búho nuevo (#13 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_buho.py).
// Paradito con las alas dobladas, café con la carita y la pancita crema, 5 plumitas en V cosidas, piquito y patitas naranjas, alas más oscuras
// y cola de abanico. Cada punto trae su color y se junta como las demás piezas de los animalitos del bosque
const BU_PIEL=%s;
function forOwlParts(){ const D=BU_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#a8724a','#efe0c8','#f5ebda','#f0902e','#f0902e','#8a5636','#6a4228'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#7a4c2c']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[a:]
c0=s.index("    buho:[[sph"); c1=s.index("] };   // v295b: cejitas, plumitas en alas y pecho, deditos",c0)+len("] };   // v295b: cejitas, plumitas en alas y pecho, deditos")
s=s[:c0]+"    buho:forOwlParts() };"+s[c1:]
e=D['eyes']; k=s.index("const FORA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o=" buho:[.1,.68,.19,.075]};"; assert lin.count(o)==1
lin=lin.replace(o," buho:[%s,[%s]]};" % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("// v313: los ojitos del venado, el conejo y la ardilla nuevos salen de su mapa","// v313: los ojitos del venado, el conejo, la ardilla y el búho nuevos salen de su mapa")
s=s[:k]+lin+s[k2:]
for a_,b_ in (("Cuco, el venado, el conejo y la ardilla del bosque son nuevos","Cuco y el venado, el conejo, la ardilla y el búho del bosque son nuevos"),("Cuco and the forest deer, rabbit and squirrel are brand new","Cuco and the forest deer, rabbit, squirrel and owl are brand new")):
  if a_ in s: s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
