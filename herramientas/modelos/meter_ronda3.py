# Mete al juego los huesitos y el movimiento de los animalitos del desierto (ronda 3): python3 meter_ronda3.py juego.html huesos_ronda3.json
import sys, json
p=sys.argv[1]; s=open(p).read(); H=open(sys.argv[2]).read()
def rep(a,b,n=1):
  global s
  assert s.count(a)==n, (s.count(a),a[:80]); s=s.replace(a,b)
# 1) los huesos (antes del camello: se arma al cargar)
a="function desCamelMesh(){"
rep(a,"""// v313: animaciones con huesitos (ronda 3): huesos y bolitas de los animalitos del desierto y del camello (herramientas/modelos/pesos_ronda3.py).
// Fénec, liebre y camello con las bolitas de su ajuste; lagartija (columna y patitas), serpiente (columna en cadena), escorpión (cola en cadena, pinzas y 8 patitas),
// tortuguita (patas, cabeza y colita) y halcón (cabeza y cola; sus alas aparte, con la puntita que se dobla). La piel se estira en las uniones (nada se despega)
const DES_HUESOS="""+H+""";
"""+a)
rep("sm.bind(new THREE.Skeleton(bones)); const h=D.bones.find(q=>q[0]==='cabeza');","sm.bind(new THREE.Skeleton(bones)); const h=D.bones.find(q=>q[0]==='cabeza')||D.bones[0];",2)   # (también en critHuesos)
rep("function aniSkin(key,g,mat){ const D=ANI_HUESOS[key];","function aniSkin(key,g,mat){ const D=DES_HUESOS[key]||ANI_HUESOS[key];")
# 2) camello: la piel con huesitos se pone la primera vez que se mueve (al cargar aún no están los pesos); los ojitos en la cabeza
a="function desCamelAnim(g,ph,amp){ const L=g.userData.legs; L.forEach((p,i)=>{ p.rotation.x=Math.sin(ph+(i===0||i===3?0:Math.PI))*amp; }); const U=g.userData;"
rep(a,"""function desCamelSkin(g){ const U=g.userData; if(U.sk!==undefined) return; const old=U.body, sk=aniSkin('camello',old.geometry,DES_FVC); U.sk=sk||null; if(!sk) return;
  sk.m.castShadow=true; sk.m.userData.noCol=true; sk.m.userData.noBatch=true; sk.m.position.copy(old.position); g.remove(old); g.add(sk.m); g.children.unshift(g.children.pop()); U.body=sk.m;
  if(U.eyes){ U.eyes.parent&&U.eyes.parent.remove(U.eyes); U.eyes=null; } }
// v313: el cuello se mece al caminar (adelante y atrás, como los camellos de verdad) y la colita; quieto mira a los lados y a ratos mastica
function desCamelNeck(g,ph,amp){ const U=g.userData, S=U.sk; if(!S) return; const B=S.b, t=performance.now()/1000+(U.tph||(U.tph=Math.random()*20)), w=Math.min(1,amp*3), q=1-w, chew=Math.max(0,Math.sin(t*.4)-.3)/.7;
  B.cuello.rotation.set(.13*Math.sin(ph*2)*w+.04*Math.sin(t*.5)*q,0,0); B.cabeza.rotation.set(-.09*Math.sin(ph*2)*w+.035*Math.sin(t*8)*chew*q,.45*Math.sin(t*.27)*Math.sin(t*.11)*q,0);
  if(B.cola) B.cola.rotation.set(.15*Math.sin(ph*2)*w,(.3*Math.sin(t*1.3)*q+.12*Math.sin(ph*2)*w),0); }
"""+a.replace("const U=g.userData;","const U=g.userData; desCamelSkin(g); desCamelNeck(g,ph,amp);"))
rep("if(!U.eyes && U.body){ U.eyes=new THREE.Group(); U.body.add(U.eyes); googlyEyes(U.eyes,CM_EYE[0],CM_EYE[1],CM_EYE[2],CM_EYE[3],{dir:[CM_EYE[4],CM_EYE[5],CM_EYE[6]], fit:U.body, key:'camel'}); }",
    "if(!U.eyes && U.body){ U.eyes=new THREE.Group(); if(U.sk){ U.sk.b.cabeza.add(U.eyes); U.eyes.position.copy(U.sk.hp).negate(); } else U.body.add(U.eyes); googlyEyes(U.eyes,CM_EYE[0],CM_EYE[1],CM_EYE[2],CM_EYE[3],{dir:[CM_EYE[4],CM_EYE[5],CM_EYE[6]], fit:U.sk?undefined:U.body, key:'camel'}); }   // (v313: en la cabeza, para que la sigan)")
