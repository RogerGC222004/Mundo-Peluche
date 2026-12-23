# Las criaturas de la Luna Neón (v315), sin hojas nuevas: python3 meter_neon_al_juego.py juego.html
# Medusa = la medusa del mar (MD_PIEL) transparente y luminosa; gatito = el gatito de la isla (GA_PIEL, con sus huesitos) con rayas de neón dibujadas por la
# tarjeta de video; robotito = armado con código (cajitas de orillas redondas y cables en resorte), todo en una sola piel con huesitos.
# Cambia lcMake(), lcTick() y lcThumb(). Se puede correr otra vez.
import sys
HTML=sys.argv[1]; s=open(HTML).read()
T='// v315: criaturas de la Luna Neón (recicladas y sin hojas nuevas; idea de Roger)'
GEO=T+r'''
// piel con luz propia: aK dice qué parte brilla (0 nada, 1 siempre). rayas:1 le dibuja al gatito sus rayas (por su lugar en la piel quieta, así caminan con ella)
function nnMat(col,rayas,map){ const m=new THREE.MeshStandardMaterial({vertexColors:true, map:map||null, roughness:rayas?.95:.38, metalness:rayas?0:.12}), u={nC:{value:new THREE.Color(col).convertSRGBToLinear()}, nT:{value:0}, nI:{value:1}}; m.userData.u=u;
  m.customProgramCacheKey=()=>'nn'+(rayas?1:0);
  m.onBeforeCompile=sh=>{ Object.assign(sh.uniforms,u); sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nattribute float aK; varying float vK; varying vec3 vO;').replace('#include <begin_vertex>','#include <begin_vertex>\nvK=aK; vO=position;');
    sh.fragmentShader=sh.fragmentShader.replace('#include <common>',`#include <common>
uniform vec3 nC; uniform float nT, nI; varying float vK; varying vec3 vO;
vec2 nRaya(float d,float w){ float a=fwidth(d)+1e-5; return w<.0008?vec2(0.):vec2(1.-smoothstep(w-a,w+a,d), exp(-max(0.,d-w)*70.)*smoothstep(0.,.008,w)); }
vec2 nRayas(vec3 p){ vec2 r=vec2(0.); float ax=abs(p.x);
  if(p.z<.02 && p.z>-.33 && p.y>.2 && p.y<.62 && distance(p,vec3(0.,.66,.2))>.36){ float z=p.z+.05*(p.y-.4), f=abs(fract(z/.105)-.5)*.105; r=max(r,nRaya(.0525-f,.0125*smoothstep(.30,.47,p.y))); }   // lomo: anchas arriba y en punta hacia la pancita
  if(p.z>.18 && p.y>.72 && ax<.1){ float f=min(ax,abs(ax-.055)); r=max(r,nRaya(f,.0095*smoothstep(ax>.0275?.77:.73,.84,p.y))); }   // frente
  if(p.z>.2 && p.y>.5 && p.y<.66 && ax>.2){ float f=min(abs(p.y-.60+.25*(ax-.24)),abs(p.y-.54+.1*(ax-.24))); r=max(r,nRaya(f,.008*smoothstep(.20,.26,ax)*smoothstep(.2,.3,p.z))); }   // cachetes
  if(p.y<.2){ float f=min(abs(p.y-.155),abs(p.y-.10)); r=max(r,nRaya(f,.0075)); }   // patitas
  if(p.z<-.40 && p.y>.42){ float d=distance(p.yz,vec2(.50,-.36)), f=abs(fract(d/.085)-.5)*.085; r=max(r,nRaya(.0425-f,.011)); if(p.y>TAIL_Y) r=vec2(1.); }   // cola: anillos y la puntita prendida
  return r; }`.replace('TAIL_Y','NN_COLA')).replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
{ float ola=.62+.38*sin(nT*3.+vO.z*7.+vO.y*2.), k=smoothstep(.35,.65,vK); vec2 r=vec2(k,0.);
`+(rayas?'  r=max(r,nRayas(vO));\n':'')+`  diffuseColor.rgb=mix(diffuseColor.rgb,nC*.35,r.x); totalEmissiveRadiance+=nC*nI*(r.x*(.55+1.05*ola)+r.y*.22*ola)+vec3(1.)*r.x*.18*ola; }`).replace('NN_COLA',NN_COLA.toFixed(3)).replace('#include <map_fragment>','#ifdef USE_MAP\n diffuseColor.rgb*=pow(texture2D(map,vMapUv).r,1.4);\n#endif'); }; return m; }   // (la textura de fieltro solo trae el canal rojo: se lee como gris)
const NN_COLA=.93;
// ---- medusa: la del mar (herramientas/modelos/piel_medusa.py): la campana por un lado y tentáculos y bracitos por otro
let NN_MED=null, NN_GATO=null, NN_ROB=null;
function nnMedGeo(){ if(NN_MED) return NN_MED; const g=desPielVC(MD_PIEL,['#000000','#010000','#020000','#ff0000','#ff0000']), P=g.attributes.position, N=g.attributes.normal, C=g.attributes.color, I=g.index.array, A=[[],[],[]], B=[[],[]];
  for(let i=0;i<I.length;i+=3){ const t=[I[i],I[i+1],I[i+2]], br=C.getX(t[0])>.5; let us=t.map(j=>Math.atan2(P.getX(j),P.getZ(j))/6.28319+.5); if(Math.max(...us)-Math.min(...us)>.5) us=us.map(u=>u<.5?u+1:u);   // (la costura de atrás)
    t.forEach((j,q)=>{ const D=br?B:A; D[0].push(P.getX(j),P.getY(j),P.getZ(j)); D[1].push(N.getX(j),N.getY(j),N.getZ(j)); if(!br) A[2].push(us[q]*1.5,.3+P.getY(j)*1.1); }); }
  const mk=D=>{ const q=new THREE.BufferGeometry(); q.setAttribute('position',new THREE.Float32BufferAttribute(D[0],3)); q.setAttribute('normal',new THREE.Float32BufferAttribute(D[1],3)); if(D[2]) q.setAttribute('uv',new THREE.Float32BufferAttribute(D[2],2)); q.computeBoundingSphere(); return q; };
  const h=new THREE.Shape(); h.moveTo(0,-.9); h.bezierCurveTo(-.5,-.45,-1.05,.05,-.95,.5); h.bezierCurveTo(-.85,.95,-.2,.98,0,.5); h.bezierCurveTo(.2,.98,.85,.95,.95,.5); h.bezierCurveTo(1.05,.05,.5,-.45,0,-.9);   // su corazoncito
  const cg=new THREE.ExtrudeGeometry(h,{depth:.5, bevelEnabled:true, bevelThickness:.22, bevelSize:.16, bevelSegments:3, curveSegments:8}); cg.translate(0,0,-.25); // tentáculos: cada triángulo en 4, para que ondulen sin quebrarse
  { const P0=B[0], N0=B[1], D=[[],[]], at=(L,i)=>L.slice(i*3,i*3+3), md=(a,b)=>a.map((x,q)=>(x+b[q])/2); for(let i=0;i<P0.length/3;i+=3) [P0,N0].forEach((L,w)=>{ const a=at(L,i), b=at(L,i+1), c=at(L,i+2), ab=md(a,b), bc=md(b,c), ca=md(c,a); D[w].push(...a,...ab,...ca,...ab,...b,...bc,...ca,...bc,...c,...ab,...bc,...ca); }); B[0]=D[0]; B[1]=D[1]; }
  return NN_MED={bell:mk(A), ten:mk(B), cor:cg}; }
function nnMedusa(B,P,o){ const G=nnMedGeo(), U={uT:{value:0}, uS:{value:0}, uC:{value:new THREE.Color()}}; B.nU=U;
  const m=new THREE.MeshStandardMaterial({color:'#ff3af0', emissive:'#ff3af0', emissiveIntensity:.4, transparent:true, opacity:.5, roughness:.25, depthWrite:false}), om=new THREE.MeshBasicMaterial({map:lcMedTex(0), transparent:true, blending:THREE.AdditiveBlending, depthWrite:false});
  const tm=new THREE.MeshStandardMaterial({color:'#ff3af0', emissive:'#18e8ff', emissiveIntensity:.5, transparent:true, opacity:.78, roughness:.3}), im=new THREE.MeshBasicMaterial({color:'#ffffff'}); B.mat=m; B.tmat=tm; B.imat=im; B.omat=om;
  tm.customProgramCacheKey=()=>'nnMed'; tm.onBeforeCompile=sh=>{ Object.assign(sh.uniforms,U); sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nuniform float uT,uS; varying float vD;')   // los tentáculos ondulan de arriba hacia abajo y se abren con cada empujón
      .replace('#include <begin_vertex>','#include <begin_vertex>\n{ float d=max(0.,-.02-position.y); vD=d; transformed.x+=sin(uT*2.1+position.y*2.8+position.z*2.)*d*.15; transformed.z+=cos(uT*1.7+position.y*2.5+position.x*2.)*d*.13; transformed.xz*=1.+uS*d*.16; transformed.y*=1.+uS*.05; }');
    sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying float vD; uniform vec3 uC;').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n{ float h=smoothstep(.25,1.05,vD); totalEmissiveRadiance=mix(uC*.8,totalEmissiveRadiance*1.5,h)*(1.+1.3*smoothstep(1.,1.4,vD)); totalEmissiveRadiance+=vec3(.3)*smoothstep(1.2,1.42,vD); }'); };   // (del color de la campana al de sus líneas, con las puntitas prendidas)
  const tn=new THREE.Mesh(G.ten,tm), be=new THREE.Group(), li=new THREE.Mesh(G.bell,om), co=new THREE.Mesh(G.cor,im); tn.renderOrder=1; o.add(tn,be); const bl=new THREE.Mesh(G.bell,m); bl.renderOrder=2; li.renderOrder=3; li.scale.setScalar(1.012); be.add(bl,li); co.scale.setScalar(.095); co.position.set(0,.2,0); be.add(co);
  B.eyes=lcGoogly(be,be,[.19,.21,.53,.115,.33,.05,.94],1); P.bell=be; P.cor=co; }
function nnMedusaTick(c,s){ if(c.B.cv!==c.v && c.v!==undefined){ const B=c.B, M=LC_MED[B.cv=c.v], L=h=>new THREE.Color(h).convertSRGBToLinear(); B.mat.color.copy(L(M.b)); B.mat.emissive.copy(L(M.b)); B.nU.uC.value.copy(L(M.b)); B.tmat.color.copy(L(M.b)).multiplyScalar(.35); B.tmat.emissive.copy(L(M.l[0])); }   // sus colores, bien encendidos
  const B=c.B, P=B.parts, f=c.t*2.3+c.i, q=Math.sin(f)*.65+Math.sin(2*f+.6)*.35, pu=.5+.5*Math.sin(c.t*2.6+c.i); B.nU.uT.value=c.t+c.i; B.nU.uS.value=q; P.bell.scale.set(1+.1*q,1-.09*q,1+.1*q); P.cor.scale.setScalar(.095*(1+.22*Math.pow(Math.max(0,Math.sin(c.t*5.2)),3)));   // nada: se infla y se encoge; el corazoncito late
  B.omat.color.setScalar(1+.9*pu); B.tmat.emissiveIntensity=.35+.45*pu; B.omat.map.offset.x=(c.t*.02)%1; B.o.scale.setScalar(s); }
// ---- gatito: el de la isla, en morado oscuro; orejitas por dentro y naricita prendidas, y sus rayas en nnMat
function nnGatoGeo(){ if(NN_GATO) return NN_GATO; const M=CRIT_MK('gatito','#111111','#00ff00'), src=M.body.children.find(m=>m.isMesh), g=src.geometry.clone(), C=g.attributes.color, n=C.count, K=new Float32Array(n), a=new THREE.Color('#3a2f66').convertSRGBToLinear(), b=new THREE.Color('#7a68b8').convertSRGBToLinear(), P=g.attributes.position, k=new THREE.Color(); if(M.g.parent) M.g.parent.remove(M.g); GOOGLY.list=GOOGLY.list.filter(e=>{ let q=e.g; while(q.parent) q=q.parent; return q!==M.g; });
  for(let i=0;i<n;i++){ k.fromBufferAttribute(C,i); const verde=k.g>.45 && k.r<.3 && k.b<.3, claro=k.r>.6 && k.g>.75, rosa=k.r>.6 && k.g<.6; K[i]=verde||rosa?1:0; const c=claro?b:a; C.setXYZ(i,c.r,c.g,c.b); }
  g.setAttribute('aK',new THREE.BufferAttribute(K,1)); return NN_GATO=g; }
function nnGato(B,P,o){ const f=new THREE.Group(), mt=nnMat(NEON_PAL[(Math.random()*6)|0],1,DES_FVC.map); f.add(new THREE.Mesh(nnGatoGeo(),mt)); const sk=critHuesos('gatito',f); o.add(f); B.nU=mt.userData.u; const ey=new THREE.Group(); sk.b.cabeza.add(ey); ey.position.set(0,-.437,-.1696); B.eyes=lcGoogly(ey,ey,[.14,.647,.437,.068,.3,.06,.95],1); P.an={sk, kind:'gatito', phase:0, ph:[Math.random()*6,Math.random()*6,Math.random()*6,Math.random()*6]}; P.k=0; }
function nnGatoTick(c,dt,v){ const P=c.B.parts, A=P.an; P.k+=((v>.05?1:0)-P.k)*Math.min(1,dt*6); A.phase+=dt*(4+3.2*Math.min(3,v)); critAnim(A,c.t,P.k); c.B.nU.nT.value=c.t; A.sk.b.cola.rotation.z+=Math.sin(c.t*2.2)*.3; }
// ---- robotito de cable: una sola piel con huesitos. Los resortes van unidos por arriba a un hueso y por abajo a otro: al alejarse, se estiran
const RB_H={cuerpo:[0,.62,0], cabeza:[0,.93,0], pie_d:[.17,.07,.02], pie_i:[-.17,.07,.02], mano_d:[.47,.5,.06], mano_i:[-.47,.5,.06], antena:[0,1.36,0], cable:[0,.55,-.24], clavija:[0,.72,-.62]}, RB_N=Object.keys(RB_H);
function nnRobGeo(){ if(NN_ROB) return NN_ROB; const P=[],N=[],C=[],K=[],SI=[],SW=[],I=[], v=new THREE.Vector3(), ob=new THREE.Object3D(), nm=new THREE.Matrix3(), c=new THREE.Color();
  const su=t=>Math.sign(t)*Math.pow(Math.abs(t),.36), mkc=(a,b)=>{ const g=new THREE.SphereGeometry(1,a,b), p=g.attributes.position; for(let i=0;i<p.count;i++) p.setXYZ(i,su(p.getX(i)),su(p.getY(i)),su(p.getZ(i))); g.computeVertexNormals(); return g; }, cajaG=mkc(24,14), caja=mkc(12,8);   // cajitas de orillas redondas (las grandes con más detalle)
  const pon=(g,x,y,z,sx,sy,sz,col,h,o={})=>{ ob.position.set(x,y,z); ob.scale.set(sx,sy,sz); ob.rotation.set(o.rx||0,o.ry||0,o.rz||0); ob.updateMatrix(); nm.getNormalMatrix(ob.matrix); c.set(col).convertSRGBToLinear(); const p=g.attributes.position, n=g.attributes.normal, b0=P.length/3;
    for(let i=0;i<p.count;i++){ v.fromBufferAttribute(p,i).applyMatrix4(ob.matrix); P.push(v.x,v.y,v.z); const w=o.w?o.w(v):null; SI.push(RB_N.indexOf(h),w?RB_N.indexOf(w[0]):0,0,0); SW.push(w?1-w[1]:1,w?w[1]:0,0,0); v.fromBufferAttribute(n,i).applyMatrix3(nm).normalize(); N.push(v.x,v.y,v.z); C.push(c.r,c.g,c.b); K.push(o.k||0); }
    if(g.index) for(const i of g.index.array) I.push(i+b0); else for(let i=0;i<p.count;i++) I.push(i+b0); };
  const cil=new THREE.CylinderGeometry(1,1,1,12), aro=new THREE.TorusGeometry(1,.16,6,18), M='#a9b8d0', M2='#7d8ca8', OS='#2c3246', NG='#141826';
  // resorte de a hacia b; vueltas nv, ancho r
  const resorte=(a,b,nv,r,gr,h,h2,col)=>{ const A=new THREE.Vector3(...a), D=new THREE.Vector3(...b).sub(A), L=D.length(); D.normalize(); const u=new THREE.Vector3(1,0,0).addScaledVector(D,-D.x); if(u.lengthSq()<.1) u.set(0,0,1).addScaledVector(D,-D.z); u.normalize(); const w=new THREE.Vector3().crossVectors(D,u), pts=[], n=nv*8;
    for(let i=0;i<=n;i++){ const t=i/n, e=Math.min(1,Math.min(t,1-t)*8), an=t*nv*6.28319; pts.push(A.clone().addScaledVector(D,L*t).addScaledVector(u,Math.cos(an)*r*e).addScaledVector(w,Math.sin(an)*r*e)); }
    pon(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),n,gr,5,false),0,0,0,1,1,1,col||'#18e8ff',h,{k:1, w:q=>[h2,THREE.MathUtils.clamp(q.clone().sub(A).dot(D)/L,0,1)]}); };
  // cuerpo: con marco para la pantallita, tornillos y una línea de luz
  pon(cajaG,0,.62,0,.27,.215,.205,M,'cuerpo'); pon(cajaG,0,.63,.17,.185,.135,.05,OS,'cuerpo'); pon(caja,0,.415,0,.2,.035,.15,OS,'cuerpo'); for(const x of [-1,1]) for(const y of [-1,1]) pon(cil,x*.225,.62+y*.155,.195,.016,.014,.016,M2,'cuerpo',{rx:Math.PI/2});
  pon(aro,0,.865,0,.15,.15,.16,'#18e8ff','cuerpo',{rx:Math.PI/2,k:1}); pon(cil,0,.88,0,.1,.12,.1,OS,'cuerpo'); for(const x of [-1,1]) pon(cil,x*.275,.69,0,.062,.05,.062,OS,'cuerpo',{rz:Math.PI/2});
  for(let j=0;j<3;j++) pon(caja,0,.7-j*.06,-.2,.12,.012,.012,OS,'cuerpo');   // rejillita de atrás
  // cabeza grande: visera oscura con orilla de luz, orejitas de tuerca
  pon(cajaG,0,1.135,0,.325,.215,.24,M,'cabeza'); pon(cajaG,0,1.13,.2,.272,.152,.055,'#18e8ff','cabeza',{k:1}); pon(cajaG,0,1.13,.21,.255,.135,.056,NG,'cabeza'); pon(caja,0,1.335,0,.1,.025,.09,OS,'cabeza');
  for(const x of [-1,1]){ pon(cil,x*.335,1.13,0,.085,.05,.085,M2,'cabeza',{rz:Math.PI/2}); pon(cil,x*.365,1.13,0,.05,.03,.05,'#ff3af0','cabeza',{rz:Math.PI/2,k:1}); }
  resorte([0,1.34,0],[0,1.5,0],4,.028,.011,'cabeza','antena','#c9d4e6');
  for(const [x,f,m] of [[1,'pie_d','mano_d'],[-1,'pie_i','mano_i']]){ resorte([x*.13,.42,0],[x*.17,.13,.0],5,.05,.017,'cuerpo',f); resorte([x*.29,.69,0],[x*.47,.56,.04],6,.042,.015,'cuerpo',m);
    pon(caja,x*.17,.075,.045,.105,.07,.15,OS,f); pon(caja,x*.17,.018,.045,.115,.02,.16,'#ff3af0',f,{k:1});   // botitas con suela de luz
    pon(caja,x*.47,.515,.05,.06,.045,.055,OS,m); for(const q of [-1,1]) pon(caja,x*.47+q*.038,.44,.07,.021,.055,.035,M,m,{rz:q*.28}); }   // pinzas
  // su cable con clavija, como colita
  { const A=new THREE.Vector3(0,.52,-.2), cu=new THREE.CatmullRomCurve3([[0,.52,-.2],[0,.44,-.36],[0,.47,-.52],[0,.62,-.6],[0,.74,-.62]].map(q=>new THREE.Vector3(...q))); pon(new THREE.TubeGeometry(cu,14,.024,6,false),0,0,0,1,1,1,OS,'cable',{w:q=>['clavija',THREE.MathUtils.smoothstep(q.y-q.z*.6,.62,1.08)]});
    pon(cil,0,.79,-.62,.055,.12,.055,M2,'clavija'); pon(aro,0,.76,-.62,.056,.056,.07,'#18e8ff','clavija',{rx:Math.PI/2,k:1}); for(const x of [-1,1]) pon(cil,x*.025,.88,-.62,.009,.08,.009,'#e8c96a','clavija'); }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3)); g.setAttribute('color',new THREE.Float32BufferAttribute(C,3)); g.setAttribute('aK',new THREE.Float32BufferAttribute(K,1)); g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(SI,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(SW,4)); g.setIndex(I); g.computeBoundingSphere(); g.boundingSphere.radius*=1.3; return NN_ROB=g; }
// lo que sale en su pantallita: barritas (paseando), «!» (te vio) y un corazón (te sigue)
let NN_PAN=null; function nnPant(){ if(NN_PAN) return NN_PAN; const mk=f=>{ const c=document.createElement('canvas'); c.width=96; c.height=64; const g=c.getContext('2d'); g.fillStyle='#07101c'; g.fillRect(0,0,96,64); g.shadowBlur=8; f(g); const t=new THREE.CanvasTexture(c); t.encoding=THREE.sRGBEncoding; return t; };
  const bar=q=>mk(g=>['#2aff6a','#18e8ff','#ffc21a','#ff3af0','#2aff6a'].forEach((k,i)=>{ const h=[[18,34,46,26,38],[40,22,30,48,18]][q][i]; g.fillStyle=g.shadowColor=k; g.fillRect(14+i*15,56-h,9,h); }));
  return NN_PAN={a:bar(0), b:bar(1), ve:mk(g=>{ g.fillStyle=g.shadowColor='#ffc21a'; g.fillRect(43,10,10,28); g.fillRect(43,45,10,9); }), am:mk(g=>{ g.fillStyle=g.shadowColor='#ff3af0'; g.beginPath(); g.moveTo(48,56); g.bezierCurveTo(14,34,20,8,36,10); g.bezierCurveTo(44,11,48,20,48,22); g.bezierCurveTo(48,20,52,11,60,10); g.bezierCurveTo(76,8,82,34,48,56); g.fill(); })}; }
function nnRobot(B,P,o){ const g=nnRobGeo(), mt=nnMat('#18e8ff',0), b={}, L=RB_N.map(n=>{ const q=b[n]=new THREE.Bone(); q.name=n; return q; }), pos=n=>new THREE.Vector3(...RB_H[n]); mt.userData.u.nC.value.set(1,1,1); mt.onBeforeCompile=(f=>sh=>{ f(sh); sh.fragmentShader=sh.fragmentShader.replace('{ float ola=','{ vec3 nC=vColor; float ola='); })(mt.onBeforeCompile); mt.customProgramCacheKey=()=>'nnRob';   // (cada parte brilla de su propio color)
  const pa={cabeza:'cuerpo',antena:'cabeza',cable:'cuerpo',clavija:'cable'}; for(const n of RB_N){ const q=pa[n]; b[n].position.copy(pos(n)); if(q){ b[n].position.sub(pos(q)); b[q].add(b[n]); } }
  const sm=new THREE.SkinnedMesh(g,mt); for(const n of RB_N) if(!pa[n]) sm.add(b[n]); sm.updateMatrixWorld(true); sm.bind(new THREE.Skeleton(L)); o.add(sm); P.b=b; P.p0={}; for(const n of RB_N) P.p0[n]=b[n].position.clone(); B.nU=mt.userData.u;
  const lm=new THREE.MeshStandardMaterial({color:'#ff2a55', emissive:'#ff2a55', emissiveIntensity:1, roughness:.35}), bo=new THREE.Mesh(sphereG,lm); bo.scale.setScalar(.062); bo.position.set(0,.18,0); b.antena.add(bo); B.lamp=lm;
  const sc=new THREE.Mesh(new THREE.PlaneGeometry(.27,.18),new THREE.MeshBasicMaterial({map:nnPant().a})); sc.position.set(0,.01,.2255); b.cuerpo.add(sc); P.pan=sc.material;
  const ey=new THREE.Group(); b.cabeza.add(ey); ey.position.copy(pos('cabeza')).negate(); B.eyes=lcGoogly(ey,ey,[.115,1.13,.268,.088,0,0,1],1); P.v=0; P.f=0; }
function nnRobotTick(c,dt,v){ const P=c.B.parts, b=P.b, z=P.p0, t=c.t, S=Math.sin; P.v+=(v-P.v)*Math.min(1,dt*6); const k=Math.min(1,P.v*1.2), am=c.st==='follow'?1:0; P.am=(P.am||0)+(am-(P.am||0))*Math.min(1,dt*5); P.f+=dt*(3+5*Math.min(2,P.v)); const f=P.f, A=P.am;
  const bo=Math.abs(S(f))*.055*k+S(t*2.1)*.012; b.cuerpo.position.set(z.cuerpo.x+S(f)*.02*k,z.cuerpo.y+bo,0); b.cuerpo.rotation.set(.05*k,0,S(f)*.05*k);   // el cuerpo rebota en sus resortes
  for(const [n,q] of [['pie_d',0],['pie_i',Math.PI]]){ b[n].position.set(z[n].x,z[n].y+Math.max(0,S(f+q))*.13*k,z[n].z+Math.cos(f+q)*.13*k); b[n].rotation.x=-Math.max(0,S(f+q))*.35*k; }
  for(const [n,q,x] of [['mano_d',0,1],['mano_i',Math.PI,-1]]) b[n].position.set(z[n].x+x*(.03*S(t*2.1+q)+A*.04),z[n].y+S(f*2+q)*.03*k+S(t*2.6+q)*.012+A*(.3+.09*S(t*9+q)),z[n].z-Math.cos(f+q)*.12*k*(1-A)+A*.06), b[n].rotation.z=x*A*2.7;   // si te sigue, brazos arriba
  const ve=c.st==='look'; b.cabeza.rotation.set(-.04+S(f*2)*.03*k,ve?0:S(t*.7)*.25*(1-A),ve?.24*S(t*3):S(f+.6)*.07*k+S(t*4)*.06*A); b.cabeza.position.y=z.cabeza.y+Math.abs(S(f+.5))*.02*k; b.antena.rotation.set(S(f*2+.8)*.2*k,0,S(t*5)*.12+S(f+1)*.25*k+(ve?S(t*22)*.18:0));
  b.cable.rotation.y=S(t*(3+4*A))*(.25+.35*A); b.clavija.rotation.set(S(t*2.3)*.12,0,S(t*(3+4*A)-.9)*.3); const N=nnPant(); P.pan.map=A>.5?N.am:ve?N.ve:(t*3|0)%2?N.a:N.b; c.B.nU.nT.value=t; }
'''
def cambia(s,ini,fin,nuevo,desde=0): a=s.index(ini,desde); b=s.index(fin,a+len(ini)); return s[:a]+nuevo+s[b:]
mk="function lcMake(k){"
s=cambia(s,T,mk,GEO) if T in s else s.replace(mk,GEO+mk,1)
s=cambia(s,"  else if(k==='medusa'){","  else if(k==='pixel'){","  else if(k==='medusa') nnMedusa(B,P,o); else if(k==='robot') nnRobot(B,P,o); else if(k==='gato') nnGato(B,P,o);   // v315: las tres de la Luna Neón\n",s.index(mk)) if "else if(k==='medusa'){ const om" in s else s
def uno(a,b):
  global s
  if b in s and a not in s: return
  assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
