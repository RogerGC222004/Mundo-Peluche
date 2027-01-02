import asyncio, re, sys, json
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("const iRideCuco=","window.__CU=CU; window.__P=()=>player; window.__acts=()=>{ scanActions(); return [actA&&actA.label, actB&&actB.label]; }; window.__run=k=>{ const a=k?actB:actA; if(a&&!a.disabled) a.run(); }; window.__keys=keys; window.__step=n=>{ for(let i=0;i<n;i++){ cucoUpdate(.05,i*.05); } return [CU.x,CU.z].map(v=>+v.toFixed(1)); }; window.__rem=()=>[...mp.remotes.values()].map(r=>[r.name, r.pl, r.obj.position.toArray().map(v=>+v.toFixed(1))]); const iRideCuco=",1)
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
    near="(()=>{ const C=__CU, P=__P(); P.pos.set(C.x+Math.cos(C.h)*7.5, 0.2, C.z-Math.sin(C.h)*7.5); P.vel.set(0,0,0); })()"
    J=lambda X,e: X.evaluate("JSON.stringify(%s)"%e)
    d=lambda a,b: ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
    await A.evaluate(near); await A.wait_for_timeout(800); aa=json.loads(await J(A,"__acts()"))
    await A.evaluate("__run(0)"); await A.wait_for_timeout(2500); apg=json.loads(await J(A,"__P().pg&&[__P().pg.i,__P().pg.seated]"))
    ok(aa[0]=='Subirse a Cuco' and apg==[0,True], 'Ana se sube a Cuco (asiento de quien guía)', [aa,apg])
    await B.evaluate(near); await B.wait_for_timeout(1500); ba=json.loads(await J(B,"__acts()"))
    await B.evaluate("__run(0)"); await B.wait_for_timeout(2500); bpg=json.loads(await J(B,"__P().pg&&[__P().pg.i,__P().pg.seated]"))
    ok(ba[0]=='Subirse a Cuco' and bpg and bpg[0]==1, 'Beto se sube atrás de Ana (otro asiento)', [ba,bpg])
    rem=json.loads(await J(A,"__rem()")); ok(any(r[0]=='Beto' for r in rem), 'Ana ve a Beto montado', rem)
    c0=json.loads(await J(A,"[__CU.x,__CU.z]"))
    await A.evaluate("__keys.KeyW=true; const r=__step(120); __keys.KeyW=false; 1")
    await A.wait_for_timeout(300); await B.wait_for_timeout(9000)
    ca,cb=json.loads(await J(A,"[__CU.x,__CU.z]")), json.loads(await J(B,"[__CU.x,__CU.z]"))
    ok(d(ca,c0)>5 and d(ca,cb)<3, 'Ana guía a Cuco y Beto lo ve en el mismo lugar', [c0,ca,cb])
    await A.evaluate("__run(0)"); await A.wait_for_timeout(2500)
    ba=json.loads(await J(B,"__acts()"))
    await B.evaluate("__run(1)"); await B.wait_for_timeout(1000); bpg=json.loads(await J(B,"__P().pg&&[__P().pg.i]"))
    ok('Guiar a Cuco' in ba and bpg==[0], 'Ana se baja y Beto puede pasar a guiar', [ba,bpg])
    c0=cb
    await B.evaluate("__keys.KeyW=true; const r=__step(80); __keys.KeyW=false; 1")
    await B.wait_for_timeout(300); await A.wait_for_timeout(9000)
    ca,cb=json.loads(await J(A,"[__CU.x,__CU.z]")), json.loads(await J(B,"[__CU.x,__CU.z]"))
    ok(d(cb,c0)>5 and d(ca,cb)<3, 'Beto guía a Cuco y Ana lo ve en el mismo lugar', [c0,ca,cb])
    ok(not ea and not eb, 'sin errores', [ea[:3], eb[:3]])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
