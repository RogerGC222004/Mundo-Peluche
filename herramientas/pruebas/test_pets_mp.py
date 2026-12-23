import asyncio, re, sys, json
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("function frame(){","window.__PE={pets, savePets, P:()=>player, myPet, rem:()=>[...mp.remotes.values()].map(r=>[r.name, r.pet?r.pet.id:null, r.pet?r.pet.name:null, r.pet?r.pet.P.root.visible:null, r.pet?+Math.hypot(r.pet.x-r.pos.x,r.pet.z-r.pos.z).toFixed(2):null]), pres:()=>JSON.stringify(petPresence()), bytes:()=>mp.presBytes}; function frame(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
# (v315: espera a que se vea, hasta 60 s: con dos teléfonos a la vez esta computadora va a menos de 1 cuadro por segundo)
async def hasta(pg,cond,seg=60):
  for k in range(seg*4):
    v=json.loads(await pg.evaluate("JSON.stringify(__PE.rem())"))
    if v and cond(v[0]): return v
    await pg.wait_for_timeout(250)
  return v
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":500,"height":300}); await ctx.add_init_script("window.__NOR=true; localStorage.setItem('mundoPelucheEnLinea','{\"on\":true,\"tip\":true}'); ")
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
    B,eb=await open_game(ctx,'Beto'); await B.wait_for_selector('#mpCode',state='visible',timeout=120000); await B.fill('#mpCode',code,timeout=120000); await B.evaluate("document.getElementById('mpJoin').click()"); await B.wait_for_timeout(2500)
    await A.evaluate("(()=>{ __PE.pets.own=['pt_dragon','pt_gato']; __PE.pets.eq='pt_dragon'; __PE.pets.names={pt_dragon:'Chispitas'}; __PE.savePets(); })()")
    v=await hasta(B,lambda r:r[1]=='pt_dragon' and r[2]=='Chispitas' and r[3])
    ok(v and v[0][0]=='Ana' and v[0][1]=='pt_dragon' and v[0][2]=='Chispitas' and v[0][3], 'Beto ve el dragón «Chispitas» de Ana', v)
    await A.evaluate("(()=>{ __PE.pets.eq='pt_gato'; __PE.pets.names.pt_gato='Pelusa'; __PE.savePets(); })()")
    v=await hasta(B,lambda r:r[1]=='pt_gato' and r[2]=='Pelusa' and r[3])
    ok(v and v[0][1]=='pt_gato' and v[0][2]=='Pelusa' and v[0][3], 'Ana cambia a su gato «Pelusa» y Beto lo ve', v)
    await A.evaluate("(()=>{ __PE.pets.eq=''; __PE.savePets(); })()")
    v=await hasta(B,lambda r:r[1] is None)
    ok(v and v[0][1] is None, 'Ana se quita la mascota y a Beto ya no le sale', v)
    ok(not ea and not eb, 'sin errores', [ea[:3], eb[:3]])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