uno("      hop=Math.abs(Math.sin(c.t*7))*.04*s; }\n","      nnRobotTick(c,dt,c.st==='walk'?1.1:c.st==='follow'&&pd>2.5+s?2:0); }\n")
uno("      P.tail.rotation.z=Math.sin(c.t*2.2)*.4; lcEyeTick(c,dt,0,0);","      nnGatoTick(c,dt,spd/v0); lcEyeTick(c,dt,0,0);")
uno("      hop=Math.abs(Math.sin(c.t*8))*.05*s; P.tail.rotation.z=Math.sin(c.t*2.2)*.4; }","      nnGatoTick(c,dt,c.st==='walk'?.8:pd>2+s?2.4:0); }")
uno("lcPlaceFly(S,c,h); const pu=.5+.5*Math.sin(c.t*2.6+c.i); B.omat.color.setScalar(1+.9*pu); B.tmat.emissiveIntensity=.25+.5*pu; B.omat.map.offset.x=(c.t*.02)%1; P.ten.forEach((m,j)=>{ m.rotation.x=Math.sin(c.t*2.2+j)*.35; m.rotation.z=Math.cos(c.t*1.7+j)*.25; }); o.scale.setScalar(s*(1+Math.sin(c.t*2)*.04));","lcPlaceFly(S,c,h); nnMedusaTick(c,s);")
TH=s.index("function lcThumb(")
s=cambia(s,"  else if(k==='medusa'){","  else if(k==='robot'){",r'''  else if(k==='medusa'){ const luz=(c,b)=>{ if(!sil){ g.shadowColor=c; g.shadowBlur=S*b; } };   // v315: como la nueva
    luz('#18e8ff',.05); g.strokeStyle=C('#18e8ff'); g.lineWidth=X(.018); for(let j=0;j<6;j++){ const x=.29+j*.084; g.beginPath(); g.moveTo(X(x),X(.5)); g.bezierCurveTo(X(x+.05),X(.6),X(x-.05),X(.72),X(x+.01),X(.86)); g.stroke(); E(x+.01,.87,.013,.013,'#ffffff'); }
    luz('#ff3af0',.1); g.fillStyle=C('#e63ad8'); g.beginPath(); g.moveTo(X(.2),X(.5)); g.bezierCurveTo(X(.2),X(.12),X(.8),X(.12),X(.8),X(.5)); for(let j=0;j<6;j++) g.arc(X(.75-j*.1),X(.5),X(.05),0,Math.PI); g.closePath(); g.fill(); g.shadowBlur=0;
    if(!sil){ g.lineWidth=X(.012); [['#18e8ff',.32,.3,.44,.3,.44,.25],['#ffc21a',.5,.27,.62,.27,.66,.32],['#2aff6a',.26,.46,.34,.46,.34,.42]].forEach(([c2,...p])=>{ g.strokeStyle=c2; g.beginPath(); g.moveTo(X(p[0]),X(p[1])); g.lineTo(X(p[2]),X(p[3])); g.lineTo(X(p[4]),X(p[5])); g.stroke(); }); } eye(.42,.4,.06); eye(.58,.4,.06); }
''',TH)
s=cambia(s,"  else if(k==='robot'){","  else if(k==='gato'){",r'''  else if(k==='robot'){ const M='#a9b8d0', O='#2c3246', cab=(x,y,x2,y2)=>{ g.strokeStyle=C('#18e8ff'); g.lineWidth=X(.018); g.beginPath(); for(let q=0;q<=40;q++){ const t=q/40, a=t*31, px=x+(x2-x)*t+Math.cos(a)*.028*(Math.abs(y2-y)>Math.abs(x2-x)?1:.4), py=y+(y2-y)*t+Math.cos(a)*.028*(Math.abs(y2-y)>Math.abs(x2-x)?.3:1); q?g.lineTo(X(px),X(py)):g.moveTo(X(px),X(py)); } g.stroke(); }, RR=(x,y,w,h,r,c)=>{ g.fillStyle=C(c); g.beginPath(); if(g.roundRect) g.roundRect(X(x),X(y),X(w),X(h),X(r)); else g.rect(X(x),X(y),X(w),X(h)); g.fill(); };   // v315: como el nuevo
    cab(.42,.7,.4,.84); cab(.58,.7,.6,.84); cab(.36,.58,.2,.64); cab(.64,.58,.8,.64); RR(.31,.83,.16,.07,.03,O); RR(.53,.83,.16,.07,.03,O); E(.18,.66,.035,.035,O); E(.82,.66,.035,.035,O); R(.493,.12,.014,.08,O); E(.5,.1,.032,.032,'#ff2a55');
    RR(.35,.51,.3,.21,.05,M); RR(.27,.18,.46,.31,.07,M); RR(.305,.225,.39,.22,.05,'#18e8ff'); RR(.317,.237,.366,.196,.045,'#141826'); if(!sil){ RR(.41,.55,.18,.12,.02,'#07101c'); [[.43,.05],[.462,.08],[.494,.06],[.526,.09]].forEach(([x,h],i)=>R(x,.66-h,.02,h,['#2aff6a','#18e8ff','#ffc21a','#ff3af0'][i])); } eye(.42,.335,.062); eye(.58,.335,.062); }
''',TH)
a=s.index("  else if(k==='gato'){",TH); b=s.index("\n  else if(k==='pixel'){ const",a)
G=r'''  else if(k==='gato'){ const M='#3a2f66', N='#2aff6a', tri=(p,c)=>{ g.fillStyle=C(c); g.beginPath(); p.forEach(([x,y],i)=>i?g.lineTo(X(x),X(y)):g.moveTo(X(x),X(y))); g.closePath(); g.fill(); };   // v315: como el nuevo
    g.strokeStyle=C(M); g.lineCap='round'; g.lineWidth=X(.055); g.beginPath(); g.moveTo(X(.2),X(.66)); g.quadraticCurveTo(X(.06),X(.55),X(.13),X(.34)); g.stroke(); E(.135,.33,.034,.045,N); for(const x of [.27,.37,.55,.64]){ E(x,.82,.045,.075,M); if(!sil) R(x-.04,.81,.08,.014,N); }
    E(.44,.66,.26,.155,M); if(!sil){ g.strokeStyle=N; g.lineWidth=X(.02); for(const x of [.27,.36,.45]){ g.beginPath(); g.moveTo(X(x),X(.53)); g.quadraticCurveTo(X(x+.02),X(.6),X(x-.005),X(.67)); g.stroke(); } }
    tri([[.54,.4],[.56,.2],[.68,.31]],M); tri([[.74,.31],[.86,.2],[.88,.4]],M); if(!sil){ tri([[.575,.36],[.582,.255],[.645,.315]],N); tri([[.775,.315],[.838,.255],[.845,.36]],N); } E(.71,.46,.19,.165,M); if(!sil){ R(.704,.305,.013,.06,N); R(.672,.315,.012,.045,N); R(.737,.315,.012,.045,N); } eye(.63,.45,.055); eye(.79,.45,.055); E(.71,.525,.02,.014,N); g.lineCap='butt'; }'''
s=s[:a]+G+s[b:]
s=s.replace("desc:'Te mira, parpadea y te sigue unos pasos', main:'#8fa0b8'","desc:'Te mira, parpadea y te sigue unos pasos', main:'#a9b8d0'").replace("desc:'Rayas que brillan: te sigue un rato', main:'#2a2440'","desc:'Rayas que brillan: te sigue un rato', main:'#3a2f66'")
open(HTML,'w').write(s); print('listo, Luna Neón',len(GEO)//1024,'KB')
