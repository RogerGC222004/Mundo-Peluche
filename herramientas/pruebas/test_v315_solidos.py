# v315: lo sólido de los planetas y las lunas. Ningún adorno está hueco ni con caras volteadas; la forma para chocar es la del dibujo; caminando, corriendo o con turbo
# no traspasas nada; lo bajito se sube, encima te paras, bajo un arco pasas y bajo un techo bajo no; nada cuelga en el aire; cohete, vetas, placas y letreros también cuentan.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
PRE=r"""(()=>{ window.__run=(sec,d=.05)=>{ for(let k=0;k<Math.round(sec/d);k++) update(d,(window.__t=(window.__t||100)+d)); };
 window.__en=(P,d)=>{ if(SP.on) exitSpace(true); ATM.k=0; ATM.ph=''; enterSpace('walk',{P,d:d||new THREE.Vector3(.3,.5,.8).normalize()}); __run(.3); for(let i=0;i<6;i++){ qtSync(camera.position,9000); __run(.1); } return SURF.S; };
 window.__tipo=ty=>{ for(let i=-6;i<7;i++) for(let j=-6;j<7;j++) for(let k=-6;k<7;k++){ const P=planetAt(i,j,k); if(P && P.type===ty && P.R<30000) return P; } return null; };
 // todos los adornos cercanos (de los cuadros armados)
 window.__props=(S,max)=>{ const out=[]; for(const n of QT.live){ const A=n.solA; if(!A) continue; for(let i=0;i<A.length;i+=11){ const p=new THREE.Vector3(n.solP.x+A[i],n.solP.y+A[i+1],n.solP.z+A[i+2]); if(p.distanceTo(SP.pos)>120) continue; const L=[]; for(let j=0;j<A[i+10];j++) L.push(solPz(n.solQ,(A[i+9]+j)*SOL_S)); out.push(solObj(p,new THREE.Quaternion(A[i+3],A[i+4],A[i+5],A[i+6]),A[i+7],A[i+8],L)); } } return out.slice(0,max); };
 // caminar hacia el centro de un adorno desde un lado; regresa qué tan adentro llegó y a qué altura quedó
 window.__va=(S,o,ang,v,dt,sec)=>{ const D=o.R+3, st=new THREE.Vector3().copy(o.p).addScaledVector(o.e1,Math.cos(ang)*D).addScaledVector(o.e2,Math.sin(ang)*D), d=st.clone().sub(S.c).normalize(); if(liquidR(S,d)>surfSR(S,d)) return null;
   SP.pos.copy(S.c).addScaledVector(d,surfSR(S,d)); SP.hv=0; SP.vy=0; SP.vel.set(0,0,0); SOL.h=0; SOL.t=0; SP.up.copy(d); SOL.near.length=0; solBusca(S); for(const q of SOL.near) for(const h of SOL_HS){ const l=solLoc(q,SP.pos); if(solD(q,l[0],l[1]+h,l[2])<.5) return null; }
   let min=9, top=0, near=9, pas=0; for(let k=0;k<sec/dt;k++){ const f=o.p.clone().sub(SP.pos); const u=SP.pos.clone().sub(S.c).normalize(); f.addScaledVector(u,-f.dot(u)); if(!window.__recto) window.__dir=null; window.__dir=window.__dir||f.clone().normalize(); SP.camFwd.copy(window.__recto?window.__dir:f.normalize()); SP.lastYaw=yaw; stick.x=0; stick.y=-v; walkUpdate(dt,k*dt); spacePose(k*dt,dt); 
     for(const h of SOL_HS){ const l=solLoc(o,SP.pos); min=Math.min(min,solD(o,l[0],l[1]+h,l[2])); } top=Math.max(top,SOL.h); const l=solLoc(o,SP.pos); near=Math.min(near,Math.hypot(l[0],l[2])); }
   stick.y=0; const l=solLoc(o,SP.pos); return {min,top,near,h:SOL.h,fin:Math.hypot(l[0],l[2]),y:l[1],bad:!isFinite(SP.pos.x)}; }; return 1; })()"""
