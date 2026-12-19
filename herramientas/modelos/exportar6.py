# Saca del juego las figuras de los animales chiquitos del mar (ronda 6) (puntos, colores y caritas): python3 exportar.py juego.html salida.json
import asyncio, json, sys
from playwright.async_api import async_playwright
exec(open('/tmp/lod/medir_zonas.py').read().split("async def m():")[0].replace("HTML,Q,OUT=sys.argv[1],sys.argv[2],sys.argv[3]","HTML,Q,OUT=sys.argv[1],'high',sys.argv[2]"))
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
      const G=UWA.G; for(const k of ['fish','sardine','clown','lantern','angler','seahorse','crab','flyfish']){ put(k,G[k]); const A=G[k].attributes.aw; out[k].aw=A?Array.from(A.array).map(v=>+v.toFixed(3)):null; }
      const rr=(D)=>{ const s=atob(D.b); return Array.from({length:D.n},(_,i)=>s.charCodeAt(D.n*9+i)); }; out.R={angler:rr(LU_PIEL), seahorse:rr(HP_PIEL), crab:rr(CG_PIEL), fish:rr(PC_PIEL), clown:rr(PY_PIEL), lantern:rr(LN_PIEL), flyfish:rr(PV_PIEL), sardine:rr(SD_PIEL)};
      out.EY={lure:[0,0.355,0.571]};
      return JSON.stringify(out); })()""")
    open(OUT,'w').write(r); d=json.loads(r)
    for k,v in d.items():
      if 'n' in v: print(k, v['n'], (len(v['i'])//3 if v['i'] else v['n']//3), v['attrs'], v.get('variantes',''), v.get('nb',''))
    print(errs[:2]); await b.close()
asyncio.run(m())
