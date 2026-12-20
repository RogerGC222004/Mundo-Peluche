# v314: ojitos. Todos con el mismo estilo de manualidades que los ositos de gomita (base blanca plana, bolita negra plana y domo de vidrio),
# siempre delante de la piel y del blanco (polygonOffset: así no se esconden de lejos en teléfonos con poca precisión de profundidad),
# la bolita rebota con cada pasito, los ojitos de googlyEyes se dibujan todos juntos de un jalón (y se ven de más lejos),
# y ojitos para las ballenas de la tienda y los delfines, ballenas y tortugas de la superficie.
# Uso: python3 meter_ojitos.py juego.html   (lo cambia en su lugar)
import sys
F=sys.argv[1]; s=open(F).read()
def rep(a,b,n=1):
  global s
  c=s.count(a); assert c==n,(c,a[:100]); s=s.replace(a,b)

rep("const GAME_VERSION='313';","const GAME_VERSION='314';")

# --- 2) siempre delante: materiales con polygonOffset (la bolita más que lo blanco) ---
rep("""const GOOGLY={list:[], W:new THREE.MeshStandardMaterial({color:0xf4f4f2, roughness:.45}), P:new THREE.MeshStandardMaterial({color:0x0c0c0c, roughness:.5}),
  D:new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false})};""",
"""const GOOGLY={list:[], W:new THREE.MeshStandardMaterial({color:0xf4f4f2, roughness:.45}), P:new THREE.MeshStandardMaterial({color:0x0c0c0c, roughness:.5}),
  D:new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false}), R:70};
// v314: los ojitos van siempre delante de la piel, y la bolita negra delante de lo blanco (sin esto, en teléfonos con poca precisión
// para la profundidad la piel o lo blanco se dibujaban encima y los ojitos o la bolita desaparecían a unos metros)
function eyeFront(m,k){ m.polygonOffset=true; m.polygonOffsetFactor=-k; m.polygonOffsetUnits=-2*k; return m; }
eyeFront(GOOGLY.W,1); eyeFront(GOOGLY.P,2); eyeFront(GOOGLY.D,2);""")
rep("const eyeWhites=new THREE.InstancedMesh(eyeSphG, new THREE.MeshStandardMaterial({color:0xf4f4f2, roughness:.45, metalness:0}), critters.length*2);",
    "const eyeWhites=new THREE.InstancedMesh(eyeSphG, eyeFront(new THREE.MeshStandardMaterial({color:0xf4f4f2, roughness:.45, metalness:0}),1), critters.length*2);   // (v314: siempre delante)")
rep("const eyePupils=new THREE.InstancedMesh(eyeSphG, new THREE.MeshStandardMaterial({color:0x0c0c0c, roughness:.5}), critters.length*2);",
    "const eyePupils=new THREE.InstancedMesh(eyeSphG, eyeFront(new THREE.MeshStandardMaterial({color:0x0c0c0c, roughness:.5}),2), critters.length*2);")
rep("const eyeDomes=new THREE.InstancedMesh(eyeSphG, new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false}), critters.length*2);",
    "const eyeDomes=new THREE.InstancedMesh(eyeSphG, eyeFront(new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false}),2), critters.length*2);")
# la bolita de los ositos, un poquito más afuera de lo blanco (antes asomaba solo 3 milímetros)
rep("_cl.compose(_cp.set(ex*sd+e.p.x*er*.36,eyY+e.p.y*er*.36,ez+er*.3),_cq.identity(),_cs.set(er*.6,er*.6,er*.08));",
    "_cl.compose(_cp.set(ex*sd+e.p.x*er*.36,eyY+e.p.y*er*.36,ez+er*.34),_cq.identity(),_cs.set(er*.6,er*.6,er*.08));")
# los del mar: mismos materiales con polygonOffset
rep("UWA.eyeW=mk(new THREE.MeshStandardMaterial({color:0xf4f4f2, roughness:.45, emissive:0x2a2a2a})); UWA.eyeP=mk(new THREE.MeshStandardMaterial({color:0x0c0c0c, roughness:.5}),{geo:new THREE.SphereGeometry(1,8,6)});",
    "UWA.eyeW=mk(eyeFront(new THREE.MeshStandardMaterial({color:0xf4f4f2, roughness:.45, emissive:0x2a2a2a}),1)); UWA.eyeP=mk(eyeFront(new THREE.MeshStandardMaterial({color:0x0c0c0c, roughness:.5}),2),{geo:new THREE.SphereGeometry(1,8,6)});")
