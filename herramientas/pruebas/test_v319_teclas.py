# v319 (idea de Roger): jugar en computadora. Ratón atrapado que se suelta solo con las ventanas, Tab, Esc, P, N, X, clic para usar lo de la mano, y las teclas del arcade, boliche, garra y feria.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev:s=>eval(s)};\nfunction frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]
    async def abre(**k):
      pg=await b.new_page(viewport={"width":960,"height":540}, locale='es-MX', **k); pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min', qDef:1, hints:false, weather:false, shadows:false}));")
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(2500); return pg
    pg=await abre(); K=pg.keyboard; cap=pg.wait_for_timeout; ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); J=lambda s: ev("(async()=>{ "+s+" })()"); N=lambda n: J(f"await __n({n}); return 1")
    async def S(): return json.loads(await ev("JSON.stringify([state,!!document.pointerLockElement,[...document.querySelectorAll(PC_SEL)].filter(pcVe).map(e=>e.id).join()])"))
    await pg.click('#playBtn'); await cap(400); await pg.click('#soloBtn'); await cap(1500)
    await J("window.requestAnimationFrame=f=>{ if(f!==frame) setTimeout(()=>f(performance.now()),5); return 1; }; window.__n=async n=>{ for(let i=0;i<n;i++){ const t=clock.elapsedTime+=.033; update(.033,t); await new Promise(r=>setTimeout(r,2)); } }; window.__tc=(u,v,y=0)=>{ player.pos.set(cdjX(u,v),CDJ.y+y+.05,cdjZ(u,v)); player.vel.set(0,0,0); player.vy=0; }; return 1")
    J1=['play',True,'']; ok(await S()==J1,'al jugar, el ratón queda atrapado')
    r=[]
    for a,c in [('KeyT','KeyT'),('KeyM','KeyM'),('KeyI','Escape')]:
      await K.press(a); await cap(300); q=await S(); await K.press(c); await cap(600); r.append([q,await S()])
    ok(all(q[0]=='play' and not q[1] and z==J1 for q,z in r),'gestos, mapa e inventario sueltan el ratón, no pausan y al cerrar lo atrapan',r)
    await ev("mosAbre();1"); await cap(400); q=await S(); await K.press('Escape'); await cap(600); ok(q==['play',False,'premV'] and await S()==J1,'una tarjeta (premios) suelta el ratón y Esc la cierra sin pausar',q)
    a=await ev('settings.muted'); await K.press('KeyN'); q=await ev('settings.muted'); await K.press('KeyN'); ok(a!=q and a==await ev('settings.muted'),'N silencia y activa el sonido')
    await K.press('Tab'); await cap(300); q=await S(); await K.press('Tab'); await cap(500); ok(q==['play',False,''] and await S()==J1,'Tab suelta y atrapa el ratón')
    await K.press('KeyP'); await cap(600); q=await S(); await K.press('KeyP'); await cap(500); q2=await S(); await ev("Document.prototype.exitPointerLock.call(document);1"); await cap(700); q3=await S(); await K.press('Escape'); await cap(500); ok(q[0]=='pause' and q2==J1 and q3[0]=='pause' and (await S())[0]=='play','P y Esc pausan y quitan la pausa',[q,q2,q3])
    await K.down('KeyW'); a=await ev("keys.KeyW"); await ev("dispatchEvent(new Event('blur'));1"); c=await ev("keys.KeyW"); await K.up('KeyW'); y=await ev("yaw"); await ev("dispatchEvent(new MouseEvent('mousemove',{movementX:120,movementY:0}));1"); await J("miraYa(); return 1"); ok(a and not c and abs(await ev("yaw")-y)>.05,'al cambiar de ventana se sueltan las teclas; el ratón mira')
    # arcade
    await J("__tc(-100,0); await __n(60); return 1"); r=[]
    for i in range(14):
      await ev(f"arcJuega({i},0);1"); await N(40); await cap(200); q=await S(); await K.press('Enter'); await N(100); await K.down('KeyD'); await N(3); x=await ev("arcD()&&arcD().G?arcD().inp.x:null"); await K.up('KeyD'); r.append(q==['play',False,''] and x==1); await ev("stopMini();1"); await cap(200)
    ok(all(r),'las 14 máquinas: ratón suelto y se mueven con el teclado',r)
    await ev("arcJuega(12,0);1"); await N(40); await K.press('Enter'); await N(100); await K.press('Space'); await N(14); a=await ev("arcD().G.pts"); await K.press('KeyX'); await N(130); await cap(200); q=await S(); await K.press('Enter'); await cap(200); await K.press('KeyX'); await N(5); await cap(500); ok(a>0 and q[2]=='arcRes' and await S()==J1,'pollito brinca con Espacio; X termina y Enter toma los boletos',[a,q])
    await J("__tc(BOC.U[2],BOC.V+3); await __n(60); return 1"); await K.press('KeyE'); await N(80); await K.down('KeyA'); await N(8); await K.up('KeyA'); await K.press('Space'); await N(12); await K.press('Space'); await N(260); a=json.loads(await ev("JSON.stringify([boD().x,boD().R.length])")); await K.press('KeyX'); await N(5); await cap(300); ok(a[0]<0 and a[1]==1 and not await ev("!!player.mg"),'boliche con A y Espacio; X sale',a)
    await J("__tc(-131,99,1.2); await __n(14); return 1"); await K.press('KeyE'); await N(10); a=await ev("CDJ.mano+''"); await pg.mouse.down(); await pg.mouse.up(); await N(9); await pg.mouse.down(); await pg.mouse.up(); await N(3); ok(a=='1' and await ev("CDJ.mano+''")=='null','el clic lanza el balón',a)
    # feria: los ceros de las teclas y la X de los topos
    await ev("startMini(MINIS.find(q=>q.id==='topos'));1"); await cap(300); await J("window.__q=[]; const g=player.mg.g, f=g.input; g.input=(M,k,d)=>{ if(d) __q.push(k); return f(M,k,d); }; return 1")
    for k in ['KeyX','Digit1','Numpad9']: await K.press(k)
    a=await ev("JSON.stringify(__q)"); await K.press('Backspace'); await N(5); await ev("if(player.mg) stopMini();1"); await cap(400); ok(a=='[1,0,8]','topos: X, 1 y 9 pegan en su hoyo',a)
    await ev("cpuStart(0,1,0);1"); await N(200); await K.press('KeyX'); await cap(150); a=await ev("AR.me.a"); await K.press('KeyX'); await cap(300); ok(a==0 and await ev("AR.me.a")==-1,'en los minijuegos grandes X se presiona dos veces')
    await K.press('KeyP'); await cap(500); await pg.click('#toMenuBtn'); await cap(400); await pg.click('#controlsBtn'); await cap(300); t=await pg.inner_text('#ctlKeys'); await K.press('Escape'); await cap(300); ok('Soltar el ratón' in t and await ev("controlsEl.hidden"),'Controles trae las teclas nuevas y se cierra con Esc')
    await ev("I18N.set&&I18N.set('en');1"); await cap(300); t=await ev("document.querySelector('#ctlKeys').textContent"); ok('Free the mouse' in t and 'Open the inventory · open the map' in t,'también en inglés',t[:120])
    # ronda 2: la tecla a la vista y los textos según el dispositivo
    q=json.loads(await ev("JSON.stringify([I18N.t('Toca para soltar'),I18N.t('Toca un planeta para viajar · pellizca para acercar'),HOWTO.G.bola[3].map(x=>I18N.t(x)).join('|'),HOWTO.G.aros[3].concat(HOWTO.G.pesca[3],HOWTO.G.aros[2],HOWTO.G.pesca[2]).map(x=>I18N.t(x)).filter(x=>/[ñ¡]| de | una? | los? /.test(x))])")); ok('Click or press Space' in q[0] and q[1].startswith('Click a planet') and 'finger' not in q[1] and 'W A S D' in q[2] and not q[3],'carteles en inglés con teclas',q)
    await ev("I18N.set('es');1"); await cap(400); q=json.loads(await ev("JSON.stringify(['Toca para soltar','Toca un planeta para viajar · pellizca para acercar','Si tienes la papa, toca a otro jugador para pasarla','Te toca una figura: dibújala lo más parecido posible.'].map(x=>I18N.t(x)).concat([KTL.map(C=>KTL_T[C.id][2].map(x=>I18N.t(x)).join(' ')).filter(x=>/palanca|\\bdedo|[Tt]oca «/.test(x)).length, Object.values(HOWTO.G).map(g=>g[3].map(x=>I18N.t(x)).join(' ')).filter(x=>/palanca|\\bdedo|[Tt]oca «/.test(x)).length, ui('mapChip').textContent]))"))
    ok(q[0]=='Clic o Espacio para soltar' and q[1]=='Haz clic en un planeta para viajar · rueda para acercar' and 'toca a otro' in q[2] and q[3].startswith('Te toca') and q[4]==0 and q[5]==0 and 'Mapa' in q[6],'textos de computadora en español; «te toca» no se cambia',q)
    await pg.click('#playBtn'); await cap(300); await pg.click('#soloBtn'); await cap(900); M=lambda: ev("[...document.querySelectorAll('#pcTk .pc-k')].filter(e=>!e.hidden).map(e=>e.textContent).join()+'|'+[...document.querySelectorAll('#pcLey .pc-k')].map(e=>e.textContent).join()")
    a=await M(); await ev("startMini(MINIS.find(q=>q.id==='canasta'));1"); await cap(500); c=await M(); await ev("stopMini();startMini(MINIS.find(q=>q.id==='topos'));1"); await cap(500); d=await M(); await ev("stopMini();cpuStart(2,1,0);1"); await N(200); await cap(500); e=await M(); await ev("arLeave();1")
    ok(all(k in a.split('|')[0].split(',') for k in 'PMIV') and 'Espacio' in c and 'Retroceso' in d and '7' in d and e.endswith('W A S D,Espacio'),'marquitas de teclas y lista de la derecha',[a,c,d,e])
    await pg.close()
    # teléfono: nada de esto se prende
    pg=await abre(has_touch=True,is_mobile=True); ev2=lambda q: pg.evaluate("s=>__T.ev(s)", q); await ev2("startGame();1"); await pg.wait_for_timeout(1500); ok(await ev2("isTouch && !document.pointerLockElement && act4.hidden && !PC.sol && !document.getElementById('pcTk') && I18N.t('Toca para soltar')==='Toca para soltar' && !/WASD|Shift|\\(o Q\\)|Espacio|A S W D/.test(JSON.stringify(HOWTO.G))"),'en el teléfono no se usa')
    ok(not errs,'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