HAC=r"""(()=>{ // camina hacia un punto en línea recta
      window.__hacia=(S,ini,meta,sec,v=1)=>{ const d=ini.clone().sub(S.c).normalize(); SP.pos.copy(S.c).addScaledVector(d,surfSR(S,d)); SP.hv=0; SP.vy=0; SP.vel.set(0,0,0); SOL.h=0; SP.dive=null; let min=1e9; for(let k=0;k<sec/.05;k++){ const u=SP.pos.clone().sub(S.c).normalize(), f=meta.clone().sub(SP.pos); f.addScaledVector(u,-f.dot(u)).normalize(); SP.camFwd.copy(f); SP.lastYaw=yaw; stick.x=0; stick.y=-v; update(.05,(window.__t+=.05)); if(PCV.in||PCV.tr) break; const q=meta.clone().sub(SP.pos), u2=SP.up; q.addScaledVector(u2,-q.dot(u2)); min=Math.min(min,q.length()); } stick.y=0; return +min.toFixed(2); };
      window.__lado=(S,p,ang,dist)=>{ const u=p.clone().sub(S.c).normalize(), a=new THREE.Vector3(1,0,0).addScaledVector(u,-u.x).normalize(), b=new THREE.Vector3().crossVectors(u,a); return p.clone().addScaledVector(a,Math.cos(ang)*dist).addScaledVector(b,Math.sin(ang)*dist); }; return 1; })()"""
AUD=r"""(()=>{ const mal={}, vis=new Set(), tipos=[...PT_LIST,...PT_NEW,'neon']; let n=0, geos=0;
 const cerrada=g=>{ const P=g.attributes.position, I=g.index?g.index.array:null, N=I?I.length:P.count, id=[], M=new Map(); for(let i=0;i<P.count;i++){ const k=[P.getX(i),P.getY(i),P.getZ(i)].map(v=>Math.round(v*2000)).join(); if(!M.has(k)) M.set(k,M.size); id.push(M.get(k)); }
   const E=new Map(); for(let i=0;i<N;i+=3){ const t=[0,1,2].map(q=>id[I?I[i+q]:i+q]); if(t[0]===t[1]||t[1]===t[2]||t[0]===t[2]) continue; for(let q=0;q<3;q++){ const k=t[q]+'>'+t[(q+1)%3]; E.set(k,(E.get(k)||0)+1); } } let ab=0; for(const [k,c] of E){ const [a,b]=k.split('>'); if((E.get(b+'>'+a)||0)!==c) ab++; }
   let vol=0; for(let i=0;i<N;i+=3){ const a=I?I[i]:i,b=I?I[i+1]:i+1,c=I?I[i+2]:i+2; vol+=P.getX(a)*(P.getY(b)*P.getZ(c)-P.getZ(b)*P.getY(c))-P.getY(a)*(P.getX(b)*P.getZ(c)-P.getZ(b)*P.getX(c))+P.getZ(a)*(P.getX(b)*P.getY(c)-P.getY(b)*P.getX(c)); } return [ab,vol/6]; };
 for(const ty of tipos) for(let i=0;i<300;i++) for(const w of [false,true]){ const o=surfProp({type:ty,tint:'#c77dff',ast:i%9===0},rngOf(i*7919+31337),i,1,w); if(!o) continue; n++; for(const m of o.children){ const g=m.geometry; if(vis.has(g.uuid)){ if(mal[g.uuid]) mal[g.uuid].t.add(ty); continue; } vis.add(g.uuid); geos++; const [ab,v]=cerrada(g); if(ab||v<=0) mal[g.uuid]={g:g.type,ab,v,t:new Set([ty])}; } }
 return JSON.stringify({n,geos,mal:Object.values(mal).map(m=>[m.g,m.ab,+m.v.toFixed(3),[...m.t]])}); })()"""
