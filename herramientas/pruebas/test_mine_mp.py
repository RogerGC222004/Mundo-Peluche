import asyncio, re, sys, json
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":500,"height":300}); await ctx.add_init_script("localStorage.getItem('mundoPelucheBarra')||localStorage.setItem('mundoPelucheBarra', JSON.stringify({v:1,bar:['map','bow','flag','book','lamp']})); window.__NOR=true; localStorage.setItem('mundoPelucheEnLinea','{\"on\":true,\"tip\":true}'); ")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=page_html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    A,ea=await open_game(ctx,'Ana'); await A.evaluate("document.getElementById('mpCreate').click()"); await A.wait_for_timeout(500)
    for k in range(120):   # (v315: espera a que salga el código)
      cm=re.search(r'Código (\w{6})', await A.text_content('#roomDiag'))
      if cm: break
      await A.wait_for_timeout(250)
    code=cm.group(1)
    B,eb=await open_game(ctx,'Beto'); await B.wait_for_selector('#mpCode',state='visible',timeout=120000); await B.fill('#mpCode',code,timeout=120000); await B.evaluate("document.getElementById('mpJoin').click()"); await B.wait_for_timeout(3000)
    ea_=lambda s: A.evaluate("s=>__T.ev(s)", s); eb_=lambda s: B.evaluate("s=>__T.ev(s)", s)
    await ea_("(()=>{ mine.pick=2; caveEnter(); return 1; })()")
    # (v315: espera a estar adentro de verdad; con dos teléfonos a la vez esta computadora va a menos de 1 cuadro por segundo y la prueba se adelantaba)
    for k in range(160):
      if await ea_("player.pos.y<-200 && !player.busy"): break
      await A.wait_for_timeout(250)
    await A.wait_for_timeout(3000)
    await ea_("(()=>{ selectedSlot=hotbar.indexOf('lamp'); holding=true; applyHeld(); const v=CV_VEINS.find(v=>v.k===0); player.pos.set(v.sx,v.y,v.sz); return 1; })()"); await A.wait_for_timeout(1500)
    await B.wait_for_timeout(4000)
    await eb_("(()=>{ player.pos.set(CV_EXIT.x+CV_EXIT.fx*3, CV_EXIT.y+.3, CV_EXIT.z+CV_EXIT.fz*3); return 1; })()"); await B.wait_for_timeout(2000)
    seq0=await eb_("(()=>{ const r=[...mp.remotes.values()][0]; return JSON.stringify([r.pos.y.toFixed(1), r.mi, r.held, r.obj.userData.mg&&r.obj.userData.mg.helmet.visible, r.obj.userData.mg&&r.obj.userData.mg.pick&&r.obj.userData.mg.pick.userData.tier, r.obj.userData.mg&&r.obj.userData.mg.lamp.visible]); })()")
    q=json.loads(seq0); ok(float(q[0])<-280 and q[1] and q[2]=='lamp' and q[3] and q[4]==2 and q[5], 'Beto ve a Ana dentro de la mina con casco, pico y lámpara', q)
    for k in range(40):
      if await ea_("(()=>{ const v=CV_VEINS.find(v=>v.k===0); player.pos.set(v.sx,v.y,v.sz); const a=mineActions(); return !!(a && a[0] && /^Picar/.test(a[0].label)); })()"): break
      await A.wait_for_timeout(500)
    for i in range(3):
      acc=json.loads(await ea_("(()=>{ const a=mineActions(); const l=a&&a[0]?a[0].label:null; if(a&&a[0]&&!a[0].disabled) a[0].run(); return JSON.stringify([l, player.busy, MS.swingT.toFixed(2), player.pos.y.toFixed(1)]); })()")); await A.wait_for_timeout(1500)
      if i==0: ok(acc[0] and acc[0].startswith('Picar'), 'Ana pica la veta', acc)
    for k in range(40):
      g=json.loads(await eb_("(()=>{ const r=[...mp.remotes.values()][0]; return JSON.stringify([r.mi, r.miSwing<5]); })()"))
      if g[1]: break
      if k%6==5: await ea_("(()=>{ const a=mineActions(); if(a&&a[0]&&!a[0].disabled) a[0].run(); return 1; })()")
      await B.wait_for_timeout(500)
    ok(g[1], 'Beto ve a Ana dar los golpes con el pico', g)
    await ea_("caveLeave()"); await A.wait_for_timeout(16000)   # v294: con three.js r140 las 2 páginas tardan un poco más en SwiftShader (compila más shaders al empezar)
    f=json.loads(await eb_("(()=>{ const r=[...mp.remotes.values()][0]; return JSON.stringify([r.pos.y.toFixed(1), r.mi, r.obj.userData.mg.helmet.visible]); })()"))
    ok(float(f[0])>0 and f[1] is None and not f[2], 'Ana sale: Beto la ve afuera y ya sin casco', f)
    ok(not ea and not eb, 'sin errores', [ea[:3], eb[:3]])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
