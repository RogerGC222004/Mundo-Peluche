# Mete la tortuguita nueva al juego: python3 meter_tortuga_al_juego.py juego.html out/piel.json [K]
# desTortoiseParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del desierto (desMerge, la misma tela DES_FVC).
# La piel ya sale del tamaño de la tortuga de antes (de la nariz a la colita 2.45, casi de tu tamaño), así que K es 1 si no se pide otro.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
D['k']=K
s=open(HTML).read()
a=s.index('// v276: la tortuga del desierto: caparazón alto'); _e='P.push([cone,0,.24,-.92,.08,.22,.08,-1.9,0,0,SK]); return P; }\n'; b0=s.index(_e,a)+len(_e)
NEW='''// v313: la tortuguita nueva (#21 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_tortuga.py).
// Caparazón alto de domo café arena con placas café oscuro y su orillita, pancita crema, cabeza redondita con cuello cortito, 4 patas de columnita
// con 3 uñitas crema y colita. Casi de tu tamaño (choca y no huye). Cada punto trae su color y se junta como las demás piezas
const TT_PIEL=%s;
function desTortoiseParts(){ const D=TT_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#bdb19c','#b98d5c','#eedcb4','#7a5030','#f2e6cc','#4a3a2e'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.008*D.k,3,false),0,0,0,1,1,1,0,0,0,'#a89c86']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[b0:]
o="    tortuga:desTortoiseParts(sph,cyl,cone),   // v276: tortuga del desierto de verdad (grande, colores opacos, placas, cuello largo, patas de columna)"; assert s.count(o)==1
s=s.replace(o,"    tortuga:desTortoiseParts(),   // v313: tortuguita nueva (ver desTortoiseParts)")
e=D['eyes']; k=s.index("const DESA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o="tortuga:[0,.1,.85,1.33,.055],"; assert lin.count(o)==1
lin=lin.replace(o,"tortuga:[0,%s,[%s]]," % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("(v313: los del fénec, la liebre, la lagartija, la serpiente y el escorpión nuevos salen de su mapa)","(v313: los del fénec, la liebre, la lagartija, la serpiente, el escorpión y la tortuguita nuevos salen de su mapa)")
s=s[:k]+lin+s[k2:]
# («¿Qué hay de nuevo?» se escribe al final con todos, Roger 17 dic)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
