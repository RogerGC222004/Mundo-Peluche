# v296: naves espaciales, etapa 2 (idea de Roger): el platillo volador y la nave garra se compran con el Michi galáctico (monedas, estrellas o anuncios)
# y se escogen en lugar del cohete: en la plataforma de la isla te subes por la compuerta de abajo, despegan, vuelan planas, aterrizan y se estacionan;
# volando en la atmósfera de un planeta puedes abrir la compuerta y bajar flotando (de pasajero, también en pleno espacio).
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
      o.open=+(-islandRocket.door.rotation.y).toFixed(2); o.beam=islandRocket.ship.beam.visible; __run(3); o.ph=player.rk&&player.rk.ph; o.hid=!plush.visible; o.closed=+(-islandRocket.door.rotation.y).toFixed(2);
      const B=rocketActions(); B[0].run(); __run(9); o.mode=SP.on&&SP.mode; o.tilt=+myRocket.ship.body.rotation.x.toFixed(2); return o; })())"""))
    ok(a['lab']=='Subir a la nave' and a['open']>1.5 and a['beam'] and a['ph']=='seat' and a['hid'] and a['closed']<.1 and a['mode']=='fly' and a['tilt']<-1.4,
       'en la isla: la compuerta se abre con su rayo, te sube, se cierra, despegas y en el espacio la nave vuela plana', a)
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
    # 5. volver al cohete: regresan sus piezas (y sus colores)
    a=json.loads(await ev("""JSON.stringify((()=>{ stnVeh(''); const R=makeRocket(); rkSkin(R,'v:garra'); const n1=R.g.children.length; rkSkin(R,''); const n2=R.g.children.length;
      return {veh:wardrobe.veh, my:!!myRocket.ship, isl:!!islandRocket.ship, n1, n2, base:R.base.every(c=>c.parent===R.g), fl:R.flames.children.length}; })())"""))
    ok(a['veh']=='' and not a['my'] and not a['isl'] and a['n2']>a['n1'] and a['base'] and a['fl']==2, 'volver al cohete: regresan todas sus piezas', a)
    # 6. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Naves'), txl('Platillo volador'), txl('Nave garra'), txl('Subir a la nave'), txl('🚪 Abrir puerta')]; I18N.set('es'); return r; })())"""))
    ok(a==['Ships','Flying saucer','Claw ship','Board the ship','🚪 Open door'], 'en inglés', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
