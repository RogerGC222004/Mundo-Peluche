# v296: naves espaciales, etapa 2 (idea de Roger): el platillo volador y la nave garra se compran con el Michi galáctico (monedas, estrellas o anuncios)
# y se escogen en lugar del cohete: en la plataforma de la isla te subes por la compuerta de abajo, despegan, vuelan planas, aterrizan y se estacionan;
# volando en la atmósfera de un planeta puedes abrir la compuerta y bajar flotando (de pasajero, también en pleno espacio).
# Etapa 2b: en la isla vuelas libre con la nave (muy alto = al espacio), el rayo del platillo absorbe lo del piso y la garra agarra, lleva y suelta.
# Etapa 3: con la nave atrapas jugadores, animalitos y mascotas; un jugador atrapado sale por la puerta de abajo cuando quiere.
# Etapa 4: la rápida (turbo y estela), la minera (láser a las vetas de los asteroides desde el aire) y la imán (jala estrellas fugaces y lo del piso).
# Etapa 4, ronda 2: el autobús (5 lugares; sus pasajeros vuelan con él por la isla), la pintora (rastros de colores) y la camaleón (camuflaje). Las naves de tus amigos se ven (antes la presencia solo pasaba cohetes).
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
    # 1. comprar con monedas y con estrellas; la pestaña «Naves» del Michi; escoger con qué viajas
    a=json.loads(await ev("""JSON.stringify((()=>{ coins=2000; const c0=coins; stnBuyVeh('platillo','c'); const o={paid:c0-coins, own:wardrobe.own.includes('veh_platillo'), veh:wardrobe.veh, isl:islandRocket.ship&&islandRocket.ship.kind, my:myRocket.ship&&myRocket.ship.kind, rs:spacePresence().rs};
      invAdd('estrella',40,{quiet:true, noDrop:true}); const s0=invCount('estrella'); stnBuyVeh('garra','s'); o.stars=s0-invCount('estrella'); o.veh2=wardrobe.veh;
      stnTab='naves'; openFishOv('stn'); o.chips=[...ui('fishBody').querySelectorAll('.chip')].map(c=>c.textContent); o.rows=[...ui('fishBody').querySelectorAll('.fish-row b')].map(b=>b.textContent); closeFishOv(false);
      stnVeh('platillo'); o.saved=JSON.parse(localStorage.getItem('mundoPelucheRopa')).veh; o.libre=typeof vehTick==='function' && vehTick.length===1; return o; })())"""))
    ok(a['paid']==600 and a['own'] and a['veh']=='platillo' and a['isl']=='platillo' and a['my']=='platillo' and a['rs']=='v:platillo' and a['stars']==40 and a['veh2']=='garra' and 'Naves' in a['chips'] and a['rows'][:3]==['Cohete','Platillo volador','Nave garra'] and a['saved']=='platillo' and a['libre'],
       'comprar naves (600 monedas o 40 estrellas), la pestaña «Naves» del Michi y escoger con qué viajas (se guarda; tus amigos la ven)', a)
    # 2. en la isla: te subes por la compuerta de abajo, despegas y en el espacio vuela plana
    a=json.loads(await ev("""JSON.stringify((()=>{ player.pos.set(RK.x+4,RK.h,RK.z+3); player.vel.set(0,0,0); __run(.5); const A=rocketActions(), o={lab:A&&A[0]&&A[0].label}; A[0].run(); __run(1.2);
      o.open=+(-islandRocket.door.rotation.y).toFixed(2); o.beam=islandRocket.ship.beam.visible; __run(3); o.ph=player.rk&&player.rk.ph; o.hid=!plush.visible||plush.parent!==scene; /* desde la v323 vas adentro de la cabina: no se te ve por fuera */ o.closed=+(-islandRocket.door.rotation.y).toFixed(2);
      const B=rocketActions(); B[0].run(); o.ifly=player.rk&&player.rk.ph; __run(.3); o.hid=o.hid&&(!plush.visible||plush.parent!==scene); keys.Space=true; __run(60,()=>SP.on); keys.Space=false; __run(2); o.mode=SP.on&&SP.mode; o.tilt=+myRocket.ship.body.rotation.x.toFixed(2); return o; })())"""))
    ok(a['lab']=='Subir a la nave' and a['open']>1.5 and a['beam'] and a['ph']=='seat' and a['hid'] and a['closed']<.1 and a['ifly']=='ifly' and a['mode']=='fly' and a['tilt']<-1.4,
       'en la isla: la compuerta se abre con su rayo, te sube, se cierra, despegas, subes al espacio y ahí la nave vuela plana', a)
    # 3. en la atmósfera de un planeta: «Abrir puerta» y bajas flotando; la nave queda estacionada con la compuerta abierta
    a=json.loads(await ev("""JSON.stringify((()=>{ const u=new THREE.Vector3(.3,.8,.5).normalize(); enterSpace('fly',{at:NEON.c.clone().addScaledVector(u,NEON.R+250), dir:u.clone().negate(), noFade:true}); __run(4);
      const L=spaceActions(), o={lab:L[1]&&L[1].label}; L[1].run(); __run(.3); o.mode=SP.mode; o.hv=+SP.hv.toFixed(0); o.parked=!!SP.rocketAt; let vmin=0; __run(16,()=>{ vmin=Math.min(vmin,SP.vy); });
      o.vmin=+vmin.toFixed(1); o.landed=SP.hv===0; o.hatch=myRocket.ship&&myRocket.ship.ok>.5; o.call=(spaceActions()[1]||{}).label; return o; })())"""))
    ok(a['lab']=='🚪 Abrir puerta' and a['mode']=='walk' and a['hv']>=30 and a['parked'] and a['vmin']>=-3.6 and a['landed'] and a['hatch'],
       'volando en un planeta: «Abrir puerta», bajas flotando suavecito y tu nave se queda estacionada con la compuerta abierta', a)
    # 4. de pasajero: en pleno espacio, al abrir la puerta tu propio vehículo viene por ti
    a=json.loads(await ev("""JSON.stringify((()=>{ exitSpace(true); __run(.3); enterSpace('fly',{at:new THREE.Vector3(0,HOME.R+40000,0), dir:new THREE.Vector3(0,1,0), noFade:true}); __run(.5); SP.mode='ride'; SP.crew='nadie';
      const L=spaceActions(), o={lab:L[1]&&L[1].label}; L[1].run(); __run(.5); o.mode=SP.mode; o.vis=myRocket.g.visible; return o; })())"""))
    ok(a['lab']=='🚪 Abrir puerta' and a['mode']=='fly' and a['vis'], 'de pasajero en pleno espacio: abres la puerta y tu propio vehículo viene por ti', a)
    # 4b. en la isla: volar libre, el rayo del platillo, aterrizar (la nave regresa sola), la garra y subir al espacio
    a=json.loads(await ev("""JSON.stringify((()=>{ exitSpace(true); __run(.3); stnVeh('platillo'); const o={};
      const board=()=>{ player.pos.set(RK.x+4,RK.h,RK.z+3); player.vel.set(0,0,0); __run(.5); rocketActions()[0].run(); __run(4.5); rocketActions()[0].run(); __run(.3); };
      board(); o.ph=player.rk&&player.rk.ph; keys.Space=true; __run(2); keys.Space=false; keys.KeyW=true; __run(3); keys.KeyW=false; __run(1); const R=islandRocket.g;
      o.up=+(R.position.y-RK.h).toFixed(0); o.moved=Math.round(Math.hypot(R.position.x-RK.x,R.position.z-RK.z));
      const p=R.position, g=isfGround(p.x,p.z,p.y), n0=invCount('polvo'); drAdd('polvo',3,p.x+1,g,p.z+.5,{own:true}); keys.KeyQ=true; __run(1.2); keys.KeyQ=false;
      const A=isfActions(); o.rayo=A[0].label; A[0].run(); __run(2.6); o.got=invCount('polvo')-n0; isfActions()[0].run();
      const L=isfActions(); o.land=L[1]&&L[1].label; L[1].run(); __run(2.5); o.off=!player.rk && plush.visible; __run(7); o.back=Math.round(R.position.distanceTo(new THREE.Vector3(RK.x,RK.h,RK.z)));
      stnVeh('garra'); board(); keys.Space=true; __run(1); keys.Space=false; __run(.5); const q=R.position.clone(), g2=isfGround(q.x,q.z,q.y); drAdd('clunar',1,q.x,g2,q.z+.8,{own:true});
      isfActions()[0].run(); __run(3); o.held=!!ISF.held; keys.KeyW=true; __run(2); keys.KeyW=false; __run(.5); const t=isfClawTip(); isfActions()[0].run(); __run(1);
      const d=DR.mine.find(x=>x.k==='clunar'); o.carried=d?Math.round(Math.hypot(d.x-q.x,d.z-q.z)):-1; o.atTip=d?+Math.hypot(d.x-t.x,d.z-t.z).toFixed(1):-1;
      keys.Space=true; __run(60,()=>SP.on); keys.Space=false; o.space=SP.on && SP.mode; o.pad=Math.round(R.position.distanceTo(new THREE.Vector3(RK.x,RK.h,RK.z))); return o; })())"""))
    ok(a['ph']=='ifly' and a['up']>=15 and a['moved']>=30 and a['rayo']=='🛸 Rayo' and a['got']==3 and a['land']=='Aterrizar' and a['off'] and a['back']==0 and a['held'] and a['carried']>=15 and a['atTip']<1.5 and a['space']=='fly' and a['pad']==0,
       'en la isla: vuelas libre, el rayo absorbe lo del piso, al aterrizar la nave regresa sola; la garra agarra, lleva y suelta; muy alto sales al espacio', a)
    # 4c. atrapar a un jugador: a ti te atrapa una nave (y sales por la puerta); tú atrapas a una amiga (si no avisa que está adentro, se escapó)
    a=json.loads(await ev("""JSON.stringify((()=>{ exitSpace(true); __run(.3); return (()=>{ const o={}; coins=5000; stnBuyVeh('platillo','c'); stnVeh('platillo'); 
  // A) a ti te atrapa una nave
  const P=player.pos.clone(); const peers=(L)=>onPeers({peers:L}); const R2=(sec)=>{ for(let i=0;i<Math.round(sec/.05);i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); abLate(.05); } };
  peers([{peer:'A', presence:{p:[P.x,P.y,P.z], n:'Navecita', id:'naveuid1', rk:[5,P.x,P.y+25,P.z,0], ab:['pl',myUid,1]}}]); __run(1); abLate(.05); o.on1=AB.on; __run(1); for(let i=0;i<20;i++){ __run(.05); abLate(.05); }
  o.up=+(player.pos.y-P.y).toFixed(1); o.hid=!plush.visible; let acts=null; try{ scanActions(); }catch(e){} o.lab=ui('actA')?ui('actA').textContent:'';
  abEscape(); o.off=!AB.on; o.ign=(AB.ign['naveuid1']||0)>Date.now(); abLate(.05); o.again=AB.on;
  peers([]); __run(.5);
  // B) tú atrapas a una amiga con el rayo
  player.pos.set(RK.x+4,RK.h,RK.z+3); __run(.5); rocketActions()[0].run(); __run(4.5); rocketActions()[0].run(); __run(.3); keys.Space=true; __run(1.5); keys.Space=false; __run(.5);
  const S=islandRocket.g.position, g=isfGround(S.x,S.z,S.y);
  const amiga=()=>peers([{peer:'B', presence:{p:[S.x+1,g,S.z], n:'Amiga', id:'amiga123'}}]); amiga(); R2(1); amiga(); R2(1);
  o.rem=[...mp.remotes.values()].map(r=>({vis:r.obj.visible, par:r.obj.parent===scene, d:+Math.hypot(r.obj.position.x-S.x,r.obj.position.z-S.z).toFixed(1), y:+r.obj.position.y.toFixed(1), sy:+S.y.toFixed(1), car:!!r.car, ai:!!r.ai, rk:!!r.rk, sp:!!r.sp, bl:!!r.bl, uid:uidOf(r)})); isfActions()[0].run(); R2(.8); o.cap=ISF.cap&&ISF.cap.kind; o.pres=JSON.stringify(abPres()); o.lab2=isfActions()[0].label;
  for(let i=0;i<8;i++){ amiga(); R2(.5); } o.esc=!ISF.cap;
  // ahora sí avisa que está adentro
  ISF.beam=false; isfActions()[0].run(); R2(.8); const amiga2=()=>peers([{peer:'B', presence:{p:[S.x+1,g,S.z], n:'Amiga', id:'amiga123', abv:[myUid]}}]); for(let i=0;i<8;i++){ amiga2(); R2(.5); } o.stays=!!ISF.cap;
  isfActions()[0].run(); o.rel=!ISF.cap; peers([]); __run(.5);
  return o; })(); })())"""))
    ok(a['on1'] and a['up']>15 and a['off'] and a['ign'] and not a['again'] and a['cap']=='pl' and a['pres']=='["pl","amiga123",1]' and a['lab2']=='🛸 Soltar a Amiga' and a['esc'] and a['stays'] and a['rel'],
       'atrapar jugadores: te sube su nave y sales por la puerta cuando quieres; tú atrapas a una amiga (si no está adentro, se escapó) y la sueltas', a)
    # 4d. atrapar animalitos: el rayo lo sube y queda adentro; la garra lo lleva colgando
    a=json.loads(await ev("""JSON.stringify((()=>{ isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z); return (()=>{ const o={}; coins=5000; stnBuyVeh('platillo','c'); invAdd('estrella',40,{quiet:true, noDrop:true}); stnBuyVeh('garra','s'); stnVeh('platillo');
  const R2=(sec)=>{ for(let i=0;i<Math.round(sec/.05);i++){ const p=islandRocket.g.position; camera.position.set(p.x+18,p.y+4,p.z+18); camera.lookAt(p.x,p.y-4,p.z); camera.updateMatrixWorld(); __run(.05); updateCritters(.05); updateRemotes(.05,clock.elapsedTime); abLate(.05); } };
  const shot=()=>{ renderer.render(scene,camera); renderer.render(scene,camera); return renderer.domElement.toDataURL('image/jpeg',.9); };
  const board=()=>{ player.pos.set(RK.x+4,RK.h,RK.z+3); player.vel.set(0,0,0); __run(.5); rocketActions()[0].run(); __run(4.5); rocketActions()[0].run(); __run(.3); };
  // un conejito cerca de la plataforma
  let c=null, bd=1e9; for(const q of critters){ if(q.snake) continue; const d=Math.hypot(q.home.x-RK.x,q.home.y-RK.z); if(d<bd){ bd=d; c=q; } } o.dist=Math.round(bd); o.kind=c.kind;
  board(); camera.position.set(c.home.x+10,terrainH(c.home.x,c.home.y)+5,c.home.y+10); camera.lookAt(c.home.x,0,c.home.y); camera.updateMatrixWorld(); updateCritters(.05); updateCritters(.05);
  const cp=c.g.position.clone(); ISF.p.set(cp.x,isfGround(cp.x,cp.z,cp.y+1)+9,cp.z); R2(.3); o.cvis=c.vis;
  isfActions()[0].run(); R2(.7); o.cap=ISF.cap&&ISF.cap.kind; o.abd=!!c.abd;  R2(1.2); o.inside=c.abd?c.abd.vis===false:null; o.lab=isfActions()[0].label;
  isfActions()[0].run(); R2(.3); o.freed=!c.abd;
  // la garra agarra a otro
  isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z); stnVeh('garra'); board();
  let c2=null; bd=1e9; for(const q of critters){ if(q.snake||q===c) continue; const d=Math.hypot(q.home.x-RK.x,q.home.y-RK.z); if(d<bd){ bd=d; c2=q; } }
  camera.position.set(c2.home.x+10,terrainH(c2.home.x,c2.home.y)+5,c2.home.y+10); camera.lookAt(c2.home.x,0,c2.home.y); camera.updateMatrixWorld(); updateCritters(.05); updateCritters(.05);
  const cp2=c2.g.position.clone(); ISF.p.set(cp2.x,isfGround(cp2.x,cp2.z,cp2.y+1)+6,cp2.z-.8); R2(.3); isfActions()[0].run(); R2(2.5); o.cap2=ISF.cap&&ISF.cap.kind; keys.KeyW=true; R2(1.5); keys.KeyW=false; R2(.4);  o.hang=!!(ISF.cap&&ISF.cap.c&&ISF.cap.c.abd&&ISF.cap.c.abd.vis);
  return o; })(); })())"""))
    ok(a['cvis'] and a['cap']=='cr' and a['abd'] and a['inside'] and a['lab']=='🛸 Soltar a un animalito' and a['freed'] and a['cap2']=='cr' and a['hang'],
       'atrapar animalitos: el rayo del platillo lo sube y queda adentro (se suelta con brillitos); la garra lo lleva colgando', a)
    # 4e. etapa 4: la rápida (más veloz, turbo y estela), la minera (láser a las vetas desde el aire) y la imán (jala estrellas y cosas)
    a=json.loads(await ev("""JSON.stringify((()=>{ isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z); islandRocket.g.updateMatrixWorld(true); const o={}; coins=9000;
  for(const k of ['rapida','minera','iman']) stnBuyVeh(k,'c'); o.own=['rapida','minera','iman'].every(k=>wardrobe.own.includes('veh_'+k)); o.paid=9000-coins;
  stnTab='naves'; openFishOv('stn'); o.rows=[...ui('fishBody').querySelectorAll('.fish-row b')].map(b=>b.textContent); closeFishOv(false);
  const sh={}; for(const k of ['rapida','minera','iman']){ const S=makeShip(k); let n=0; S.g.traverse(q=>{ if(q.isMesh) n++; }); sh[k]=n; } o.parts=sh; o.drill=!!makeShip('minera').drill; o.arcs=(makeShip('iman').arcs||[]).length;
  const board=()=>{ player.pos.set(RK.x+4,RK.h,RK.z+3); player.vel.set(0,0,0); __run(.5); rocketActions()[0].run(); __run(4.5); rocketActions()[0].run(); __run(.3); };
  stnVeh('rapida'); board(); keys.Space=true; __run(1.5); keys.Space=false; keys.KeyW=true; __run(3); o.vR=+ISF.v.length().toFixed(0); keys.KeyW=false;
  const A=isfActions(); o.tl=A[0]&&A[0].label; VX.cd=0; A[0].run(); __run(1.2); o.vT=+ISF.v.length().toFixed(0); o.tl2=isfActions()[0].label; o.dis=!!isfActions()[0].disabled;
  const T=VX.trl.get(scene); o.trail=T?Array.from(T.life).filter(x=>x>0).length:0; __run(4);
  isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z); stnVeh('iman'); board(); keys.Space=true; __run(1.2); keys.Space=false; __run(.5);
  const q=islandRocket.g.position.clone(), g=isfGround(q.x+9,q.z,q.y), n0=invCount('polvo'); drAdd('polvo',3,q.x+9,g,q.z,{own:true});
  const M=isfActions(); o.ml=M[0]&&M[0].label; M[0].run(); __run(3); o.mgot=invCount('polvo')-n0; o.ml2=isfActions()[0].label; isfActions()[0].run();
  isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z);
  enterSpace('fly',{at:new THREE.Vector3(0,HOME.R+40000,0), dir:new THREE.Vector3(0,1,0), noFade:true}); const t0=Date.now()/1000; SHW.off=((Math.floor(t0/SH_P)+1)*SH_P+5-t0)*1000; __run(.5); const e0=invCount('estrella'); shSpawn(); const st=SHS.L[SHS.L.length-1]; st.p.copy(SP.pos).add(new THREE.Vector3(300,0,0)); st.v.set(0,0,-40); st.zz=null;
  __run(3); o.star=invCount('estrella')-e0; o.gone=!SHS.L.includes(st); SHW.off=0;
  stnVeh('rapida'); __run(.3); VX.cd=0; const B=spaceActions(); o.st=B[0]&&B[0].label; SP.speed=100; B[0].run(); __run(1); o.sp=Math.round(SP.speed); const TS=VX.trl.get(spaceScene); o.trailS=TS?Array.from(TS.life).filter(x=>x>0).length:0;
  exitSpace(true); __run(.3); stnVeh('minera'); const P=ASTS[0], u=new THREE.Vector3(.2,.9,.4).normalize(); enterSpace('fly',{at:P.c.clone().addScaledVector(u,P.R+200), dir:u.clone().negate(), noFade:true}); __run(4);
  o.vn=!!VN.g; const v=VN.V&&VN.V.find(x=>x.on); if(v){ const up=v.p.clone().sub(VN.S.c).normalize(); SP.pos.copy(v.p).addScaledVector(up,25); SP.speed=0; __run(.05); const L=spaceActions(); o.ll=L[0]&&L[0].label;
    const c0=invCount('polvo')+invCount('clunar'), need=astNeed(); for(let i=0;i<need;i++){ SP.pos.copy(v.p).addScaledVector(up,25); SP.speed=0; VX.lcd=0; spaceActions()[0].run(); __run(.1); if(i===0) o.lz=!!(LZM&&LZM.visible); }
    o.mined=invCount('polvo')+invCount('clunar')-c0; o.off=!v.on; }
  exitSpace(true); __run(.3); return o; })())"""))
    ok(a['own'] and a['paid']==1850 and a['rows'][3:6]==['Nave rápida','Nave minera','Nave imán'] and a['drill'] and a['arcs']==3 and len(set(a['parts'].values()))==3
       and a['vR']>=30 and a['tl']=='⚡ Turbo' and a['vT']>=45 and a['tl2']=='⚡ ¡Turbo!' and a['dis'] and a['trail']>=10
       and a['ml']=='🧲 Imán' and a['mgot']==3 and a['ml2']=='🧲 Apagar el imán' and a['star']>=1 and a['gone'] and a['st']=='⚡ Turbo' and a['sp']>400 and a['trailS']>=4
       and a['vn'] and str(a.get('ll','')).startswith('⛏ Láser (') and a.get('lz') and a.get('mined',0)>=1 and a.get('off'),
       'etapa 4: la rápida vuela más rápido con turbo y estela; la imán jala lo del piso y las estrellas fugaces; la minera pica vetas con su láser desde el aire', a)
    # 4f. etapa 4 ronda 2: autobús (5 lugares, pasajeros vuelan con él por la isla), pintora (rastros de colores) y camaleón (camuflaje); las naves de tus amigos se ven
    a=json.loads(await ev("""JSON.stringify((()=>{ isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z); islandRocket.g.updateMatrixWorld(true); const o={}; coins=9000;
  for(const k of ['autobus','pintora','camaleon']) stnBuyVeh(k,'c'); o.paid=9000-coins; stnTab='naves'; openFishOv('stn'); o.rows=[...ui('fishBody').querySelectorAll('.fish-row b')].map(b=>b.textContent).slice(6); closeFishOv(false);
  const peers=(L)=>onPeers({peers:L}); const R2=(sec)=>{ for(let i=0;i<Math.round(sec/.05);i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); } };
  const board=()=>{ player.pos.set(RK.x+4,RK.h,RK.z+3); player.vel.set(0,0,0); __run(.5); rocketActions()[0].run(); __run(4.5); rocketActions()[0].run(); __run(.3); };
  // pintora
  stnVeh('pintora'); board(); keys.Space=true; __run(1.2); keys.Space=false; const A=isfActions(); o.pl=A[0]&&A[0].label; A[0].run(); o.vx=JSON.stringify(spacePresence().vx); keys.KeyW=true; __run(2); keys.KeyW=false;
  const T=VX.trl.get(scene.uuid+'p'); o.paint=T?Array.from(T.life).filter(x=>x>0).length:0; o.pl2=isfActions()[0].label; isfActions()[0].run();
  isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z);
  // camaleón
  stnVeh('camaleon'); const S=islandRocket.ship; o.cm=!!(S&&S.cm&&S.cm.length); const h0=S.skin.color.getHSL({}).h; __run(3); o.hue=Math.abs(S.skin.color.getHSL({}).h-h0)>.005;
  board(); keys.Space=true; __run(1); keys.Space=false; const C=isfActions(); o.cl=C[0]&&C[0].label; C[0].run(); __run(2.5); o.opOwn=+islandRocket.ship.op.toFixed(2); o.cl2=isfActions()[0].label; isfActions()[0].run(); __run(2.5); o.opBack=+islandRocket.ship.op.toFixed(2);
  isfStop(); player.rk=null; plush.visible=true; ISF.ret=null; islandRocket.g.position.set(RK.x,RK.h,RK.z);
  // las naves de tus amigos: una camaleón con camuflaje (casi no se ve) y un platillo
  const P=player.pos; peers([{peer:'C', presence:{p:[P.x+30,P.y,P.z], n:'Cami', id:'camiuid', rs:'v:camaleon', vx:[0,1], rk:[5,P.x+30,P.y+20,P.z,0]}}, {peer:'D', presence:{p:[P.x-30,P.y,P.z], n:'Pla', id:'plauid', rs:'v:platillo', rk:[5,P.x-30,P.y+20,P.z,0]}}]); R2(3);
  const rem=[...mp.remotes.values()], rc=remoteRockets.get(rem.find(r=>uidOf(r)==='camiuid')), rp=remoteRockets.get(rem.find(r=>uidOf(r)==='plauid'));
  o.remK=[rc&&rc.ship&&rc.ship.kind, rp&&rp.ship&&rp.ship.kind]; o.remOp=rc&&rc.ship?+rc.ship.op.toFixed(2):null; peers([]); __run(.5);
  // autobús: 5 lugares
  stnVeh('autobus'); player.pos.set(RK.x+4,RK.h,RK.z+3); const crew=(rs)=>peers([1,2,3,4].map(i=>({peer:'S'+i, presence:{p:[RK.x,RK.h,RK.z], n:'Ami'+i, id:'seat'+i, rs:i===1?rs:'', rk:[1,0,i]}}))); crew('v:autobus'); R2(.5); o.seatBus=(rocketActions()||[{}])[0].label; crew(''); R2(.5); rkLocal(0,0,RK_LADDER_Z+.6,player.pos); player.pos.y=RK.h; player.vel.set(0,0,0); R2(.2); /* (v323: con gente adentro se ve su cohete, no tu nave: te subes por su escalera) */ o.seatRk=(rocketActions()||[{}])[0].label; peers([]); __run(.5);
  // de pasajero en el autobús de un amigo por la isla
  stnVeh('platillo'); const B=(rk)=>peers([{peer:'E', presence:{p:[RK.x,RK.h,RK.z], n:'Beto', id:'betouid', rs:'v:autobus', rk}}]); B([1,0,1]); R2(.3); player.rk={ph:'seat', t:0, seatT:Date.now()%1e9}; plush.visible=false; R2(.5);
  B([5,RK.x+40,RK.h+30,RK.z,0]); R2(.5); o.ph=player.rk&&player.rk.ph; R2(1.5); o.bpos=Math.round(player.pos.distanceTo(new THREE.Vector3(RK.x+40,RK.h+30,RK.z))); o.brk=JSON.stringify(spacePresence().rk); o.bact=rocketActions().map(x=>x&&x.label);
  B([5,RK.x+80,RK.h+20,RK.z,0]); R2(2); o.follow=Math.round(player.pos.distanceTo(new THREE.Vector3(RK.x+80,RK.h+20,RK.z))); rocketActions()[1].run(); o.out=!player.rk && plush.visible;
  peers([]); __run(.5); stnVeh(''); return o; })())"""))
    ok(a['paid']==1500 and a['rows']==['Nave autobús','Nave pintora','Nave camaleón'] and a['pl']=='🎨 Pintar' and a['vx']=='[1,0]' and a['paint']>=20 and a['pl2']=='🎨 Dejar de pintar'
       and a['cm'] and a['hue'] and a['cl']=='🦎 Camuflaje' and a['opOwn']<.3 and a['cl2']=='🦎 Quitar camuflaje' and a['opBack']>.9 and a['remK']==['camaleon','platillo'] and a['remOp'] is not None and a['remOp']<.1
       and a['seatBus']=='Subir a la nave (4/5)' and a['seatRk']=='Cohete lleno (4/4)' and a['ph']=='ibus' and a['bpos']<3 and a['brk'].startswith('[3,') and a['bact']==['🚌 Piloto: Beto','🚪 Abrir puerta'] and a['follow']<3 and a['out'],
       'etapa 4 ronda 2: la pintora deja rastros de colores; la camaleón cambia de color y se camufla (tus amigos casi no la ven); el autobús lleva 5 y sus pasajeros vuelan con él por la isla; las naves de tus amigos se ven', a)
    # 5. volver al cohete: regresan sus piezas (y sus colores)
    a=json.loads(await ev("""JSON.stringify((()=>{ stnVeh(''); const R=makeRocket(); rkSkin(R,'v:garra'); const n1=R.g.children.length; rkSkin(R,''); const n2=R.g.children.length;
      return {veh:wardrobe.veh, my:!!myRocket.ship, isl:!!islandRocket.ship, n1, n2, base:R.base.every(c=>c.parent===R.g), fl:R.flames.children.length}; })())"""))
    ok(a['veh']=='' and not a['my'] and not a['isl'] and a['n2']>a['n1'] and a['base'] and a['fl']==2, 'volver al cohete: regresan todas sus piezas', a)
    # 6. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Naves'), txl('Platillo volador'), txl('Nave garra'), txl('Subir a la nave'), txl('🚪 Abrir puerta'), txl('Nave rápida'), txl('⛏ Láser (1/3)'), txl('🧲 Imán'), txl('Nave autobús'), txl('🎨 Pintar'), txl('🦎 Camuflaje'), txl('🚌 Piloto: Beto')]; I18N.set('es'); return r; })())"""))
    ok(a==['Ships','Flying saucer','Claw ship','Board the ship','🚪 Open door','Fast ship','⛏ Laser (1/3)','🧲 Magnet','Bus ship','🎨 Paint','🦎 Camouflage','🚌 Pilot: Beto'], 'en inglés', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