rep("UWA.eyeD=ULTRA?null:mk(new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false}),{ro:3});",
    "UWA.eyeD=ULTRA?null:mk(eyeFront(new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false}),2),{ro:3});")

# --- 4) mismo estilo para todos: base blanca plana, bolita negra plana y domo ---
# googlyEyes (sus piezas de verdad quedan para cuando están en otra escena, como las fotos; en la isla se dibujan de un jalón)
rep("""    const w=new THREE.Mesh(sphereG,GOOGLY.W); w.scale.set(r,r,r*.42); g.add(w);
    const p=new THREE.Mesh(sphereLo,GOOGLY.P); p.scale.setScalar(r*.56); p.position.set(0,-r*.38,r*.3); g.add(p);
    if(!ULTRA){ const dm=new THREE.Mesh(sphereG,GOOGLY.D); dm.scale.set(r*1.04,r*1.04,r*.62); dm.renderOrder=3; g.add(dm); }
    g.traverse(q=>{ if(q.isMesh){ q.castShadow=false; q.userData.noCol=true; q.userData.googly=true; } });
    par.add(g); const e={g, p, r, root:o.root||null, pp:new THREE.Vector2(0,-.9), v:new THREE.Vector2(), last:new THREE.Vector3(), lv:new THREE.Vector3(), first:true};""",
"""    const w=new THREE.Mesh(sphereG,GOOGLY.W); w.scale.set(r,r,r*.3); g.add(w);   // v314: como los de los ositos de gomita: base plana,
    const p=new THREE.Mesh(sphereLo,GOOGLY.P); p.scale.set(r*.6,r*.6,r*.08); p.position.set(0,-r*.32,r*.34); g.add(p);   // bolita negra plana
    let dm=null; if(!ULTRA){ dm=new THREE.Mesh(sphereG,GOOGLY.D); dm.scale.set(r*.97,r*.97,r*.5); dm.position.z=r*.05; dm.renderOrder=3; g.add(dm); }   // y domo de vidrio
    g.traverse(q=>{ if(q.isMesh){ q.castShadow=false; q.userData.noCol=true; q.userData.googly=true; } });
    par.add(g); const e={g, p, w, d:dm, own:true, sd:GOOGLY.sd, r, root:o.root||null, pp:new THREE.Vector2(0,-.9), v:new THREE.Vector2(), last:new THREE.Vector3(), lv:new THREE.Vector3(), first:true};""")
rep("function googlyEyes(par,x,y,z,r,o={}){ const dir=o.dir||[0,0,1], out=[];",
    "function googlyEyes(par,x,y,z,r,o={}){ const dir=o.dir||[0,0,1], out=[]; GOOGLY.sd=Math.random()*6.28;   // (v314: los dos ojos de un animalito rebotan juntos)")
# física: la bolita rebota con cada pasito (según qué tan rápido camina) y se ve de más lejos
rep("e.off=0; e.g.getWorldPosition(_gw); if(_gw.distanceToSquared(cam)>40*40){ e.first=true; continue; }",
    "e.off=0; e.g.getWorldPosition(_gw); if(_gw.distanceToSquared(cam)>50*50){ e.first=true; continue; }")
rep("    e.v.x+=_ga.x*dt*3.2; e.v.y+=_ga.y*dt*3.2; e.v.multiplyScalar(Math.exp(-dt*2.2)); e.pp.addScaledVector(e.v,dt);\n    const L=e.pp.length();",
    "    e.v.x+=_ga.x*dt*3.2; e.v.y+=_ga.y*dt*3.2; googlyJig(e,Math.hypot(_gv.x,_gv.z),dt); e.v.multiplyScalar(Math.exp(-dt*2.2)); e.pp.addScaledVector(e.v,dt);\n    const L=e.pp.length();")
