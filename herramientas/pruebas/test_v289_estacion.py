# v289: la estación espacial (en el espacio cerca de la isla; adentro un cuarto redondo con Cometín y su puesto de canje),
# la lluvia de estrellas (cada 30 min, 10 min; estrellas en el espacio que atrapas con el cohete y 3 que caen en la isla, con aviso,
# «👀 Ver» y ⭐ en el mapa; cada quien agarra cada una), Estrellita (mascota con estela) y el jetpack (mantén «Saltar»; combustible).
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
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
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__SH=s=>{ const t=Date.now()/1000, x=t%1800; SHW.off=-(x-s)*1000; }; __SH(1200); return 1; })()""")
    # 1. la estación en el espacio
    a=json.loads(await ev("""(()=>{ const o={}; enterSpace('fly'); __run(.2); o.vis=!!STN.g && STN.g.visible; const d=HOME.c.clone().sub(STN.c).normalize(); SP.pos.copy(STN.c).addScaledVector(d,STN.R+60); SP.q.setFromUnitVectors(_y1,d.clone().negate()); SP.speed=0; __run(.2);
      o.act=(spaceActions()||[]).map(a=>a&&a.label); renderSpaceHud(true); o.hud=ui('spTxt').textContent; SP.speed=200; __run(1); o.dist=+SP.pos.distanceTo(STN.c).toFixed(1); o.calls=(()=>{ camera.position.copy(STN.c).add(new THREE.Vector3(0,20,90)); camera.up.set(0,1,0); camera.lookAt(STN.c); camera.updateMatrixWorld(); renderer.info.reset(); renderer.render(spaceScene,camera); return renderer.info.render.calls; })(); return JSON.stringify(o); })()"""))
    ok(a['vis'] and a['act'][0]=='🛰️ Entrar a la estación' and 'Estación espacial' in a['hud'] and a['dist']>=26+4, 'en el espacio la estación está cerca de la isla: «Entrar a la estación» al acercarte, sale en el letrero y no la atraviesas', a)
    # 2. adentro
    r=json.loads(await ev("""(()=>{ const o={}; stnGo(); __run(.3); o.in=stnIn(player.pos) && !SP.on; o.g=groundAt(player.pos.x,player.pos.z,player.pos.y+.5)===STN_Y; o.rain=precipCovers(player.pos.x,player.pos.y+2,player.pos.z);
      o.hatch=(stnActions()||[]).map(a=>a&&a.label); player.pos.set(STN.X+STN_DESK.x,STN_Y,STN.Z+STN_DESK.z+2); o.desk=(stnActions()||[]).map(a=>a&&a.label);
      player.pos.set(STN.X,STN_Y,STN.Z); player.facing=0; let mx=0; __run(3,()=>{ touchMove(0,1); mx=Math.max(mx,Math.hypot(player.pos.x-STN.X,player.pos.z-STN.Z)); }); touchMove(0,0); o.wall=+mx.toFixed(2); o.stay=stnIn(player.pos) && Math.abs(player.pos.y-STN_Y)<.2;
      camera.position.set(STN.X,STN_Y+2.2,STN.Z+7.5); camera.up.set(0,1,0); camera.lookAt(STN.X,STN_Y+1.4,STN.Z); camera.updateMatrixWorld(); __run(.1); renderer.info.reset(); renderer.render(scene,camera); o.calls=renderer.info.render.calls; o.sky='#'+scene.background.getHexString(); return JSON.stringify(o); })()""".replace("touchMove(0,1)","(stick.y=-1,stick.x=0)").replace("touchMove(0,0)","(stick.y=0)")))
    ok(r['in'] and r['g'] and r['rain']=='all' and r['hatch']==['🚀 Subir al cohete','Volver a la isla'] and r['desk']==['⭐ Canjear estrellas',None], 'al entrar caminas en su cuarto (piso propio, sin lluvia); junto a la escotilla: «Subir al cohete» / «Volver a la isla»; en el puesto: «Canjear estrellas»', r)
    ok(r['wall']<9.6 and r['stay'], 'las paredes no te dejan salir del cuarto', r)
    # 3. el canje con Cometín
    c=json.loads(await ev("""(()=>{ const o={}; invAdd('estrella',30); openFishOv('stn'); const bt=()=>[...ui('fishBody').querySelectorAll('button')].map(b=>[b.textContent,b.disabled]); o.poor=bt(); o.title=ui('fishTitle').textContent;
      invAdd('estrella',75); renderFishOv(); [...ui('fishBody').querySelectorAll('button')][0].click(); [...ui('fishBody').querySelectorAll('button')][1].click(); o.after=bt(); o.left=invCount('estrella'); o.pet=pets.eq; o.jp=[espOwns('jetpack'), INV.some(S=>S&&S.k==='es:jetpack')];
      o.shop=SHOP.filter(it=>it.cat==='especiales' && !it.hide).some(it=>it.id==='es_jetpack'); closeFishOv(); return JSON.stringify(o); })()"""))
    ok(c['title'].startswith('Cometín') and c['poor']==[['Canjear · 40 ⭐',True],['Canjear · 60 ⭐',True]], 'Cometín: Estrellita por 40 estrellas y el jetpack por 60 (con 30 todavía no te alcanza)', c)
    ok(c['after']==[['Contigo ✓',True],['En tu inventario ✓',True]] and c['left']==5 and c['pet']=='pt_estrellita' and c['jp']==[True,True], 'canjeas: Estrellita ya vuela contigo y el jetpack está en tu inventario (te quedan 5 estrellas)', c)
    # 4. salir
    x=json.loads(await ev("""(()=>{ stnLeave(); __run(.2); return JSON.stringify([SP.on, SP.mode, +SP.pos.distanceTo(STN.c).toFixed(0), !!STN.room.visible]); })()"""))
    ok(x[0] and x[1]=='fly' and 50<x[2]<80, '«Subir al cohete» te deja volando junto a la estación', x)
    # 5. lluvia de estrellas en el espacio
    s=json.loads(await ev("""(()=>{ const o={}; __SH(30); const n0=invCount('estrella'), l0=LG.s.estrella|0; SP.speed=0; __run(4); o.on=shState().on; o.chip=[!ui('shChip').hidden, ui('shT').textContent]; o.n=SHS.L.length;
      const s0=SHS.L[0]; s0.p.copy(SP.pos); s0.v.set(0,0,0); s0.zz=null; __run(.1); o.got=invCount('estrella')-n0; o.lg=(LG.s.estrella|0)-l0; o.note=ui('toast').textContent; return JSON.stringify(o); })()"""))
    ok(s['on'] and s['chip'][0] and s['chip'][1].startswith('9:') and s['n']>=1, 'cuando llueve: el chip 🌠 dice cuánto falta y las estrellas fugaces cruzan cerca de tu cohete', s)
    ok(s['got']==1 and s['lg']==1 and 'Atrapaste una estrella' in s['note'], 'tocas una con el cohete: la atrapas (a tu inventario y cuenta para el logro)', s)
    # 6. estrellas que caen en la isla
    i=json.loads(await ev("""(()=>{ const o={}; exitSpace(true); __SH(120.2); __run(.2); const Q=SHW.isl[0]; o.note=[!ui('sfNote').hidden, ui('sfTxt').textContent, !ui('sfSee').hidden]; ui('sfSee').click(); o.view=!!SHW.view;
      __SH(126); __run(.3); const sp=Q.spot; o.spot=[sp.y>SEA_Y+.5, waterSurfaceY(sp.x,sp.z)<sp.y, typeof sp.place]; o.map=(()=>{ openMapBtn(); drawMap(true); const has=pillRects.length>0; closeMap(); return has; })();
      const n0=invCount('estrella'); player.pos.set(sp.x+.5,sp.y,sp.z); __run(.2); o.got=invCount('estrella')-n0; o.hid=!Q.G.visible; o.saved=JSON.parse(localStorage.getItem('mundoPelucheEstrellas'));
      player.pos.set(sp.x+.5,sp.y,sp.z); __run(.2); o.again=invCount('estrella')-n0; __SH(305); __run(.3); o.second=!!SHW.isl[1].G && SHW.isl[1].G.visible; return JSON.stringify(o); })()"""))
    ok(i['note'][0] and 'Cayó una estrella fugaz cerca de' in i['note'][1] and i['note'][2] and i['view'], 'al caer una en la isla sale el aviso con «👀 Ver» (la cámara la sigue)', i)
    ok(all(i['spot'][:2]) and i['got']==1 and i['hid'] and i['saved']['g']==[0] and i['again']==1 and i['second'], 'cae en tierra (no en el agua); la agarras una vez y se guarda; a los 3 min cae la siguiente', i)
    # 7. sin lluvia
    q=json.loads(await ev("""(()=>{ __SH(1000); __run(.3); return JSON.stringify([shState().on, ui('shChip').hidden, SHW.isl.length, SHS.L.length]); })()"""))
    ok(q==[False,True,0,0], 'sin lluvia: no hay chip ni estrellas (las de la isla se quitan 5 min después de la lluvia)', q)
    # 8. el jetpack
    j=json.loads(await ev("""(()=>{ const o={}; player.pos.set(60,terrainH(60,60),60); player.vel.set(0,0,0); player.grounded=true; selectedSlot=INV.findIndex(S=>S&&S.k==='es:jetpack'); holding=true; applyHeld(); __run(.3); o.held=espMine(); o.parts=plush.userData.espParts.reduce((n,g)=>n+(g.children?g.children.length:0),0); o.btn=espAction();
      touchHold.up=true; jump(); let top=0, thr=false, pres=null; __run(4,()=>{ const h=player.pos.y-terrainH(player.pos.x,player.pos.z); top=Math.max(top,h); if(ESP.jpThr){ thr=true; if(!pres) pres=espPres(); } }); o.top=+top.toFixed(1); o.thr=thr; o.eo=pres&&pres.length===13&&pres[12]; o.fuel=+ESP.jpFuel.toFixed(2); o.bar=!ui('jpFuel').hidden;
      touchHold.up=false; let vmin=0; __run(4,()=>{ if(!player.grounded) vmin=Math.min(vmin,player.vy); }); o.vmin=+vmin.toFixed(1); __run(3); o.fuel2=+ESP.jpFuel.toFixed(2);
      const I=FI[0]; player.pos.set(I.x+I.R+4,terrainH(I.x+I.R+4,I.z),I.z); player.grounded=true; ESP.jpFuel=1; touchHold.up=true; jump(); let top2=0; __run(2,()=>{ top2=Math.max(top2,player.pos.y-terrainH(player.pos.x,player.pos.z)); }); touchHold.up=false; __run(3); o.fi=+top2.toFixed(1);
      return JSON.stringify(o); })()"""))
    ok(j['held']=='jetpack' and j['parts']>=5 and j['btn'] is None and j['bar'], 'el jetpack en tu espalda (sin botón aparte; su barrita de combustible junto a «Saltar»)', j)
    ok(j['thr'] and 10<j['top']<16.5 and j['eo']==1 and j['fuel']<.3, 'mantener «Saltar» te eleva (hasta unos 13 m, se gasta el combustible; tus amigos ven el fuego)', j)
    ok(j['vmin']>=-3.5 and j['fuel2']==1 and j['fi']<4, 'al soltar bajas despacito; en el piso se recarga; junto a una isla flotante no sube (es para el arco)', j)
    # 9. Estrellita, presencia y logro
    e=json.loads(await ev("""(()=>{ const o={}; holding=false; applyHeld(); const n0=ESPS.L.length; __run(1.5); petsUpdate(.05,clock.elapsedTime); for(let k=0;k<20;k++) petsUpdate(.05,clock.elapsedTime+k*.05); o.spk=ESPS.L.length>n0; o.pet=!!myPet.inst && myPet.inst.spec.k==='star';
      o.idx=PETS.findIndex(p=>p.id==='pt_estrellita')===PETS.length-1; o.pres=JSON.stringify(petPresence()); const r={obj:new THREE.Group()}; espParse(r,{eo:[0,0,0,0,0,1,0,0,1,0,0,0,1]}); o.remote=[r.eoBl, r.eoPaint, r.eoJp];
      o.logro=LOGROS.some(L=>L[0]==='estrellas' && L[3][1]===50); o.item=[ITEMS.estrella && ITEMS.estrella.name, itStack('estrella')]; return JSON.stringify(o); })()"""))
    ok(e['pet'] and e['spk'] and e['idx'], 'Estrellita vuela contigo y va dejando estrellitas', e)
    ok(e['remote']==[True,True,True] and e['logro'] and e['item']==['Estrella fugaz',True], 'los amigos ven tu globo, tu brocha y el fuego del jetpack (antes el globo y la brocha no se veían); logro «Cazaestrellas» (50 = plata)', e)
    # 10. mapa del espacio: la estación (y viajar a ella)
    sm=json.loads(await ev("""(()=>{ openMapBtn(); ui('mapBook').click(); const chips=[...ui('spmBar').children].map(b=>b.dataset.k); spmCenter('estacion',true); drawMap(true); const [x,y]=spmToS(STN.c.x,STN.c.z); spmTap(x,y,true); const o=[chips.slice(0,2), VIEW.map]; return JSON.stringify(o); })()"""))
    await pg.wait_for_timeout(900)
    sm2=json.loads(await ev("JSON.stringify([stnIn(player.pos), SP.on])"))
    ok(sm[0]==['home','estacion'] and sm[1]==False and sm2==[True,False], 'en el mapa del espacio está la estación (en la barrita) y tocarla te lleva', [sm,sm2])
    ok(r['calls']<120 and a['calls']<200, 'dibujos: adentro de la estación %d, en el espacio junto a ella %d'%(r['calls'],a['calls']), [r['calls'],a['calls']])
    await ev("I18N.set('en'); 1"); await pg.wait_for_timeout(300)
    en=json.loads(await ev("JSON.stringify([I18N.t('🛰️ Entrar a la estación'), I18N.t('⭐ Canjear estrellas'), I18N.t('Estrella fugaz')])"))
    await ev("I18N.set('es'); 1")
    ok(en==['🛰️ Enter the station','⭐ Trade stars','Shooting star'], 'en inglés', en)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