FOR=r"""(()=>{ const r={}; const v=new THREE.Vector3(); for(const ty of [...PT_LIST,...PT_NEW,'neon']) for(let i=0;i<60;i++){ const o=surfProp({type:ty,tint:'#c77dff'},rngOf(i*7919+31337),i,1.3,false); if(!o) continue; for(const m of o.children){ const f=solForma(m.geometry,m.scale), P=m.geometry.attributes.position; let mx=0; for(let k=0;k<P.count;k++){ v.fromBufferAttribute(P,k).multiply(m.scale); mx=Math.max(mx,Math.abs(solDist(f[0],f[1],f[2],f[3],f[4],v.x-f[5],v.y-f[6],v.z-f[7]))); } const q=r[m.geometry.type+f[0]]||(r[m.geometry.type+f[0]]=[0,0]); q[0]++; q[1]=Math.max(q[1],+mx.toFixed(3)); } } return JSON.stringify(r); })()"""
PISTA=r"""(()=>{ let res0=0; const S=__en(MOON); __run(.5); { let bd=9; const u=SP.pos.clone().sub(S.c).normalize(), q=new THREE.Vector3(), bu=u.clone(), t=new THREE.Vector3(), H=new Map(); for(let i=0;i<3000 && bd>.12;i++){ q.set(Math.random()-.5,Math.random()-.5,Math.random()-.5).normalize(); t.set(1,0,0).addScaledVector(q,-q.x).normalize(); const h=[0,2,4,6,8,10].map(k=>surfSR(S,q.clone().addScaledVector(t,k/S.R).normalize())), m=Math.max(...h)-Math.min(...h); if(m<bd && liquidR(S,q)<h[0]-1){ bd=m; bu.copy(q); } } res0=bd; SP.pos.copy(S.c).addScaledVector(bu,surfSR(S,bu)); } const base=SP.pos.clone(), up=base.clone().sub(S.c).normalize(), t=new THREE.Vector3(1,0,0).addScaledVector(up,-up.x).normalize(), bb=solBusca, res={};
      const pon=(hijos,dist)=>{ const g=new THREE.Group(); for(const [geo,sx,sy,sz,x,y,z,rx=0,ry=0,rz=0] of hijos){ const m=new THREE.Mesh(geo); m.scale.set(sx,sy,sz); m.position.set(x,y,z); m.rotation.set(rx,ry,rz); g.add(m); } const A=[],Q=[]; const d=base.clone().addScaledVector(t,dist).sub(S.c).normalize(); g.position.copy(S.c).addScaledVector(d,surfSR(S,d)); const X=t.clone().addScaledVector(d,-t.dot(d)).normalize(); g.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X,d,new THREE.Vector3().crossVectors(X,d))); solPack(g,1,A,Q); const L=[]; for(let j=0;j<A[10];j++) L.push(solPz(Q,(A[9]+j)*12)); return solObj(g.position.clone(),g.quaternion.clone(),A[7],A[8],L); };
      const prueba=(nombre,o,salta,sec=2.5,v=1)=>{ QT.live.forEach(n=>{ n.solA=null; }); SOL.near=[o]; SOL.S=S; SP.pos.copy(base); SP.hv=0; SP.vy=0; SP.vel.set(0,0,0); SOL.h=0; SOL.sm=0; let mx=0, min=9, salt=0, prev=null, hmax=0; for(let k=0;k<sec/.05;k++){ SOL.near=[o]; SOL.t=9; SOL.p.copy(SP.pos); SP.camFwd.copy(t); SP.lastYaw=yaw; stick.x=0; stick.y=-v; touchHold.up=!!(salta && k>=salta[0] && k<salta[1]); walkUpdate(.05,k*.05); spacePose(k*.05,.05); const l=solLoc(o,SP.pos); for(const h of SOL_HS) min=Math.min(min,solD(o,l[0],l[1]+h,l[2])); mx=Math.max(mx,SOL.h); const y=plush.position.clone().sub(S.c).length()-surfSR(S,SP.pos.clone().sub(S.c).normalize()); hmax=Math.max(hmax,y); if(prev!==null) salt=Math.max(salt,Math.abs(y-prev)); prev=y; }
        touchHold.up=false; stick.y=0; const l=solLoc(o,SP.pos); res[nombre]={paso:+l[0].toFixed(2), min:+min.toFixed(2), encima:+mx.toFixed(2), brinco:+salt.toFixed(2), alto:+hmax.toFixed(2), hv:+SP.hv.toFixed(2)}; };
      prueba('muro alto', pon([[fBox,1,3,8,0,1.5,0]],4));
      prueba('escalón .4', pon([[fBox,3,.4,8,0,.2,0]],4));
      prueba('caja 1 m caminando', pon([[fBox,3,1,8,0,.5,0]],4));
      prueba('caja 1 m saltando', pon([[fBox,3,1,8,0,.5,0]],4),[4,6]);
      prueba('arco (pasa por en medio)', pon([[halfTorusG,3,3,3,0,0,0,0,Math.PI/2,0]],4));
      prueba('hongo alto (pasa abajo)', pon([[decoSphG,2,.5,2,0,3,0]],4));
      prueba('hongo bajo de cabeza', pon([[decoSphG,2,.5,2,0,1.6,0]],4));
      prueba('techo de 1.2 (no cabe)', pon([[fBox,6,.4,8,0,1.4,0]],5)); prueba('salta bajo techo', pon([[fBox,30,.4,8,2,2.2,0]],4),[2,40]);
      prueba('poste delgado turbo', pon([[fCyl,.08,3,.08,0,1.5,0]],4),null,2.5,1);
      prueba('escalera', pon([[fBox,1,.4,8,0,.2,0],[fBox,1,.8,8,1,.4,0],[fBox,1,1.2,8,2,.6,0],[fBox,4,1.6,8,4,.8,0]],3));
      prueba('bola', pon([[decoSphG,1.5,1.5,1.5,0,1.5,0]],4));
      prueba('cae desde arriba', pon([[fBox,6,3,8,0,1.5,0]],0),null,2.5,1);
      res.plano=res0; return JSON.stringify(res); })()"""
