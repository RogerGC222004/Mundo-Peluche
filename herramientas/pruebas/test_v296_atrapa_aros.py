# v296: minijuegos de la Luna Neón, etapa 5 parte 1 (idea de Roger): «Atrapa aros» (vuelas una nave prestada entre los edificios de la Ciudad Láser
# y pasas por aros de neón: de color 1, morados 3, dorados 5; el primero que pasa se lo lleva) y el mapa de la Luna Neón (otra pestaña del mapa).
import asyncio, os, json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: errs.append(m.text) if m.type=='error' or (m.type=='warning' and ('Shader' in m.text or 'WebGLProgram' in m.text)) else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if await fuentes(r): return
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; }; return 1; })()""")
    # 1. en la lista de minijuegos (Tú solo, CPU, Jugadores) y no en los teletransportes de la isla
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; o.lri=LRI; o.moon=!!AR_SPOTS[LRI].moon; o.tp=TELEPORTS.some(t=>t.id==='ar_aros'); openMgq(); const rows=[...ui('mgqList').children].map(b=>b.querySelector('b').textContent);
      o.row=rows.find(t=>t.includes('Atrapa aros'))||''; const b=[...ui('mgqList').children].find(b=>b.querySelector('b').textContent.includes('Atrapa aros')); o.btn=b?[...b.querySelectorAll('button')].map(x=>x.textContent):[]; closeMgq(); return o; })())"""))
    ok(a['moon'] and not a['tp'] and '🎯' in a['row'] and a['btn']==['🙂 Tú solo','🤖 CPU','👥 Jugadores'], 'Atrapa aros sale en Jugar → Minijuegos con Tú solo, CPU y Jugadores (y no en los teletransportes de la isla)', a)
    # 2. el mapa: pestaña «🌙 Luna Neón» desde la isla, tocar el minijuego te lleva a su placa; en la luna el mapa abre ahí
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; openMapBtn(); o.isla=[VIEW.space, ui('mapBook').textContent, ui('mapMoon').textContent, ui('mapIsle').hidden]; ui('mapMoon').click(); o.menu=[!ui('mapMoonList').hidden, [...ui('mapMoonList').children].map(b=>b.textContent)]; ui('mapMoonList').children[0].click(); o.luna=[VIEW.space, VIEW.moonMap, ui('mapTitle').textContent, ui('mapBook').hidden, ui('mapIsle').hidden, ui('mapMoonList').hidden, ui('spmBar').querySelectorAll('.spm-chip').length]; drawMap(true);
      const v=LM.xy.get('aros'); lmTap(v[0],v[1],true); __run(1.5); o.on=[lrOnMoon(), SP.mode, lrPlateNear(), (spaceActions()[0]||{}).label]; openMapBtn(); o.again=[VIEW.moonMap, ui('mapTitle').textContent]; ui('mapIsle').click(); o.back=[VIEW.space, VIEW.moonMap, ui('mapTitle').textContent]; closeMap(); return o; })())"""))
    ok(a['isla']==[False,'🌌 Espacio','🌙 Lunas ▾',True] and a['menu']==[True,['Luna Neón','Luna de queso']] and a['luna']==[True,True,'Luna Neón',False,False,True,9] and a['on']==[True,'walk',True,'🤖 Jugar contra la CPU'] and a['again']==[True,'Luna Neón'] and a['back']==[False,False,'Mapa de la isla'],
       'mapa: «🌙 Lunas ▾» → Luna Neón (9 lugares), tocar «Atrapa aros» te lleva a su placa y en la luna el mapa abre ahí; «🏝️ Isla» regresa (v298: botones según dónde estás)', a)
    # 2b. el mapa de la Luna Neón es la luna en 3D: se gira como globo (y sigue un poquito), alejada al máximo no hay puntos, cerca sí; cerrar el mapa lo quita
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; lrGoPlate(); __run(1); openMapBtn(); o.on=[VIEW.moonMap, glbSync(), document.body.classList.contains('map-globe'), mapWrap.classList.contains('globe')]; glbRender(.016); o.n1=LM.xy.size;
      const q0=GLB.q.clone(); glbRot(120,40); o.turn=+GLB.q.angleTo(q0).toFixed(2); GLB.vx=400; GLB.drag=false; const q1=GLB.q.clone(); glbRender(.1); o.spin=GLB.q.angleTo(q1)>.01 && Math.abs(GLB.vx)<400;
      spmZoom(1/10); glbRender(.016); o.far=[+GLB.D.toFixed(1), LM.xy.size]; spmZoom(10); glbRender(.016); o.near=[+GLB.D.toFixed(2), LM.xy.size>0]; closeMap(); o.off=[glbSync(), document.body.classList.contains('map-globe')]; return o; })())"""))
    ok(a['on']==[True,True,True,True] and a['n1']>=2 and a['turn']>.2 and a['spin'] and a['far'][1]==0 and a['far'][0]>4.6 and a['near'][1] and a['off']==[False,False],
       'el mapa de la Luna Neón es la luna en 3D: se gira como globo, alejada al máximo sin puntos, cerca con puntos', a)
    # 2c. también la Isla Peluche (alejando el mapa plano del todo se vuelve el planeta; acercando del todo, regresa) y el planeta donde estás (tocándolo en el mapa del espacio)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; exitSpace(true); __run(.5); openMapBtn(); for(let i=0;i<40 && !VIEW.moonMap;i++) zoomAt(MAPW/2,MAPH/2,1/1.3); o.isla=[VIEW.moonMap, glbP()===HOME, ui('mapTitle').textContent]; glbRender(.016); o.tp=LM.xy.size;
      for(let i=0;i<20 && VIEW.space;i++) spmZoom(1.6); o.plano=[VIEW.space, ui('mapTitle').textContent]; closeMap();
      enterSpace('walk',{P:MOON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(1); openMapBtn(); spmTravel({P:MOON, d:new THREE.Vector3(0,1,0)}); o.queso=[VIEW.moonMap, glbP()===MOON, ui('mapTitle').textContent]; glbRender(.016); o.me=LM.xy.size; closeMap(); exitSpace(true); __run(.5); return o; })())"""))
    ok(a['isla']==[True,True,'Isla Peluche'] and a['tp']>5 and a['plano']==[False,'Mapa de la isla'] and a['queso']==[True,True,'Luna de queso'] and a['me']==0,
       'la Isla Peluche en 3D al alejar su mapa (con sus teletransportes) y de regreso al acercar; el planeta donde estás en 3D al tocarlo', a)
    # 2d. (v297) pellizcar sin soltar: el cambio plano → globo → plano no se queda atascado, el globo empieza del mismo tamaño que el mapa plano
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; openMapBtn(); mapView.z=MAP_E/MAP_W*1.3; clampView(); drawMap(true); const R=mapCv.getBoundingClientRect(), P=(t,id,x,y)=>mapCv.dispatchEvent(new PointerEvent(t,{pointerId:id,clientX:R.left+x*R.width,clientY:R.top+y*R.height,pointerType:'touch',bubbles:true}));
      P('pointerdown',1,.3,.5); P('pointerdown',2,.7,.5); for(let i=1;i<=40 && !VIEW.moonMap;i++) P('pointermove',1,.3+i*.008,.5);
      o.sw=[VIEW.moonMap, glbP()===HOME, mapPtrs.size, SPM.ptrs.size, Math.abs(GLB.D-GLB.Dflat)<.15];
      const D1=GLB.D; for(let i=1;i<=6;i++) P('pointermove',1,.5+i*.01,.5); o.sigue=GLB.D>D1+.1;
      P('pointerup',1,.5,.5); P('pointerup',2,.7,.5); o.suelto=[mapPtrs.size, SPM.ptrs.size, GLB.drag];
      glbCam(); const q0=GLB.cam.position.clone(); P('pointerdown',3,.5,.5); for(let i=1;i<=5;i++) P('pointermove',3,.5+i*.02,.5); P('pointerup',3,.6,.5); glbCam(); o.gira=GLB.cam.position.angleTo(q0)>.05;
      P('pointerdown',4,.45,.5); P('pointerdown',5,.55,.5); for(let i=1;i<=40 && VIEW.moonMap;i++) P('pointermove',4,.45-i*.01,.5); o.vuelve=[VIEW.moonMap, mapPtrs.size, SPM.ptrs.size];
      const z1=mapView.z; for(let i=1;i<=4;i++) P('pointermove',4,.05-i*.005,.5); o.sigue2=mapView.z>z1; P('pointerup',4,0,.5); P('pointerup',5,.55,.5); o.fin=[mapPtrs.size, SPM.ptrs.size];
      const cx=mapView.cx; P('pointerdown',6,.5,.5); for(let i=1;i<=5;i++) P('pointermove',6,.5+i*.03,.5); P('pointerup',6,.65,.5); o.arrastra=Math.abs(mapView.cx-cx)>5; closeMap(); return o; })())"""))
    ok(a['sw']==[True,True,0,2,True] and a['sigue'] and a['suelto']==[0,0,False] and a['gira'] and a['vuelve']==[False,2,0] and a['sigue2'] and a['fin']==[0,0] and a['arrastra'],
       'pellizcando sin soltar: el mapa plano pasa al globo y de regreso sin atascarse (se sigue pellizcando, girando y arrastrando)', a)
    # 3. tú solo: nave prestada, pasar aros (de color 1, morado 3), los edificios no se atraviesan, el aro sale en otro lugar, premio y récord
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; mgqLocal(LRI,0,1); const G=AR.G[LRI]; MENU_MG.a=-1; __run(12,()=>G.ph===3); o.ph=G.ph; o.fly=LR.fly; o.rk=[myRk(), myRocket.ship&&myRocket.ship.kind]; o.rings=LR.site.rings.visible;
      const F=lrFrame(SURF.S), thr=(i,dir)=>{ const c=lrRingPos(F,G,i,new THREE.Vector3()), R=lrRing(F,G,i), n=new THREE.Vector3(Math.sin(R.yaw),0,Math.cos(R.yaw)).multiplyScalar(dir); LR.yaw=Math.atan2(n.x,n.z); LR.pt=0; LR.wy=LR.wp=0; LR.p.copy(c).addScaledVector(n,-6.75); LR.p.y-=2; LR.v.set(0,0,0); LR.vy=0; LR.bv.copy(n).multiplyScalar(40); __run(.4); return c; };
      const c0=thr(0,1); o.s1=lrScore(myUid); o.g0=G.lg[0]; const c1=lrRingPos(F,G,0,new THREE.Vector3()); o.moved=Math.round(c0.distanceTo(c1)); thr(33,-1); o.s2=lrScore(myUid);
      const B=F.boxes[0]; LR.p.set(B.x,B.top-8,B.z); LR.bv.set(0,0,0); __run(.1); const dx=LR.p.x-B.x, dz=LR.p.z-B.z; o.out=Math.max(Math.abs(dx*B.ux+dz*B.uz)-B.hw, Math.abs(-dx*B.uz+dz*B.ux)-B.hd)>=LR_SHIP-.01;
      o.hud=ui('arHud').textContent; __run(200,()=>G.ph===4); __run(.5); o.res=ui('arResText').textContent; o.coins=+ui('arResCoins').textContent.replace('+',''); o.rec=soloRecs()[soloKey(LRI,G)]; __run(8); o.after=[SP.mode, LR.fly, AR.me.a, myRk(), lrPlateNear()]; return o; })())"""))
    ok(a['ph']==3 and a['fly'] and a['rk']==['v:rapida','rapida'] and a['rings'] and a['s1']==1 and a['g0']==1 and a['moved']>3 and a['s2']==4 and a['out'] and '🎯 4' in a['hud'] and a['rec']>=4 and ('Aros: %d'%a['rec']) in a['res'] and a['coins']>=10 and a['after'][:4]==['walk',False,-1,''],
       'tú solo (v299: la nave sigue volando sola y a veces pasa más aros: cuenta 4 o más): con la nave prestada pasas aros (1 y 3 puntos), los edificios no se atraviesan, el aro sale en otro lugar; al final premio, récord y de vuelta a la placa', a)
    # 3c. (v298) controles nuevos: la nave siempre avanza hacia su punta; palanca arriba sube, a la derecha gira a la derecha; cámara detrás; Turbo; el aro cuenta por su orilla de arriba (centro de la nave) y no por fuera; durante el minijuego el mapa no se abre
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; mgqLocal(LRI,0,1); const G=AR.G[LRI]; MENU_MG.a=-1; __run(12,()=>G.ph===3); __run(.3); o.btn=[ui('tJump').textContent.trim(), ui('tDive').style.visibility];
      const F=lrFrame(SURF.S), y0=LR.p.y; stick.x=0; stick.y=-1; __run(1); stick.y=0; o.sube=LR.p.y-y0>4; __run(.2); spaceCamera0(.05); camera.updateMatrixWorld();
      const cr=new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld,0), P0=lrPose(F,LR.p,LR.yaw,LR_PO,LR.pt); o.detras=P0.f.dot(new THREE.Vector3().subVectors(P0.w,camera.position).normalize())>.8;
      stick.x=1; __run(.6); stick.x=0; const P1=lrPose(F,LR.p,LR.yaw,LR_PO,LR.pt); o.derecha=P1.f.dot(cr)>.3; const v0=Math.hypot(LR.v.x,LR.v.z,LR.vy); keys.Space=true; __run(1); keys.Space=false; o.vel=[v0>20, Math.hypot(LR.v.x,LR.v.z,LR.vy)>v0+8];
      const c=lrRingPos(F,G,5,new THREE.Vector3()), R=lrRing(F,G,5), s0=lrScore(myUid); LR.yaw=R.yaw; LR.pt=0; LR.wy=LR.wp=0; LR.bv.set(0,0,0); const fx=Math.sin(R.yaw), fz=Math.cos(R.yaw);
      LR.p.set(c.x-fx*14.75, c.y+3.5-2, c.z-fz*14.75); LR.v.set(fx*26,0,fz*26); LR.vy=0; __run(1); o.orilla=lrScore(myUid)-s0;
      const s1=lrScore(myUid), c2=lrRingPos(F,G,6,new THREE.Vector3()), R2=lrRing(F,G,6), gx=Math.sin(R2.yaw), gz=Math.cos(R2.yaw); LR.yaw=R2.yaw; LR.p.set(c2.x-gx*14.75+gz*8, c2.y-2, c2.z-gz*14.75-gx*8); LR.v.set(gx*26,0,gz*26); __run(1); o.fuera=lrScore(myUid)-s1;
      arGuard(); openMapBtn(); o.mapa=[VIEW.map, getComputedStyle(ui('mapChip')).display, glbSync()]; arLeave(); __run(3); arGuard(); o.fin=[LR.fly, getComputedStyle(ui('mapChip')).display!=='none']; LR.req=[]; LR.pend.clear(); return o; })())"""))
    ok(a['btn']==['Turbo','hidden'] and a['sube'] and a['detras'] and a['derecha'] and a['vel']==[True,True] and a['orilla']>=1 and a['fuera']==0 and a['mapa']==[False,'none',False] and a['fin']==[False,True],
       'controles nuevos: avanza sola, la palanca apunta (arriba sube, derecha gira a la derecha), cámara detrás, Turbo; el aro cuenta por su orilla y no por fuera; jugando el mapa no se abre', a)
    # 3d. (v298) en la Luna de queso el mapa abre en 3D con «Espacio», «Isla» y «Lunas ▾» (marca dónde estás); desde la isla, «Lunas ▾» → Luna de queso muestra el punto para viajar
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; exitSpace(true); __run(.5); enterSpace('walk',{P:MOON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(1); openMapBtn();
      o.queso=[VIEW.moonMap, glbP()===MOON, ui('mapTitle').textContent, ui('mapBook').hidden, ui('mapIsle').hidden]; ui('mapMoon').click(); o.aqui=[...ui('mapMoonList').children].map(b=>b.classList.contains('here')); ui('mapMoonList').children[0].click(); o.neon=[glbP()===NEON, VIEW.moonMap]; closeMap();
      exitSpace(true); __run(.5); openMapBtn(); ui('mapMoon').click(); ui('mapMoonList').children[1].click(); o.desde=[glbP()===MOON, glbPts(MOON).length, ui('mapIsle').hidden]; closeMap(); return o; })())"""))
    ok(a['queso']==[True,True,'Luna de queso',False,False] and a['aqui']==[False,True] and a['neon']==[True,True] and a['desde']==[True,1,False],
       'en la Luna de queso el mapa abre en 3D (con Espacio, Isla y Lunas; marca dónde estás); desde la isla se llega a la Luna de queso por «Lunas ▾» con su punto para viajar', a)
    # (v299) la placa es como las de la isla (dorada, con su costura y el triangulito), no se entierra ni flota
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; if(!lrOnMoon()){ enterSpace('walk',{P:NEON, d:new THREE.Vector3(0,1,0)}); __run(1); } lrSite(SURF.S); const G=LR.site.g; const pm=[]; G.traverse(m=>{ if(m.isMesh && Array.isArray(m.material) && m.material.some(x=>x.map===padTex)) pm.push(m); }); o.placa=pm.length===1; if(pm[0]){ const m=pm[0], F=lrFrame(SURF.S), x=LR_PL.x, z=LR_PL.z; let ok=true; for(let k=0;k<12;k++){ const a=k/12*6.283; if(lrGround(F,x+Math.cos(a)*1.1,z+Math.sin(a)*1.1)>m.userData.top-.02) ok=false; if(lrGround(F,x+Math.cos(a)*1.1,z+Math.sin(a)*1.1)<m.userData.low) ok=false; } o.placaSuelo=ok; }  return o; })())"""))
    ok(a['placa'] and a.get('placaSuelo') , 'la placa es como las de la isla y está bien puesta sobre el suelo', a)
    # 4. contra la CPU: las naves de la CPU juntan aros; chocar empuja; las naves de los demás se ven bien (no al revés)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; cpuStart(LRI,3,1); const G=AR.G[LRI]; __run(12,()=>G.ph===3); __run(45); for(let i=0;i<4;i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); } o.bots=cpuBots().map(r=>lrScore(r.uid)); o.vis=cpuBots().map(r=>{ const R=remoteRockets.get(r); return !!(R && R.g.visible && R.ship && R.ship.kind==='rapida'); });
      const b=cpuBots()[0]; LR.p.copy(b.lr.p).add(new THREE.Vector3(2,0,0)); LR.bv.set(0,0,0); LR.bumpT=0; __run(.05); o.bump=+LR.bv.length().toFixed(1);
      LR.v.set(0,0,0); LR.bv.set(0,0,0); __run(.3); const pr=spacePresence(); onPeers({peers:[{peer:'X', presence:{p:[0,0,0], n:'Remo', id:'remo99', sp:pr.sp, rs:'v:rapida'}}]}); for(let i=0;i<6;i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); }
      const rr=remoteRockets.get([...mp.remotes.values()].find(r=>uidOf(r)==='remo99')); o.ang=rr?+rr.g.quaternion.angleTo(myRocket.g.quaternion).toFixed(3):null; onPeers({peers:[]});
      __run(200,()=>G.ph===4); __run(.5); o.rank=!ui('arResRank').hidden && ui('arResRank').textContent.includes('🎯'); __run(8); return o; })())"""))
    ok(a['bots'] and all(v>0 for v in a['bots']) and all(a['vis']) and a['bump']>3 and a['ang'] is not None and a['ang']<.05 and a['rank'],
       'contra la CPU: sus naves juntan aros y se ven; chocar te empuja; las naves de los demás se ven derechas; lugares con sus aros', a)
    # 5. con jugadores: el líder le da el aro al primero que lo pidió (y no dos veces) y los demás copian lo que dice
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}, G=AR.G[LRI]; cpuEnd(); AR.me.a=-1; AR.me.st=0; LR.req=[]; LR.pend.clear(); Object.assign(G,{ph:3, ms:LR_DUR-5000, gid:'tst1', pl:[myUid,'~~amigo7'], el:[], sd:77}); lrNew(G);
      onPeers({peers:[{peer:'Y', presence:{p:[0,0,0], n:'Amigo', id:'~~amigo7', az:[LRI,2,3,5,0,24,0]}}]}); __run(.1); lrLead(G); lrLead(G); o.ls=G.ls.slice(); o.lg=[G.lg[5],G.lg[24]];
      LR.req=[[5,0]]; lrLead(G); o.mine=G.ls[0]; const ag={a:LRI, ph:3, ms:9000, gid:'tst2', pl:[myUid,'~~amigo7'], el:[], lr:[...Array(45).fill(2), 0, 0, 0, 0, 0, 7, 9]}; const r=[...mp.remotes.values()].find(r=>uidOf(r)==='~~amigo7');
      parseArena(r,{az:[LRI,2], ag}); AR.recvAt[LRI]=-1; arFollow(LRI,'~~amigo7'); o.f=[G.lg[3], G.ls[0], G.ls[1], G.lrGid]; onPeers({peers:[]}); Object.assign(G,{ph:0, ms:-1, pl:[], el:[]}); return o; })())"""))
    ok(a['ls']==[0,2] and a['lg']==[1,1] and a['mine']==0 and a['f']==[2,7,9,'tst2'], 'con jugadores: el líder da cada aro al primero (una sola vez) y los demás copian los puntos', a)
    # 6. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Atrapa aros'), txl('🌙 Luna Neón'), txl('Toca para ir'), txl('🎯 12 · 2º lugar · 1:30')]; I18N.set('es'); return r; })())"""))
    ok(a==['Ring Catch','🌙 Neon Moon','Tap to go','🎯 12 · 2nd place · 1:30'], 'en inglés', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
