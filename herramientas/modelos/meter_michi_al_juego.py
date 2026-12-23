# Mete al Michi galáctico nuevo (el que atiende la tienda de la estación) al juego: python3 meter_michi_al_juego.py juego.html out/piel.json michi_huesos_anim.json
# Cambia stnBuildNpc() entera (la de piezas sueltas, o la nueva si ya estaba) por la piel suave con huesitos. Conserva lo que usa la estación: userData.body
# (rebota), head, arms (el de +x saluda), ants (se mecen), tail (se menea), eyes (parpadean: ahora es una lista con una sola pieza) y blinkT/blink.
# También ajusta cómo se mecen las antenitas y la colita (ya no llevan su inclinación de antes: la piel ya viene así).
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); HU=json.load(open(HJ))
s=open(HTML).read()
ALTO=round(2.46/D['alto'],4)   # (del mismo alto que el de antes: 2.46 con las antenitas)
NEW='''// v315: el Michi galáctico nuevo (el que atiende la tienda de la estación), hecho con la hoja de 6 vistas y el mapa de partes de Roger
// (herramientas/modelos/piel_michi.py): una sola piel suave verde con huesitos, cachetitos, orejas de gato con su verde clarito adentro, naricita verde oscuro,
// 2 antenitas, collar morado con su estrellita, pancita verde clarito, almohaditas en las manitas y los pies, 4 estrellitas en la espalda y la colita con la
// puntita clarita. Aparte: el collar con su estrellita y su aro (en 3D, idea de Roger), ojitos de frijolito (un poco más grandes que en la hoja: idea de Roger), y lo que brilla (las bolitas de las antenas y el sol azul de la
// espalda, Galeia en chiquito: idea de Roger) en una sola pieza con los mismos huesitos. Sus huesitos en ANI_HUESOS.michi
const MI_PIEL=%s;
ANI_HUESOS.michi=%s;
const MI_ALTO=%s;   // (del mismo alto que el de antes, con las antenitas)
let MI_GEO=null, MI_BRI=null;
function michiGeo(){ if(MI_GEO) return MI_GEO; const D=MI_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#9cc95a','#cfe3a6','#2f5e40','#6f4a8a','#f2cf4a'].map(h=>new THREE.Color(h));   // verde, verde clarito (pancita, orejitas y puntita de la cola), verde oscuro (naricita y almohaditas), el collar y lo amarillo (estrellitas)
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const tubo=(pts,r,c,sx=1)=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([x,y,z])=>new THREE.Vector3(sx*x,y,z))),Math.max(2,pts.length),r,3,false),0,0,0,1,1,1,0,0,0,c];
  const seams=D.costura.map(S=>tubo(S.map(([z,y])=>[0,y,z]),.0042,'#6c9a3a'));   // la costura del centro
  const big=D.bigotitos.flatMap(S=>[1,-1].map(sx=>tubo(S,.0035,'#efe6cf',sx)));   // los bigotitos de hilo
  const hil=D.hilitos.flatMap(S=>[1,-1].map(sx=>tubo(S,.003,'#f2cf4a',sx)));   // los hilitos que unen las estrellitas con el sol
  return MI_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams, ...big, ...hil]); }
// el collar (una banda lisita alrededor del cuello, con orillas redonditas) y su estrellita de fieltro relleno con su aro: en 3D, de verdad (idea de Roger).
// Van en una pieza aparte que se mueve solo con el cuerpo (así el collar no se tuerce cuando voltea la cabeza)
let MI_ADO=null;
function michiAdornos(sk){ const D=MI_PIEL, BH=ANI_HUESOS.michi.bones, b=BH.findIndex(q=>q[0]==='cuerpo');
  if(!MI_ADO){ const C=D.collar, N=C.p.length/3, K=14, u=new THREE.Vector3(...C.u), [hx,hy]=C.h, pos=[], nor=[], ix=[], t=new THREE.Vector3(), c=new THREE.Vector3(), q=new THREE.Vector3();
    for(let i=0;i<N;i++){ c.fromArray(C.p,i*3); t.fromArray(C.t,i*3).normalize();
      for(let k=0;k<K;k++){ const a=k/K*Math.PI*2, ca=Math.cos(a), sa=Math.sin(a), x=Math.sign(ca)*Math.pow(Math.abs(ca),.5)*hx, y=Math.sign(sa)*Math.pow(Math.abs(sa),.5)*hy;   // (corte de cuadrito con las orillas redondas)
        q.copy(c).addScaledVector(t,x).addScaledVector(u,y); pos.push(q.x,q.y,q.z); q.copy(t).multiplyScalar(Math.sign(ca)*Math.pow(Math.abs(ca),1.5)/hx).addScaledVector(u,Math.sign(sa)*Math.pow(Math.abs(sa),1.5)/hy).normalize(); nor.push(q.x,q.y,q.z); } }
    for(let i=0;i<N;i++) for(let k=0;k<K;k++){ const a=i*K+k, b2=i*K+(k+1)%%K, c2=((i+1)%%N)*K+k, d=((i+1)%%N)*K+(k+1)%%K; ix.push(a,b2,c2,b2,d,c2); }
    const cg=new THREE.BufferGeometry(); cg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); cg.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3)); cg.setIndex(ix);
    const P=D.placa, sh=new THREE.Shape(); for(let k=0;k<10;k++){ const a=Math.PI/2+k*Math.PI/5, r=(k%%2?.45:1)*P.r; k?sh.lineTo(Math.cos(a)*r,Math.sin(a)*r):sh.moveTo(Math.cos(a)*r,Math.sin(a)*r); }
    const sg=new THREE.ExtrudeGeometry(sh,{depth:P.g*.45, bevelEnabled:true, bevelThickness:P.g*.3, bevelSize:P.r*.12, bevelSegments:3, curveSegments:1}); sg.translate(0,0,-P.g*.225);   // (gordita: de fieltro relleno)
    const A=D.aro; MI_ADO=desMerge([[cg,0,0,0,1,1,1,0,0,0,'#6f4a8a'],[sg,P.c[0],P.c[1],P.c[2],1,1,1,P.rx,0,0,'#f2cf4a'],[new THREE.TorusGeometry(A[3],A[4],6,16),A[0],A[1],A[2],1,1,1,A[5],0,0,'#e0b83c']]);
    const n=MI_ADO.attributes.position.count, si=new Uint16Array(n*4), sw=new Float32Array(n*4); for(let i=0;i<n;i++){ si[i*4]=b; sw[i*4]=1; }
    MI_ADO.setAttribute('skinIndex',new THREE.BufferAttribute(si,4)); MI_ADO.setAttribute('skinWeight',new THREE.BufferAttribute(sw,4)); }
  const m=new THREE.SkinnedMesh(MI_ADO,DES_FVC); m.bind(sk.m.skeleton,sk.m.bindMatrix); m.castShadow=true; return m; }
// lo que brilla (no le pega la luz): las bolitas de las antenas (cada una con su huesito) y el sol azul de la espalda (con el del cuerpo)
function michiBrillo(sk){ const B=MI_PIEL.brillo, BH=ANI_HUESOS.michi.bones, bi=nm=>BH.findIndex(b=>b[0]===nm);
  if(!MI_BRI){ const P=[], C=[], K=[], I=[], cc=h=>new THREE.Color(h), SOL=['#f4faff','#9fd0ff','#4f8dff'].map(cc), BOLA=cc('#d9f590');
    const [bx,by,bz,br]=B.bola, sg=new THREE.SphereGeometry(br,14,10), sp=sg.attributes.position, si=sg.index.array;
    for(const [sx,nm] of [[1,'antena_d'],[-1,'antena_i']]){ const o=P.length/3, b=bi(nm);
      for(let i=0;i<sp.count;i++){ P.push(sx*bx+sp.getX(i),by+sp.getY(i),bz+sp.getZ(i)); C.push(BOLA.r,BOLA.g,BOLA.b); K.push(b); }
      for(const i of si) I.push(o+i); }
    { const o=P.length/3, b=bi('cuerpo'), S=B.sol; for(let i=0;i<S.c.length;i++){ P.push(S.p[i*3],S.p[i*3+1],S.p[i*3+2]); const c=SOL[S.c[i]]; C.push(c.r,c.g,c.b); K.push(b); } for(const i of S.f) I.push(o+i); }
    const g=new THREE.BufferGeometry(), n=P.length/3, ix=new Uint16Array(n*4), wt=new Float32Array(n*4); for(let i=0;i<n;i++){ ix[i*4]=K[i]; wt[i*4]=1; }
    g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setAttribute('color',new THREE.Float32BufferAttribute(C,3)); g.setAttribute('skinIndex',new THREE.BufferAttribute(ix,4)); g.setAttribute('skinWeight',new THREE.BufferAttribute(wt,4)); g.setIndex(I);
    MI_BRI=g; }
  const m=new THREE.SkinnedMesh(MI_BRI,new THREE.MeshBasicMaterial({vertexColors:true})); m.bind(sk.m.skeleton,sk.m.bindMatrix); return m; }
function stnBuildNpc(){ const R=new THREE.Group(), body=new THREE.Group(); R.add(body); R.userData.body=body; body.scale.setScalar(MI_ALTO); const D=MI_PIEL, E=D.eyes, BH=ANI_HUESOS.michi.bones;
  const sk=aniSkin('michi',michiGeo(),DES_FVC); sk.m.castShadow=true; body.add(sk.m); const B=sk.b;
  const at=(nm,o,x,y,z)=>{ const q=BH.find(b=>b[0]===nm); B[nm].add(o); o.position.set(x-q[1],y-q[2],z-q[3]); return o; };   // pega algo a un huesito (en las medidas de la piel)
  // ojitos de frijolito (como los que atienden), mirando hacia donde mira la tela
  const ry=Math.atan2(E[4],E[6]), r=E[3], eyes=at('cabeza',new THREE.Mesh(desMerge([-1,1].flatMap(sd=>[[sphereG,sd*E[0],0,E[2],r,r*1.5,r*.6,0,sd*ry,0,'#10201c'],[sphereG,sd*(E[0]-r*.25),r*.55,E[2]+r*.5,r*.3,r*.36,r*.2,0,sd*ry,0,'#ffffff']])),DES_FVC),0,E[1],0);
  body.add(michiAdornos(sk)); body.add(michiBrillo(sk));
  Object.assign(R.userData,{head:B.cabeza, arms:[B.brazo_i,B.brazo_d], ants:[B.antena_i,B.antena_d], tail:B.cola, eyes:[eyes], blinkT:2, blink:0}); R.rotation.y=0; return R; }
'''% (json.dumps(D,separators=(',',':')),json.dumps(HU,separators=(',',':')),ALTO)
if '// v315: el Michi galáctico nuevo' in s: a=s.index('// v315: el Michi galáctico nuevo')
else: a=s.index('function stnBuildNpc(){')
b=s.index('// un maullido (al abrir su tienda)',a)
s=s[:a]+NEW+s[b:]
for x,y in [("a.rotation.z=(i?-.18:.18)+Math.sin(t*2.3+i)*.08; });","a.rotation.z=Math.sin(t*2.3+i)*.08; });"),
            ("N.userData.tail.rotation.x=Math.sin(t*1.1)*.12;","N.userData.tail.rotation.x=Math.sin(t*1.1)*.05;"),
            ("N.userData.arms[1].rotation.z=near?2.4+Math.sin(t*7)*.35:.2+Math.sin(t*1.5)*.05;","N.userData.arms[1].rotation.z=near?1.35+Math.sin(t*7)*.25:.05+Math.sin(t*1.5)*.05;")]:   # (el bracito es cortito: más arriba se metía en el cachete)
  if x in s: s=s.replace(x,y,1)
  else: assert y in s,y
open(HTML,'w').write(s); print('listo, Michi nuevo',len(NEW)//1024,'KB','alto',ALTO)