rep("    e.p.position.set(e.pp.x*e.r*.42, e.pp.y*e.r*.42, e.r*.3); } }",
    """    e.p.position.set(e.pp.x*e.r*.36, e.pp.y*e.r*.36, e.r*.34); } }
// v314: al caminar, cada pasito le da un saltito a la bolita negra (como a los ositos de gomita cuando brincan); hs = qué tan rápido va (m/s)
function googlyJig(e,hs,dt){ if(!(hs>.15)) return; const k=Math.min(hs,3), ph=(GOOGLY.clk||0)*9+(e.sd||0); e.v.y+=Math.sin(ph)*k*26*dt; e.v.x+=Math.cos(ph*.5)*k*9*dt; }
// v314: los ojitos de googlyEyes que están en la isla se dibujan todos juntos de un jalón (antes, cada ojo eran 3 dibujos y por eso se
// escondían a los 22 m). Se arma justo antes de dibujar (scene.onBeforeRender: ya con todo en su lugar). Los que están en otra escena
// (fotos de las mascotas y así) se dibujan con sus piezas de siempre.
const _gdA=new THREE.Matrix4(), _gdB=new THREE.Matrix4(), _gdV=new THREE.Vector3(), _gdS=new THREE.Vector3(), _gdQ=new THREE.Quaternion();
function googlyInst(n){ const I=GOOGLY.I; if(I && I.cap>=n) return I; const cap=Math.max(64,n*2), mk=(g,m,ro)=>{ const im=new THREE.InstancedMesh(g,m,cap); im.count=0; im.frustumCulled=false; im.castShadow=false; im.visible=false;
    im.userData.noCol=true; im.userData.noBatch=true; im.userData.noSlim=true; if(ro) im.renderOrder=ro; scene.add(im); return im; };
  if(I){ for(const k of ['w','p','d']) if(I[k]){ scene.remove(I[k]); I[k].dispose(); } }
  GOOGLY.I={cap, w:mk(sphereG,GOOGLY.W), p:mk(sphereLo,GOOGLY.P), d:ULTRA?null:mk(sphereG,GOOGLY.D,3)}; return GOOGLY.I; }
function googlyDraw(cam){ const L=GOOGLY.list; if(!L.length && !GOOGLY.I) return; const I=googlyInst(L.length*2), cp=cam.position, R2=GOOGLY.R*GOOGLY.R;
  const W=I.w.instanceMatrix.array, P=I.p.instanceMatrix.array, D=I.d?I.d.instanceMatrix.array:null; let n=0;
  for(const e of L){ if(!e.w) continue; let q=e.g, hid=false; while(q.parent){ if(!q.visible) hid=true; q=q.parent; }
    const main=q===scene; if(e.own!==!main){ e.own=!main; e.w.visible=e.p.visible=!main; if(e.d) e.d.visible=!main; }   // en otra escena: sus piezas de siempre
    if(!main || hid || !e.g.visible) continue; const M=e.g.matrixWorld, me=M.elements, dx=me[12]-cp.x, dy=me[13]-cp.y, dz=me[14]-cp.z; if(dx*dx+dy*dy+dz*dz>R2) continue;
    const r=e.r, o=n*16; _gdA.makeScale(r,r,r*.3); _gdB.multiplyMatrices(M,_gdA).toArray(W,o);
    _gdA.compose(_gdV.set(e.p.position.x,e.p.position.y,r*.34),_gdQ.identity(),_gdS.set(r*.6,r*.6,r*.08)); _gdB.multiplyMatrices(M,_gdA).toArray(P,o);
    if(D){ _gdA.compose(_gdV.set(0,0,r*.05),_gdQ,_gdS.set(r*.97,r*.97,r*.5)); _gdB.multiplyMatrices(M,_gdA).toArray(D,o); } n++; }
  for(const k of ['w','p','d']){ const im=I[k]; if(!im) continue; im.count=n; im.visible=n>0; if(n) im.instanceMatrix.needsUpdate=true; } }
scene.onBeforeRender=(r,sc,cam)=>{ try{ googlyDraw(cam); }catch(err){ if(!GOOGLY.err){ GOOGLY.err=1; console.warn('ojitos',err); } } };""")
rep("function googlyTick(dt){ if(!GOOGLY.list.length || dt<=0) return; dt=Math.min(dt,.05); const cam=camera.position;",
    "function googlyTick(dt){ if(!GOOGLY.list.length || dt<=0) return; dt=Math.min(dt,.05); const cam=camera.position; GOOGLY.clk=(GOOGLY.clk||0)+dt;")

