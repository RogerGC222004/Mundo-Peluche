# Mete la versión de lejos de los animalitos que son muchos (v313): python3 meter_lejos_al_juego.py juego.html lejos.json
# Los del mar (todos los de UWA): a más de 26 m (por su tamaño; los chiquitos un poco antes) van en un segundo grupo de copias con la figura ligera.
# Tucanes, monitos, ranitas, pingüinos y los animalitos de la isla: a más de 26 m su cuerpo (y sus alitas) cambian a la figura ligera.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
FN="function aniLejosGeo(g,k){ const D=ANI_LJ[k]; if(!g||!D) return null; const nv=g.attributes.position.count; if(nv!==D.nn && !(D.nb && nv>=D.nb)) return null;\n  const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);\n  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), S=Uint16Array.from(new Uint16Array(u.buffer,n*6,n)), I=new Uint16Array(u.buffer,n*8,D.f*3);\n  const o=new THREE.BufferGeometry(), pos=new Float32Array(n*3); for(let i=0;i<n*3;i++) pos[i]=P[i]*q; o.setAttribute('position',new THREE.BufferAttribute(pos,3));\n  if(nv!==D.nn){ const G=g.attributes.position; for(let i=0;i<n;i++){ if(S[i]<D.nb) continue; let best=0, bd=1e9; for(let j=D.nb;j<nv;j++){ const dx=G.getX(j)-pos[i*3], dy=G.getY(j)-pos[i*3+1], dz=G.getZ(j)-pos[i*3+2], d=dx*dx+dy*dy+dz*dz; if(d<bd){ bd=d; best=j; } } S[i]=best; } }   // (los adornos chiquitos cambian de puntos con la calidad: se copia del más cercano)\n  for(const a in g.attributes){ if(a==='position') continue; const A=g.attributes[a], w=A.itemSize, out=new A.array.constructor(n*w); for(let i=0;i<n;i++) for(let j=0;j<w;j++) out[i*w+j]=A.array[S[i]*w+j]; o.setAttribute(a,new THREE.BufferAttribute(out,w,A.normalized)); }\n  o.setIndex(new THREE.BufferAttribute(Uint16Array.from(I),1)); o.computeBoundingSphere(); return o; }\n"
s=open(HTML).read()
if "const ANI_LJ=" in s:   # (ya estaba: solo se cambian las figuras de lejos)
  a=s.index("const ANI_LJ=")+len("const ANI_LJ="); b=s.index(", ANI_LJ_M=",a); s=s[:a]+json.dumps(D,separators=(',',':'))+s[b:]
  a=s.index("function aniLejosGeo(g,k)"); b=s.index("return o; }\n",a)+len("return o; }\n"); s=s[:a]+FN+s[b:]
  open(HTML,'w').write(s); print('listo: figuras de lejos cambiadas'); sys.exit()
def rp(o,n):
  global s; assert s.count(o)==1,(o[:80],s.count(o)); s=s.replace(o,n)
