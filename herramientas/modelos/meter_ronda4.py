# Mete al juego los huesitos y el movimiento de los animalitos de la selva y la nieve (ronda 4): python3 meter_ronda4.py juego.html huesos_ronda4.json
import sys
p=sys.argv[1]; s=open(p).read(); H=open(sys.argv[2]).read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n, (s.count(a),a[:90]); s=s.replace(a,b)
# 1) los huesos (junto a los del desierto)
a="function desCamelMesh(){"
rep(a,"""// v313: ronda 4 de animaciones: huesos y bolitas del tucán, el monito, la ranita y el pingüino (herramientas/modelos/pesos_ronda4.py)
Object.assign(DES_HUESOS,"""+H+""");
// la piel con huesitos de un animalito de la selva o la nieve (el primero del grupo) y sus ojitos colgados de la cabeza
function jiSkin(G,key,geo,mat,E){ const sk=aniSkin(key,geo,mat), m=sk?sk.m:new THREE.Mesh(geo,mat); m.castShadow=true; G.add(m); G.userData.sk=sk;
  const ey=new THREE.Group(); if(sk){ sk.b.cabeza.add(ey); ey.position.copy(sk.hp).negate(); } else G.add(ey); return {sk, m, ey:googlyEyes(ey,E[0],E[1],E[2],E[3],{dir:E[4]})}; }
// un ala con 2 huesitos (raíz y punta en x=px): la puntita se dobla un poco atrasada al aletear
function aniWingSkin(g,mat,px){ if(!g.attributes.skinIndex){ const P=g.attributes.position, n=P.count, si=new Uint16Array(n*4), sw=new Float32Array(n*4);
    for(let i=0;i<n;i++){ const f=Math.min(1,Math.max(0,(P.getX(i)-px*.75)/(px*.6))); si[i*4+1]=1; sw[i*4]=1-f; sw[i*4+1]=f; } g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4)); }
  const b0=new THREE.Bone(), b1=new THREE.Bone(); b1.position.set(px,0,0); b0.add(b1); const sm=new THREE.SkinnedMesh(g,mat); sm.add(b0); sm.updateMatrixWorld(true); sm.bind(new THREE.Skeleton([b0,b1])); sm.userData.tip=b1; return sm; }
"""+a)
# 2) tucán: piel con huesitos y alas con puntita
rep("for(let i=0;i<NJ;i++){ const G=new THREE.Group(); { const m=new THREE.Mesh(jiTucanGeo(),DES_FVC); m.castShadow=true; G.add(m); } googlyEyes(G,0.2,0.364,0.298,0.088,{dir:[0.45,0.1,0.89]});",
    "for(let i=0;i<NJ;i++){ const G=new THREE.Group(); jiSkin(G,'tucan',jiTucanGeo(),DES_FVC,[0.2,0.364,0.298,0.088,[0.45,0.1,0.89]]);")
rep("const m=new THREE.Mesh(jiTucanAla(),DES_FVC); m.scale.x=e; w.add(m); return w; });",
    "const m=aniWingSkin(jiTucanAla(),DES_FVC,.3); m.castShadow=true; m.scale.x=e; w.add(m); return w; });")
rep("JI2.animals.push({t:'tucan', G, wl,","JI2.animals.push({t:'tucan', G, wl, sk:G.userData.sk,")
# 3) monitos (los del piso ya no son copias: cada uno con su piel y sus huesitos)
rep("      { const m=new THREE.Mesh(jiMonoGeo(),DES_FVC); m.castShadow=true; G.add(m); }   // v313: el monito nuevo (ver jiMonoGeo)\n      googlyEyes(G,0.092,0.985,0.248,0.054,{dir:[0.16,0.06,0.98]}); G.userData.noBatch=true; scene.add(G);",
    "      jiSkin(G,'mono',jiMonoGeo(),DES_FVC,[0.092,0.985,0.248,0.054,[0.16,0.06,0.98]]); G.userData.noBatch=true; scene.add(G);   // v313: el monito nuevo (ver jiMonoGeo), con huesitos")