# hongos de la meseta (ya se dibujan de un jalón): mismo estilo y saltito al caminar
rep("acc.set(-acc.x,-9.8-acc.y,-acc.z).applyQuaternion(_mfQ.clone().invert()); e.v.x+=acc.x*dd*3.2; e.v.y+=acc.y*dd*3.2; e.v.multiplyScalar(Math.exp(-dd*2.2));",
    "acc.set(-acc.x,-9.8-acc.y,-acc.z).applyQuaternion(_mfQ.clone().invert()); e.v.x+=acc.x*dd*3.2; e.v.y+=acc.y*dd*3.2; if(e.sd===undefined) e.sd=A.ph||Math.random()*6.28; googlyJig(e,Math.hypot(_mfA.x,_mfA.z),dd); e.v.multiplyScalar(Math.exp(-dd*2.2));")
rep("_mfo.position.copy(_mfV); _mfo.quaternion.copy(_mfQ); _mfo.scale.set(r,r,r*.42); _mfo.updateMatrix(); MF.I.ew.setMatrixAt(j,_mfo.matrix);",
    "_mfo.position.copy(_mfV); _mfo.quaternion.copy(_mfQ); _mfo.scale.set(r,r,r*.3); _mfo.updateMatrix(); MF.I.ew.setMatrixAt(j,_mfo.matrix);   // (v314: como los de los ositos)")
rep("_mfo.scale.set(r*1.04,r*1.04,r*.62); _mfo.updateMatrix(); MF.I.ed.setMatrixAt(j,_mfo.matrix);",
    "_mfo.position.copy(_mfV).add(_mfA.set(0,0,r*.05).applyQuaternion(_mfQ)); _mfo.scale.set(r*.97,r*.97,r*.5); _mfo.updateMatrix(); MF.I.ed.setMatrixAt(j,_mfo.matrix);")
rep("_mfA.set(e.pp.x*r*.42,e.pp.y*r*.42,r*.3).applyQuaternion(_mfQ); _mfo.position.copy(_mfV).add(_mfA); _mfo.scale.setScalar(r*.56); _mfo.updateMatrix(); MF.I.ep.setMatrixAt(j,_mfo.matrix);",
    "_mfA.set(e.pp.x*r*.36,e.pp.y*r*.36,r*.34).applyQuaternion(_mfQ); _mfo.position.copy(_mfV).add(_mfA); _mfo.scale.set(r*.6,r*.6,r*.08); _mfo.updateMatrix(); MF.I.ep.setMatrixAt(j,_mfo.matrix);")

# los del mar: mismo estilo
rep("out.push({pos:new THREE.Vector3(s*x,y,z), q, r, W:new THREE.Matrix4().compose(new THREE.Vector3(s*x,y,z),q,new THREE.Vector3(r,r,r*.42)), D:new THREE.Matrix4().compose(new THREE.Vector3(s*x,y,z),q,new THREE.Vector3(r*1.04,r*1.04,r*.62))}); }",
    "out.push({pos:new THREE.Vector3(s*x,y,z), q, r, W:new THREE.Matrix4().compose(new THREE.Vector3(s*x,y,z),q,new THREE.Vector3(r,r,r*.3)), D:new THREE.Matrix4().compose(new THREE.Vector3(0,0,r*.05).applyQuaternion(q).add(new THREE.Vector3(s*x,y,z)),q,new THREE.Vector3(r*.97,r*.97,r*.5))}); }   // (v314: como los de los ositos)")
rep("const px=Math.max(-.9,Math.min(.9,_uaDn.x*.9+wob)), py=Math.max(-.9,Math.min(.9,_uaDn.y*.9)); _uaV.set(px*E.r*.42,py*E.r*.42,E.r*.3).applyQuaternion(E.q).add(E.pos);",
    "const px=Math.max(-.9,Math.min(.9,_uaDn.x*.9+wob)), py=Math.max(-.9,Math.min(.9,_uaDn.y*.9)); _uaV.set(px*E.r*.36,py*E.r*.36,E.r*.34).applyQuaternion(E.q).add(E.pos);")
rep("_uaM2.compose(_uaV,_uaQ3.identity(),_uaS2.set(E.r*.56,E.r*.56,E.r*.56)); _uaM2.premultiply(EM); eP.setMatrixAt(ie,_uaM2);",
    "_uaM2.compose(_uaV,E.q,_uaS2.set(E.r*.6,E.r*.6,E.r*.08)); _uaM2.premultiply(EM); eP.setMatrixAt(ie,_uaM2);")

