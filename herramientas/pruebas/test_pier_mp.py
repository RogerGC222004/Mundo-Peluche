import asyncio, re, sys, json
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("function pierFallback(){","window.__PI={hold:id=>{ invAdd('pz:'+id,1); const i=INV.findIndex(S=>S&&S.k==='pz:'+id); invMove(i,2); selectedSlot=2; holding=true; applyHeld(); }, PIER, pW, CU, P:()=>player, setDoor:pierDoor, takeBucket, startFishing, rem:()=>[...mp.remotes.values()].map(r=>[r.name, r.pz, !!(r.pzBucket&&r.pzBucket.visible), r.pzHand&&r.pzHand.id]), rodPos:i=>PIER.rods[i].pos.toArray().map(v=>+v.toFixed(1)), feedCuco}; function pierFallback(){",1)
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
    A,ea=await open_game(ctx,'Ana'); await A.evaluate("document.getElementById('mpCreate').click()"); await A.wait_for_timeout(500)
    code=re.search(r'Código (\w{6})', await A.text_content('#roomDiag')).group(1)
    B,eb=await open_game(ctx,'Beto'); await B.wait_for_selector('#mpCode',state='visible',timeout=120000); await B.fill('#mpCode',code,timeout=120000); await B.evaluate("document.getElementById('mpJoin').click()"); await B.wait_for_timeout(2500)
    for X in (A,B): await X.evaluate("(()=>{ const [x,z]=__PI.pW(0,40); __PI.P().pos.set(x,__PI.PIER.Y,z); })()")
    await A.evaluate("__PI.takeBucket(__PI.PIER.buckets[0])"); await A.evaluate("__PI.hold(5)")   # (v262: el pez de la mano sale de tu inventario)
    await A.evaluate("__PI.startFishing(__PI.PIER.rods[2])"); await A.evaluate("__PI.setDoor(true)")
    await B.wait_for_timeout(9000)   # (v293: con 6 s a veces el corcho del amigo aún no terminaba de caer)
    v=json.loads(await B.evaluate("JSON.stringify(__PI.rem())")); z=v[0][1] if v else None
    ok(z and z[0]==1 and v[0][2], 'Beto ve a Ana cargando el balde', v)
    ok(z and z[2]==2 and z[3]>=1, 'Beto ve a Ana pescando en la caña 2', z)
    ok(await B.evaluate("__PI.PIER.door.open"), 'Ana abre la puerta de Tortu y a Beto también se le abre', '')
    for _ in range(12):   # (v295: el corcho del amigo se acerca poco a poco a su lugar; con el juego más cargado a veces le faltaba, así que se espera hasta 12 s más a que llegue)
      cb,ca=json.loads(await B.evaluate("JSON.stringify(__PI.rodPos(2))")), json.loads(await A.evaluate("JSON.stringify(__PI.rodPos(2))"))
      if ((ca[0]-cb[0])**2+(ca[2]-cb[2])**2)**.5<.5: break
      await B.wait_for_timeout(1000)
    ok(((ca[0]-cb[0])**2+(ca[2]-cb[2])**2)**.5<1.5, 'el corcho de la caña 2 cae en el mismo lugar para los dos (de lado; la altura puede ir distinta mientras vuela)', [ca,cb])
    ok(not ea and not eb, 'sin errores', [ea[:3], eb[:3]])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
