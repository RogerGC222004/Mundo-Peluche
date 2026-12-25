# v317: sin tirones. El mapa no se vuelve a pintar completo a medio pellizco (y al soltar queda igual de nítido), los planetas de donde termina un salto
# ya están armados al llegar (por partes, durante el salto), y el espacio y el hangar ya están listos antes de cruzar el túnel de la estación.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
AYUDA=r"""(()=>{ window.__R=[]; window.__q=(p,sc)=>renderer.info.programs.filter(q=>!p.has(q)).map(P=>{ let r='?'; sc.traverse(o=>{ if(o.material && !Array.isArray(o.material) && renderer.properties.get(o.material).currentProgram===P){ let q=o; while(q.parent&&q.parent!==sc) q=q.parent; r=[o.type,o.material.type,o.geometry&&o.geometry.type,q===plush?'peluche':q===STN.room?'cuarto':q===STN.hang?'hangar':q===STN.skyG?'cielo':q===(STN.hr&&STN.hr.g)?'cohete':Object.keys(q.userData).join(),o.renderOrder].join('/'); } }); return r; }); window.requestAnimationFrame=f=>{ if(f!==frame) __R.push(f); return 1; };
  window.__cu=(n,fn)=>{ for(let i=0;i<n;i++){ const t=clock.elapsedTime+=.033; for(const f of __R.splice(0)) f(); update(.033,t); updateSpaceRemotes(.033,t); stnAdelanta(); if(POCO.q.length) pocoTick(8); const S=SP.on?spaceScene:scene, R=()=>renderer.render(S,camera); if(!SP.on && STN.solo) stnSoloRender(R); else R(); if(fn && fn(i)===true) return i; } return -1; }; return 1; })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]
    async def abre():
      pg=await b.new_page(viewport={"width":760,"height":360}, locale='es-MX', has_touch=True, is_mobile=True); pg.on("pageerror",lambda e:errs.append(str(e))); pg.on('console',lambda c:errs.append(c.text) if c.type=='warning' and any(x in c.text for x in('poco a poco','planeta por partes','mapa')) else None)
      await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
      ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev(AYUDA); return pg,ev
    pg,ev=await abre()
    # 1. el mapa
    a=json.loads(await ev(r"""(()=>{ const o={}; let n=0; const f=mapPintaTrozo; mapPintaTrozo=(...q)=>{ n++; return f(...q); }; const cu=()=>{ const a=n; __R.splice(0).forEach(f=>f()); return n-a; }, sig=()=>MCL.L[MCL.L.length-1]; openMapBtn(); let k=0, mx=0; while(sig().falta.length && k++<400) mx=Math.max(mx,cu()); o.abre=[!mapWrap.hidden,sig().T.length,k,mx]; let g=0; while(POCO.q.length && g++<4000) pocoTick(8); o.globo=!!GLB.gh && !!GLB.scene;
      const z0=MAP_E/MAP_W*1.02; mapPtrs.set(1,{x:0,y:0}); mapPtrs.set(2,{x:9,y:9}); mx=0; for(const d of [1,-1]) for(let i=1;i<=20;i++){ const q=d>0?i/20:1-i/20; mapView.z=z0*Math.pow(30/z0,q); clampView(); const a=n; drawMap(true); mx=Math.max(mx,n-a+cu()); } o.pellizco=[mx,MCL.L.length]; mapPtrs.clear(); mapWheelT=-1e9;
      o.dif=[]; for(const z of [.65,3,9,22]){ const [x,y]=toMap(300,-200); mapView.z=z; mapView.cx=x; mapView.cy=y; clampView(); drawMap(true); k=0; while(sig().falta.length && k++<400) cu(); const l=sig(), c=document.createElement('canvas'), W=c.width=l.W, H=c.height=l.H, g=c.getContext('2d'); for(const t of l.T) g.drawImage(t.c,t.i*MCT-MCB,t.j*MCT-MCB); const A=g.getImageData(0,0,W,H).data, zk=l.z*MAPK;
        g.setTransform(1,0,0,1,0,0); g.fillStyle=MAP_SEA; g.fillRect(0,0,W,H); g.setTransform(zk,0,0,zk,W/2-l.cx*zk,H/2-l.cy*zk); g.imageSmoothingEnabled=true; mapDrawTerrain(g); wiMapDraw(g); jiMapDraw(g); diMapDraw(g); drawMapDetails(g,z); g.setTransform(1,0,0,1,0,0);
        const B=g.getImageData(0,0,W,H).data; let d=0; for(let i=0;i<A.length;i+=4) if(Math.abs(A[i]-B[i])+Math.abs(A[i+1]-B[i+1])+Math.abs(A[i+2]-B[i+2])>90) d++; o.dif.push(+(d/(W*H)*100).toFixed(2)); }
      const ult=mapPintaTrozo; closeMap(); return JSON.stringify(o); })()"""))
    ok(a['abre'][0] and a['abre'][1]>5 and a['abre'][2]>=5 and a['globo'],'el mapa abre, se pone nítido por cuadritos y el planeta 3D queda listo desde que lo abres',a['abre'])
    ok(a['pellizco'][0]<=2 and a['pellizco'][1]<=3,'acercar y alejar rápido: nunca se pintan más de uno o dos cuadritos a la vez',a['pellizco'])
    ok(max(a['dif'])<4,'al soltar queda como pintado de una vez (% de píxeles que cambian de tono: las orillitas de los árboles, medio píxel)',a['dif'])
    # 1b. apuntar con el cohete: el contorno no se calcula en cada cuadro, y nunca es más grande que la pantalla
    m=json.loads(await ev(r"""(()=>{ const o={}; enterSpace('fly'); __cu(60); let n=0; const f=spAimSil; spAimSil=(...a)=>{ n++; return f(...a); }; const P=spVisible.filter(P=>P.mesh&&P.mesh.visible&&!P.home).sort((a,b)=>a.c.distanceTo(SP.pos)-b.c.distanceTo(SP.pos))[0]; const ap=k=>{ SP.speed=0; const cd=camera.getWorldDirection(new THREE.Vector3()), td=P.c.clone().sub(camera.position).normalize(); SP.q.premultiply(new THREE.Quaternion().setFromUnitVectors(cd,td)); }; for(let i=0;i<60;i++){ ap(); __cu(1); } n=0; const T=new Set(); for(let i=0;i<30;i++){ SP.speed=0; SP.q.premultiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),.002)); __cu(1); T.add(SPJ.el.firstChild.style.transform); } o.tgt=SPJ.tgt===P; o.n=n; o.mueve=T.size; o.ve=!SPJ.el.hidden;
      SP.pos.copy(P.c).addScaledVector(SP.pos.clone().sub(P.c).normalize().lengthSq()?_y1:_y1,P.R*1.35); for(let i=0;i<40;i++){ SP.speed=0; if(!SURF.on) ap(); __cu(1); if(SPJ.el && !SPJ.el.hidden){ const N=SPJ.el.querySelector('path').getAttribute('d').match(/-?\d+(\.\d+)?/g).map(Number); o.mx=Math.max(o.mx||0,...N.map(Math.abs)); } } spAimSil=f; exitSpace(true); __cu(2); return JSON.stringify(o); })()"""))
    ok(m['tgt'] and m['ve'] and m['n']<=7 and m['mueve']>10 and m.get('mx',0)<4000,'al apuntar a un planeta, el contorno se calcula pocas veces y entre medio solo se mueve; de cerca no crece fuera de la pantalla',m)
    # 2. el salto
    s=json.loads(await ev(r"""(()=>{ const o={}; enterSpace('fly'); __cu(10); const V=nearbyPlanets(SP.pos,2).filter(P=>!P.home&&!P.ast&&!P.mesh&&P.R>1000).sort((a,b)=>b.c.distanceTo(SP.pos)-a.c.distanceTo(SP.pos)), P=V[0]; SP.q.setFromUnitVectors(_y1,P.c.clone().sub(SP.pos).normalize()); spJumpGo(P);
      o.por=PLQ.J.length; __cu(400,()=>!SP.jump); o.fin=!SP.jump; const L=nearbyPlanets(SP.pos,2).filter(Q=>Q.R/Q.c.distanceTo(SP.pos)>.02); o.hay=L.length; o.listos=L.filter(Q=>Q.mesh).length; let g=0; const f=planetMesh; planetMesh=Q=>{ if(!Q.mesh) g++; return f(Q); }; __cu(3); o.degolpe=g; planetMesh=f; o.ven=L.filter(Q=>Q.mesh&&Q.mesh.visible).length; o.dest=!!P.mesh&&P.mesh.visible;
      const u=SP.pos.clone().sub(P.c).normalize(); SP.pos.copy(P.c).addScaledVector(u,P.R*2); SP.speed=0; __cu(60); o.fina=P.hi && P.mesh.geometry.attributes.position.count>1500; SP.pos.copy(P.c).addScaledVector(u,P.R*6); __cu(3); o.simple=!P.hi && P.mesh.geometry.attributes.position.count===41*29; return JSON.stringify(o); })()"""))
    ok(s['fin'] and s['por']>5 and s['listos']>=s['hay']-1 and s['degolpe']==0 and s['dest'],'el salto: al llegar ya están armados los planetas de alrededor (ninguno de golpe)',s)
    ok(s['fina'] and s['simple'],'de cerca el planeta se pone redondito (por partes) y de lejos vuelve a su esfera sencilla',s)
    # 3. entrar volando al hangar
    h=json.loads(await ev(r"""(()=>{ const o={}; SP.pos.copy(stnToSpace(new THREE.Vector3(0,17,HG.TZ1+900),new THREE.Vector3())); SP.speed=0; __cu(2); let k=0; while(POCO.q.length && k++<900) __cu(1); o.listo=!!STN.hang && !!STN.room && !!STN.skyG && !!STN.hr; const p=new Set(renderer.info.programs); stnAutoDock(); __cu(900,()=>!SP.on); o.dentro=!SP.on && player.rk && player.rk.ph; __cu(2); o.q=__q(p,scene); o.nuevos=o.q.length; return JSON.stringify(o); })()"""))
    ok(h['listo'] and h['dentro']=='hland' and h['nuevos']<=2,'antes de entrar volando, el hangar ya está armado y con sus dibujos listos',h)
    await pg.close(); pg,ev=await abre()
    # 4. salir por el túnel habiendo llegado sin volar
    t=json.loads(await ev(r"""(()=>{ const o={}; stnGo(); __cu(5); o.pide=POCO.k.has('espacio'); hgCall(1); let k=0; while((POCO.q.length || PLQ.J.length) && k++<900) __cu(1); hgPadAt(1,player.pos).z-=6; hgBoard(); __cu(4); player.rk.ph='hoff'; player.rk.t=0; const f=planetMesh; let g=0; planetMesh=Q=>{ if(!Q.mesh) g++; return f(Q); }; __cu(700,()=>player.rk && player.rk.z+11-STN.Z>HG.SWAP-6); const p=new Set(renderer.info.programs); __cu(40,()=>SP.on); __cu(3); planetMesh=f; o.sale=SP.on && SP.mode; o.q=__q(p,spaceScene); o.nuevos=o.q.length; o.degolpe=g; o.planetas=spVisible.filter(P=>P.mesh&&P.mesh.visible).length; o.est=STN.g.visible;
      const gl=renderer.getContext(); o.vp=[...gl.getParameter(gl.VIEWPORT)], o.sc=gl.isEnabled(gl.SCISSOR_TEST); return JSON.stringify(o); })()"""))
    ok(t['pide'] and t['sale']=='fly' and t['nuevos']==0 and t['degolpe']==0 and t['planetas']>5 and t['est'],'al salir por el túnel ya está listo el espacio: ningún dibujo nuevo y ningún planeta de golpe',t)
    ok(t['vp'][2]>100 and not t['sc'],'(los dibujos de preparación no dejan movida la pantalla)',t['vp'])
    ok(not errs,'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
