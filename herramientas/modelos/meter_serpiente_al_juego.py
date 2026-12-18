# Mete la serpiente nueva al juego: python3 meter_serpiente_al_juego.py juego.html out/piel.json [K]
# desSnakeParts arma la piel (un color por punto, con su costura) y la junta como las demás piezas de los animalitos del desierto (la misma tela DES_FVC).
# La lengüita es una pieza aparte: casi siempre guardada, de vez en cuando sale de abajo del hocico, vibra y se vuelve a meter (Roger, 17 dic).
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
D['k']=K
s=open(HTML).read()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:70],s.count(o)); s=s.replace(o,n)
a=s.index('// v295c: la serpiente rehecha'); b0=s.index('\n',s.index('return [[tubeTaper(pts,rr,72,12,col)',a))+1
NEW='''// v313: la serpiente nueva (#19 de los animalitos): una sola piel suave hecha con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_serpiente.py).
// Acostada en S con la cabecita un poco levantada, naranja con pancita crema, rombos café con su orillita crema en el lomo y dos naricitas.
// Cada punto trae su color y se junta como las demás piezas de los animalitos del desierto. La lengüita va aparte (desTongueGeo) porque se mueve
const SN_PIEL=%s;
function desSnakeParts(){ const D=SN_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767*D.k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#e8a04a','#f6e2b8','#8a5a2e','#f6e2b8','#5a3420'].map(h=>new THREE.Color(h));
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([x,y,z])=>new THREE.Vector3(x*D.k,y*D.k,z*D.k))),S.length,.0042*D.k,3,false),0,0,0,1,1,1,0,0,0,'#c9813a']);
  return [[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]; }
// la lengüita partida en dos puntitas (plana, rosa), apuntando hacia adelante desde su base
let DES_TONGUE=null;
const DES_TONGUE_MAT=new THREE.MeshLambertMaterial({color:'#e85a7a'});
function desTongueGeo(){ if(DES_TONGUE) return DES_TONGUE; const w=.006, L=.075, f=.03, sp=.014, sh=new THREE.Shape();
  sh.moveTo(-w,0); sh.lineTo(w,0); sh.lineTo(w,L-f*.45); sh.lineTo(sp+w*.8,L); sh.lineTo(sp-w*.5,L); sh.lineTo(0,L-f*.6); sh.lineTo(-sp+w*.5,L); sh.lineTo(-sp-w*.8,L); sh.lineTo(-w,L-f*.45); sh.closePath();
  const g=new THREE.ExtrudeGeometry(sh,{depth:.004,bevelEnabled:false}); g.rotateX(Math.PI/2); g.translate(0,.002,0); return DES_TONGUE=g; }
'''%json.dumps(D,separators=(',',':'))
s=s[:a]+NEW+s[b0:]
rp("    serpiente:desSnakeParts(),   // v295c: serpiente rehecha (ver desSnakeParts)","    serpiente:desSnakeParts(),   // v313: serpiente nueva (ver desSnakeParts)")
e=D['eyes']; k=s.index("const DESA_EYE={"); k2=s.index("\n",k); lin=s[k:k2]
o="serpiente:[Math.sin(-.45)*.1,.066,.13,.67,.044],"; assert lin.count(o)==1
lin=lin.replace(o,"serpiente:[0,%s,[%s]]," % (','.join(str(round(v*K,3)) for v in e[:4]),','.join(str(round(v,2)) for v in e[4:7])))
lin=lin.replace("(v313: los del fénec, la liebre y la lagartija nuevos salen de su mapa)","(v313: los del fénec, la liebre, la lagartija y la serpiente nuevos salen de su mapa)")
s=s[:k]+lin+s[k2:]
# la lengüita: se pega a la cabeza al nacer la serpiente
rp("  g.traverse(o=>{ if(o.isMesh){ o.userData.noCol=true; o.userData.noBatch=true; } }); scene.add(g);\n  const A={kind, g, m, wings, ey, x, z,",
   "  let tg=null; if(kind==='serpiente'){ const L=SN_PIEL.lengua, k=SN_PIEL.k; tg=new THREE.Mesh(desTongueGeo(),DES_TONGUE_MAT); tg.position.set(L[0]*k,L[1]*k,L[2]*k); tg.visible=false; m.add(tg); }   // v313: la lengüita (sale y vibra de vez en cuando)\n  g.traverse(o=>{ if(o.isMesh){ o.userData.noCol=true; o.userData.noBatch=true; } }); scene.add(g);\n  const A={kind, g, m, wings, ey, tg, tt:1+Math.random()*4, x, z,")
# cada serpiente a su ritmo: cada 2 a 5 segundos la saca, vibra medio segundo y la mete (solo de cerca, como los ojitos)
rp("    if(A.kind==='serpiente') ry+=Math.sin(A.ph*4)*.35;\n",
   "    if(A.kind==='serpiente') ry+=Math.sin(A.ph*4)*.35;\n    if(A.tg){ A.tt-=dt; if(A.tt<0){ const e=-A.tt, DUR=.55; if(e>DUR || !A.ey.visible){ A.tt=2+Math.random()*3; A.tg.visible=false; } else { const k=Math.min(1,e/.08,(DUR-e)/.08); A.tg.visible=true; A.tg.scale.set(1,1,Math.max(.01,k)); A.tg.rotation.x=Math.sin(e*70)*.3*k; } } }   // v313: la lengüita sale rapidito, vibra y se mete\n")
for a_,b_ in (("y el camello, el fénec, la liebre y la lagartija del desierto son nuevos","y el camello, el fénec, la liebre, la lagartija y la serpiente del desierto son nuevos"),("and the desert camel, fennec fox, hare and lizard are brand new","and the desert camel, fennec fox, hare, lizard and snake are brand new")):
  if a_ in s: s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',[round(v*K,3) for v in e[:4]],e[4:],len(NEW)//1024,'KB')