rep("JI2.animals.push({t:'mono', G, x:P.x+Math.cos(a)*2.4,","JI2.animals.push({t:'mono', G, sk:G.userData.sk, x:P.x+Math.cos(a)*2.4,")
rep("const G=JI2.animals.find(A=>A.t==='mono').G.clone(true); googlyEyes(G,0.092,0.985,0.248,0.054,{dir:[0.16,0.06,0.98]}); G.userData.noBatch=true; scene.add(G); const y=terrainH(x,z); JI2.animals.push({t:'mono', G, x, z, y, ph:tries*.37});",
    "const G=new THREE.Group(); jiSkin(G,'mono',jiMonoGeo(),DES_FVC,[0.092,0.985,0.248,0.054,[0.16,0.06,0.98]]); G.userData.noBatch=true; scene.add(G); const y=terrainH(x,z); JI2.animals.push({t:'mono', G, sk:G.userData.sk, x, z, y, ph:tries*.37});")
# 4) ranitas
rep("i++; const G=new THREE.Group(); { const m=new THREE.Mesh(jiRanaGeo(),DES_FVC); m.castShadow=true; G.add(m); } googlyEyes(G,0.111,0.372,0.146,0.039,{dir:[0.38,0.29,0.88]}); G.userData.noBatch=true; scene.add(G);",
    "i++; const G=new THREE.Group(); jiSkin(G,'rana',jiRanaGeo(),DES_FVC,[0.111,0.372,0.146,0.039,[0.38,0.29,0.88]]); G.userData.noBatch=true; scene.add(G);")
rep("JI2.animals.push({t:'rana', G, x, z,","JI2.animals.push({t:'rana', G, sk:G.userData.sk, x, z,")
# 5) pingüinos
rep("const mk=(x,z,i)=>{ const G=new THREE.Group(), s=.75+rlHash(i,61)*.35, m=new THREE.Mesh(bodyG,TEX_IA_ON?pgM:DES_FVC); pgL.push(m); G.add(m); const ey=googlyEyes(G,0.188,1.07,0.375,0.105,{dir:[0.2,-0.05,0.98]});",
    "const mk=(x,z,i)=>{ const G=new THREE.Group(), s=.75+rlHash(i,61)*.35, J=jiSkin(G,'ping',bodyG,TEX_IA_ON?pgM:DES_FVC,[0.188,1.07,0.375,0.105,[0.2,-0.05,0.98]]), m=J.m, ey=J.ey; pgL.push(m);")
rep("return {G, fl, ey, x, z, hx:x, hz:z,","return {G, fl, ey, sk:J.sk, x, z, hx:x, hz:z,")
# 6) cómo se mueven
rep("A.wl.forEach((w,i)=>w.rotation.z=(i?-1:1)*Math.sin(t*14+A.ph)*.6); }",
    "jiTucanAnim(A,t); }")
rep("    else if(A.t==='mono'){ const b=Math.abs(Math.sin(t*2.2+A.ph)); A.G.position.set(A.x,A.y+b*.35,A.z); A.G.rotation.y=Math.sin(t*.4+A.ph)*1.2; }",
    "    else if(A.t==='mono'){ A.G.position.set(A.x,A.y,A.z); A.G.rotation.y=Math.sin(t*.25+A.ph)*.5; if(A.sk) jiMonoAnim(A,t); }   // v313: ya no rebota completo: se mueve con sus huesitos (ver jiMonoAnim)")
rep("const k=A.hop>0?Math.sin((.45-A.hop)/.45*Math.PI):0; A.G.position.set(A.x,terrainH(A.x,A.z)+k*.5,A.z); A.G.rotation.y=A.h; } }",
    "const k=A.hop>0?Math.sin((.45-A.hop)/.45*Math.PI):0; A.G.position.set(A.x,terrainH(A.x,A.z)+k*.5,A.z); A.G.rotation.y=A.h; if(A.sk) jiRanaAnim(A,t,k); } }")
rep("    q.fl.forEach((f,i)=>{ f.rotation.z=(i?1:-1)*q.flap*(.5+.4*Math.sin(t*14)); }); } }",
    "    q.fl.forEach((f,i)=>{ f.rotation.set(walk?.25*Math.sin(q.ph)*(i?1:-1):0,0,(i?1:-1)*(q.flap*(.5+.4*Math.sin(t*14))+(walk?.12*Math.abs(Math.sin(q.ph)):0))); }); if(q.sk) wiPingAnim(q,t,walk,d); } }   // v313: las aletas se mecen al caminar")
