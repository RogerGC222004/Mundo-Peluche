import asyncio, re, sys, json
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("function frame(){","window.__B={BL, blEnter, blExit, blActions, P:()=>player, touchHold, stick, rem:()=>[...mp.remotes.values()].map(r=>[r.name, r.bl?r.bl[0]:null, +r.pos.y.toFixed(1)]), st:i=>{ const b=BL[i]; return [+b.x.toFixed(1),+b.y.toFixed(1),+b.z.toFixed(1), b.pilot, !!b.remote]; }}; function frame(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":500,"height":300}); await ctx.add_init_script("window.__NOR=true; localStorage.setItem('mundoPelucheEnLinea','{\"on\":true,\"tip\":true}'); ")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=page_html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    A,ea=await open_game(ctx,'Ana'); await A.evaluate("document.getElementById('mpCreate').click()"); await A.wait_for_function(r"/Código \w{6}/.test(document.getElementById('roomDiag').textContent)",timeout=60000)
    code=re.search(r'Código (\w{6})', await A.text_content('#roomDiag')).group(1)
    B,eb=await open_game(ctx,'Beto'); await B.wait_for_selector('#mpCode',state='visible',timeout=120000); await B.fill('#mpCode',code,timeout=120000); await B.evaluate("document.getElementById('mpJoin').click()"); await B.wait_for_timeout(2500)
    await A.evaluate("(()=>{ const b=__B.BL[2]; __B.P().pos.set(b.x+1,b.y,b.z); __B.blEnter(b); __B.touchHold.up=true; })()")
    await A.wait_for_timeout(6000); await A.evaluate("__B.touchHold.up=false; __B.stick.y=-1"); await A.wait_for_timeout(4000); await A.evaluate("__B.stick.y=0")
    await B.wait_for_timeout(3000)
    a=json.loads(await A.evaluate("JSON.stringify(__B.st(2))")); bb=json.loads(await B.evaluate("JSON.stringify(__B.st(2))")); rem=json.loads(await B.evaluate("JSON.stringify(__B.rem())"))
    ok(a[3]=='me' and bb[4] and abs(a[0]-bb[0])<1.5 and abs(a[2]-bb[2])<1.5, 'Ana maneja el globo 2 y Beto lo ve en el mismo lugar (manejado por otro)', [a,bb])
    ok(any(r[0]=='Ana' and r[1]==2 for r in rem), 'Beto ve a Ana arriba del globo 2', rem)
    acts=json.loads(await B.evaluate("(()=>{ const b=__B.BL[2]; __B.P().pos.set(b.x+1,b.y,b.z); return JSON.stringify(__B.blActions()); })()"))
    ok(not acts or not any(x and 'Subir' in (x.get('label','') if isinstance(x,dict) else str(x)) for x in (acts if isinstance(acts,list) else [acts])), 'Beto no se puede subir al globo que maneja Ana', acts)
    await A.evaluate("__B.blExit()"); await A.wait_for_timeout(8000); await B.wait_for_timeout(1000)
    a=json.loads(await A.evaluate("JSON.stringify(__B.st(2))")); bb=json.loads(await B.evaluate("JSON.stringify(__B.st(2))")); rem=json.loads(await B.evaluate("JSON.stringify(__B.rem())"))
    ok(a[3] is None and not bb[4] and any(r[0]=='Ana' and r[1] is None for r in rem), 'Ana se baja: el globo queda libre para los dos y Beto la ve abajo', [a,bb,rem])
    ok(not ea and not eb, 'sin errores', [ea[:3], eb[:3]])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
