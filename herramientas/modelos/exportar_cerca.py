# Saca del juego las figuras de cerca de los animalitos que son muchos (puntos, colores y caritas) para lejos.py: python3 exportar_cerca.py juego.html cerca.json
# (usa las herramientas de medir_zonas.py: ponlo junto a este archivo o cambia la ruta de abajo)
import asyncio, json, sys
from playwright.async_api import async_playwright
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'medir_zonas.py')).read().split("async def m():")[0].replace("HTML,Q,OUT=sys.argv[1],sys.argv[2],sys.argv[3]","HTML,Q,OUT=sys.argv[1],'high',sys.argv[2]"))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    ctx=await b.new_context(viewport={"width":780,"height":360}); pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps(OPTS))
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: asyncio.wait_for(pg.evaluate("s=>__T.ev(s)", s), 600)
    r=await ev("""(()=>{ const out={}; const put=(k,g)=>{ const P=g.attributes.position, C=g.attributes.color; out[k]={n:P.count, p:Array.from(P.array).map(v=>+v.toFixed(5)), c:C?Array.from(C.array).map(v=>+v.toFixed(3)):null, i:g.index?Array.from(g.index.array):null, attrs:Object.keys(g.attributes)}; };
      for(const S of UWA.sp) put(S.k,S.m.geometry); put('tucan',jiTucanGeo()); put('mono',jiMonoGeo()); put('rana',jiRanaGeo()); put('ping',wiPingGeo()); put('tucanAla',jiTucanAla()); put('pingAla',wiPingAla());
      for(const k of ['conejo','osito','cerdito','gatito','ovejita','pato','osoGoma']){ const L=critters.filter(c=>c.kind===k && c.body), nn=new Set(L.map(c=>{ const m=c.body.children.find(o=>o.isMesh); return m&&m.geometry.attributes.position.count; })); const c=L.find(c=>c.s===1)||L[0]; if(c){ put('cr_'+k,c.body.children.find(o=>o.isMesh).geometry); out['cr_'+k].variantes=[...nn]; { const [A,B]=c.def.colors[0], P=c.def.build(A,B); out['cr_'+k].nb=P.filter((q,i)=>i===0||(q[0]&&q[0].type==='TubeGeometry')).reduce((n,q)=>n+q[0].attributes.position.count,0); } } }
      return JSON.stringify(out); })()""")
    open(OUT,'w').write(r); d=json.loads(r)
    for k,v in d.items(): print(k, v['n'], (len(v['i'])//3 if v['i'] else v['n']//3), v['attrs'], v.get('variantes',''), v.get('nb',''))
    print(errs[:2]); await b.close()
asyncio.run(m())