# 3) animalitos del desierto: piel con huesitos, ojitos y lengüita en la cabeza, alas del halcón con la puntita que se dobla
a="function desAnimalSpawn(kind,x,z){ const g=new THREE.Group(), m=new THREE.Mesh(desAnimalGeo(kind),DES_FVC); m.castShadow=kind!=='halcon'; g.add(m); let wings=null;\n  const E=DESA_EYE[kind], ey=new THREE.Group(); ey.position.x=E[0]; m.add(ey);"
rep(a,"""// v313: el ala del halcón con 2 huesitos (raíz y punta): la puntita se dobla un poco atrasada al aletear
function desHawkWingSkin(){ const g=desAnimalWing(); if(!g.attributes.skinIndex){ const P=g.attributes.position, n=P.count, si=new Uint16Array(n*4), sw=new Float32Array(n*4);
    for(let i=0;i<n;i++){ const f=Math.min(1,Math.max(0,(P.getX(i)-.17)/.15)); si[i*4+1]=1; sw[i*4]=1-f; sw[i*4+1]=f; } g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(si,4)); g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(sw,4)); }
  const b0=new THREE.Bone(), b1=new THREE.Bone(); b1.position.set(.24,0,.08); b0.add(b1); const sm=new THREE.SkinnedMesh(g,DES_FVC); sm.add(b0); sm.updateMatrixWorld(true); sm.bind(new THREE.Skeleton([b0,b1])); sm.userData.tip=b1; return sm; }
function desAnimalSpawn(kind,x,z){ const g=new THREE.Group(), sk=aniSkin(kind,desAnimalGeo(kind),DES_FVC), m=sk?sk.m:new THREE.Mesh(desAnimalGeo(kind),DES_FVC); m.castShadow=kind!=='halcon'; g.add(m); let wings=null;   // v313: con huesitos (ver DES_HUESOS)
  const E=DESA_EYE[kind], ey=new THREE.Group(); if(sk){ (sk.b.cabeza||sk.root).add(ey); ey.position.copy(sk.hp).negate(); ey.position.x+=E[0]; }   // (el escorpión no tiene cabeza aparte: van en el cuerpo)\n   else { ey.position.x=E[0]; m.add(ey); }""")
rep("wings=[-1,1].map(s=>{ const w=new THREE.Mesh(desAnimalWing(),DES_FVC); w.scale.x=s; w.position.set(s*pv[0],pv[1],pv[2]); g.add(w); return w; }); }",
    "wings=[-1,1].map(s=>{ const w=new THREE.Group(), sm=desHawkWingSkin(); w.add(sm); w.userData.tip=sm.userData.tip; w.scale.x=s; w.position.set(s*pv[0],pv[1],pv[2]); g.add(w); return w; }); }")
rep("tg.position.set(L[0]*k,L[1]*k,L[2]*k); tg.visible=false; m.add(tg); }",
    "tg.position.set(L[0]*k,L[1]*k,L[2]*k); tg.visible=false; if(sk){ sk.b.cabeza.add(tg); tg.position.sub(sk.hp); } else m.add(tg); }")
