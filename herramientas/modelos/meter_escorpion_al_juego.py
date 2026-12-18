# Mete el escorpión nuevo al juego: python3 meter_escorpion_al_juego.py juego.html out/piel.json [K]
# desScorpionParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del desierto (desMerge, la misma tela DES_FVC).
# La piel ya sale del tamaño del escorpión de antes (de las pinzas a la cola 0.9), así que K es 1 si no se pide otro.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
D['k']=K
s=open(HTML).read()
a=s.index('// v295c: el escorpión rehecho'); b0=s.index('  return P; }\n',s.index('function desScorpionParts(){',a))+len('  return P; }\n')
NEW='''// v313: el escorpión nuevo (#20 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_escorpion.py).
// Cabeza redondita y cuerpo ovalado con rayitas café oscuro en el lomo, pancita crema, 8 patitas gorditas con rodilla, 2 pinzas un poquito abiertas
// y la cola de bolitas infladas que se enrosca con su aguijón de gotita suave. Cada punto trae su color y se junta como las demás piezas
const ES_PIEL=%s;
function desScorpionParts(){ const D=ES_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#c97b45','#f0d9b0','#7a4422','#c97b45'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#a8602f']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[b0:]
o="    escorpion:desScorpionParts(),   // v295c: escorpión rehecho (ver desScorpionParts)"; assert s.count(o)==1
s=s.replace(o,"    escorpion:desScorpionParts(),   // v313: escorpión nuevo (ver desScorpionParts)")
e=D['eyes']; k=s.index("const DESA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o="escorpion:[0,.06,.16,.3,.042],"; assert lin.count(o)==1
lin=lin.replace(o,"escorpion:[0,%s,[%s]]," % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("(v313: los del fénec, la liebre, la lagartija y la serpiente nuevos salen de su mapa)","(v313: los del fénec, la liebre, la lagartija, la serpiente y el escorpión nuevos salen de su mapa)")
s=s[:k]+lin+s[k2:]
# («¿Qué hay de nuevo?» se escribe al final con todos, Roger 17 dic)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
