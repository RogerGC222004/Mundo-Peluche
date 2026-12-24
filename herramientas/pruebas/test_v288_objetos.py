# v288: objetos especiales (Personalizar → ✨ Objetos especiales): botas saltarinas (súper salto), botas veloces (turbo),
# bote de burbujas (soplar con la varita) y paraguas (bajar planeando). Uno a la vez; tus amigos los ven; no funcionan en partidos ni minijuegos grandes.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":960,"height":440}, locale='es-MX', has_touch=True, is_mobile=True); pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.EH=id=>{ if(!id){ holding=false; applyHeld(); renderHotbar(); return; } if(!wardrobe.own.includes('es_'+id)) wardrobe.own.push('es_'+id); const k=espKey(id); let i=INV.findIndex(S=>S&&S.k===k); if(i<0){ INV[0]={k,n:1}; i=0; } else if(i>=INV_BAR){ const t=INV[0]; INV[0]=INV[i]; INV[i]=t; i=0; } invChanged(); selectedSlot=i; holding=true; applyHeld(); renderHotbar(); }; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
    W=lambda ms: pg.wait_for_timeout(ms)
    # 1) la tienda
    a=json.loads(await ev("""(()=>{ const o={}, L=SHOP.filter(it=>it.cat==='especiales' && !it.hide); o.cat=!!SHOP_CATS.find(c=>c.id==='especiales'); o.ids=L.map(it=>it.id); o.p=L.map(it=>it.price); o.slot=[...new Set(L.map(it=>it.slot))];
      o.th=L.every(it=>/^data:image\\/svg/.test(espThumb(it.esp))); o.icons=['☂','🥾','🫧','👟'].map(e=>EMI_EMO[e]); o.pres=espPres(); o.act=espAction(); return JSON.stringify(o); })()"""))
    ok(a['cat'] and a['ids']==['es_saltar','es_veloz','es_burbujas','es_paraguas','es_gecko','es_globo','es_confeti','es_bumeran','es_brocha','es_pelota','es_chispitas','es_cajita','es_trompeta','es_arco','es_bandera','es_linterna','es_goggles'] and a['p']==[300,300,200,200,400,200,150,250,200,150,200,250,250,150,100,100,300] and a['slot']==['esp'] and a['th'] and a['icons']==['paraguas','bota','burbujas','tenis'] and a.get('pres') is None and a.get('act') is None,
       'Personalizar tiene «Objetos especiales»: 17 (con el arco, la bandera, la linterna y los goggles), de 100 a 400 monedas, con su dibujito; sin comprar nada no sale ningún botón', a)
    th=await pg.evaluate("""async()=>{ const out=[]; for(const id of ['saltar','veloz','burbujas','paraguas','gecko','globo','confeti','bumeran','brocha','pelota','chispitas','cajita','trompeta','arco','bandera','linterna']){ const im=new Image(); im.src=__T.ev("espThumb('"+id+"')"); try{ await im.decode(); out.push(im.width>0); }catch(e){ out.push(false); } } return out; }""")
    ok(all(th), 'los dibujitos de la tienda se ven (los 17)', th)
    await ev("coins=5000; openShop(); shopCat='especiales'; renderShop(); 1"); await W(500)
    b1=json.loads(await ev("""(()=>{ const o={}; o.inv0=INV.filter(Boolean).map(S=>S.k); shopPick(SHOP_BY['es_saltar']); shopFlush(); o.tryParts=(plush.userData.espParts||[]).length; ui('shopBuyBtn').click(); o.coins=coins; o.inv=INV.filter(Boolean).map(S=>S.k);
      shopPick(SHOP_BY['es_burbujas']); ui('shopBuyBtn').click(); shopPick(SHOP_BY['es_arco']); ui('shopBuyBtn').click(); o.inv2=INV.filter(Boolean).map(S=>S.k); o.card=shopCards.find(c=>c.it.id==='es_saltar').st.textContent;
      o.parts=(plush.userData.espParts||[]).length; o.eq=wardrobe.eq.esp||null; closeShop(); state='play';
      const i=INV.findIndex(S=>S&&S.k==='es:saltar'); if(i>=INV_BAR){ const t=INV[0]; INV[0]=INV[i]; INV[i]=t; } invChanged(); useSlot(INV.findIndex(S=>S&&S.k==='es:saltar')); o.held=espMine(); o.parts2=plush.userData.espParts.length; o.ou=outfitList(espEq()).includes('es_saltar');
      useSlot(selectedSlot); o.parts3=plush.userData.espParts.length; o.held2=espMine(); return JSON.stringify(o); })()"""))
    ok(b1['inv0']==[] and b1['tryParts']==6 and b1['coins']==4700 and b1['inv']==['es:saltar'] and set(b1['inv2'])=={'es:saltar','es:burbujas','bow'} and 'inventario' in b1['card'] and b1['parts']==0 and b1['eq'] is None,
       'el inventario empieza vacío; te las pruebas (se ven en tus pies) y al comprarlas van a tu inventario (puedes tener todas, también el arco)', b1)
    ok(b1['held']=='saltar' and b1['parts2']==6 and b1['ou'] and b1['parts3']==0 and b1['held2']=='', 'al tomarlas en tu barra se ven en tus pies (y tus amigos las ven); al guardarlas se quitan', b1)
    # 2) las botas en los 4 peluches
    c=json.loads(await ev("""(()=>{ const o={}; EH('saltar'); const B0=wardrobe.eq.body;
      for(const [k,b] of [['f',null],['c','av_chibi'],['a','av_amigu'],['k','av_cubo']]){ if(b) wardrobe.eq.body=b; else delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); plush.updateMatrixWorld(true);
        const P=plush.userData.espParts, v=new THREE.Vector3(), ys=P.filter((m,i)=>i%3===0).map(m=>{ m.getWorldPosition(v); return +(v.y-player.pos.y).toFixed(2); }), sc=P.filter((m,i)=>i%3===0).map(m=>{ const s=new THREE.Vector3(); m.getWorldScale(s); return +s.x.toFixed(2); });
        o[k]={n:P.length, y:ys, s:sc, av:plush.userData.av}; }
      if(B0) wardrobe.eq.body=B0; else delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); return JSON.stringify(o); })()"""))
    ok(all(c[k]['n']==6 and all(-.05<y<.3 for y in c[k]['y']) and all(.03<s<.4 for s in c[k]['s']) for k in 'fcak'), 'las botas quedan en los pies del Frijolito, el Chibi, el Amigurumi y el Cubito', c)
    # 3) modo saltarín: «Saltar» da súper saltos, sin esperar
    d=json.loads(await ev("""(()=>{ const o={}; EH('saltar'); player.pos.set(30,terrainH(30,30),30); player.vel.set(0,0,0); player.vy=0; player.grounded=true; __run(.3);
      const y0=player.pos.y; o.act=espAction().label; espUse(); o.on=ESP.sjOn; o.act2=espAction().label; jump(); o.vy=player.vy; let top=y0; __run(2.5,()=>{ top=Math.max(top,player.pos.y); }); o.h=+(top-y0).toFixed(1); o.seq=ESP.sjSeq; o.eo=espPres();
      __run(.3); jump(); o.again=player.vy; __run(2.5); player.vy=0; player.grounded=false; player.lastGroundT=0; player.pos.y+=3; jump(); o.air=player.vy; __run(2); espUse(); jump(); o.normal=player.vy; __run(2); return JSON.stringify(o); })()"""))
    ok(d['act']=='🥾 Modo saltarín' and d['on'] and d['act2']=='🥾 Quitar modo saltarín' and d['vy']==14 and 4<d['h']<6 and d['seq']==1 and d['eo'][3]==1 and len(d['eo'])==13 and d['again']==14 and d['air']<=0 and d['normal']==7.2,
       'botas saltarinas: con el modo saltarín, «Saltar» da súper saltos (unos 5 m) uno tras otro; en el aire no; apagado, salto normal', d)
    # 4) turbo sin límite
    e=json.loads(await ev("""(()=>{ const o={}; wardrobe.own.push('es_veloz','es_paraguas'); EH('veloz'); applyOutfit(plush,wardrobe.eq); o.parts=plush.userData.espParts.length;
      o.k0=espSpeedK(); o.a0=espAction().label; espUse(); o.k1=espSpeedK(); o.a1=espAction().label; o.eo=espPres(); __run(10); o.k2=espSpeedK(); espUse(); o.k3=espSpeedK(); return JSON.stringify(o); })()"""))
    ok(e['parts']==6 and e['k0']==1 and e['a0']=='⚡ Turbo' and e['k1']==1.85 and e['a1']=='⚡ Quitar turbo' and e['eo'][2]==1 and e['k2']==1.85 and e['k3']==1,
       'botas veloces: el turbo se prende y se apaga, sin límite de tiempo (corres casi el doble)', e)
    # 5) burbujas
    f=json.loads(await ev("""(()=>{ const o={}; EH('burbujas'); applyOutfit(plush,wardrobe.eq); o.parts=plush.userData.espParts.length; player.pos.set(30,terrainH(30,30),30); player.facing=0; player.grounded=true; __run(.2);
      espUse(); __run(.15); const R=plush.userData.espRig; o.wand=R.wand.visible && R.bottle.visible; __run(1.2); o.n=ESPB.L.length; o.im=ESPB.im.count; o.ahead=ESPB.L.every(b=>b.z>player.pos.z+.1); o.up=ESPB.L.every(b=>b.y>player.pos.y+.8);
      __run(1); o.wandOff=!R.wand.visible; const n0=ESPB.L.length, b=ESPB.L[0]; b.x=player.pos.x; b.z=player.pos.z; b.y=player.pos.y+1; __run(.1); o.popped=n0-ESPB.L.length; o.calls=1;
      __run(9); o.gone=ESPB.L.length; o.im2=ESPB.im.count; o.eo=espPres(); return JSON.stringify(o); })()"""))
    ok(f['parts']==0 and f['wand'] and f['n']==7 and f['im']==7 and f['ahead'] and f['up'] and f['wandOff'] and f['popped']>=1 and f['gone']==0 and f['im2']==0 and f['eo'][1]==1,
       'bote de burbujas: sacas la varita y el bote, soplas 7 burbujas hacia adelante (un solo dibujo), se revientan al tocarlas y luego solas', f)
    # 6) paraguas
    g=json.loads(await ev("""(()=>{ const o={}; EH('paraguas'); applyOutfit(plush,wardrobe.eq); o.a0=espAction().label; espUse(); o.a1=espAction().label; __run(.1); o.vis=plush.userData.espRig.umb.visible;
      player.pos.set(30,terrainH(30,30)+12,30); player.grounded=false; player.vy=0; let mn=0; __run(1.5,()=>{ mn=Math.min(mn,player.vy); }); o.vmin=+mn.toFixed(2); o.eo=espPres()[0];
      player.busy=true; __run(.1); o.closed=!ESP.open; player.busy=false; player.pos.set(30,terrainH(30,30),30); player.grounded=true; __run(.3); o.vis2=plush.userData.espRig.umb.visible; return JSON.stringify(o); })()"""))
    ok(g['a0']=='☂️ Abrir paraguas' and g['a1']=='🌂 Cerrar paraguas' and g['vis'] and g['vmin']>=-2.31 and g['eo']==1 and g['closed'] and not g['vis2'],
       'paraguas: lo abres (se ve arriba de tu cabeza), bajas despacito y se cierra solo al nadar', g)
    # 7) no en partidos ni minijuegos
    h=json.loads(await ev("""(()=>{ const o={}; ESP.open=true; BBG.mode='bat'; o.act=espAction(); __run(.1); o.closed=!ESP.open; BBG.mode='bat'; espUse(); o.still=!ESP.open; BBG.mode=null;
      FB.act=true; o.fb=espAction(); FB.act=false; o.back=!!espAction(); return JSON.stringify(o); })()"""))
    ok(h.get('act') is None and h['closed'] and h.get('fb') is None and h['back'], 'en el béisbol y el fútbol (y en los minijuegos grandes) no se usan: el paraguas se cierra solo', h)
    # 8) botoncito en la pantalla táctil y tecla B
    i=json.loads(await ev("""(()=>{ const o={}; o.open0=ESP.open; o.pact=pactOn(); paKey=''; scanActions(); o.labels=PA.map(x=>x.label); o.icon=[...ui('pacts').children].some(b=>b.innerHTML.includes('#emi-paraguas'));
      ESP.open=false; dispatchEvent(new KeyboardEvent('keydown',{code:'KeyB'})); o.keyB=!ESP.open; ESP.open=false; return JSON.stringify(o); })()"""))
    ok(i['pact'] and '☂️ Abrir paraguas' in i['labels'] and i['icon'] and i['keyB'], 'en la pantalla táctil sale su botoncito (con el dibujo del paraguas); la tecla B ya no hace nada (el juego es para teléfono)', i)
    # 9) tus amigos
    j=json.loads(await ev("""(()=>{ const o={}; const RU=()=>updateRemotes(.05,clock.elapsedTime); const r=makeRemote(2,'Ana'); r.uid='x1'; r.pos.set(player.pos.x+3,player.pos.y,player.pos.z); r.target.copy(r.pos); r.facing=Math.PI; mp.remotes.set('x1',r);
      r.ou=parseOutfit(['es_burbujas']); applyOutfit(r.obj,r.ou); espParse(r,{eo:[0,0,0,0]}); __run(.1,RU); espParse(r,{eo:[0,1,0,0]}); __run(.2,RU); o.wand=r.obj.userData.espRig.wand.visible; __run(1.1,RU); o.bubs=ESPB.L.filter(b=>b.own==='x1').length;
      applyOutfit(r.obj,parseOutfit(['es_paraguas'])); espParse(r,{eo:[1,1,0,0]}); __run(.1,RU); o.umb=r.obj.userData.espRig.umb.visible;
      applyOutfit(r.obj,parseOutfit(['es_veloz'])); o.boots=r.obj.userData.espParts.length; espParse(r,{}); o.off=r.eoOpen===false; __run(.1,RU); o.umb2=r.obj.userData.espRig.umb.visible;
      mp.remotes.delete('x1'); scene.remove(r.obj); ESPB.L.length=0; __run(.1); return JSON.stringify(o); })()"""))
    ok(j['bubs']>=5 and j['wand'] and j['umb'] and j['boots']==6 and j['off'] and not j['umb2'], 'tus amigos ven tus botas, tus burbujas (las soplas y les salen) y tu paraguas abierto', j)
    # 10) inglés
    k=json.loads(await ev("""(()=>{ I18N.set('en'); const o=['Objetos especiales','Botas saltarinas','Botas veloces','Bote de burbujas','Paraguas','🥾 Súper salto','☂️ Abrir paraguas','Turbo (espera)'].map(s=>I18N.t(s)); I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(k==['Special items','Bouncy boots','Speedy boots','Bubble bottle','Umbrella','🥾 Super jump','☂️ Open umbrella','Turbo (wait)'], 'en inglés', k)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