AND=r"""(()=>{ const P=%s; const S=__en(P), L=__props(S,45), R={n:L.length, pr:0, den:0, peor:9, baj:0, bajOk:0, nan:0}; for(const o of L) for(const [a,v,dt] of [[.3,1,.05],[2.4,1,.1],[4.4,.7,.033]]){ ESP.turboOn=dt===.1; const r=__va(S,o,a,v,dt,3); ESP.turboOn=false; if(!r) continue; R.pr++; if(r.bad) R.nan++; R.peor=Math.min(R.peor,+r.min.toFixed(2)); if(r.min<.1) R.den++; if(o.H<.46 && o.H>.15 && o.R>.4){ R.baj++; if(r.top>.08 || r.near<.4) R.bajOk++; } }
  // nada cuelga en el aire: la base de los grandes toca el suelo por todos lados
  let cuelga=0, gr=0; for(const o of L){ if(o.R<1 || o.H<1) continue; let B=0; for(const q of o.L){ const m=q.m, ey=q.k===2||q.k===0||q.k===1||q.k===3||q.k===4?Math.abs(m[1])*q.a+Math.abs(m[4])*q.b+Math.abs(m[7])*q.c:0; if(q.y-ey<.3) B=Math.max(B,Math.hypot(q.x,q.z)+q.a*.7); } if(B<.4) continue; gr++; for(let k=0;k<4;k++){ const w=o.p.clone().addScaledVector(o.e1,Math.cos(k*1.571)*B).addScaledVector(o.e2,Math.sin(k*1.571)*B), d=w.clone().sub(S.c), h=d.length()-surfSR(S,d.clone().normalize()); if(h>.5){ cuelga++; break; } } } R.gr=gr; R.cuelga=cuelga; return JSON.stringify(R); })()"""