rep("const A={kind, g, m, wings, ey, tg, tt:1+Math.random()*4,","const A={kind, g, m, sk, wings, ey, tg, sd:Math.random()*9, tt:1+Math.random()*4,")
# 4) cómo se mueve cada uno
rep("    if(A.kind==='serpiente') ry+=Math.sin(A.ph*4)*.35;\n","")
rep("    if(A.kind==='lagartija' && A.v>.1) ry+=Math.sin(A.ph*20)*.18;\n","")
rep("A.wings.forEach((w,i)=>{ w.rotation.z=(i?-1:1)*fl*.5; });",
    "A.wings.forEach((w,i)=>{ w.rotation.z=(i?-1:1)*fl*.5; if(w.userData.tip) w.userData.tip.rotation.z=-.45*Math.cos(A.ph*6)*(.5+.5*Math.max(0,Math.sin(A.ph*.7))); }); if(A.sk) desHawkAnim(A);")
rep("    A.g.position.set(A.x,y,A.z); A.g.rotation.set(rx,ry,rz); } }",
    "    if(A.sk) desAnim(A,Math.min(1,A.v/SPD));   // v313: sus huesitos (ver desAnim)\n    A.g.position.set(A.x,y,A.z); A.g.rotation.set(rx,ry,rz); } }")
