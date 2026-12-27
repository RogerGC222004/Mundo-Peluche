# PRUEBA fuera del juego: copia con ideas sueltas (cada una se prende con XQ.x)
s=open('/home/claude/mundo-peluche.html').read()
def R(a,b,n=1):
  global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
import re
# prendidas según la dirección (?pr=ABC) o window.__PR
R("const farRelief=(()=>{ const E=COAST3_MAX+260","window.XQ=new Set((window.__PR||'').split(','));\n"+r"""
function xqJunta(geo,N,eh,ec,maxS){ if(!XQ.has('lejos')) return; const W=N+1, P=geo.attributes.position, C=geo.attributes.color.array, Y=new Float32Array(P.count); for(let i=0;i<P.count;i++) Y[i]=P.getY(i); const st=Math.abs(P.getX(1)-P.getX(0)), us=new Uint8Array(N*N), sz=new Uint8Array(W*W), idx=[], B=[];
  const plano=(i,j,s)=>{ const a=j*W+i,b=a+s,c=a+s*W,d=c+s, e=st*s*eh; for(let y=0;y<=s;y++) for(let x=0;x<=s;x++){ if(x<s&&y<s&&us[(j+y)*N+i+x]) return false; const k=a+y*W+x, u=x/s, v=y/s, L=(A,m,o)=>(A[a*m+o]*(1-u)+A[b*m+o]*u)*(1-v)+(A[c*m+o]*(1-u)+A[d*m+o]*u)*v; if(Math.abs(Y[k]-L(Y,1,0))>e) return false; for(let z=0;z<3;z++) if(Math.abs(C[k*3+z]-L(C,3,z))>ec) return false; } return true; };
  for(const s of [8,4,2,1].filter(q=>q<=maxS)) for(let j=0;j+s<=N;j+=s) for(let i=0;i+s<=N;i+=s) if(s===1?!us[j*N+i]:plano(i,j,s)){ B.push([i,j,s]); for(let y=0;y<s;y++) for(let x=0;x<s;x++) us[(j+y)*N+i+x]=1; }
  for(const [i,j,s] of B) for(const [x,y] of [[i,j],[i+s,j],[i,j+s],[i+s,j+s]]) sz[y*W+x]=1;   // puntos que alguien usa
  for(const [i,j,s] of B){ const a=j*W+i, ring=[]; for(let y=0;y<s;y++) if(sz[a+y*W]) ring.push(a+y*W); for(let x=0;x<s;x++) if(sz[a+s*W+x]) ring.push(a+s*W+x); for(let y=s;y>0;y--) if(sz[a+y*W+s]) ring.push(a+y*W+s); for(let x=s;x>0;x--) if(sz[a+x]) ring.push(a+x);
    if(ring.length===4){ idx.push(ring[0],ring[1],ring[3],ring[1],ring[2],ring[3]); continue; } if(s>1){ const c=a+(s>>1)*W+(s>>1); for(let k=0;k<ring.length;k++) idx.push(c,ring[k],ring[(k+1)%ring.length]); } }
  geo.setIndex(idx); }
"""+"const farRelief=(()=>{ const E=COAST3_MAX+260")
R("geo.setAttribute('color',new THREE.BufferAttribute(col,3)); geo.computeVertexNormals();\n  const m=new THREE.MeshLambertMaterial({vertexColors:true}); m.defines={TERRAIN_FOG:''};","geo.setAttribute('color',new THREE.BufferAttribute(col,3)); geo.computeVertexNormals(); xqJunta(geo,N,.012,.03,4);\n  const m=new THREE.MeshLambertMaterial({vertexColors:true}); m.defines={TERRAIN_FOG:''};")
n=s.count("geo.computeVertexNormals();\n  const mesh=new THREE.Mesh(geo,farRelief.material);"); print('islas lejos',n)
s=s.replace("geo.computeVertexNormals();\n  const mesh=new THREE.Mesh(geo,farRelief.material);","geo.computeVertexNormals(); xqJunta(geo,Math.round(Math.sqrt(geo.attributes.position.count))-1,.012,.03,4);\n  const mesh=new THREE.Mesh(geo,farRelief.material);")
# el mar: solo hasta donde se ve y hacia donde miras; fuera de su alcance, nada
R("  m.position.y=SEA_Y; m.renderOrder=2; scene.add(m);\n  return m;","  m.position.y=SEA_Y; m.renderOrder=2; scene.add(m); m.userData.ani=[ULTRA?44:MIN_Q?60:110,ULTRA?48:MIN_Q?64:128];\n  return m;")
R("function updateSea(dt,px,pz){",r"""function xqMar(){ if(!XQ.has('mar')) return; const m=seaSurface, U=m.userData, [NR,NS]=U.ani, cam=camera, far=cam.far, tv=Math.tan(cam.fov*Math.PI/360), th=tv*cam.aspect, lim=far*Math.sqrt(1+tv*tv+th*th)+20;
  const nr=Math.min(NR,Math.ceil(NR*Math.pow(lim/1500,1/2.4))+1), hf=Math.atan(th*Math.sqrt(1+tv*tv))+.35, K=16, kq=nr+'|'+hf.toFixed(1);
  if(U.kq!==kq){ U.kq=kq; const idx=[], ri=Math.min(nr,Math.ceil(NR*Math.pow(45/1500,1/2.4))), tri=(i,j)=>{ const a=1+(i-1)*NS+j, b=1+(i-1)*NS+(j+1)%NS, c=a+NS, d=b+NS; idx.push(a,b,c,b,d,c); }; const cen=()=>{ for(let j=0;j<NS;j++) idx.push(0,1+(j+1)%NS,1+j); }; const nw=Math.min(NS,Math.ceil(hf*2/(Math.PI*2)*NS)+2+Math.ceil(NS/K)); U.L=[];
    for(let k=0;k<K;k++){ const o=idx.length, j0=Math.round((k+.5)*NS/K-nw/2); cen(); for(let i=1;i<ri;i++) for(let j=0;j<NS;j++) tri(i,j); for(let i=ri;i<nr;i++) for(let q=0;q<nw;q++) tri(i,((j0+q)%NS+NS)%NS); U.L.push([o,idx.length-o]); }
    { const o=idx.length; cen(); for(let i=1;i<nr;i++) for(let j=0;j<NS;j++) tri(i,j); U.T=[o,idx.length-o]; } m.geometry.setIndex(idx); }
  const e=cam.matrixWorld.elements, fx=-e[8], fy=-e[9], fz=-e[10], h=Math.hypot(fx,fz); let g=U.T; if(h>.72){ let a=Math.atan2(fz,fx); if(a<0) a+=Math.PI*2; g=U.L[Math.floor(a/(Math.PI*2)*K)%K]; } m.geometry.setDrawRange(g[0],g[1]);
  // ¿hay agua al nivel del mar en lo que alcanzas a ver?
  if(!U.M){ const D=m.material.uniforms.uDepth.value.image, n=D.width, b=64, q=n/b, M=U.M=new Uint8Array(b*b); for(let y=0;y<n;y++) for(let x=0;x<n;x++) if(D.data[(y*n+x)*(D.data.length/(n*n))]>2/12*255*.2) M[((y/q)|0)*b+((x/q)|0)]=1; U.E=3950; }
  if(!XQ.has('marq')) return; }
function updateSea(dt,px,pz){""")
# pajaritos y ojitos sencillos de lejos
R("  birdBody.count=birdWing.count=birdWingL.count=bi;",r"""  if(XQ.has('aves')&&bi){ if(!PJ.lo){ const L=g=>{ const o=xqMenos(g); return o; }; PJ.lo=[L(PJ.body),L(PJ.wr),L(PJ.wl)]; PJ.hi=[birdBody.geometry,birdWing.geometry,birdWingL.geometry]; } birdBody.getMatrixAt(0,_bmx); const d=Math.hypot(_bmx.elements[12]-cam.x,_bmx.elements[13]-cam.y,_bmx.elements[14]-cam.z), G=d>26?PJ.lo:PJ.hi; [birdBody,birdWing,birdWingL].forEach((m,i)=>{ if(m.geometry!==G[i]) m.geometry=G[i]; }); }
  birdBody.count=birdWing.count=birdWingL.count=bi;""")