k=s.index("const UWA={sp:[], on:false};")
s=s[:k]+'''// v313: la versión de lejos de los animalitos que son muchos (herramientas/modelos/lejos.py): la misma figura con más o menos 5 veces menos
// triangulitos. Cada punto copia del punto de cerca que le toca (src) su color, su luz, lo que se mueve (aw) y lo demás. Si la figura de cerca
// cambió y ya no es la misma (otro número de puntos), no hay versión de lejos y se usa la de cerca
const ANI_LJ=%s, ANI_LJ_M=26;
function aniLejosGeo(g,k){ const D=ANI_LJ[k]; if(!g||!D) return null; const nv=g.attributes.position.count; if(nv!==D.nn && !(D.nb && nv>=D.nb)) return null;
  const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), S=Uint16Array.from(new Uint16Array(u.buffer,n*6,n)), I=new Uint16Array(u.buffer,n*8,D.f*3);
  const o=new THREE.BufferGeometry(), pos=new Float32Array(n*3); for(let i=0;i<n*3;i++) pos[i]=P[i]*q; o.setAttribute('position',new THREE.BufferAttribute(pos,3));
  if(nv!==D.nn){ const G=g.attributes.position; for(let i=0;i<n;i++){ if(S[i]<D.nb) continue; let best=0, bd=1e9; for(let j=D.nb;j<nv;j++){ const dx=G.getX(j)-pos[i*3], dy=G.getY(j)-pos[i*3+1], dz=G.getZ(j)-pos[i*3+2], d=dx*dx+dy*dy+dz*dz; if(d<bd){ bd=d; best=j; } } S[i]=best; } }   // (los adornos chiquitos cambian de puntos con la calidad: se copia del más cercano)
  for(const a in g.attributes){ if(a==='position') continue; const A=g.attributes[a], w=A.itemSize, out=new A.array.constructor(n*w); for(let i=0;i<n;i++) for(let j=0;j<w;j++) out[i*w+j]=A.array[S[i]*w+j]; o.setAttribute(a,new THREE.BufferAttribute(out,w,A.normalized)); }
  o.setIndex(new THREE.BufferAttribute(Uint16Array.from(I),1)); o.computeBoundingSphere(); return o; }
'''%json.dumps(D,separators=(',',':'))+s[k:]
# el mar: un segundo grupo de copias con la figura ligera
rp("    UWA.sp.push(sp); }","""    { const gf=aniLejosGeo(g,k); if(gf){ const mf=new THREE.InstancedMesh(gf,MAT[k],L[k].length); mf.frustumCulled=false; mf.userData.noCol=true; mf.castShadow=false; if(L[k][0].col) mf.setColorAt(0,new THREE.Color(1,1,1)); mf.count=0; mf.visible=false; scene.add(mf); sp.mf=mf; } }   // v313: los de lejos (ver aniLejosGeo)
    UWA.sp.push(sp); }""")
rp("uvBox(S.m.geometry,k==='e'?3:k==='t'?2:1);","uvBox(S.m.geometry,k==='e'?3:k==='t'?2:1); if(S.mf) uvBox(S.mf.geometry,k==='e'?3:k==='t'?2:1);")
rp("  for(const S of UWA.sp){ const m=S.m; let n=0;","  for(const S of UWA.sp){ const m=S.m; let n=0, nf=0;")
rp("        const s=e.s||1; _uaE.set(o.pitch,o.yaw,o.roll); _uaM.compose(o.p,_uaQ.setFromEuler(_uaE),_uaS.set(s,s,s)); m.setMatrixAt(n,_uaM); if(m.instanceColor) m.setColorAt(n,_uaC.set(e.col||'#ffffff').convertSRGBToLinear());",
   "        const s=e.s||1, far=S.mf && ex*ex+ey*ey+ez*ez>(ANI_LJ_M*Math.max(.7,s))**2, M=far?S.mf:m, j=far?nf:n;   // v313: de lejos, la figura ligera (los chiquitos un poco antes)\n        _uaE.set(o.pitch,o.yaw,o.roll); _uaM.compose(o.p,_uaQ.setFromEuler(_uaE),_uaS.set(s,s,s)); M.setMatrixAt(j,_uaM); if(M.instanceColor) M.setColorAt(j,_uaC.set(e.col||'#ffffff').convertSRGBToLinear());")
rp("S.lure.setMatrixAt(n,_uaM); }   // la lucecita, en la punta de su antena\n        n++; } }","S.lure.setMatrixAt(n+nf,_uaM); }   // la lucecita, en la punta de su antena\n        if(far) nf++; else n++; } }")
rp("    m.count=n; if(n){ m.instanceMatrix.needsUpdate=true; if(m.instanceColor) m.instanceColor.needsUpdate=true; } m.visible=n>0;\n    if(S.lure){ S.lure.count=n; S.lure.visible=n>0; if(n) S.lure.instanceMatrix.needsUpdate=true; } }",
   "    m.count=n; if(n){ m.instanceMatrix.needsUpdate=true; if(m.instanceColor) m.instanceColor.needsUpdate=true; } m.visible=n>0;\n    if(S.mf){ const f=S.mf; f.count=nf; if(nf){ f.instanceMatrix.needsUpdate=true; if(f.instanceColor) f.instanceColor.needsUpdate=true; } f.visible=nf>0; }\n    if(S.lure){ S.lure.count=n+nf; S.lure.visible=n+nf>0; if(n+nf) S.lure.instanceMatrix.needsUpdate=true; } }")
