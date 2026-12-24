import asyncio, json, sys
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open('/home/claude/mundo-peluche.html').read()
html=html.replace("function pierFallback(){","window.__PI={setDoor:pierDoor, go:()=>{ updateMyFishing(.0); let n=0; while(player.fish && player.fish.ph!=='bite' && n<800){ updateMyFishing(.05); n++; } if(!player.fish) return 'sin pesca'; const N=player.fish.N; for(let i=0;i<N;i++) reelFish(); for(let i=0;i<30;i++) updateMyFishing(.05); return n; }, PIER, pW, pL, FDEX, P:()=>player, CU, acts:()=>{ actKey=''; scanActions(); return [actA&&actA.label, actB&&actB.label]; }, run:k=>{ const a=k?actB:actA; if(a&&!a.disabled) a.run(); return a&&a.label; }, step:n=>{ for(let i=0;i<n;i++){ updateMyFishing(.05); updateFeed(.05); cucoFeedAnim(.05,i*.05); } }, bu:i=>PIER.buckets[i].items.slice(), cam:camera, show}; function pierFallback(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(locale='es-MX',viewport={"width":720,"height":400}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console", lambda m: errs.append('console:'+m.text) if m.type in ('error','warning') else None)
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); 
    try: await pg.wait_for_function("window.__PI", timeout=120000)
    except Exception as e: print('NO CARGA', errs[:5]); await b.close(); return
    await pg.wait_for_timeout(2500)
    await pg.evaluate("document.getElementById('soloBtn').click()"); await pg.wait_for_timeout(1500)
    # caminar desde la playa al muelle
    await pg.evaluate("(()=>{ const [x,z]=__PI.pW(0,-26); __PI.P().pos.set(x, 0.3, z); __PI.P().facing=__PI.PIER.th; })()"); await pg.wait_for_timeout(600); await pg.evaluate("(()=>{ window.__yawSet && 0; })()")
    await pg.keyboard.down('KeyW'); await pg.wait_for_timeout(5000); await pg.keyboard.up('KeyW')
    # junto a la primera caña
    await pg.evaluate("(()=>{ const r=__PI.PIER.rods[0]; const [x,z]=__PI.pW(...r.stand); __PI.P().pos.set(x, __PI.PIER.Y, z); })()"); await pg.wait_for_timeout(800)
    a=json.loads(await pg.evaluate("JSON.stringify(__PI.acts())")); ok(a[0]=='Pescar con lombriz', 'junto a una caña sale «Pescar con lombriz»', a); caught=[]
    for k in range(5):
      await pg.evaluate("__PI.run(0)"); await pg.wait_for_timeout(200)
      await pg.evaluate("__PI.go()"); caught.append(json.loads(await pg.evaluate("JSON.stringify([__PI.bu(0), document.getElementById('toast').textContent])"))[1])
    # carnada pez pequeño -> mediano
    ok(len(caught)==5 and sum('Atrapaste' in c or 'Misión' in c for c in caught)==5, 'pescas 5 peces con lombriz', caught)
    a=json.loads(await pg.evaluate("JSON.stringify(__PI.acts())")); ok(a[1] and a[1].startswith('Carnada'), 'con peces chicos ya puedes cambiar de carnada', a)
    await pg.evaluate("__PI.run(1)"); a=json.loads(await pg.evaluate("JSON.stringify(__PI.acts())")); ok(a[0]=='Pescar con pez pequeño', 'cambias la carnada a pez pequeño', a)
    await pg.evaluate("__PI.run(0)"); await pg.evaluate("__PI.go()")
    t=json.loads(await pg.evaluate("JSON.stringify([__PI.bu(0), document.getElementById('toast').textContent])"))[1]; ok('(mediano' in t, 'con pez pequeño de carnada sale un pez mediano', t)
    # tomar balde
    await pg.evaluate("(()=>{ const b=__PI.PIER.buckets[0]; __PI.P().pos.set(b.pos.x+.5, __PI.PIER.Y, b.pos.z); })()"); await pg.wait_for_timeout(600)
    a=json.loads(await pg.evaluate("JSON.stringify(__PI.acts())")); ok(a[0]=='Tomar el balde', 'junto al balde sale «Tomar el balde»', a)
    await pg.evaluate("__PI.run(0)"); await pg.wait_for_timeout(600); c=json.loads(await pg.evaluate("JSON.stringify([__PI.P().bucket, __PI.acts()])")); ok(c[0]==0 and c[1][1]=='Dejar el balde', 'cargas el balde', c)
    # ir a la puerta
    await pg.evaluate("(()=>{ const [x,z]=__PI.pW(0,__PI.PIER.HZ-__PI.PIER.HH-1.6); __PI.P().pos.set(x, __PI.PIER.Y, z); __PI.P().facing=__PI.PIER.th; })()"); await pg.wait_for_timeout(700)
    a=json.loads(await pg.evaluate("JSON.stringify(__PI.acts())")); ok(a[0]=='Abrir la puerta', 'en la puerta de la casa sale «Abrir la puerta»', a)
    await pg.evaluate("__PI.run(0)"); await pg.wait_for_timeout(2500)
    a=json.loads(await pg.evaluate("JSON.stringify([__PI.PIER.door.open, __PI.acts()])")); ok(a[0] and a[1][0]=='Cerrar la puerta', 'la puerta se abre', a)
    await pg.keyboard.down('KeyW'); await pg.wait_for_timeout(4000); await pg.keyboard.up('KeyW')
    await pg.evaluate("(()=>{ const [x,z]=__PI.pW(0,__PI.PIER.HZ+__PI.PIER.HH-2.8); __PI.P().pos.set(x, __PI.PIER.Y, z); __PI.P().facing=__PI.PIER.th; })()"); await pg.wait_for_timeout(1500)
    a=json.loads(await pg.evaluate("JSON.stringify(__PI.acts())")); ok(a[0]=='Hablar con Tortu', 'adentro sale «Hablar con Tortu»', a)
    await pg.evaluate("__PI.run(0)"); await pg.wait_for_timeout(800); t=await pg.evaluate("document.getElementById('fishSay').textContent"); ok(len(t)>5, 'Tortu te habla', t)
    await pg.evaluate("document.querySelector('#fishTabs [data-tab=dex]').click()"); await pg.wait_for_timeout(800)
    await pg.evaluate("document.querySelector('#fishTabs [data-tab=sell]').click()"); await pg.wait_for_timeout(300)
    c0=int(await pg.evaluate("document.getElementById('coinN').textContent"))
    await pg.evaluate("document.querySelector('.fish-all') && document.querySelector('.fish-all').click()"); await pg.wait_for_timeout(500)
    c1=int(await pg.evaluate("document.getElementById('coinN').textContent")); ok(c1>c0, 'Tortu te compra los peces', [c0,c1])
    await pg.evaluate("document.getElementById('fishClose').click()")
    e2=[e for e in errs if not e.startswith('console:')]; ok(not e2, 'sin errores', e2[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
