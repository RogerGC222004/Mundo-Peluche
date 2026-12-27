# medir.py: abre el juego y ayuda a medir. Uso: exec(open('base.py').read())
import sys,json,asyncio,collections,os,time
JUEGO=os.environ.get('JUEGO','/home/claude/mundo-peluche.html')
_a=sys.argv; sys.argv=['x',JUEGO]; exec(open('/tmp/cv.py').read()); sys.argv=_a
LN=os.environ.get('LN')
if LN: REAL='Error.stackTraceLimit=14; window.__stk=()=>{ const L=new Error().stack.split("\\n"), o=[]; for(const l of L){ const m=/at (?:new )?([\\w$.<>]*) ?\\(?https:\\/\\/test\\.local\\/:(\\d+):/.exec(l); if(m) o.push((m[1]||"")+":"+m[2]); if(o.length>2) break; } return o.join("<"); };\n'+open('/home/claude/trabajo/an/three_ln.js').read()
OPS={'ultra':{'quality':'min','ultra':True,'draw':80},'min':{'quality':'min'},'low':{'quality':'low'},'mid':{'quality':'mid'},'high':{'quality':'high'},'max':{'quality':'max'}}
COMUN={'cons':'nunca','wxMsg':False,'autoRes':False,'fpsCap':'free'}
PRE=r"""window.requestAnimationFrame=()=>0; startGame(); settings.autoRes=false; settings.fpsCap='free'; { const dn=Date.now, b0=dn(), h0=new Date(2026,11,26,12,0,0).getTime(); Date.now=()=>h0+(dn()-b0); } freeEnvSky=()=>({p:.455,w:'clear'});
// contadores de WebGL
/*GLC0*/window.GLC={on:false}; { const gl=renderer.getContext(), z=()=>Object.assign(GLC,{draw:0,inst:0,prog:0,tex:0,uni:0,buf:0,bufB:0,texUp:0,texB:0,vao:0,fbo:0,vattr:0}); z(); GLC.z=z;
 const w=(n,f)=>{ const o=gl[n].bind(gl); gl[n]=function(...a){ if(GLC.on) f(a); return o(...a); }; };
 w('drawElements',()=>GLC.draw++); w('drawArrays',()=>GLC.draw++); w('drawElementsInstanced',()=>{GLC.draw++;GLC.inst++;}); w('drawArraysInstanced',()=>{GLC.draw++;GLC.inst++;});
 w('useProgram',()=>GLC.prog++); w('bindTexture',()=>GLC.tex++); w('bindVertexArray',()=>GLC.vao++); w('bindFramebuffer',()=>GLC.fbo++); for(const k in gl) if(/^uniform[1-4M]/.test(k)&&typeof gl[k]==='function') w(k,()=>GLC.uni++);
 window.GLQ=new Map(); w('bufferSubData',a=>{ GLC.buf++; const d=a[2]; const el=d?(d.BYTES_PER_ELEMENT||1):1; const b=a[4]!==undefined&&a[4]?a[4]*el:(d?d.byteLength:0); GLC.bufB+=b; const k=b; GLQ.set(k,(GLQ.get(k)||0)+1); }); w('bufferData',a=>{ GLC.buf++; const d=a[1]; const b=typeof d==='number'?d:(d?d.byteLength:0); GLC.bufB+=b; });
 for(const n of ['texImage2D','texSubImage2D','texStorage2D','compressedTexImage2D']) w(n,a=>{ GLC.texUp++; }); }
/*GLC1*/window.__F=n=>{ const R=renderer, o=[]; for(let i=0;i<n;i++){ capLast=0; const t=performance.now(); let d=0; const r0=R.render; R.render=function(){ const a=performance.now(); r0.apply(this,arguments); d+=performance.now()-a; }; frame(); R.render=r0; o.push([performance.now()-t-d,d,R.info.render.calls,R.info.render.triangles]); } return o; };
window.__med=a=>{ const b=[...a].sort((x,y)=>x-y); return +b[b.length>>1].toFixed(2); };
window.__gira=q=>{ if(SP.on&&SP.mode==='walk') SP.camFwd.applyAxisAngle(SP.up,Math.PI/2); else yaw=(window.__y0||0)+q*Math.PI/2; };
window.__aqui=n=>{ const A=__F(n||24); const D=[],U=[],C=[],T=[]; const G={}; GLC.z(); let nf=0; for(let q=0;q<4;q++){ __gira(q); __F(3); GLC.on=true; for(const b of __F(6)){ U.push(b[0]); D.push(b[1]); C.push(b[2]); T.push(b[3]); nf++; } GLC.on=false; } for(const k in GLC) if(typeof GLC[k]==='number') G[k]=Math.round(GLC[k]/nf); const I=renderer.info, s=a=>a.reduce((x,y)=>x+y,0)/a.length; return {peor:Math.round(Math.max(...A.map(a=>a[0]+a[1]))),log:__med(U),dib:__med(D),dc:Math.round(s(C)),dcM:Math.max(...C),tri:Math.round(s(T)/1000),triM:Math.round(Math.max(...T)/1000),...G,progs:I.programs.length,texs:I.memory.textures,geos:I.memory.geometries}; };
window.__lugar=(x,z,yh)=>{ if(SP.on) exitSpace(true); player.pos.set(x,groundAt(x,z,yh||99),z); player.vel.set(0,0,0); player.vy=0; player.swim=false; __y0=0; };
window.__cdj=(u,v)=>{ if(SP.on) exitSpace(true); player.pos.set(cdjX(u,v),CDJ.y,cdjZ(u,v)); player.vel.set(0,0,0); player.vy=0; __y0=CDJ.ry; };
window.__tipo=ty=>{ let m=null; for(let i=-6;i<7;i++) for(let j=-6;j<7;j++) for(let k=-6;k<7;k++){ const P=planetAt(i,j,k); if(P&&P.type===ty&&!P.ast&&P.R<30000&&P.R>3000&&(!m||P.R<m.R)) m=P; } return m; };
window.__pl=P=>{ if(SP.on) exitSpace(true); ATM.k=0; ATM.ph=''; enterSpace('walk',{P,d:new THREE.Vector3(.3,.5,.8).normalize()}); __F(8); for(let i=0;i<5;i++){ qtSync(camera.position,9000); __F(3); } for(let i=0;i<80&&ATM.ph;i++) __F(1); }; 1"""
async def abrir(p,q,w=330,h=150,dpr=1,ops=None):
  b,pg,ev=await abre(p,{**COMUN,**OPS[q],**(ops or {})},w=w,h=h,dpr=dpr); await pg.wait_for_timeout(2500); await ev(PRE if not os.environ.get('NOGLC') else PRE[:PRE.index('/*GLC0*/')]+'window.GLC={z(){}}; '+PRE[PRE.index('/*GLC1*/'):]); await ev("__F(40); 1"); return b,pg,ev
