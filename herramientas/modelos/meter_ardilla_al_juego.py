# Mete la ardilla nueva al juego: python3 meter_ardilla_al_juego.py juego.html out/piel.json ALTO_CABEZA
# forSquirrelParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del bosque (desMerge, la misma tela DES_FVC).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=round(.54/float(sys.argv[3]),4)   # la cabeza un poco más alta que la de antes (la de antes se veía más grande por su cola larga y delgadita)
D['k']=K
s=open(HTML).read()
a=s.index('function forAnimalGeo(kind){')
NEW='''// v313: la ardilla nueva (#12 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_ardilla.py).
// Sentadita con los pies planos, naranja café con hocico, pancita y plantas crema, orejitas en pico con su mechoncito, naricita café,
// cola grande en S con la puntita crema y una bellota con su gorrito en las manitas. Cada punto trae su color y se junta como las demás piezas de los animalitos del bosque
const AR_PIEL=%s;
function forSquirrelParts(){ const D=AR_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#c97e4a','#ecdabf','#f0e2ca','#e8d2b4','#5a3628','#ecdabf','#b58a5c','#7a4d2f'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#9a5c32']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[a:]
c0=s.index("    ardilla:[[sph"); c1=s.index("\n    buho:[",c0)
s=s[:c0]+"    ardilla:forSquirrelParts(),"+s[c1:]
e=D['eyes']; k=s.index("const FORA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o=" ardilla:[.052,.38,.2,.035],"; assert lin.count(o)==1
lin=lin.replace(o," ardilla:[%s,[%s]]," % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("// v313: los ojitos del venado y del conejo nuevos salen de su mapa","// v313: los ojitos del venado, el conejo y la ardilla nuevos salen de su mapa")
s=s[:k]+lin+s[k2:]
for a_,b_ in (("Cuco, el venado y el conejo del bosque son nuevos","Cuco, el venado, el conejo y la ardilla del bosque son nuevos"),("Cuco and the forest deer and rabbit are brand new","Cuco and the forest deer, rabbit and squirrel are brand new")):
  if a_ in s: s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