COH=r"""(()=>{ const S=__en(MOON); const c=myRocket.g.position.clone(), r=[]; for(let k=0;k<8;k++) r.push(__hacia(S,__lado(S,c,k*Math.PI/4+.2,9),c,4)); return JSON.stringify({cohete_moon:r, subir:!!nearRocket(), near:SOL.near.length}); })()"""
VET=r"""(()=>{ const A=ASTS[0], S=__en(A); const v=VN.V.find(v=>v.on&&flatAt(S,v.d))||VN.V.find(v=>v.on); const r=[]; for(let k=0;k<6;k++){ r.push(__hacia(S,__lado(S,v.p,k*1.05,8),v.p,7)); r.push(vnNear()===v?'pica':'lejos'); } return JSON.stringify({veta:r}); })()"""
PLA=r"""(()=>{ const S=__en(NEON); __run(.5); const o={}; const F=lrFrame(S), pl=LR.site?LR.site.plate:null; if(!pl) return 'sin plaza'; const d=pl.clone().sub(S.c).normalize(); enterSpace; SP.pos.copy(pl); __run(.3); for(let i=0;i<4;i++){ qtSync(camera.position,6000); __run(.1);} o.placa=[]; for(let k=0;k<8;k++) o.placa.push(__hacia(S,__lado(S,pl,k*Math.PI/4,10),pl,5)); const w=SP.pos.distanceTo(pl); o.enPlaca=+w.toFixed(2); o.accion=JSON.stringify((spaceActions()||[]).map(a=>a&&a.label)); const L=solMallas(LR.site.g,LR.site.up,{planos:1}); o.solidos=L.length; o.letrero=[]; for(const q of L.filter(q=>q.L[0].k===1 && q.L[0].a<.2)) for(let k=0;k<3;k++) o.letrero.push(__hacia(S,__lado(S,q.p,k*2+.3,5),q.p,3));
         const pp=PP.site.plate; SP.pos.copy(pp); __run(.3); for(let i=0;i<4;i++){ qtSync(camera.position,6000); __run(.1);} o.placa2=[]; for(let k=0;k<8;k++) o.placa2.push(__hacia(S,__lado(S,pp,k*Math.PI/4,9),pp,5)); const Fp=ppFrame(S), cen=lrW(Fp,0,0,0,new THREE.Vector3()); o.caja=__hacia(S,pp,cen,25); return JSON.stringify(o); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    async def j(s): return json.loads(await ev(s))
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1"); await ev(PRE); await ev(HAC)
    a=await j(AUD); ok(a['n']>8000 and not a['mal'], 'ningún adorno está hueco ni tiene caras volteadas', a)
    a=await j(FOR); ok(max(v[1] for v in a.values())<.2 and len(a)>=8, 'la forma para chocar es la misma del dibujo', a)
    a=await j(PISTA); g=lambda k,c: a[k][c]
    ok(all(a[k]['paso']<0 and a[k]['min']>.35 for k in ('muro alto','caja 1 m caminando','hongo bajo de cabeza','techo de 1.2 (no cabe)','poste delgado turbo','bola')), 'lo alto y lo que no te deja pasar te detiene', a)
    ok(g('escalón .4','paso')>10 and .3<g('escalón .4','encima')<.5 and g('escalera','encima')>1.5, 'los escalones se suben caminando', a['escalera'])
    ok(g('caja 1 m saltando','encima')>.9 and g('caja 1 m saltando','paso')>10, 'saltando te paras encima de una caja', a['caja 1 m saltando'])
    ok(g('arco (pasa por en medio)','paso')>10 and g('hongo alto (pasa abajo)','paso')>10 and g('salta bajo techo','alto')<.7 and g('salta bajo techo','min')>.05, 'bajo un arco o un hongo alto pasas, y al saltar la cabeza no atraviesa el techo', a['salta bajo techo'])
    for ty,P in (('Luna de queso','MOON'),('Luna Neón','NEON'),('bosque',"__tipo('bosque')"),('juguetes',"__tipo('juguetes')"),('metal',"__tipo('metal')"),('tela',"__tipo('tela')"),('hielo',"__tipo('hielo')")):
      a=await j(AND%P); ok(a['pr']>25 and a['den']<=a['pr']*.03 and not a['nan'] and a['bajOk']>=a['baj']*.7 and a['cuelga']<=a['gr']*.05, ty+': no traspasas sus adornos y ninguno cuelga en el aire', a)
    a=await j(COH); ok(min(a['cohete_moon'])>2 and a['subir'], 'el cohete te detiene y te puedes subir', a)
    a=await j(VET); ok(all(x=='pica' for x in a['veta'][1::2]) and min(a['veta'][0::2])>.4, 'las vetas de los asteroides te detienen y se pueden picar', a)
    a=await j(PLA); ok(max(a['placa']+a['placa2'])<.3 and min(a['letrero'])>.35 and a['caja']>35, 'en la Luna Neón te subes a las placas por todos lados; los postes y la caja de vidrio te detienen', a)
    ok(not errs, 'sin errores', errs[:3]); print('RESUMEN', sum(RES), 'de', len(RES)); await b.close()
asyncio.run(m())
