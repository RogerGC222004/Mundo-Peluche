# v289: inventario limpio. Los objetos especiales se compran y van a tu inventario (puedes tener todos y usas el que traes en la mano);
# el mapa es un botón fijo junto a «3ª persona» y el libro de planetas se abre desde el mapa; el arco, la bandera y la linterna se venden
# en la tienda (los jugadores de antes los conservan); cartel abajo de cada isla flotante si aún no tienes el arco.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
OPTS="localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));"
async def abrir(p, seed, errs):
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":960,"height":440}, locale='es-MX', has_touch=True, is_mobile=True); pg.on("pageerror",lambda e:errs.append(str(e)))
  await pg.add_init_script("localStorage.clear(); "+OPTS+seed)
  async def route(r):
    if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
    elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
  ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
  await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
  await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
  return b, ev
async def m():
  async with async_playwright() as p:
    errs=[]
    # ---------- jugador nuevo ----------
    b, ev = await abrir(p, "", errs)
    a=json.loads(await ev("""(()=>{ const o={}; o.inv=INV.filter(Boolean).map(S=>S.k); o.chip=!ui('mapChip').hidden; const r1=ui('mapChip').getBoundingClientRect(), r2=ui('camChip').getBoundingClientRect();
      o.left=r1.right<=r2.left+1 && Math.abs(r1.top-r2.top)<12; o.own=['es_arco','es_bandera','es_linterna'].filter(i=>wardrobe.own.includes(i));
      o.shop=SHOP.filter(it=>it.cat==='especiales' && ['es_arco','es_bandera','es_linterna'].includes(it.id)).map(it=>[it.id,it.price]);
      o.desc=(SHOP.find(it=>it.id==='es_arco')||{}).desc||''; return JSON.stringify(o); })()"""))
    ok(a['inv']==[] and a['own']==[] and a['chip'] and a['left'], 'jugador nuevo: el inventario empieza vacío (sin mapa, libro, arco, bandera ni linterna); el botón «Mapa» está a la izquierda de «3ª persona»', a)
    ok(a['shop']==[['es_arco',150],['es_bandera',100],['es_linterna',100]] and 'islas flotantes' in a['desc'], 'el arco (150), la bandera (100) y la linterna (100) se venden en «Objetos especiales»; el arco dice que sirve para subir a las islas', a)
    m1=json.loads(await ev("""(()=>{ const o={}; ui('mapChip').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})); ui('mapChip').dispatchEvent(new PointerEvent('pointerup',{bubbles:true})); ui('mapChip').click();
      o.st=[state]; o.map=VIEW.map && !ui('mapWrap').hidden; o.book1=!ui('mapBook').hidden; ui('mapBook').click(); ui('spmFichas').click(); o.st.push(state); o.book=VIEW.book && !VIEW.map && ui('mapWrap').hidden && !bookEl().hidden;
      o.back=ui('bookClose').textContent.trim(); ui('bookClose').click(); o.st.push(state); o.again=VIEW.map && !VIEW.book && !ui('mapWrap').hidden; closeMap(); o.st.push(state); o.closed=!VIEW.map && !VIEW.book && ui('mapWrap').hidden;
      return JSON.stringify(o); })()"""))
    ok(m1['map'] and m1['book1'] and m1['book'] and 'Volver al mapa' in m1['back'] and m1['again'] and m1['closed'], 'tocar «Mapa» abre el mapa; «🌌 Planetas» → «📖 Fichas» abre el libro y «Volver al mapa» regresa; cerrar quita los dos', m1)
    # cartel abajo de las islas
    s=json.loads(await ev("""(()=>{ const o={}; const I=FI[1]; player.pos.set(I.x+3,terrainH(I.x+3,I.z),I.z); FIS.t=0; fiSignTick(1); o.n=FIS.L?FIS.L.length:0; o.vis=FIS.L?FIS.L.every(G=>G.visible):false;
      o.pos=FIS.L.map(G=>{ const J=FI.reduce((a,b)=>Math.hypot(b.x-G.position.x,b.z-G.position.z)<Math.hypot(a.x-G.position.x,a.z-G.position.z)?b:a), x=G.position.x, z=G.position.z, g=terrainH(x,z);
        return [+(Math.hypot(x-J.x,z-J.z)/J.R).toFixed(1), g>waterSurfaceY(x,z), G.position.y<J.y-5]; });
      let n=0; FIS.L[0].traverse(q=>{ if(q.isMesh) n++; }); o.draws=n; o.qa=[]; for(let d=1;d<80;d++) if(qToday(d).some(q=>q.k==='arco')) o.qa.push(d); return JSON.stringify(o); })()"""))
    ok(s['n']==6 and s['vis'] and all(q[1] and q[2] and q[0]<=2.2 for q in s['pos']) and s['draws']==2, 'sin arco: un cartel en el piso abajo de cada una de las 6 islas (fuera del agua; 2 dibujos cada uno)', s)
    ok(s['qa']==[], 'sin arco no salen misiones del arco', s['qa'])
    # comprar objetos especiales: van a la barra (si hay lugar) y se usan desde ahí
    c=json.loads(await ev("""(()=>{ const o={}; coins=5000; openShop(); shopCat='especiales'; renderShop(); const buy=id=>{ shopPick(SHOP.find(i=>i.id===id)); ui('shopBuyBtn').click(); };
      buy('es_globo'); buy('es_arco'); buy('es_burbujas'); o.card=[...ui('shopGrid').querySelectorAll('.shop-item')].some(k=>k.textContent.includes('Arco') && k.textContent.includes('En tu inventario'));
      closeShop(); o.bar=INV.slice(0,INV_BAR).map(S=>S?S.k:'-'); o.coins=coins; o.eq=wardrobe.eq.esp||null;
      selectedSlot=0; holding=true; applyHeld(); renderHotbar(); o.held=espMine(); const A=toolActions(); o.btn=!!(A && A[0]); o.ou=outfitList(espEq()).includes('es_globo');
      selectedSlot=1; applyHeld(); o.bow=bowHeld(); o.held2=espMine(); selectedSlot=2; applyHeld(); o.held3=espMine();
      FIS.t=0; fiSignTick(1); o.sign=FIS.L.some(G=>G.visible); return JSON.stringify(o); })()"""))
    ok(c['bar'][:3]==['es:globo','bow','es:burbujas'] and c['coins']==5000-200-150-200 and c['eq'] is None and c['card'], 'lo que compras va a tu barra (globo, arco, burbujas) y la tienda dice que ya está en tu inventario; ya no hay «equipar uno»', c)
    ok(c['held']=='globo' and c['btn'] and c['ou'] and c['bow'] and c['held2']=='' and c['held3']=='burbujas', 'tocas el globo en la barra y lo traes (con su botón y tus amigos lo ven); el arco y las burbujas igual, uno a la vez en la mano', c)
    ok(not c['sign'], 'con el arco ya no se ven los carteles', c['sign'])
    e=json.loads(await ev("""(()=>{ I18N.set('en'); const o=[ui('mapChip').textContent.trim(), ui('mapBook').textContent.trim(), I18N.t('Necesitas un objeto especial para subir…'), I18N.t('¿Cuál será?')]; I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(e[0]=='🗺️ Map' and e[1]=='🌌 Space' and 'special item' in e[2] and e[3]!='¿Cuál será?', 'en inglés: «Map», «Space» (v298, antes «Planets») y el cartel', e)
    await b.close()
    # ---------- jugador de antes (v288: barra con mapa y libro; compró el globo y lo traía puesto) ----------
    seed="localStorage.setItem('mundoPelucheBarra', JSON.stringify({v:1,bar:['map','bow','flag','book','lamp']})); localStorage.setItem('mundoPelucheMonedas','300'); localStorage.setItem('mundoPelucheRopa', JSON.stringify({own:['es_globo','es_gecko'], eq:{esp:'es_globo'}}));"
    b, ev = await abrir(p, seed, errs)
    d=json.loads(await ev("""(()=>{ const o={}; o.inv=INV.filter(Boolean).map(S=>S.k); o.map=INV.some(S=>S&&(S.k==='map'||S.k==='book')); o.own=['es_arco','es_bandera','es_linterna','es_globo','es_gecko'].every(i=>wardrobe.own.includes(i));
      o.eq=wardrobe.eq.esp||null; o.mig=localStorage.getItem('mundoPelucheInv288'); FIS.t=0; const I=FI[1]; player.pos.set(I.x+3,0,I.z); fiSignTick(1); o.sign=!!(FIS.L && FIS.L.some(G=>G.visible));
      return JSON.stringify(o); })()"""))
    ok(not d['map'] and all(k in d['inv'] for k in ['bow','flag','lamp','es:globo','es:gecko']) and d['own'] and d['eq'] is None and d['mig']=='1' and not d['sign'],
       'jugador de antes: conserva arco, bandera y linterna; lo que compró en v288 (globo, botas de gecko) pasa a su inventario; el mapa y el libro salen de la barra; no ve carteles', d)
    # al volver a abrir: igual (no se vuelve a regalar ni a duplicar)
    await ev("invSave && invSave(); 1")
    f=json.loads(await ev("""(()=>{ const o={}; const k0=INV.filter(Boolean).map(S=>S.k).sort().join(','); invLoad(); o.same=INV.filter(Boolean).map(S=>S.k).sort().join(',')===k0; o.n=INV.filter(S=>S&&S.k==='bow').length; return JSON.stringify(o); })()"""))
    ok(f['same'] and f['n']==1, 'al cargar otra vez queda igual (sin repetir)', f)
    await b.close()
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES)))
asyncio.run(m())
