import asyncio, json, base64
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open('/home/claude/mundo-peluche.html').read()
html=html.replace("function frame(){","window.__P={pets, PETS, myPet, P:()=>player, cam:camera, show, step:(n,fn)=>{ for(let i=0;i<n;i++){ window.__tt=(window.__tt||100)+.033; if(fn) fn(i); update(.033,window.__tt); petsUpdate(.033,window.__tt); } }, petPresence, renderer, scene}; function frame(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    pg=await b.new_page(viewport={"width":900,"height":500}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheMonedas','500'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}))")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__P", timeout=120000); await pg.wait_for_timeout(1500)
    await pg.evaluate("document.getElementById('shopBtn').click()"); await pg.wait_for_timeout(600)
    await pg.evaluate("[...document.querySelectorAll('#shopTabs button')].find(b=>b.textContent.includes('Mascotas')).click()"); await pg.wait_for_timeout(400)
    n=await pg.evaluate("document.querySelectorAll('#shopGrid .shop-item').length"); ok(n>=12, 'la tienda enseña las mascotas', n)
    await pg.evaluate("document.querySelectorAll('#shopGrid .shop-item')[5].click()"); await pg.wait_for_timeout(1500)
    br=await pg.evaluate("[document.getElementById('shopBuy').hidden, document.getElementById('shopBuyTxt').textContent, document.getElementById('shopBuyBtn').textContent]")
    ok(not br[0] and br[2].startswith('Adoptar'), 'al tocar una mascota sale «Adoptar» con su precio', br); c0=int(await pg.evaluate("localStorage.getItem('mundoPelucheMonedas')"))
    await pg.evaluate("document.getElementById('shopBuyBtn').click()"); await pg.wait_for_timeout(500)
    cp=await pg.evaluate("[JSON.stringify(__P.pets), localStorage.getItem('mundoPelucheMonedas'), document.getElementById('shopPetName').hidden]"); pets=json.loads(cp[0])
    ok(len(pets['own'])==1 and pets['eq']==pets['own'][0] and int(cp[1])<c0 and not cp[2], 'la adoptas: es tuya, la traes puesta, te cobra y te pide un nombre', [cp, c0])
    await pg.fill('#petNameIn','Toby'); await pg.evaluate("document.getElementById('petNameBtn').click()"); await pg.wait_for_timeout(1200)
    nm=await pg.evaluate("[JSON.stringify(__P.pets.names), JSON.stringify(__P.petPresence()), localStorage.getItem('mundoPelucheMascotas')]")
    ok('Toby' in nm[0] and 'Toby' in nm[1] and 'Toby' in (nm[2] or ''), 'le pones nombre (Toby): se guarda y va en la presencia', nm)
    await pg.evaluate("document.getElementById('shopBack').click()"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.getElementById('soloBtn').click()"); await pg.wait_for_timeout(1500)
    # caminar: mover al jugador hacia adelante
    r=await pg.evaluate("""(()=>{ const P=__P.P(); const out=[]; const p0=P.pos.clone();
      __P.step(60,i=>{ P.vel.set(3.6,0,0); P.pos.x+=0.12; P.facing=Math.PI/2; }); P.vel.set(0,0,0);
      const m=__P.myPet.inst; out.push(['tras caminar', +P.pos.x.toFixed(2), +m.x.toFixed(2), +m.z.toFixed(2), +Math.hypot(m.x-P.pos.x,m.z-P.pos.z).toFixed(2), m.P.root.visible, m.name]);
      __P.step(40); out.push(['quieto', +Math.hypot(m.x-P.pos.x,m.z-P.pos.z).toFixed(2), +m.y.toFixed(2), +P.pos.y.toFixed(2)]);
      P.pos.x+=60; __P.step(2); out.push(['teletransporte', +Math.hypot(m.x-P.pos.x,m.z-P.pos.z).toFixed(2)]);
      return out; })()""")
    D={x[0]:x for x in r}
    ok(D['tras caminar'][4]<4.5 and D['tras caminar'][5] and D['tras caminar'][6]=='Toby', 'al caminar, tu mascota te sigue', D['tras caminar'])
    ok(D['quieto'][1]<3.5, 'si te paras, se queda cerquita', D['quieto'])
    ok(D['teletransporte'][1]<4.5, 'si te teletransportas, llega contigo', D['teletransporte'])
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
