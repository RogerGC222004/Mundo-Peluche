# v306 (revisión con robot): al viajar con el mapa te bajas solo del coche, guardas la caña y se corta la subida al trampolín (antes te quedabas sentado en el coche o seguías pescando en el otro lugar)
import asyncio, os, json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: errs.append(m.text) if m.type=='error' or (m.type=='warning' and ('Shader' in m.text or 'WebGLProgram' in m.text)) else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if await fuentes(r): return
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; }; return 1; })()""")
    await ev("""(()=>{ window.acts=()=>[actA,actB,actC,...(PA||[])].filter(Boolean); window.__F=()=>TELEPORTS.find(t=>t.id==='feria'); window.__d=()=>{ const F=__F(); return +Math.hypot(player.pos.x-F.x,player.pos.z-F.z).toFixed(1); }; return 1; })()""")
    # 1. coche: subirse, quedar sentado, viajar a la feria
    a=await ev("""(()=>{ player.pos.set(451,groundAt(451,-22,99),-22); __run(.1); scanActions(); const d=acts().find(x=>/Abrir puerta/.test(x.label)); if(d){ d.run(); __run(.5); } player.pos.set(451,groundAt(451,-19,99),-19); __run(.1); scanActions(); const o=acts().find(x=>/^Subir/.test(x.label)); if(!o) return 'no'; o.run(); return o.label; })()""")
    await pg.wait_for_timeout(5000)
    a=json.loads(await ev("""JSON.stringify((()=>{ __run(.2); const k=player.car&&player.car.kind; teleportTo(__F()); __run(.5); scanActions(); return {antes:k, coche:!!player.car, dist:__d(), vis:plush.visible}; })())"""))
    ok(a['antes']=='seated' and not a['coche'] and a['dist']<3 and a['vis'], 'sentado en el coche y viajas: llegas a la feria y ya no estás en el coche', a)
    # 2. pescando en el muelle y viajas: se guarda la caña
    a=json.loads(await ev("""JSON.stringify((()=>{ player.pos.set(1540.9,groundAt(1540.9,-1956.6,99),-1956.6); __run(.1); scanActions(); const o=acts().find(x=>/Pescar/.test(x.label)); if(!o) return {no:1}; o.run(); __run(1); const f=!!player.fish; teleportTo(__F()); __run(1); scanActions(); return {antes:f, pesca:!!player.fish, busy:!!player.busy, dist:__d(), acts:acts().map(x=>x.label)}; })())"""))
    ok(a.get('antes') and not a['pesca'] and not a['busy'] and a['dist']<3 and not any('pique' in x or 'pescar' in x for x in a['acts']), 'pescando y viajas: llegas sin la caña (antes seguías esperando que picara en la feria)', a)
    # 3. subiendo al trampolín y viajas a la mitad: ya no te regresa
    a=json.loads(await ev("""JSON.stringify((()=>{ player.pos.set(-187,groundAt(-187,-141,99),-141); __run(.1); scanActions(); const o=acts().find(x=>/Subirse al trampol/.test(x.label)); if(!o) return {no:1}; o.run(); __run(.3); const t=!!player.tramp; teleportTo(__F()); __run(2); return {antes:t, tramp:!!player.tramp, busy:!!player.busy, dist:__d()}; })())"""))
    ok(a.get('antes') and not a['tramp'] and not a['busy'] and a['dist']<3, 'viajas mientras subes al trampolín: te quedas en la feria (antes la subida te regresaba)', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
