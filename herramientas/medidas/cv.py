import sys; sys.path.insert(0,'/home/claude/trabajo/rev'); import asyncio,json
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read(); J=sys.argv[1]
OPC=dict(quality='low',qDef=1,hints=False,weather=False)
async def abre(p,opc=None,w=876,h=394,dpr=2,juego=J):
  html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style><script>{ const D=Date.now.bind(Date), o=%d; Date.now=()=>D()+o; }</script>'%0+open(juego).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":w,"height":h},device_scale_factor=dpr,locale='es-MX',has_touch=True,is_mobile=True)
  pg.on("pageerror",lambda e:print('ERR',str(e)[:400])); pg.on('console',lambda m:m.type in('warning','error') and any(x in m.text for x in('costura','Error')) and print('C',m.text[:300]))
  await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({**OPC,**(opc or {})}))
  async def route(r):
    if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
    elif "three" in r.request.url: await r.fulfill(body=REAL,content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*",route); await pg.goto("https://test.local/",timeout=120000); await pg.wait_for_function("window.__T",timeout=180000)
  ev=lambda s: pg.evaluate("s=>__T.ev(s)",s); await pg.wait_for_function("__T.ev('COS.on')",timeout=60000)
  return b,pg,ev
