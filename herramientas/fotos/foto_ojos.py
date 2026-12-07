# Foto en el juego de un animalito con sus ojitos saltones (los ojos se dibujan aparte, en vivo)
import asyncio, os, json, base64, sys
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
kind=sys.argv[1]; idxs=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":640,"height":480}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'high', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); update(.05,t); } }; return 1; })()")
    shots=[]
    for i in idxs:
      u=await ev(f"""(()=>{{ const L=critters.filter(c=>c.kind==='{kind}'), c=L[{i}%L.length]; player.pos.set(c.home.x+12,terrainH(c.home.x+12,c.home.y),c.home.y); __run(1.5);
        player.pos.set(c.pos.x+3,terrainH(c.pos.x+3,c.pos.z),c.pos.z+3); __run(1.2); plush.visible=false;
        const f=c.g.rotation.y, d=1.25*(c.s||1), P=c.g.position; camera.position.set(P.x+Math.sin(f+.45)*d, P.y+.75*(c.s||1), P.z+Math.cos(f+.45)*d); camera.lookAt(P.x,P.y+.5*(c.s||1),P.z); camera.updateMatrixWorld();
        renderer.render(scene,camera); return renderer.domElement.toDataURL('image/jpeg',.9); }})()""")
      shots.append(u)
    for k,u in enumerate(shots): open(f"{out}_{k}.jpg",'wb').write(base64.b64decode(u.split(',')[1]))
    print('errs',errs[:3]); await b.close()
asyncio.run(m())
