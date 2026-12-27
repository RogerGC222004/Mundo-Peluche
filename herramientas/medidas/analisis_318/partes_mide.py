# cuánto tarda cada instrucción del arranque (con partes.js mide)
import sys,json,asyncio,re
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read(); J=sys.argv[1]; Q=json.loads(sys.argv[2]) if len(sys.argv)>2 else {'quality':'low'}
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style><script>window.__TP=[]; window.__tp=n=>{ __TP.push(n,performance.now()); };</script>'+open(J).read()
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360},locale='es-MX',has_touch=True,is_mobile=True); pg.on("pageerror",lambda e:print('ERR',str(e)[:300]))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({'qDef':1,**Q}))
    async def r(r):
      u=r.request.url
      if u.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL,content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*",r); await pg.goto("https://test.local/",timeout=120000); await pg.wait_for_function("window.__LD&&__LD.done",timeout=180000)
    T=await pg.evaluate("__TP"); L=[(T[i],T[i+1]) for i in range(0,len(T),2)]; D=[(L[i+1][1]-L[i][1],L[i][0]) for i in range(len(L)-1)]; tot=L[-1][1]-L[0][1]; print('total',round(tot)); src=open('/home/claude/mundo-peluche.html').read().split('\n')
    print('mayores'); [print(round(d),l) for d,l in sorted(D,reverse=True)[:40]]; ac=0; t0=L[0][1]; json.dump([[l,round(t-t0,1)] for l,t in L],open('/tmp/partes_t.json','w')); await b.close()
asyncio.run(m())
