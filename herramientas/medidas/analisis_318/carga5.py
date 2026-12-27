# la carga por partes: errores, avance de la barra, el tramo más largo sin contestar y el total
import sys,json,asyncio
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read(); J=sys.argv[1]; Q=json.loads(sys.argv[2]) if len(sys.argv)>2 else {'quality':'low'}; PP=len(sys.argv)<4; LENTO=int(sys.argv[4]) if len(sys.argv)>4 else 0
PRE="<script>window.__porPartes=%s; window.__EV=[]; window.__G=[]; { let u=performance.now(); const MC=new MessageChannel(); MC.port1.onmessage=()=>{ const n=performance.now(); if(n-u>60) __G.push([Math.round(n),Math.round(n-u)]); u=n; if(!window.__fin) MC.port2.postMessage(0); }; MC.port2.postMessage(0); } %s</script>"%('true' if PP else 'false', "{ const r=requestAnimationFrame.bind(window); window.requestAnimationFrame=f=>r(()=>setTimeout(()=>f(performance.now()),%d)); }"%LENTO if LENTO else '')
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+PRE+open(J).read().replace("    step(txt,frac){","    step(txt,frac){ __EV.push([Math.round(performance.now()),+frac.toFixed(3),txt]);",1)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360},locale='es-MX',has_touch=True,is_mobile=True); pg.on("pageerror",lambda e:print('ERR',str(e)[:400],(e.stack or '')[:300])); pg.on("console",lambda m:print('C',m.type,m.text[:300]) if m.type in('warning','error') and 'GL Driver' not in m.text and 'net::' not in m.text and 'THREE.' not in m.text and 'Canvas2D' not in m.text and 'three.min' not in m.text else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({'qDef':1,**Q}))
    async def r(r):
      u=r.request.url
      if u.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL,content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*",r); await pg.goto("https://test.local/",timeout=120000); n=0
    while not await pg.evaluate("!!(window.__LD&&(__LD.done||__LD.failed))"):
      n+=1
      try: await pg.touchscreen.tap(200+n%50,200); await pg.keyboard.press('KeyW')
      except Exception as e: pass
      await pg.evaluate("dispatchEvent(new Event('resize')); document.dispatchEvent(new Event('visibilitychange')); dispatchEvent(new Event('blur'));")
      await pg.wait_for_timeout(150)
    await pg.wait_for_timeout(1500); r=json.loads(await pg.evaluate("window.__fin=1, JSON.stringify([__EV,__G,__LD.failed,__LD.pausas,document.getElementById('ldErrTech')?document.getElementById('ldErrTech').textContent:''])"))
    E,G=r[0],r[1]; print('falló' if r[2] else 'cargó',r[4],'pausas',r[3],'toques',n); print('avance',[(e[0]-E[0][0],e[1],e[2]) for e in E if e[2] or e is E[-1]]); print('total desde el primer paso',E[-1][0]-E[0][0],'desde abrir',E[-1][0]); print('tramos sin contestar más largos',sorted(G,key=lambda x:-x[1])[:14]); s=sorted(E,key=lambda e:e[0]); mx=max((s[i+1][0]-s[i][0],s[i][1]) for i in range(len(s)-1)); print('la barra se queda quieta como máximo',mx); await b.close()
asyncio.run(m())
