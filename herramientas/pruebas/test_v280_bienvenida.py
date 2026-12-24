# v280: los primeros minutos de un niño nuevo: guía cortita + regalo de bienvenida, línea guía a la placa de un minijuego,
# botón de jugar con un control, cámara al quedar fuera en la papa, minijuegos que dicen qué hacer, mapa más claro, textos de logros
import asyncio, sys, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
async def jugar(p, init, fn):
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script(init)
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("window.__run=(sec,fn)=>{ let t=clock.elapsedTime; const n=Math.round(sec/.05); for(let i=0;i<n;i++){ clock.elapsedTime=(t+=.05); if(fn) fn(i); update(.05,t); } }; 1")
    await fn(ev, pg)
    await b.close(); return errs
ok=lambda c,t: print(('BIEN ' if c else 'MAL  ')+t)
async def m():
  async with async_playwright() as p:
    # A) jugador nuevo (nada guardado): regalo de 100 monedas y guía que avanza al hacer cada paso
    async def nuevo(ev, pg):
      await ev("startGame(); 1"); await pg.wait_for_function("window.__T.ev('!!GUIA.el')", timeout=30000); await ev("__run(.5); 1")
      r=json.loads(await ev("JSON.stringify({s:GUIA.s, coins, vis:!ui('guia').hidden, txt:document.querySelector('#guia .guia-t').textContent})"))
      ok(r['s']==0 and r['coins']==100 and r['vis'] and 'camina' in r['txt'].lower(), 'jugador nuevo: recibe 100 monedas y sale la guía (paso 1: caminar) %s'%r)
      await ev("__run(4,()=>{ player.pos.x+=.08; }); 1")
      s1=await ev("GUIA.s")
      await ev("player.grounded=false; player.vy=6; __run(.05); 1")
      s2=await ev("GUIA.s")
      await ev("teleportTo(TELEPORTS.find(t=>t.id==='ar_papa')); __run(.2); 1")
      s3=await ev("GUIA.s")
      await ev("show('pause'); 1")
      hid=await ev("ui('guia').hidden")
      await ev("show('play'); 1")
      gh=await ev("!GH.el || GH.el.hidden")
      ok(gh, 'en computadora (sin pantalla táctil) no salen las manitas, solo el texto')
      ok(s1==1 and s2==2 and s3==3 and hid, 'la guía avanza al caminar, saltar y viajar con el mapa, y se esconde en la pausa (%s, %s, %s, %s)'%(s1,s2,s3,hid))
      await ev("document.querySelector('#guia .guia-x').click(); 1")
      r=json.loads(await ev("JSON.stringify({s:GUIA.s, ls:localStorage.getItem('mundoPelucheGuia')})"))
      ok(r['s']==5 and '"s":5' in (r['ls'] or ''), 'la ✕ cierra la guía para siempre %s'%r)
    errs=await jugar(p, "localStorage.clear();", nuevo)
    ok(not errs, 'sin errores (jugador nuevo) %s'%errs[:3])
    # B) jugador de antes (ya tenía cosas guardadas): sin regalo ni guía; quien ya jugaba minijuegos no ve la línea
    async def viejo(ev, pg):
      await ev("startGame(); 1"); await pg.wait_for_timeout(5000); await ev("__run(.5); 1")
      r=json.loads(await ev("JSON.stringify({s:GUIA.s, coins, el:!!GUIA.el, done:MGG.done.size, n:AR_SPOTS.length})"))
      ok(r['s']==-1 and r['coins']==300 and not r['el'] and r['done']==r['n'], 'jugador de antes: no hay regalo ni guía, y la línea no le sale (ya jugaba minijuegos) %s'%r)
    errs=await jugar(p, "localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheMonedas','300'); localStorage.setItem('mundoPelucheLogros', JSON.stringify({s:{arena:3}})); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));", viejo)
    ok(not errs, 'sin errores (jugador de antes) %s'%errs[:3])
    # C) la línea guía, la placa, la papa, el mapa y los logros
    async def resto(ev, pg):
      await ev("startGame(); 1"); await pg.wait_for_timeout(5000); await ev("__run(.5); 1")
      await ev("GUIA.s=5; MGG.done.clear(); const A=AR_SPOTS[1]; arWarp(A.plate[0]+7, terrainH(A.plate[0]+7,A.plate[1]-4)+.05, A.plate[1]-4, 0); 1")
      await ev("__run(4); 1"); r0=json.loads(await ev("JSON.stringify({ring:!!(MGG.ring&&MGG.ring.visible), line:!!(MGG.line&&MGG.line.visible)})"))
      await ev("__run(3); 1"); r1=json.loads(await ev("JSON.stringify({ring:MGG.ring.visible, line:MGG.line.visible})"))
      await ev("__run(9.5); 1"); r2=json.loads(await ev("""(()=>{ const L=MGG.line, a=L.geometry.attributes.position.array, n=L.geometry.drawRange.count/6, A=AR_SPOTS[1];
        const ex=(a[n*6]+a[n*6+3])/2, ez=(a[n*6+2]+a[n*6+5])/2, gy=terrainH(a[0],a[2]);
        return JSON.stringify({line:L.visible, op:+MGG.op.toFixed(2), fin:+Math.hypot(ex-A.plate[0],ez-A.plate[1]).toFixed(2), alto:+(a[1]-gy).toFixed(2)}); })()"""))
      ok(not r0['ring'] and not r0['line'] and r1['ring'] and not r1['line'] and r2['line'] and r2['op']>.9 and r2['fin']<2 and 0<r2['alto']<.3,
         'cerca de un minijuego: a los 5 s brilla la placa y a los 15 s sale la línea pegada al piso que llega a la placa %s %s %s'%(r0,r1,r2))
      await ev("const A=AR_SPOTS[1]; arWarp(A.plate[0], terrainH(A.plate[0],A.plate[1])+.05, A.plate[1], 0); __run(1); 1")
      r=json.loads(await ev("JSON.stringify({line:MGG.line.visible, ring:MGG.ring.visible, ic:pactIcon({label:'🤖 Jugar contra la CPU'}), acts:(scanActions(),[actA&&actA.label])})"))
      ok(not r['line'] and not r['ring'] and r['ic']=='control', 'al pisar la placa se quita la línea, y el botón de jugar es un control de juego %s'%r)
      await ev("AR.G[1].ph=3; AR.G[1].gid=AR.me.gid='t280'; AR.me.a=1; AR.me.st=2; mgGuideTick(.05); AR.G[1].ph=0; AR.me.a=-1; AR.me.st=0; const A=AR_SPOTS[1]; arWarp(A.plate[0]+7, terrainH(A.plate[0]+7,A.plate[1]-4)+.05, A.plate[1]-4, 0); __run(20); 1")
      r=json.loads(await ev("JSON.stringify({done:[...MGG.done], line:MGG.line.visible, ls:localStorage.getItem(MGG.K)})"))
      ok('papa' in r['done'] and not r['line'] and 'papa' in (r['ls'] or ''), 'después de jugarlo una vez, la línea ya no sale en ese minijuego %s'%r)
      # papa: al quedar fuera quedas afuera del claro (no adentro de la pared) mirando hacia el centro, y el letrero no queda entre la cámara y tú
      r=json.loads(await ev("""(()=>{ arToBeach(1); __run(.5); const A=AR_SPOTS[1], P=player.pos, dc=Math.hypot(P.x-A.center[0],P.z-A.center[1]), g=Math.atan2(P.z-A.center[1],P.x-A.center[0]);
        const fx=Math.sin(player.facing), fz=Math.cos(player.facing), tx=A.center[0]-P.x, tz=A.center[1]-P.z, cos=(fx*tx+fz*tz)/Math.hypot(tx,tz);
        const sign=Math.hypot(A.plate[0]+A.u[0]*6.5-A.center[0], A.plate[1]+A.u[1]*6.5-A.center[1]);
        return JSON.stringify({dc:+dc.toFixed(1), R:+PAPA.R(g).toFixed(1), mira:+cos.toFixed(2), letrero:+sign.toFixed(1), camara:+(dc+camDist).toFixed(1), pared:arInZone(1,P.x,P.y,P.z)}); })()"""))
      ok(r['dc']>r['R']+1.5 and not r['pared'] and r['mira']>.95 and r['letrero']>r['camara']+.5, 'Papa caliente: al quedar fuera miras la partida desde la entrada y el letrero ya no la tapa %s'%r)
      r=json.loads(await ev("""(()=>{ const out={}; for(const id of ['plat','papa','bola','carrera','laberinto','carritos','frutas','cojines','numero']) out[id]=!!AR_GOAL[id]; return JSON.stringify({out, pas:'Toca a alguien' }); })()"""))
      ok(all(r['out'].values()), 'los minijuegos dicen qué hacer al prepararse %s'%r['out'])
      r=json.loads(await ev("JSON.stringify({tip:ui('mapTip').textContent, cerrar:ui('mapClose').textContent})"))
      ok('dorado' in r['tip'] and 'viajar' in r['tip'] and r['cerrar']=='Cerrar mapa', 'el mapa dice que tocando un botón dorado viajas, y su botón dice «Cerrar mapa» %s'%r)
      r=await ev("LOGROS.map(L=>lgPl(L[4].replace('{n}',lgFmtN(L[2],L[3][0])),L[3][0])).join(' | ')")
      bad=[x for x in ['1 veces','1 mascotas','1 planetas','1 minijuegos','1 criaturas','1 misiones'] if x in r]
      ok(not bad and 'Mejora tu pico 1 vez' in r and 'Ten 1 mascota' in r and 'Rebota 20 veces' in r, 'los logros dicen «1 vez», «1 mascota»… (y «20 veces» sigue igual) %s'%bad)
      r=json.loads(await ev("""(()=>{ let sin=0, con=0; scene.traverse(o=>{ if(o.isMesh && !o.isInstancedMesh && o.geometry && o.geometry.attributes.position && o.geometry.attributes.position.count>3000){ if(o.geometry.index) con++; else sin++; } });
        let N=0, cap=0; for(const r of ICULL.L){ if(r.n<0) continue; N+=r.N; cap+=r.m.instanceMatrix.array.length/16; }
        const ok=ICULL.L.every(r=>r.n<0 || r.m.instanceMatrix.array.length/16>=Math.max(r.n,r.m.count));
        const chicos=HOWTO.get('plat').concat(HOWTO.get('papa')).filter(t=>!t.__done).map(t=>t.image.width);
        return JSON.stringify({sinIndice:sin, conIndice:con, copias:N, lugar:cap, alcanza:ok, carteles:chicos}); })()"""))
      ok(r['sinIndice']*50<=r['conIndice'] and (r['lugar']<r['copias']*.5 or r['lugar']<10000) and r['alcanza'] and all(w==64 for w in r['carteles']),
         'memoria: las piezas grandes usan índice, las listas de copias solo guardan las de cerca (y alcanzan) y los carteles lejanos son chiquitos %s'%r)
      await ev("I18N.set('en'); 1")
      r=await ev("['Mejora tu pico 1 vez','Ten 1 mascota','Sube 1 vez a un globo','Toca a alguien para pasarla','Cerrar mapa'].map(t=>txl(t)).join(' | ')")
      ok('once' in r and 'Have 1 pet' in r and 'Touch someone' in r and 'Close map' in r, 'en inglés también: %s'%r)
      await ev("I18N.set('es'); 1")
    errs=await jugar(p, "localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));", resto)
    ok(not errs, 'sin errores %s'%errs[:3])
asyncio.run(m())
