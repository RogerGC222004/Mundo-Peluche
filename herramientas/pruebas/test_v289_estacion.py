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
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, cons:'siempre', wxMsg:false, weather:false}));")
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
    a2=json.loads(await ev("JSON.stringify([!!stnSolid(stnToLocal(SP.pos,new THREE.Vector3()),0), Math.round(STN.c.distanceTo(HOME.c)-HOME.R)])"))
    ok(a['vis'] and a['act'][0]=='🛰️ Entrar al hangar' and 'Estación espacial' in a['hud'] and not a2[0] and 3000<a2[1]<4000 and a['calls']<40, 'v290: la estación grande flota arriba de la isla: «Entrar al hangar» al acercarte, sale en el letrero y no la atraviesas', [a,a2])
    # 2. adentro
    # (v295c: para contar los dibujos, el Perrito galáctico se queda quieto en su lugar de siempre; antes, según dónde corría, a veces se pasaba del límite)
    r=json.loads(await ev("""(()=>{ const o={}; stnGo(); __run(.3); o.in=stnIn(player.pos) && !SP.on; o.g=groundAt(player.pos.x,player.pos.z,player.pos.y+.5)===STN_Y; o.rain=precipCovers(player.pos.x,player.pos.y+2,player.pos.z);
      o.hatch=(stnActions()||[]).map(a=>a&&a.label); player.pos.set(STN.X+STN_DESK.x,STN_Y,STN.Z+STN_DESK.z+2); o.desk=(stnActions()||[]).map(a=>a&&a.label);
      player.pos.set(STN.X,STN_Y,STN.Z); player.facing=0; let mx=0; __run(3,()=>{ touchMove(0,1); mx=Math.max(mx,Math.hypot(player.pos.x-STN.X,player.pos.z-STN.Z)); }); touchMove(0,0); o.wall=+mx.toFixed(2); o.stay=stnIn(player.pos) && Math.abs(player.pos.y-STN_Y)<.2;
      if(DOG.inst){ DOG.inst.x=STN.X+2; DOG.inst.z=STN.Z+3; DOG.path=[]; DOG.wait=99; } camera.position.set(STN.X,STN_Y+2.2,STN.Z+7.5); camera.up.set(0,1,0); camera.lookAt(STN.X,STN_Y+1.4,STN.Z); camera.updateMatrixWorld(); __run(.1); renderer.info.reset(); renderer.render(scene,camera); o.calls=renderer.info.render.calls; DOG.wait=0; o.sky='#'+scene.background.getHexString(); return JSON.stringify(o); })()""".replace("touchMove(0,1)","(stick.y=-1,stick.x=0)").replace("touchMove(0,0)","(stick.y=0)")))
    ok(r['in'] and r['g'] and r['rain']=='all' and r['hatch']==[None,None] and r['desk']==['⭐ Canjear estrellas',None], 'al entrar caminas en su cuarto (piso propio, sin lluvia); junto a la puerta ya no sale «Volver a la isla» (v295); en el puesto: «Canjear estrellas»', r)
    w=json.loads(await ev("""JSON.stringify((()=>{ const P=new THREE.Vector3(), t=(x,z)=>{ P.set(STN.X+x,STN_Y,STN.Z+z); stnKeepIn(P); return [+(P.x-STN.X).toFixed(1),+(P.z-STN.Z).toFixed(1)]; };
      return {lado:t(14,0), puerta:t(0,14), hangar:t(-30,60), campo:t(0,HG.Z1+6), fuera:t(60,60), g:[groundAt(STN.X,STN.Z+50,STN_Y+.5)===STN_Y, groundAt(STN.X,STN.Z+14,STN_Y+.5)===STN_Y]}; })())"""))
    ok(r['stay'] and abs(w['lado'][0])<9.3 and w['puerta']==[0,14] and w['hangar']==[-30,60] and w['campo'][1]<99.5 and abs(w['fuera'][0])<45 and all(w['g']), 'las paredes no te dejan salir; por la puerta vas al pasillo y al hangar; el campo de fuerza del túnel no te deja pasar', [r['wall'],w])
    # 3. el canje con el Michi galáctico (v291: antes Cometín; las mascotas en su pestaña)
    c=json.loads(await ev("""(()=>{ const o={}; invAdd('estrella',30); stnTab='mascotas'; openFishOv('stn'); const bt=()=>[...ui('fishBody').querySelectorAll('.sbtn')].map(b=>[b.textContent,b.disabled]); o.poor=bt(); o.title=ui('fishTitle').textContent;
      stnTab='cosas'; renderStnOv(); o.poor2=bt(); invAdd('estrella',75); stnTab='mascotas'; renderStnOv(); [...ui('fishBody').querySelectorAll('.sbtn')][0].click(); o.afterPet=bt();
      stnTab='cosas'; renderStnOv(); [...ui('fishBody').querySelectorAll('.sbtn')][0].click(); o.after=bt(); o.left=invCount('estrella'); o.pet=pets.eq; o.jp=[espOwns('jetpack'), INV.some(S=>S&&S.k==='es:jetpack')];
      o.shop=SHOP.filter(it=>it.cat==='especiales' && !it.hide).some(it=>it.id==='es_jetpack'); closeFishOv(); return JSON.stringify(o); })()"""))
    ok(c['title'].startswith('Michi galáctico') and c['poor']==[['Canjear · 40 ⭐',True],['Canjear · 50 ⭐',True]] and c['poor2']==[['Canjear · 60 ⭐',True]], 'Michi galáctico: Estrellita (40) y el Perrito galáctico (50) en «Mascotas», el jetpack (60) en «Cosas» (con 30 todavía no te alcanza)', c)
    ok(c['afterPet'][0]==['Contigo ✓',True] and c['after']==[['En tu inventario ✓',True]] and c['left']==5 and c['pet']=='pt_estrellita' and c['jp']==[True,True], 'canjeas: Estrellita ya vuela contigo y el jetpack está en tu inventario (te quedan 5 estrellas)', c)
    # 4. salir
    x=json.loads(await ev("""(()=>{ const o={}; hgCall(1); hgPadAt(1,player.pos).z-=6; __run(.2); o.a=(stnActions()||[]).map(a=>a&&a.label); stnActions()[0].run(); o.b=(stnActions()||[]).map(a=>a&&a.label); stnActions()[0].run();
      __run(15,()=>SP.on); __run(.2); o.on=SP.on; o.mode=SP.mode; o.z=Math.round(stnToLocal(SP.pos,new THREE.Vector3()).z); o.room=!!STN.room.visible; o.solo=STN.solo; return JSON.stringify(o); })()"""))
    ok(x['a'][0]=='🚀 Subir a mi cohete' and x['b'][0]=='¡Despegar!' and x['on'] and x['mode']=='fly' and 160<x['z']<230 and not x['room'] and not x['solo'], 'v290: en el hangar subes a tu cohete, despegas y sales volando por el túnel (sin pantalla negra) a un lado de la estación', x)
    # 5. lluvia de estrellas en el espacio
    s=json.loads(await ev("""(()=>{ const o={}; __SH(30); const n0=invCount('estrella'), l0=LG.s.estrella|0; SP.speed=0; __run(4); o.on=shState().on; o.chip=[!ui('shChip').hidden, ui('shT').textContent]; o.n=SHS.L.length;
      const s0=SHS.L[0]; s0.p.copy(SP.pos); s0.v.set(0,0,0); s0.zz=null; __run(.1); o.got=invCount('estrella')-n0; o.lg=(LG.s.estrella|0)-l0; o.note=ui('toast').textContent; return JSON.stringify(o); })()"""))
    ok(s['on'] and s['chip'][0] and s['chip'][1].startswith('9:') and s['n']>=1, 'cuando llueve: el chip 🌠 dice cuánto falta y las estrellas fugaces cruzan cerca de tu cohete', s)
    ok(s['got']==1 and s['lg']==1 and 'Atrapaste una estrella' in s['note'], 'tocas una con el cohete: la atrapas (a tu inventario y cuenta para el logro)', s)
    d=json.loads(await ev("""(()=>{ const o={}; stnAutoDock(); __run(20,()=>!SP.on); o.out=!SP.on; o.ph=player.rk&&player.rk.ph; __run(9,()=>!player.rk); __run(.3); o.pad=STN.hgPad; o.walk=plush.visible && !player.rk; o.in=stnIn(player.pos); o.acts=(stnActions()||[]).map(a=>a&&a.label);
      o.calls=(()=>{ renderer.info.reset(); stnSoloRender(()=>renderer.render(scene,camera)); return renderer.info.render.calls; })(); o.far=camera.far; o.pres=spacePresence().hgp; const r=makeRemote(0,'Lola'); r.hgp=[(STN.hgPad+1)%4,0,0]; mp.remotes.set('lola_h',r); updateSpaceRemotes(.05,1); const rr=remoteRockets.get(r), q=HG.PADS[r.hgp[0]];
      o.rem=!!rr && rr.g.visible && Math.hypot(rr.g.position.x-STN.X-q[0],rr.g.position.z-STN.Z-q[1])<.1 && rr.g.parent===scene; o.free=hgFreePad()!==r.hgp[0] || STN.hgPad===r.hgp[0]; mp.remotes.delete('lola_h'); updateSpaceRemotes(.05,1.1); o.gone=!remoteRockets.has(r);
      player.pos.set(RK.x,RK.h,RK.z+9); __run(.3); o.back=!STN.solo && camera.far<2000; return JSON.stringify(o); })()"""))
    ok(d['out'] and d['ph']=='hland' and d['pad']>=0 and d['walk'] and d['in'] and d['acts'][0]=='🚀 Subir a mi cohete' and d['calls']<120 and d['far']>2000 and d['back'] and d['pres'] and d['pres'][0]==d['pad'] and d['rem'] and d['free'] and d['gone'], 'v290: «Entrar al hangar» te mete volando al túnel; adentro aterrizas en una plataforma y te bajas junto a tu cohete (los demás lo ven en su plataforma)', d)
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
      o.idx=PETS.findIndex(p=>p.id==='pt_estrellita')===22; o.pres=JSON.stringify(petPresence()); const r={obj:new THREE.Group()}; espParse(r,{eo:[0,0,0,0,0,1,0,0,1,0,0,0,1]}); o.remote=[r.eoBl, r.eoPaint, r.eoJp];
      o.logro=LOGROS.some(L=>L[0]==='estrellas' && L[3][1]===50); o.item=[ITEMS.estrella && ITEMS.estrella.name, itStack('estrella')]; return JSON.stringify(o); })()"""))
    ok(e['pet'] and e['spk'] and e['idx'], 'Estrellita vuela contigo y va dejando estrellitas', e)
    ok(e['remote']==[True,True,True] and e['logro'] and e['item']==['Estrella fugaz',True], 'los amigos ven tu globo, tu brocha y el fuego del jetpack (antes el globo y la brocha no se veían); logro «Cazaestrellas» (50 = plata)', e)
    # 10. mapa del espacio: la estación (y viajar a ella)
    sm=json.loads(await ev("""(()=>{ openMapBtn(); ui('mapBook').click(); const chips=[...ui('spmBar').querySelectorAll('.spm-chip')].map(b=>b.dataset.k).slice(1); spmCenter('estacion',true); drawMap(true); const [x,y]=spmToS(STN.c.x,STN.c.z); spmTap(x,y,true); const o=[chips.slice(0,2), VIEW.map]; return JSON.stringify(o); })()"""))
    await pg.wait_for_timeout(900)
    sm2=json.loads(await ev("JSON.stringify([stnIn(player.pos), SP.on])"))
    ok(sm[0]==['home','estacion'] and sm[1]==False and sm2==[True,False], 'en el mapa del espacio está la estación (en la barrita) y tocarla te lleva', [sm,sm2])
    ok(r['calls']<120 and a['calls']<200, 'dibujos: adentro de la estación %d, en el espacio junto a ella %d'%(r['calls'],a['calls']), [r['calls'],a['calls']])
    await ev("I18N.set('en'); 1"); await pg.wait_for_timeout(300)
    en=json.loads(await ev("JSON.stringify([I18N.t('🛰️ Entrar a la estación'), I18N.t('⭐ Canjear estrellas'), I18N.t('Estrella fugaz')])"))
    await ev("I18N.set('es'); 1")
    ok(en==['🛰️ Enter the station','⭐ Trade stars','Shooting star'], 'en inglés', en)
    # v291: al llegar a la estación se dibujan el cuarto de Cometín (antes no salía), el vidrio de las ventanas y el mástil con su base
    a=json.loads(await ev("""JSON.stringify((()=>{ if(SP.on) exitSpace(true); stnGo(); __run(1); let drawn=[]; stnSoloRender(()=>{ drawn=scene.children.slice(); });
      const hasRoom=drawn.includes(STN.room), npc=!!STN.npc && STN.room.visible; let glass=false; STN.hang.traverse(o=>{ if(o.material && o.material.map && o.material.transparent && o.material.side===THREE.DoubleSide) glass=true; });
      return {hasRoom, npc, glass, keep:!!STN.room.userData.stnKeep}; })())"""))
    ok(a['hasRoom'] and a['npc'] and a['glass'] and a['keep'], 'v291: al llegar a la estación sí se dibuja el cuarto de Cometín y las ventanas tienen vidrio', a)
    # v291: el Michi galáctico (gatito marcianito) y el Perrito galáctico que corre por la estación; se acaricia y es mascota (50 ⭐)
    a=json.loads(await ev("""JSON.stringify((()=>{ if(SP.on) exitSpace(true); stnGo(); __run(.5); const N=STN.npc, o={ants:N.userData.ants.length, tail:!!N.userData.tail, sign:STN.sgCom.material.map.image&&1};
      const pos=[]; let out=0; __run(16,i=>{ const I=DOG.inst; if(i%20===0) pos.push([I.x,I.z]); if(!stnIn(new THREE.Vector3(I.x,STN_Y,I.z))) out++; });
      let far=0; for(const p of pos) far=Math.max(far,Math.hypot(p[0]-pos[0][0],p[1]-pos[0][1])); o.far=Math.round(far); o.out=out; o.drawn=(()=>{ let d=[]; stnSoloRender(()=>{ d=scene.children.slice(); }); return d.includes(DOG.inst.P.root); })();
      const I=DOG.inst; player.pos.set(I.x+1,STN_Y,I.z); __run(.05); const a=stnActions(); o.lab=a&&a[0]&&a[0].label; if(a&&a[0]) a[0].run(); const x0=I.x, z0=I.z; __run(1); o.still=Math.hypot(I.x-x0,I.z-z0)<.3; o.hearts=hearts.length>0;
      invAdd('estrella',60); stnTab='mascotas'; renderStnOv(); [...ui('fishBody').querySelectorAll('.sbtn')][1].click(); o.own=pets.own.includes('pt_perrogal'); o.eq=pets.eq; o.pres=JSON.stringify(petPresence()); closeFishOv(); __run(1,()=>{ petsUpdate(.05,clock.elapsedTime); });   // (las mascotas se mueven en frame(), no en update())
      o.myPet=!!myPet.inst && myPet.inst.id==='pt_perrogal' && myPet.inst.P.root.visible; o.stationDog=DOG.inst.P.root.visible; const r={obj:new THREE.Group()}; parsePet(r,{pt:[PET_BY.pt_perrogal.i,'Cosmo']}); o.remote=!!r.pet && r.pet.id==='pt_perrogal'; petDispose(r.pet);
      I18N.set('en'); o.en=[txl('Michi galáctico · Canje de estrellas'), txl('Acariciar al perrito'), txl('Perrito galáctico')]; I18N.set('es'); return o; })())"""))
    ok(a['ants']==2 and a['tail'] and a['far']>8 and a['out']==0 and a['drawn'], 'v291: el Michi galáctico (antenitas y cola) atiende; el Perrito galáctico corre por la estación sin salirse y sí se dibuja', a)
    ok(a['lab']=='Acariciar al perrito' and a['still'] and a['hearts'] and a['own'] and a['eq']=='pt_perrogal' and a['pres']=='[23,"Cosmo"]' and a['myPet'] and a['stationDog'] and a['remote'],
       'v291: lo acaricias (se queda quieto, corazones); lo canjeas por 50 estrellas y te sigue (y el de la estación sigue ahí); tus amigos lo ven', a)
    ok(a['en']==['Space Kitty · Star exchange','Pet the puppy','Space Puppy'], 'v291: en inglés: Space Kitty y Space Puppy', a['en'])
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
