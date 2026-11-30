import asyncio, json, sys
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open('/home/claude/mundo-peluche.html').read()
html=html.replace("function pierFallback(){","window.__PI={inv1:()=>INV[1], setHand:id=>{ INV[1]={k:'pz:'+id,n:1}; invChanged(); selectedSlot=1; holding=true; applyHeld(); }, PIER, CU, cucoMouth, P:()=>player, cam:camera, show, acts:()=>{ actKey=''; scanActions(); return [actA&&actA.label, actB&&actB.label]; }, run:k=>{ const a=k?actB:actA; if(a&&!a.disabled) a.run(); return a&&a.label; }, step:(n)=>{ for(let i=0;i<n;i++){ updateFeed(.05); cucoFeedAnim(.05,i*.05); } }}; function pierFallback(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":720,"height":400}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__PI", timeout=120000); await pg.wait_for_timeout(2500)
    await pg.evaluate("document.getElementById('soloBtn').click()"); await pg.wait_for_timeout(1500)
    await pg.evaluate("(()=>{ const C=__PI.CU, P=__PI.P(); __PI.setHand(2); const d=C.B+5.2; P.pos.set(C.x+Math.sin(C.h)*d+Math.cos(C.h)*1.5, 0, C.z+Math.cos(C.h)*d-Math.sin(C.h)*1.5); P.facing=C.h+Math.PI; })()")
    await pg.wait_for_timeout(2500); a=json.loads(await pg.evaluate("JSON.stringify(__PI.acts())")); ok(a[0]=='Darle el pez a Cuco', 'con un pez en la mano junto a Cuco sale «Darle el pez a Cuco»', a)
    await pg.evaluate("__PI.run(0)")
    await pg.evaluate("__PI.step(19)")
    await pg.evaluate("__PI.step(36)")
    r=json.loads(await pg.evaluate("JSON.stringify([__PI.P().hand, __PI.inv1(), !!__PI.P().feed, __PI.P().busy, document.getElementById('toast').textContent])"))
    ok(r[0]==-1 and r[1] is None and not r[2] and not r[3], 'Cuco se come el pez: sale de tu mano y del inventario', r)   # (el aviso «¡A Cuco le encantó!» a veces lo tapa otro aviso)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