# los ojitos de los de lejos: bolitas más sencillas y sin el vidrio de enfrente; más allá de la neblina, sin ojitos
rp("UWA.eyeD=ULTRA?null:mk(new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false}),{ro:3}); }",
   "UWA.eyeD=ULTRA?null:mk(new THREE.MeshStandardMaterial({color:0xffffff, roughness:.04, metalness:.1, transparent:true, opacity:.22, depthWrite:false}),{ro:3});\n    UWA.eyeWf=mk(UWA.eyeW.material,{geo:new THREE.SphereGeometry(1,7,5)}); UWA.eyePf=mk(UWA.eyeP.material,{geo:new THREE.SphereGeometry(1,5,4)}); UWA.eyeWf.visible=UWA.eyePf.visible=false; }   // v313: los ojitos de los de lejos (más sencillos y sin el vidrio)")
rp("UWA.ne=0;\n  const nearSurf=","UWA.ne=0; UWA.nef=0; UWA.eyeFar2=((scene.fog&&scene.fog.far)||60)**2;\n  const nearSurf=")
rp("const ES=UWA.eyeSpec[S.k]; if(ES){ _uaQ.setFromEuler(_uaE); for(const E of ES){ _uaM2.multiplyMatrices(_uaM,E.W); UWA.eyeW.setMatrixAt(UWA.ne,_uaM2); if(UWA.eyeD){ _uaM2.multiplyMatrices(_uaM,E.D); UWA.eyeD.setMatrixAt(UWA.ne,_uaM2); }",
   "const ES=UWA.eyeSpec[S.k]; if(ES && !(far && ex*ex+ey*ey+ez*ez>UWA.eyeFar2)){ const eW=far?UWA.eyeWf:UWA.eyeW, eP=far?UWA.eyePf:UWA.eyeP, eD=far?null:UWA.eyeD; _uaQ.setFromEuler(_uaE); for(const E of ES){ const ie=far?UWA.nef:UWA.ne; _uaM2.multiplyMatrices(_uaM,E.W); eW.setMatrixAt(ie,_uaM2); if(eD){ _uaM2.multiplyMatrices(_uaM,E.D); eD.setMatrixAt(ie,_uaM2); }")
rp("_uaM2.premultiply(_uaM); UWA.eyeP.setMatrixAt(UWA.ne,_uaM2); UWA.ne++; } }","_uaM2.premultiply(_uaM); eP.setMatrixAt(ie,_uaM2); if(far) UWA.nef++; else UWA.ne++; } }")
rp("for(const im of [UWA.eyeW,UWA.eyeP,UWA.eyeD]){ if(!im) continue; im.count=UWA.ne; im.visible=UWA.ne>0; if(UWA.ne) im.instanceMatrix.needsUpdate=true; }",
   "for(const im of [UWA.eyeW,UWA.eyeP,UWA.eyeD]){ if(!im) continue; im.count=UWA.ne; im.visible=UWA.ne>0; if(UWA.ne) im.instanceMatrix.needsUpdate=true; }\n  for(const im of [UWA.eyeWf,UWA.eyePf]){ if(!im) continue; im.count=UWA.nef; im.visible=UWA.nef>0; if(UWA.nef) im.instanceMatrix.needsUpdate=true; }")