a="const _wiV=new THREE.Vector3();"
rep(a,a+"""
// v313: cómo se mueven con sus huesitos los de la selva y la nieve. Al girar en x, + lleva la punta hacia atrás (patitas, colita) o hacia abajo (la cabeza)
function jiTucanAnim(A,t){ const g=Math.min(1,Math.max(0,(Math.sin(t*.4+A.ph)-.3)*3)), fp=t*14+A.ph, fl=Math.sin(fp)*.6*(1-g)+(.06+.04*Math.sin(t*1.7+A.ph))*g;   // a ratos planea
  A.wl.forEach((w,i)=>{ w.rotation.z=(i?-1:1)*fl; const m=w.children[0]; if(m&&m.userData.tip) m.userData.tip.rotation.z=-.5*Math.cos(fp)*(1-g); });   // la puntita va atrasada
  const B=A.sk&&A.sk.b; if(B){ B.cabeza.rotation.set(.06*Math.sin(t*1.3+A.ph),.3*Math.sin(t*.5+A.ph),0); if(B.cola) B.cola.rotation.set(.06*Math.sin(fp),.22,0); } }   // mira a los lados con su picote y la cola en la vuelta
function jiMonoAnim(A,t){ const B=A.sk.b, p=t+A.ph, act=Math.floor((t*.09+A.ph*.37)%4), e=Math.max(0,Math.sin((t*.09+A.ph*.37)%1*Math.PI));   // a ratos se rasca la pancita o aplaude (con giros chiquitos: el bracito va pegado al cuerpo y si sube mucho la piel se estira como ala)
  B.pierna_d.rotation.set(.35*Math.sin(p*2.2),0,0); B.pierna_i.rotation.set(-.35*Math.sin(p*2.2),0,0);   // las piernitas colgando se balancean
  const cl=act===2?e*Math.max(0,Math.sin(p*9)):0; B.brazo_d.rotation.set(act===1?(-.4+.08*Math.sin(p*9))*e:act===2?-.3*e:.1*Math.sin(p*1.1),0,act===1?-.12*e:-.14*cl); B.brazo_i.rotation.set(act===2?-.3*e:.1*Math.sin(p*1.1+1),0,.14*cl);
  const dx=player.pos.x-A.x, dz=player.pos.z-A.z; let look=.5*Math.sin(p*.4); if(dx*dx+dz*dz<64){ const a=Math.atan2(dx,dz)-A.G.rotation.y; look=Math.max(-1,Math.min(1,Math.atan2(Math.sin(a),Math.cos(a)))); }   // voltea a verte
  B.cabeza.rotation.set(act===1?.12*e:.05*Math.sin(p*.7),look,0);
  B.cola1.rotation.set(.15*Math.sin(p*1.2),.3*Math.sin(p*.7),0); B.cola2.rotation.set(.35*Math.sin(p*1.2-.8),.2*Math.sin(p*.7-.6),0); B.cuerpo.scale.set(1,1+.015*Math.sin(p*2.2),1); }   // la colita se enrosca y se mece
function jiRanaAnim(A,t,k){ const B=A.sk.b, p=t+A.ph;   // al saltar estira las patas de atrás y adelanta las de adelante; quieta infla la pancita y mira a los lados
  B.pata_tras_d.rotation.set(.7*k,0,0); B.pata_tras_i.rotation.set(.7*k,0,0); B.pata_del_d.rotation.set(-.6*k,0,0); B.pata_del_i.rotation.set(-.6*k,0,0);
  const br=(1-k)*Math.max(0,Math.sin(p*3)); B.cuerpo.scale.set(1+.04*br,1+.05*br,1+.03*br); B.cabeza.rotation.set(-.15*k,.3*Math.sin(p*.5)*(1-k),0); }
function wiPingAnim(q,t,walk,d){ const B=q.sk.b, s=walk?Math.sin(q.ph):0;   // pasitos de verdad, la colita y voltea a verte si te acercas
  B.pie_d.rotation.set(.45*s,0,0); B.pie_i.rotation.set(-.45*s,0,0); if(B.cola) B.cola.rotation.set(0,.25*s,0);
  let look=.35*Math.sin(t*.5+q.hx); if(d<4.5){ const a=Math.atan2(player.pos.x-q.x,player.pos.z-q.z)-q.h; look=Math.max(-.6,Math.min(.6,Math.atan2(Math.sin(a),Math.cos(a)))); }
  B.cabeza.rotation.set(.05*Math.sin(t*1.3+q.hz),look,0); }""")
open(p,'w').write(s); print('listo')