R("function updateSky(dt){",r"""// menos caras por cuadrícula (junta los puntos cercanos): para ver qué pasa con una figura sencilla de lejos
function xqMenos(g,K=11){ const P=g.attributes.position, n=P.count, ix=g.index?g.index.array:[...Array(n).keys()]; g.computeBoundingBox(); const b=g.boundingBox, s=Math.max(b.max.x-b.min.x,b.max.y-b.min.y,b.max.z-b.min.z)/K, M=new Map(), rep=new Int32Array(n); for(let i=0;i<n;i++){ const k=Math.round((P.getX(i)-b.min.x)/s)+'|'+Math.round((P.getY(i)-b.min.y)/s)+'|'+Math.round((P.getZ(i)-b.min.z)/s); if(!M.has(k)) M.set(k,i); rep[i]=M.get(k); } const o=[]; for(let i=0;i<ix.length;i+=3){ const a=rep[ix[i]],c=rep[ix[i+1]],d=rep[ix[i+2]]; if(a!==c&&c!==d&&a!==d) o.push(a,c,d); } const q=new THREE.BufferGeometry(); for(const k in g.attributes) q.setAttribute(k,g.attributes[k]); q.setIndex(o); q.boundingSphere=g.boundingSphere; return q; }
function updateSky(dt){""")
R("    eyePush(c);\n  }\n  eyeWhites.count=","    eyePush(c);\n  }\n  if(XQ.has('ojos')) xqOjos();\n  eyeWhites.count=")
R("function eyePush(c){",r"""const XQO={};
function xqOjos(){ if(!XQO.w){ const mk=(g,m)=>{ const q=new THREE.InstancedMesh(g,m,critters.length*2); q.frustumCulled=false; q.userData.noSlim=q.userData.noBatch=true; scene.add(q); return q; }; XQO.w=mk(new THREE.SphereGeometry(1,8,5),eyeWhites.material); XQO.p=mk(new THREE.SphereGeometry(1,7,3),eyePupils.material); }
  const W=eyeWhites.instanceMatrix.array, P=eyePupils.instanceMatrix.array, D=eyeDomes.instanceMatrix.array, W2=XQO.w.instanceMatrix.array, P2=XQO.p.instanceMatrix.array, c=camera.position; let n=0,f=0; for(let i=0;i<EYE_N;i++){ const o=i*16, x=W[o+12], y=W[o+13], z=W[o+14], d=(x-c.x)**2+(y-c.y)**2+(z-c.z)**2; _cfs.center.set(x,y,z); _cfs.radius=.3; if(d>400&&!_cfr.intersectsSphere(_cfs)) continue; if(d>14*14){ W2.set(W.subarray(o,o+16),f*16); P2.set(P.subarray(o,o+16),f*16); f++; } else { if(n!==i){ W.copyWithin(n*16,o,o+16); P.copyWithin(n*16,o,o+16); D.copyWithin(n*16,o,o+16); } n++; } } EYE_N=n; XQO.w.count=XQO.p.count=f; XQO.w.visible=XQO.p.visible=f>0; if(f) XQO.w.instanceMatrix.needsUpdate=XQO.p.instanceMatrix.needsUpdate=true; }
function eyePush(c){""")
# sombra de tu peluche con la figura sencilla
R("    try{ return R.call(this,lights,sc,cam); } finally{ for(let i=0;i<k;i++)","    let pb=null; if(XQ.has('sombra')){ const u=plush.userData; if(u.body&&u.body.geometry===FJ_GEO.body){ pb=u.body; pb.geometry=fjBodyGeoLo(); } }\n    try{ return R.call(this,lights,sc,cam); } finally{ if(pb) pb.geometry=FJ_GEO.body; for(let i=0;i<k;i++)")
# islas lejanas: solo si están hacia donde miras
R("  renderer.info.reset();\n  try{ stadSoloTick();","  try{ xqMar(); xqIslas(); }catch(e){ if(!window.__prE){ window.__prE=String(e&&e.stack||e); console.warn('prueba Error',e); } }\n  renderer.info.reset();\n  try{ stadSoloTick();")
R("function frame(){\n",r"""function xqIslas(){ if(!XQ.has('islas')||SP.on) return; const e=camera.matrixWorld.elements, fx=-e[8], fz=-e[10], h=Math.hypot(fx,fz), tv=Math.tan(camera.fov*Math.PI/360), hf=Math.atan(tv*camera.aspect*Math.sqrt(1+tv*tv))+.1; for(const I of [WI,JI,DI]) if(I.far){ const dx=I.x-camera.position.x, dz=I.z-camera.position.z, d=Math.hypot(dx,dz), a=d<1100?9:Math.asin(Math.min(1,1100/d)); I.far.visible=!FAR_OFF && farRelief.visible && (h<.72 || a>3 || Math.acos(Math.max(-1,Math.min(1,(dx*fx+dz*fz)/(d*h))))<hf+a); } }
function frame(){
""")
# luces de mentiritas: parar en cuanto no hay más (de día, ninguna)
R("if(Lw.w<=0.0) continue;","if(Lw.w<=0.0) '+(XQL?'break':'continue')+';")
R("const WL={V:Array.from(","const XQL=(window.__PR||'').split(',').includes('luces');\nconst WL={V:Array.from(")
# sin los faros «de verdad» (una luz extra que calculan todos los materiales aunque sea de día y no haya coche)
R("const headSpots=(settings.quality==='min'?[]:","const XQF=(window.__PR||'').split(',').includes('faros');\nconst headSpots=(XQF||settings.quality==='min'?[]:")
# sombras: un cuadro sí y uno no
R("  if(GXF.q || GXF.v) gxMarco();\n","  if(GXF.q || GXF.v) gxMarco();\n",1)
# pruebas de los shaders (qué cuesta cada cosa)
R("const WXU={V:[",r'''/*XQ_SH*/{ const F=new Set((window.__PR||'').split(',')), C=THREE.ShaderChunk;
  if(F.has('som4')){ const k='shadowmap_pars_fragment', a=C[k], i=a.indexOf('shadow = ('), j=a.indexOf(');',i); const i0=a.indexOf('float dx3 = dx1 / 2.0;'), i1=a.indexOf('float dy3 = dy1 / 2.0;'); const pre=a.lastIndexOf('shadow = (',a.length); const p=a.indexOf('SHADOWMAP_TYPE_PCF )'), q=a.indexOf('shadow = (',p), r=a.indexOf('* ( 1.0 / 17.0 );',q)+'* ( 1.0 / 17.0 );'.length;
    if(p<0||q<0||r<20) console.warn('prueba Error som4'); else C[k]=a.slice(0,q)+'float e4=texture2DCompare(shadowMap,shadowCoord.xy+vec2(dx0,dy0),shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy+vec2(dx1,dy0),shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy+vec2(dx0,dy1),shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy+vec2(dx1,dy1),shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy,shadowCoord.z); if(e4<0.5||e4>4.5) shadow=e4*0.2; else { '+a.slice(q,r)+' }'+a.slice(r); }
  if(F.has('som1')){ const k='shadowmap_pars_fragment', a=C[k], p=a.indexOf('SHADOWMAP_TYPE_PCF )'), q=a.indexOf('shadow = (',p), r=a.indexOf('* ( 1.0 / 17.0 );',q)+17; C[k]=a.slice(0,q)+'shadow=texture2DCompare(shadowMap,shadowCoord.xy,shadowCoord.z);'+a.slice(r); }
  if(F.has('aniso1')){ const P=THREE.Texture.prototype; Object.defineProperty(P,'anisotropy',{get(){ return 1; },set(v){},configurable:true}); }
  if(F.has('sinfog')) C.fog_fragment=''; }
const WXU={V:[''')
if __import__('os').environ.get('X_NOWX'): pass
R("(function wxPatch(){ if(ULTRA) return;","(function wxPatch(){ if(ULTRA||(window.__PR||'').includes('nowx')) return;")
R("(function wlPatch(){ const dec=","(function wlPatch(){ if((window.__PR||'').includes('nowl')) return; const dec=")
open('/home/claude/trabajo/an/proto.html','w').write(s); print('listo')