# la selva: tucanes (con sus alitas), monitos y ranitas
rp("let JI_TUCAN=null, JI_TUCAN_ALA=null;","""let JI_TUCAN=null, JI_TUCAN_ALA=null;
// v313: de lejos (a más de ANI_LJ_M) los animalitos de la selva usan la figura ligera (ver aniLejosGeo); las alitas del tucán también
const JI_LJ={};
function jiLejos(A,far){ const k=A.t==='tucan'?'tucan':A.t==='mono'?'mono':'rana', near=k==='tucan'?jiTucanGeo():k==='mono'?jiMonoGeo():jiRanaGeo(); if(!(k in JI_LJ)) JI_LJ[k]=aniLejosGeo(near,k);
  const g=far&&JI_LJ[k]?JI_LJ[k]:near, m=A.G.children[0]; if(m && m.isMesh && m.geometry!==g) m.geometry=g;
  if(A.wl){ const na=jiTucanAla(); if(!('tucanAla' in JI_LJ)) JI_LJ.tucanAla=aniLejosGeo(na,'tucanAla'); const ga=far&&JI_LJ.tucanAla?JI_LJ.tucanAla:na; A.wl.forEach(w=>{ const wm=w.children[0]; if(wm && wm.isMesh && wm.geometry!==ga) wm.geometry=ga; }); } }""")
rp("  for(const A of JI2.animals){ const P0=A.t==='tucan'?A.G.position:A, vis=Math.hypot(P0.x-camera.position.x,P0.z-camera.position.z)<(A.t==='tucan'?170:95); if(A.G.visible!==vis) A.G.visible=vis; if(!vis && A.t!=='tucan') continue;",
   "  for(const A of JI2.animals){ const P0=A.t==='tucan'?A.G.position:A, dd=Math.hypot(P0.x-camera.position.x,P0.z-camera.position.z), vis=dd<(A.t==='tucan'?170:95); if(A.G.visible!==vis) A.G.visible=vis; if(vis) jiLejos(A,dd>ANI_LJ_M); if(!vis && A.t!=='tucan') continue;")
# los pingüinos (con sus aletas)
rp("function wiPingAla(){","""// v313: de lejos (a más de ANI_LJ_M) los pingüinos usan la figura ligera (ver aniLejosGeo); sus aletas también
const WI_LJ={};
function wiLejos(q,far){ const L=[['ping',wiPingGeo(),q.G.children[0]], ...q.fl.map(f=>['pingAla',wiPingAla(),f.children[0]])];
  for(const [k,near,m] of L){ if(!(k in WI_LJ)) WI_LJ[k]=aniLejosGeo(near,k); const g=far&&WI_LJ[k]?WI_LJ[k]:near; if(m && m.isMesh && m.geometry!==g) m.geometry=g; } }
function wiPingAla(){""")
rp("if(q.G.visible!==vis) q.G.visible=vis; if(!vis) continue; const ev=dc<35;","if(q.G.visible!==vis) q.G.visible=vis; if(!vis) continue; wiLejos(q,dc>ANI_LJ_M); const ev=dc<35;")
# los animalitos de la isla (conejito, osito, cerdito, gatito, ovejita, patito y ositos de gomita): de lejos, su cuerpo con la figura ligera de su mismo color
rp("function updateCritters(dt){","""// v313: de lejos (a más de ANI_LJ_M, los chiquitos un poco antes) los animalitos de la isla usan la figura ligera (ver aniLejosGeo), hecha de la de cerca
// de sus mismos colores (una para cada figura de cerca)
const CRIT_LJ=new Map();
function critLejos(c,far){ if(c.ljFar===far) return; c.ljFar=far; for(const m of c.body.children){ if(!m.isMesh) continue; const gn=m.userData.gn||(m.userData.gn=m.geometry);
    let gf=CRIT_LJ.get(gn); if(gf===undefined){ gf=aniLejosGeo(gn,'cr_'+c.kind); CRIT_LJ.set(gn,gf); } const g=far&&gf?gf:gn; if(m.geometry!==g) m.geometry=g; } }
function updateCritters(dt){""")
rp("    if(!c.vis){ c.vis=true; if(c.snake) c.im.visible=true; else c.g.visible=true; }","    if(!c.vis){ c.vis=true; if(c.snake) c.im.visible=true; else c.g.visible=true; }\n    if(c.body) critLejos(c,Math.hypot(c.pos.x-cx,c.pos.z-cz)>ANI_LJ_M*Math.max(.7,c.s));   // v313: de lejos, la figura ligera")
open(HTML,'w').write(s); print('listo:',len(D),'figuras de lejos')
