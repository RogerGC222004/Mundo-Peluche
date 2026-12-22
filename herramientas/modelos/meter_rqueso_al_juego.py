# Mete al ratoncito de queso nuevo (Luna de queso) al juego: python3 meter_rqueso_al_juego.py juego.html out/piel.json rqueso_huesos_anim.json
# Cambia lo del ratoncito en lcMake() (las bolitas de antes, o el nuevo si ya estaba) por la piel suave de queso con huesitos. Conserva lo que usa la luna:
# B.eyes (los ojos saltones de siempre, que se bambolean con lcEyeTick) y B.parts.tail (ahora es el huesito de la colita: se menea igual). También pinta de queso su
# dibujito del libro de criaturas (lcThumb) y sus colores de la lista (main y acc).
import sys,json
import numpy as np
HTML,PJ,HJ=sys.argv[1],sys.argv[2],sys.argv[3]; D=json.load(open(PJ)); HU=json.load(open(HJ))
s=open(HTML).read()
M=np.load(PJ.replace('piel.json','malla.npz')); ALTO=round(.99/float(M['P'][:,1].max()),4)   # (del mismo alto que el de antes, con las orejotas)
GEO='''// v315: el ratoncito de queso nuevo (Luna de queso), todo de queso (idea de Roger), hecho con la hoja de 6 vistas y el mapa de partes de Roger
// (herramientas/modelos/piel_rqueso.py): una sola piel suave de queso con huesitos, orejotas anaranjadas por dentro, naricita de bolita anaranjada, hoyitos
// de queso hundiditos y la colita larga de queso de hebra. Ojos saltones aparte (lcEyes). Sus huesitos en ANI_HUESOS.rqueso
const RQ_PIEL=%s;
ANI_HUESOS.rqueso=%s;
const RQ_ALTO=%s;   // (del mismo alto que el de antes, con las orejotas)
let RQ_GEO=null;
function rquesoGeo(){ if(RQ_GEO) return RQ_GEO; const D=RQ_PIEL, s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const COL=['#f2c24e','#e79a2a','#ee7a33'].map(h=>new THREE.Color(h));   // queso, anaranjado (adentro de las orejas y de los hoyitos) y la naricita
  const pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; } for(let i=0;i<n;i++){ const c=COL[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1));
  const seams=D.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([z,y])=>new THREE.Vector3(0,y,z))),S.length,.0042,3,false),0,0,0,1,1,1,0,0,0,'#d29a33']);
  return RQ_GEO=desMerge([[g,0,0,0,1,1,1,0,0,0,'vc'], ...seams]); }
// los ojos saltones de siempre (como googlyEyes: base blanca plana, bolita negra plana y domo de vidrio), mirando hacia donde mira la tela, pero con el
// bamboleo de las criaturas de las lunas (lcEyeTick mueve las bolitas negras): en la luna no se usa el de la isla
function lcGoogly(st,pg,E,A){ const r=E[3]*A, pu=new THREE.Group(), eg=new THREE.Group(), z=new THREE.Vector3(0,0,1);
  for(const s of [1,-1]){ const d=new THREE.Vector3(s*E[4],E[5],E[6]).normalize(), q=new THREE.Quaternion().setFromUnitVectors(z,d), c=new THREE.Vector3(s*E[0]*A,E[1]*A,E[2]*A);
    const w=new THREE.Mesh(sphereG,GOOGLY.W); w.scale.set(r,r,r*.3); w.position.copy(c); w.quaternion.copy(q); eg.add(w);
    if(!ULTRA){ const dm=new THREE.Mesh(sphereG,GOOGLY.D); dm.scale.set(r*.97,r*.97,r*.5); dm.position.set(0,0,r*.05).applyQuaternion(q).add(c); dm.quaternion.copy(q); eg.add(dm); }
    const p=new THREE.Mesh(sphereLo,GOOGLY.P); p.scale.set(r*.6,r*.6,r*.08); p.position.set(0,-r*.32,r*.34).applyQuaternion(q).add(c); p.quaternion.copy(q); pu.add(p); }
  mergeStatic(eg); mergeStatic(pu); st.add(eg); pg.add(pu);   // (los dos ojos juntos: 3 dibujos en vez de 6)
  return {g:pu, off:new THREE.Vector2(), v:new THREE.Vector2(), er:r*.85}; }
'''% (json.dumps(D,separators=(',',':')),json.dumps(HU,separators=(',',':')),ALTO)
BR='''  if(k==='raton'){ const sk=aniSkin('rqueso',rquesoGeo(),DES_FVC), E=RQ_PIEL.eyes, A=RQ_ALTO; sk.m.scale.setScalar(A); o.add(sk.m);   // v315: el ratoncito de queso nuevo (ver rquesoGeo). Va en o, no en st: al final st se funde en una pieza fija y no se movía la colita
    B.eyes=lcGoogly(st,o,E,A); P.tail=sk.b.cola; }   // (los ojos saltones de siempre: Roger)
'''
a=s.index("// v315: el ratoncito de queso nuevo (Luna de queso)") if "// v315: el ratoncito de queso nuevo (Luna de queso)" in s else s.index("function lcMake(k){")
if "// v315: el ratoncito de queso nuevo (Luna de queso)" in s:
  b=s.index("function lcMake(k){"); s=s[:a]+GEO+s[b:]
else: s=s[:a]+GEO+s[a:]
a=s.index("  if(k==='raton'){",s.index("function lcMake(k){")); b=s.index("  else if(k==='gusano'){",a)
s=s[:a]+BR+s[b:]
# el dibujito del libro y sus colores
x="luna:[{k:'raton', n:'Ratoncito de queso', desc:'Ratón de peluche: se esconde en sus hoyos', main:'#d9c8b4', acc:'#f3a6b8'}"
if x in s: s=s.replace(x,"luna:[{k:'raton', n:'Ratoncito de queso', desc:'Ratón de peluche: se esconde en sus hoyos', main:'#f2c24e', acc:'#e79a2a'}")
a=s.index("  if(k==='raton'){ const Q='#f2c24e'") if "  if(k==='raton'){ const Q='#f2c24e'" in s else s.index("  if(k==='raton'){ E(.5,.68,.3,.2,"); b=s.index("  else if(k==='gusano'){",a)   # (la primera vez cambia el de antes; después, el nuevo)
s=s[:a]+'''  if(k==='raton'){ const Q='#f2c24e', O='#e79a2a'; g.strokeStyle=C(Q); g.lineWidth=X(.025); g.beginPath(); g.moveTo(X(.22),X(.72)); g.quadraticCurveTo(X(.08),X(.6),X(.16),X(.5)); g.stroke();   // v315: todo de queso, con sus hoyitos
    E(.5,.68,.3,.2,Q); E(.68,.56,.16,.15,Q); E(.6,.4,.09,.09,Q); E(.6,.4,.055,.055,O); E(.78,.42,.09,.09,Q); E(.78,.42,.055,.055,O); E(.83,.6,.03,.03,'#ee7a33');
    if(!sil) for(const [x,y,r] of [[.4,.62,.04],[.52,.74,.03],[.34,.74,.025],[.6,.66,.02],[.7,.5,.02]]) E(x,y,r,r,O); eye(.68,.52,.05); eye(.76,.52,.04); }
'''+s[b:]
open(HTML,'w').write(s); print('listo, ratoncito de queso nuevo',len(GEO)//1024,'KB','alto',ALTO)
