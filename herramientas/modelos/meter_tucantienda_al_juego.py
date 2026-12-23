# Mete al Tucán nuevo (el que atiende la Isla Selva) al juego: python3 meter_tucantienda_al_juego.py juego.html out/piel.json tucantienda_huesos_anim.json
# Cambia makeTucan() completa (la de piezas sueltas, o la nueva si ya estaba) por la piel suave con huesitos. Conserva lo que usa su puesto (npcPlace y
# npcTick): {g, head, eyes, wings, anim}: head es el huesito de la cabeza (voltea a verte y asiente), wings son los huesitos de las alas (la de +x saluda) y
# eyes son los ojitos de frijolito (se aplastan para parpadear).
import sys,json
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); HU=json.load(open(HJ))
s=open(HTML).read()
NEW='''// v315: el Tucán nuevo (el que atiende la Isla Selva), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_tucantienda.py): una
// sola piel suave negra con la cara y el pecho amarillos, la banda roja, el anillo azul clarito de los ojos, el picote naranja curvito con la punta negra, alas
// pegadas a los lados, cola corta y patitas azul clarito. Ojitos de frijolito aparte (parpadean). Sus huesitos en ANI_HUESOS.tucanTienda (no «tucan»: ese nombre ya lo usan los tucanes que vuelan en la Selva)
const TU_PIEL=%s;
ANI_HUESOS.tucanTienda=%s;
const TU_ALTO=1.2;   // su alto (como el de antes)
let TU_GEO=null;
function tucanGeo(){ if(TU_GEO) return TU_GEO; const D=TU_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#24272e','#ffd23f','#e8453c','#ff8a2a','#2a221c','#8cc8ee','#7fa6e0'].map(h=>new THREE.Color(h));   // negro, amarillo, la banda roja, el picote, su punta, el anillo de los ojos y las patitas
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0042,3,false),0,0,0,1,1,1,0,0,0,'#14161b']);   // (costura un poquito más oscura que lo negro: la clarita se veía como una raya)
  return TU_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
function makeTucan(){ const g=new THREE.Group(), S=new THREE.Group(), D=TU_PIEL, E=D.eyes, BH=ANI_HUESOS.tucanTienda.bones; S.scale.setScalar(TU_ALTO); g.add(S);
  const sk=aniSkin('tucanTienda',tucanGeo(),DES_FVC); sk.m.castShadow=true; S.add(sk.m); const B=sk.b;
  const at=(nm,o,x,y,z)=>{ const q=BH.find(b=>b[0]===nm); B[nm].add(o); o.position.set(x-q[1],y-q[2],z-q[3]); return o; };   // pega algo a un huesito (en las medidas de la piel)
  const ry=Math.atan2(E[4],E[6]), r=E[3], eyes=at('cabeza',new THREE.Mesh(desMerge([-1,1].flatMap(sd=>[[sphereG,sd*E[0],0,E[2],r,r*1.5,r*.6,0,sd*ry,0,'#151210'],[sphereG,sd*(E[0]-r*.25),r*.55,E[2]+r*.5,r*.3,r*.36,r*.2,0,sd*ry,0,'#ffffff']])),DES_FVC),0,E[1],0);   // ojitos de frijolito
  return {g, head:B.cabeza, eyes, wings:[B.ala_i,B.ala_d], anim(V,dt,t){ const fl=V.sold>0?Math.abs(Math.sin(t*16))*.9:Math.max(0,Math.sin(t*.7)-.94)*6, wv=V.wave>0?Math.min(1,V.wave*3,(1.8-V.wave)*4)*(1.6+.25*Math.sin(t*13)):0;
    V.wings[0].rotation.z=-fl; V.wings[1].rotation.z=Math.max(fl,wv); V.wings[1].rotation.x=wv>0?.5*Math.min(1,wv/1.6):0; V.g.position.y=V.y0+Math.abs(Math.sin(t*1.1))*.015; V.head.rotation.x=V.sold>0?Math.sin(V.sold*9)*.2:Math.sin(t*1.3)*.04;
    if(B.cola) B.cola.rotation.x=.06*Math.sin(t*1.7); }}; }   // (aletea cuando le vendes, saluda con un ala, asiente y menea la colita. El saludo sube menos que el de antes: el ala es de la misma piel)
'''% (json.dumps(D,separators=(',',':')),json.dumps(HU,separators=(',',':')))
if '// v315: el Tucán nuevo (el que atiende la Isla Selva)' in s: a=s.index('// v315: el Tucán nuevo (el que atiende la Isla Selva)')
else: a=s.index('function makeTucan(){')
b=s.index('// el cubito de gomita: rosa fresa',a)
s=s[:a]+NEW+s[b:]
open(HTML,'w').write(s); print('listo, Tucán nuevo',len(NEW)//1024,'KB')