# --- 5) de más lejos: los que escondían sus ojitos a los 22-40 m ---
rep("if(U.eyes) U.eyes.visible=g.position.distanceToSquared(camera.position)<30*30; }","if(U.eyes) U.eyes.visible=g.position.distanceToSquared(camera.position)<50*50; }")
rep("A.ey.visible=A.g.position.distanceToSquared(camera.position)<(A.kind==='halcon'?40*40:22*22);","A.ey.visible=A.g.position.distanceToSquared(camera.position)<(A.kind==='halcon'?60*60:50*50);   // (v314: antes 22 m; ya se dibujan de un jalón)")
rep("A.ey.visible=awake && A.g.position.distanceToSquared(camera.position)<35*35;","A.ey.visible=awake && A.g.position.distanceToSquared(camera.position)<50*50;")
rep("A.ey.visible=dp<22; forAnim(A,1,0,A.up&&A.t>0?1:0); continue; }","A.ey.visible=dp<50; forAnim(A,1,0,A.up&&A.t>0?1:0); continue; }")
rep("A.ey.visible=A.g.position.distanceToSquared(camera.position)<(A.kind==='venado'?30*30:22*22);","A.ey.visible=A.g.position.distanceToSquared(camera.position)<50*50;")
rep("const ev=dc<35; if(q.ey && q.ey[0].g.visible!==ev)","const ev=dc<50; if(q.ey && q.ey[0].g.visible!==ev)")
rep("if(A.hide>.5 || dp>30){ MF.I.ew.setMatrixAt(j,_mfZ);","if(A.hide>.5 || dp>50){ MF.I.ew.setMatrixAt(j,_mfZ);")

# --- 3) ojitos para las ballenas de la tienda y los de la superficie ---
rep("WHL.L=[[4.6,0,26],[2.4,1.3,26]].map(([s,ph,R])=>{ const o=new THREE.Mesh(G.whale,m); o.scale.setScalar(s); o.userData.noBatch=true; o.visible=false; scene.add(o); return {o, s, ph, R, spT:0}; });",
    "WHL.L=[[4.6,0,26],[2.4,1.3,26]].map(([s,ph,R])=>{ const o=new THREE.Mesh(G.whale,m); o.scale.setScalar(s); o.userData.noBatch=true; o.visible=false; scene.add(o);\n"
    "    const E=UWA.eyeSpec&&UWA.eyeSpec.whale&&UWA.eyeSpec.whale[0]; if(E){ const d=new THREE.Vector3(0,0,1).applyQuaternion(E.q); googlyEyes(o,E.pos.x,E.pos.y,E.pos.z,E.r,{dir:[d.x,d.y,d.z], fit:false}); }   // v314: sus ojitos (antes no tenían)\n"
    "    return {o, s, ph, R, spT:0}; });")
rep("SEAL.I.sp.renderOrder=8;",
    "SEAL.I.sp.renderOrder=8;\n"
    "  { const n=(SEAL.dol.length+SEAL.wha.length+SEAL.tur.length)*2, mk2=(g,m,ro)=>{ const im=new THREE.InstancedMesh(g,m,Math.max(1,n)); im.count=0; im.visible=false; im.frustumCulled=false; im.castShadow=false; im.userData.noCol=true; im.userData.noBatch=true; if(ro) im.renderOrder=ro; scene.add(im); return im; };   // v314: los de la superficie también tienen ojitos\n"
    "    SEAL.E={w:mk2(sphereG,UWA.eyeW.material), p:mk2(sphereLo,UWA.eyeP.material), d:UWA.eyeD?mk2(sphereG,UWA.eyeD.material,3):null, n:0}; }",1)
rep("if(far){ if(SEAL.I) for(const k in SEAL.I) SEAL.I[k].count=0; return; } if(!SEAL.I && !sealInit()) return; SEAL.t+=dt; const t=SEAL.t, I=SEAL.I;",
    "if(far){ if(SEAL.I) for(const k in SEAL.I) SEAL.I[k].count=0; if(SEAL.E) for(const k of ['w','p','d']) if(SEAL.E[k]){ SEAL.E[k].count=0; SEAL.E[k].visible=false; } return; } if(!SEAL.I && !sealInit()) return; SEAL.t+=dt; const t=SEAL.t, I=SEAL.I; if(SEAL.E) SEAL.E.n=0;")
