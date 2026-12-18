# Mete la liebre nueva al juego: python3 meter_liebre_al_juego.py juego.html out/piel.json ALTO_CABEZA
# desHareParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del desierto (desMerge, la misma tela DES_FVC).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=round(.565/float(sys.argv[3]),4)   # el alto de la cabeza (sin orejas) queda como el de la liebre de antes
D['k']=K
s=open(HTML).read()
a=s.index('// v295c: la liebre rehecha'); b0=s.index('  return P; }\n',s.index('function desHareParts(){',a))+len('  return P; }\n')
NEW='''// v313: la liebre nueva (#17 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_liebre.py).
// Sentadita, café arena con hocico, pechito y pancita crema, orejas muy largas con lo de adentro clarito y la puntita oscura, naricita rosa,
// pies largos y colita de pompón blanca. Cada punto trae su color y se junta como las demás piezas de los animalitos del desierto
const LB_PIEL=%s;
function desHareParts(){ const D=LB_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#c9a072','#efdcbc','#fbf7ef','#efd9bd','#e58a9a','#b8916a','#5a3d28'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#a98458']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[b0:]

e=D['eyes']; k=s.index("const DESA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o=" liebre:[0,.08,.47,.36,.052],"; assert lin.count(o)==1
lin=lin.replace(o," liebre:[0,%s,[%s]]," % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("(v313: los del fénec nuevo salen de su mapa)","(v313: los del fénec y la liebre nuevos salen de su mapa)")
s=s[:k]+lin+s[k2:]

for a_,b_ in (("y el camello y el fénec del desierto son nuevos","y el camello, el fénec y la liebre del desierto son nuevos"),("and the desert camel and fennec fox are brand new","and the desert camel, fennec fox and hare are brand new")):
  if a_ in s: s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
