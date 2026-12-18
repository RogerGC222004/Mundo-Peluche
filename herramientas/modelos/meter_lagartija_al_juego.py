# Mete la lagartija nueva al juego: python3 meter_lagartija_al_juego.py juego.html out/piel.json [K]
# desLizardParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del desierto (desMerge, la misma tela DES_FVC).
# La piel ya sale del tamaño de la lagartija de antes (de la nariz a la colita 1.28), así que K es 1 si no se pide otro.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
D['k']=K
s=open(HTML).read()
a=s.index('// v295c: la lagartija rehecha'); b0=s.index('  return P; }\n',s.index('function desLizardParts(){',a))+len('  return P; }\n')
NEW='''// v313: la lagartija nueva (#18 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_lagartija.py).
// Larga y delgadita en 4 patitas que salen a los lados, con 4 deditos redonditos en cada pie, verde con pancita clarita, manchitas verde oscuro,
// dos naricitas y cola larga. Cada punto trae su color y se junta como las demás piezas de los animalitos del desierto
const LZ_PIEL=%s;
function desLizardParts(){ const D=LZ_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#8cc46a','#d6e49c','#2f8a4e','#4a3a2a','#8cc46a'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#6f9f52']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[b0:]
o="    lagartija:desLizardParts(),   // v295c: lagartija rehecha (ver desLizardParts)"; assert s.count(o)==1
s=s.replace(o,"    lagartija:desLizardParts(),   // v313: lagartija nueva (ver desLizardParts)")
e=D['eyes']; k=s.index("const DESA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o="lagartija:[0,.084,.17,.43,.05],"; assert lin.count(o)==1
lin=lin.replace(o,"lagartija:[0,%s,[%s]]," % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("(v313: los del fénec y la liebre nuevos salen de su mapa)","(v313: los del fénec, la liebre y la lagartija nuevos salen de su mapa)")
s=s[:k]+lin+s[k2:]
for a_,b_ in (("y el camello, el fénec y la liebre del desierto son nuevos","y el camello, el fénec, la liebre y la lagartija del desierto son nuevos"),("and the desert camel, fennec fox and hare are brand new","and the desert camel, fennec fox, hare and lizard are brand new")):
  if a_ in s: s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