rep("  const put=(im,i,x,y,z,yaw,pitch,roll,s)=>{ _slE.set(pitch,yaw,roll); _slQ.setFromEuler(_slE); _slP.set(x,y,z); im.setMatrixAt(i,_slM.compose(_slP,_slQ,_slS.setScalar(s))); };",
    "  const put=(im,i,x,y,z,yaw,pitch,roll,s,k)=>{ _slE.set(pitch,yaw,roll); _slQ.setFromEuler(_slE); _slP.set(x,y,z); im.setMatrixAt(i,_slM.compose(_slP,_slQ,_slS.setScalar(s))); if(k) sealEyes(k,x,z); };")
rep("put(I.dol,n++,x,SEA_Y-.42+j*2.6,z,Math.atan2(-Math.sin(a)*dir,Math.cos(a)*dir),j>0?-ph*.9:Math.sin(t*2+D.jp)*.06,0,D.s); }",
    "put(I.dol,n++,x,SEA_Y-.42+j*2.6,z,Math.atan2(-Math.sin(a)*dir,Math.cos(a)*dir),j>0?-ph*.9:Math.sin(t*2+D.jp)*.06,0,D.s,'dolphin'); }")
rep("    put(I.wha,n++,x,SEA_Y-W.s*.22-3*(1-up),z,yaw,(cyc<.3?Math.cos(cyc/.3*Math.PI)*.08:0),0,W.s);",
    "    put(I.wha,n++,x,SEA_Y-W.s*.22-3*(1-up),z,yaw,(cyc<.3?Math.cos(cyc/.3*Math.PI)*.08:0),0,W.s,'whale');")
rep("put(I.tur,n++,x,SEA_Y-.22+Math.sin(t*1.3+T.ph)*.05,z,Math.atan2(-Math.sin(a)*dir,Math.cos(a)*dir),-.12,Math.sin(t*.9+T.ph)*.05,T.s); }",
    "put(I.tur,n++,x,SEA_Y-.22+Math.sin(t*1.3+T.ph)*.05,z,Math.atan2(-Math.sin(a)*dir,Math.cos(a)*dir),-.12,Math.sin(t*.9+T.ph)*.05,T.s,'turtle'); }")
rep("  I.tur.count=n;\n",
    "  I.tur.count=n;\n  if(SEAL.E) for(const k of ['w','p','d']){ const im=SEAL.E[k]; if(!im) continue; im.count=SEAL.E.n; im.visible=SEAL.E.n>0; if(SEAL.E.n) im.instanceMatrix.needsUpdate=true; }   // v314: sus ojitos\n")
rep("function sealTick(dt){",
    """// v314: los ojitos de los delfines, ballenas y tortugas de la superficie (con la figura recién puesta en _slM): como los del mar, la bolita cae hacia abajo
const _seA=new THREE.Matrix4(), _seV=new THREE.Vector3(), _seD=new THREE.Vector3(), _seQ=new THREE.Quaternion(), _seS=new THREE.Vector3();
function sealEyes(k,x,z){ const E2=SEAL.E, ES=UWA.eyeSpec&&UWA.eyeSpec[k]; if(!E2 || !ES) return; const HF=UW_EYEHEAD[k], M=HF?_seA.multiplyMatrices(_slM,HF(UW_T.value,x*.31+z*.17)):_slM;
  for(const E of ES){ const i=E2.n++, r=E.r; _seQ.copy(_slQ).multiply(E.q).invert(); _seD.set(0,-1,0).applyQuaternion(_seQ); const px=Math.max(-.9,Math.min(.9,_seD.x*.9)), py=Math.max(-.9,Math.min(.9,_seD.y*.9));
    _slT.multiplyMatrices(M,E.W); E2.w.setMatrixAt(i,_slT);
    _seV.set(px*r*.36,py*r*.36,r*.34).applyQuaternion(E.q).add(E.pos); _slT.compose(_seV,E.q,_seS.set(r*.6,r*.6,r*.08)).premultiply(M); E2.p.setMatrixAt(i,_slT);
    if(E2.d){ _slT.multiplyMatrices(M,E.D); E2.d.setMatrixAt(i,_slT); } } }
const _slT=new THREE.Matrix4();
function sealTick(dt){""")
open(F,'w').write(s); print('ok')