a="let desSeen=false;"
rep(a,"""// v313: cómo se mueve cada animalito del desierto con sus huesitos (k: qué tanto camina, de 0 quieto a 1). Al girar en x, + lleva la punta hacia atrás (patitas) o hacia abajo
// (la cabeza); en y, las patitas que salen de lado (lagartija, escorpión) van adelante o atrás. Giros chiquitos: nada se dobla feo ni se mete en el cuerpo
function desAnim(A,k){ const S=A.sk, B=S.b, p=A.ph, kd=A.kind, q=1-k, R=(n,x,y,z)=>{ const b=B[n]; if(b) b.rotation.set(x,y,z); }, tw=Math.max(0,Math.sin(p*1.1+A.sd)*Math.sin(p*.27+A.sd*2)-.8)*5;
  const br=Math.sin(p*2.2); if(kd!=='serpiente') B.cuerpo.scale.set(1,1+.015*br,1+.008*br);   // respira
  if(kd==='fenec'){ const s=Math.sin(p*12)*k; R('pata_del_d',.5*s,0,0); R('pata_tras_i',.5*s,0,0); R('pata_del_i',-.5*s,0,0); R('pata_tras_d',-.5*s,0,0);   // corre en cruz
    const o=.4*Math.sin(p*.7+A.sd)*q; R('oreja_d',0,o,-.2*tw); R('oreja_i',0,-.4*Math.sin(p*.6+A.sd+1)*q,0); R('cabeza',.05*Math.sin(p*12)*k,.25*Math.sin(p*.4+A.sd)*q,0); R('cola',.1*k,.25*Math.sin(p*2+A.sd),0); }   // las orejotas giran como escuchando
  else if(kd==='liebre'){ const u=Math.sin(p*9), h=Math.abs(u)*k, up=Math.cos(p*9)*Math.sign(u)*k;   // saltos largos: atrás empujan, adelante se estiran, las orejas van hacia atrás
    R('pata_tras_d',.6*h+.18*up,0,0); R('pata_tras_i',.6*h+.18*up,0,0); R('pata_del_d',-.5*h,0,0); R('pata_del_i',-.5*h,0,0);
    R('oreja_d',.45*h,0,-.3*tw*q); R('oreja_i',.45*h,0,0); R('cabeza',-.05*h+.03*Math.sin(p*18)*q*(Math.sin(p*.9+A.sd)>.3?1:0),0,0); R('cola',-.25*up,0,0); }   // quieta mueve la naricita
  else if(kd==='lagartija'){ const s=Math.sin(p*14)*k, c=Math.cos(p*14)*k;   // patitas de lado en cruz y el cuerpo ondula; quieta, a ratos hace «lagartijas»
    R('pata_del_d',0,.5*s,.12*Math.max(0,c)); R('pata_tras_i',0,-.5*s,-.12*Math.max(0,c)); R('pata_del_i',0,.5*s,-.12*Math.max(0,-c)); R('pata_tras_d',0,-.5*s,.12*Math.max(0,-c));
    const pu=Math.max(0,Math.sin(p*.9+A.sd)-.55)/.45*Math.abs(Math.sin(p*7))*q; B.cuerpo.rotation.set(-.14*pu,0,0); if(pu>0){ B.pata_del_d.rotation.x=.14*pu; B.pata_del_i.rotation.x=.14*pu; }
    R('cabeza',.1*pu,-.14*Math.sin(p*14)*k+.15*Math.sin(p*.5+A.sd)*q,0); R('cola1',0,.22*Math.sin(p*14-1)*k+.1*Math.sin(p*1.3)*q,0); R('cola2',0,.22*Math.sin(p*14-2)*k+.1*Math.sin(p*1.3-1)*q,0); R('cola3',0,.22*Math.sin(p*14-3)*k+.1*Math.sin(p*1.3-2)*q,0); }
  else if(kd==='serpiente'){ const a=.2*(.5+.5*k);   // ondas en S de verdad (cada tramo un poco después del anterior); quieta, a ratos levanta la cabecita
    ['s1','s2','s3','s4','s5','s6'].forEach((n,i)=>R(n,0,a*Math.sin(p*4-i*1.1),0)); const lift=Math.max(0,Math.sin(p*.5+A.sd)-.5)/.5*q; R('cuerpo',0,.1*Math.sin(p*4+.9)*k,0); R('cabeza',-.3*lift,.12*Math.sin(p*4+1.8)*k+.2*Math.sin(p*.8)*lift,0); }
  else if(kd==='escorpion'){ for(let j=1;j<=4;j++){ const ph=p*12+j*1.3, s=.32*Math.sin(ph)*k, l=.18*Math.max(0,Math.cos(ph))*k; R('pata'+j+'_d',0,s,l); R('pata'+j+'_i',0,-s,-l); }   // 8 patitas en ola
    const o=.18*(.5+.5*Math.sin(p*1.6+A.sd)); R('pinza_d',0,-o,0); R('pinza_i',0,o,0);   // abre y cierra las pinzas
    const st=Math.max(0,Math.sin(p*.45+A.sd)-.85)/.15; for(let j=1;j<=4;j++) R('cola'+j,.07*Math.sin(p*2.2-j*.6)-(j===4?.35*st:0),0,0); }   // la colita sube y baja y a ratos pica
  else if(kd==='tortuga'){ const s=Math.sin(p*5)*k; R('pata_del_d',.3*s,0,0); R('pata_tras_i',.3*s,0,0); R('pata_del_i',-.3*s,0,0); R('pata_tras_d',-.3*s,0,0);   // patitas lentas en cruz
    const c=B.cabeza; if(c.userData.z0===undefined) c.userData.z0=c.position.z; const io=Math.max(0,Math.sin(p*.35+A.sd)-.4)/.6*q; c.position.z=c.userData.z0-.1*io; c.rotation.set(.05*Math.sin(p*5)*k,.4*Math.sin(p*.4+A.sd)*q*(1-io),0); R('cola',0,.2*Math.sin(p*2),0); } }   // saca y mete tantito la cabeza y mira a los lados
function desHawkAnim(A){ const B=A.sk.b, p=A.ph; B.cabeza.rotation.set(.35+.08*Math.sin(p*.9),.35*Math.sin(p*.45+A.sd),0); B.cola.rotation.set(.05*Math.sin(p*6),.22,0); B.cola.scale.set(1.15,1,1); }   // la cabeza mira hacia abajo, buscando; la cola se abre y gira en la vuelta
"""+a)
open(p,'w').write(s); print('listo')
