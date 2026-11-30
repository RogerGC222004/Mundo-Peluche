import asyncio, json, sys
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open('/home/claude/mundo-peluche.html').read()
html=html.replace("const iRideCuco=","window.__CU=CU; window.__P=()=>player; window.__acts=()=>[actA&&actA.label, actB&&actB.label]; window.__keys=keys; window.__step=n=>{ for(let i=0;i<n;i++){ cucoUpdate(.05,i*.05); } return [CU.x,CU.y,CU.z,CU.v,CU.wet,CU.h,terrainH(CU.x,CU.z)].map(v=>typeof v==='number'?+v.toFixed(2):v); }; window.__cam=camera; window.__show=show; const iRideCuco=",1)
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
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__CU", timeout=120000); await pg.wait_for_timeout(3000)
    await pg.evaluate("document.getElementById('soloBtn').click()"); await pg.wait_for_timeout(1500)
    await pg.evaluate("(()=>{ const C=__CU, P=__P(); P.pos.set(C.x+Math.cos(C.h)*7.5, 0.2, C.z-Math.sin(C.h)*7.5); })()"); await pg.wait_for_timeout(800)
    await pg.keyboard.press('KeyE'); await pg.wait_for_timeout(2500)
    mt=json.loads(await pg.evaluate("JSON.stringify(__P().pg)"))
    ok(mt and mt.get('k')=='cuco' and mt.get('seated'), 'te subes a Cuco con E', mt)
    # dar la vuelta (hacia el mar) y avanzar
    g=json.loads(await pg.evaluate("__keys.KeyA=true; const r=__step(80); __keys.KeyA=false; JSON.stringify(r)"))
    a1=json.loads(await pg.evaluate("__keys.KeyW=true; JSON.stringify(__step(200))"))
    a2=json.loads(await pg.evaluate("JSON.stringify(__step(300))"))
    a3=json.loads(await pg.evaluate("__keys.KeyW=false; JSON.stringify(__step(60))"))
    ok(((a2[0]-g[0])**2+(a2[2]-g[2])**2)**.5>60 and a2[4], 'Cuco gira, camina y entra al mar', [g[:5],a2[:5]])
    ok(a3[3]<1, 'al soltar, Cuco se detiene', a3[:5])
    await pg.keyboard.press('KeyE'); await pg.wait_for_timeout(1500)
    bj=json.loads(await pg.evaluate("JSON.stringify([__P().pg, __P().swim, __P().pos.toArray().map(v=>+v.toFixed(1)), __acts()])"))
    ok(bj[0] is None and bj[1] and bj[3][0]=='Subirse a Cuco', 'te bajas en el mar: nadas junto a Cuco y puedes volver a subir', bj)
    await pg.keyboard.press('KeyE'); await pg.wait_for_timeout(2500)
    rs=json.loads(await pg.evaluate("JSON.stringify([__P().pg, __P().swim])"))
    ok(rs[0] and rs[0].get('k')=='cuco' and not rs[1], 'te vuelves a subir nadando', rs)
    t=json.loads(await pg.evaluate("__keys.KeyS=true; const a=__step(10); __keys.KeyS=false; __keys.KeyD=true; __step(80); __keys.KeyD=false; __keys.KeyW=true; const r=__step(600); __keys.KeyW=false; JSON.stringify(r)"))
    ok(not t[4] and ((t[0]-a3[0])**2+(t[2]-a3[2])**2)**.5>60, 'Cuco regresa a tierra', t[:5])
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
