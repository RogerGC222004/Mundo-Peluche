# v290 (ronda C): el cinturón de asteroides alrededor de la Isla Peluche: rocas que flotan (el cohete rebota), 7 rocas gigantes donde
# aterrizas (gravedad baja, sin lagos), vetas que brillan (polvo de estrella y cristal lunar) que se pican con tu pico y vuelven a salir
# al día siguiente (cada quien las suyas), se venden con el Topo o con Cometín, y el cinturón sale en el mapa del espacio.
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
    pg.on("console",lambda m: errs.append(m.text) if m.type=='warning' and ('cinturon' in m.text or 'estacion' in m.text or 'especiales' in m.text) else None)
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
    # 1. los asteroides: 7 alrededor de la isla (a unos 30 km), de 1.3 a 3 km de ancho, sin lagos ni bichitos; las rocas chicas no se les enciman
    a=json.loads(await ev("""JSON.stringify((()=>{ const A=ASTS; enterSpace('fly'); __run(.5); const q=new THREE.Vector3(); let lake=0; for(const P of A){ surfPrep(P); for(let i=0;i<40;i++){ q.set(Math.random()-.5,Math.random()-.5,Math.random()-.5).normalize(); if(liquidR(P,q)>-1e8) lake++; } }
      let over=0; for(const r of BLT.rocks) for(const P of A) if(Math.hypot(r.x-P.c.x,r.y-P.c.y,r.z-P.c.z)<P.R*1.5+r.r) over++;
      return {n:A.length, d:A.map(P=>Math.round(P.c.length())), R:A.map(P=>P.R), ast:A.every(P=>P.ast && planetByKey(P.key)===P && nearbyPlanets(SP.pos).includes(P)), lake, sp:A.map(P=>speciesOf(P).length).reduce((a,b)=>a+b,0), over, rocks:BLT.rocks.length}; })())"""))
    ok(a['n']==7 and all(26000<d<34000 for d in a['d']) and min(a['R'])>=600 and max(a['R'])<=1500 and a['ast'] and a['lake']==0 and a['sp']==0 and a['over']==0 and a['rocks']>=1000,
       'los asteroides: 7 alrededor de la isla (a unos 30 km), de 1.3 a 3 km de ancho, sin lagos; las rocas que flotan no se les enciman', a)
    # 2. en el espacio: el cinturón es un solo dibujo (menos rocas en calidad baja) y su polvito se ve de lejos
    a=json.loads(await ev("""JSON.stringify((()=>{ __run(.3); const o={vis:BLT.mesh.visible, n:BLT.mesh.count, dust:BLT.dust.visible, op:+BLT.dust.material.opacity.toFixed(2), calls:__draw()};
      settings.quality='max'; __run(.1); o.nMax=BLT.mesh.count; settings.quality='low'; __run(.1); o.nLow=BLT.mesh.count; return o; })())"""))
    ok(a['vis'] and a['n']==550 and a['dust'] and a['op']>.1 and a['calls']<70 and a['nMax']>a['nLow']==550, 'en el espacio: el cinturón se ve (un solo dibujo, menos rocas en calidad baja) con su polvito', a)
    # 3. el cohete no atraviesa las rocas: rebota y frena; entre las rocas vas más despacio
    a=json.loads(await ev("""JSON.stringify((()=>{ const r=BLT.bins.flat().find(b=>b.r>60); SP.pos.set(r.x,r.y,r.z).add(new THREE.Vector3(r.r*.3,0,0)); SP.speed=900; SP.q.identity(); __run(.1);
      const d=Math.hypot(SP.pos.x-r.x,SP.pos.y-r.y,SP.pos.z-r.z); return {d:Math.round(d), r:Math.round(r.r), sp:Math.round(SP.speed), vIn:Math.round(spVmax(5000)), vOut:Math.round((SP.pos.set(0,20000,0),spVmax(20000)))}; })())"""))
    ok(a['d']>=a['r'] and a['sp']<=60 and a['vIn']<=500 and a['vOut']>5000, 'el cohete rebota en las rocas del cinturón y entre ellas vas despacito', a)
    # 4. llegar a un asteroide: entras como a un planeta, desde ahí se ve lejísimos (la isla y las rocas en el cielo) y salen sus vetas
    a=json.loads(await ev("""JSON.stringify((()=>{ const A=ASTS[1]; window.__A=A; const out=A.c.clone().sub(HOME.c).normalize(); SP.pos.copy(A.c).addScaledVector(out,A.R+3000); SP.speed=0; spCheckT=0; __run(1);
      const d=SP.pos.clone().sub(A.c).normalize(); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().negate()); keys.KeyW=true; const ph=[]; let note='';
      __run(30,i=>{ if(ATM.ph && ph[ph.length-1]!==ATM.ph) ph.push(ATM.ph); if(SURF.on && ATM.ph==='' && SP.nearD<400) return true; }); keys.KeyW=false; SP.speed=0; __run(.3);
      return {ph, ast:!!(SURF.S&&SURF.S.ast), fog:Math.round(spaceScene.fog.far), far:Math.round(camera.far), home:!!(HOME.mesh&&HOME.mesh.visible), belt:BLT.mesh.visible, vn:VN.V&&VN.V.length, glow:VN.glow.geometry.drawRange.count, hud:ui('spTxt').textContent, calls:__draw()}; })())"""))
    ok(a['ph'][:3]==['in','hold','clear'] and a['ast'] and a['fog']>=150000 and a['far']>150000 and a['home'] and a['belt'] and a['vn']==7 and a['glow']==7 and '💎 7' in a['hud'] and a['calls']<170,
       'llegar a un asteroide: entras como a un planeta, ves la isla y el cinturón en el cielo, y salen sus 7 vetas (la barra dice qué tan lejos)', a)
    # 5. aterrizar: si hay vetas cerca, bajas junto a ellas
    a=json.loads(await ev("""JSON.stringify((()=>{ const S=SURF.S, v=VN.V[0], t=new THREE.Vector3(1,0,0).addScaledVector(v.d,-v.d.x).normalize(), dd=v.d.clone().addScaledVector(t,450/S.R).normalize();
      SP.pos.copy(S.c).addScaledVector(dd,surfR(S,dd)+250); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),t); SURF.chk=0; surfStream(dd,true); __run(.5); const arrow=/[⬆↗➡↘⬇↙⬅↖]/.test(ui('spTxt').textContent);
      startVLand(); __run(16,()=>{ if(!SP.anim) return true; }); __run(.5); let bd=1e9; for(const v of VN.V) bd=Math.min(bd,SP.pos.distanceTo(v.p)); return {arrow, mode:SP.mode, park:!!SP.rocketAt, bd:Math.round(bd), visited:!!visitedPl[__A.key], calls:__draw()}; })())"""))
    ok(a['arrow'] and a['mode']=='walk' and a['park'] and a['bd']<30 and a['visited'] and a['calls']<170, 'aterrizar: la barra señala hacia las vetas y el cohete baja junto a ellas', a)
    # 6. gravedad baja: saltas mucho más alto que en un planeta
    a=json.loads(await ev("""JSON.stringify((()=>{ keys.Space=true; let mx=0; __run(4,()=>{ mx=Math.max(mx,SP.hv); if(SP.hv>0) keys.Space=false; }); keys.Space=false; __run(1); return {jump:+mx.toFixed(2), ground:SP.hv}; })())"""))
    ok(a['jump']>4 and a['ground']==0, 'gravedad baja: en un asteroide saltas mucho más alto (y vuelves a caer)', a)
    # 7. picar una veta: el pico en la mano, unos golpes y sale polvo de estrella o cristal lunar; la veta se apaga
    a=json.loads(await ev("""JSON.stringify((()=>{ const S=SURF.S, v=VN.V[2]; const side=new THREE.Vector3(1,0,0).addScaledVector(v.d,-v.d.x).normalize(), pd=v.d.clone().addScaledVector(side,2.2/S.R).normalize();
      SP.pos.copy(S.c).addScaledVector(pd,surfR(S,pd)); SP.up.copy(pd); SP.face.copy(side).negate(); SP.camFwd.copy(side).negate(); SURF.chk=0; __run(.4);
      const o={pick:!!(plush.userData.mg&&plush.userData.mg.pick&&plush.userData.mg.pick.visible), labs:[]}; const n0=invCount('polvo')+invCount('clunar');
      for(let k=0;k<8;k++){ const a=spaceActions()[0]; o.labs.push(a&&a.label); if(!a||!/^Picar/.test(a.label)) break; a.run(); __run(.6); }
      o.got=invCount('polvo')+invCount('clunar')-n0; o.on=v.on; o.saved=JSON.parse(localStorage.getItem('mundoPelucheAsteroides')||'{"got":[]}').got.includes(v.k); o.glow=VN.glow.geometry.drawRange.count; o.hud=ui('spTxt').textContent; return o; })())"""))
    ok(a['pick'] and a['labs'][0]=='Picar veta brillante (0/4)' and a['labs'][3]=='Picar veta brillante (3/4)' and a['got']>=1 and not a['on'] and a['saved'] and a['glow']==6 and '💎 6' in a['hud'],
       'picar: con el pico en la mano, 4 golpes (pico de madera) y sale polvo de estrella o cristal lunar; la veta se apaga para ti', a)
    # 8. mejor pico = menos golpes; con el inventario lleno no se pica; al día siguiente las vetas vuelven a salir
    a=json.loads(await ev("""JSON.stringify((()=>{ mine.pick=3; const o={need:astNeed()}; mine.pick=0; const v=VN.V[3]; SP.pos.copy(v.p).addScaledVector(SP.up,0); __run(.1);
      const bak=INV.slice(); for(let i=0;i<INV.length;i++) INV[i]={k:'mi:carbon',n:99}; o.full=spaceActions()[0].label; for(let i=0;i<INV.length;i++) INV[i]=bak[i]; invChanged();
      astSave.d='2000-1-1'; VN.day='ayer'; VN.t=0; __run(.2); o.back=VN.V[2].on; o.glow=VN.glow.geometry.drawRange.count; return o; })())"""))
    ok(a['need']==2 and a['full']=='Tu inventario está lleno' and a['back'] and a['glow']==7, 'con mejor pico, menos golpes; con el inventario lleno no se pica; al día siguiente vuelven a salir', a)
    # 9. vender: el Topo y Cometín (pestaña «Vender») compran el polvo de estrella (8) y el cristal lunar (30)
    a=json.loads(await ev("""JSON.stringify((()=>{ exitSpace(true); __run(.3); for(const k of ['polvo','clunar']) invTake(k,invCount(k)); invAdd('polvo',4); invAdd('clunar',2);
      const o={sell:[ITEMS.polvo.sell,ITEMS.clunar.sell]}; mineTab='sell'; openFishOv('mine'); o.topo=ui('fishSay').textContent; closeFishOv(false);
      stnTab='vender'; openFishOv('stn'); o.com=ui('fishSay').textContent; o.tabs=[...ui('fishBody').querySelectorAll('.chip')].map(c=>c.textContent); const c0=coins; ui('fishBody').querySelector('.fish-all').click(); o.paid=coins-c0; o.left=invCount('polvo')+invCount('clunar'); closeFishOv(false); stnTab='cosas'; return o; })())"""))
    ok(a['sell']==[8,30] and '92' in a['topo'] and '92' in a['com'] and a['tabs']==['Mascotas','Cosas','Trajes','Cohetes','Naves','Vender'] and a['paid']==92 and a['left']==0,
       'vender: el Topo y Cometín (pestaña «Vender») compran el polvo de estrella (8) y el cristal lunar (30)', a)
    # 10. el mapa del espacio: el cinturón (con su nombre) y el asteroide que visitaste
    a=json.loads(await ev("""JSON.stringify((()=>{ openMapBtn(); spmSet(true); spmFit(); drawMap(true); const B=spmBox(); const o={w:Math.round(B.x1-B.x0), list:spmList().map(e=>e.P.key), bar:[...ui('spmBar').querySelectorAll('span')].map(s=>s.textContent)}; closeMap(); return o; })())"""))
    ok(a['w']>60000 and 'ast1' in a['list'] and 'Asteroide Chispa' in a['bar'], 'el mapa del espacio muestra el cinturón y el asteroide que visitaste (se puede viajar a él)', a)
    # 11. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Polvo de estrella'), txl('Cristal lunar'), txl('Picar veta brillante (1/4)'), txl('¡Miau! ¡Cómo brillan! Te doy 60 monedas por todo.'), txl('Cinturón de asteroides')]; I18N.set('es'); return r; })())"""))
    ok(a==['Stardust','Moon crystal','Mine shiny vein (1/4)',"Meow! So shiny! I'll give you 60 coins for everything.",'Asteroid belt'], 'en inglés', a)
    e=[x for x in errs if 'WebGL' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
