# v286: al escoger el lanzamiento (Rápida/Curva/Lenta presionado) la cámara se acerca a la zona de strike; al soltar, vuelve detrás del lanzador.
# Se prueba en la práctica de lanzar (el partido y el juego libre usan la misma cámara: bbPitchCam).
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); window.__autoListo=1; localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__btns=()=>['M','T','L','R','B'].map(k=>ui('bb'+k).hidden?'':ui('bb'+k).textContent).join('|'); return 1; })()""")
    d=lambda: "(()=>{ const S=BBS; return +Math.hypot(camera.position.x-S.x, camera.position.z-S.z).toFixed(2); })()"
    r=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x,S.h+.3,S.z-S.MOUND+1); __run(.3); bbPracStart('pitch'); __run(2); const out={};
      __run(4,()=>BBG.st==='none' && BBG.next<=0 && !BBG.myThrow); const D=()=>{ const c=camera.position; return +Math.hypot(c.x-S.x,c.z-S.z).toFixed(2); };
      const v=new THREE.Vector3(); const L=()=>{ camera.getWorldDirection(v); return +v.z.toFixed(2); };
      out.antes=D(); bbBtn('L',true); __run(.6); out.cerca=D(); out.mira=L(); out.ring=BBG.aimRing.visible;
      // la zona de strike y el circulito se ven en la pantalla
      const p=BBG.aimRing.position.clone().project(camera); out.ringPant=[+p.x.toFixed(2),+p.y.toFixed(2)];
      bbBtn('L',false); __run(.25); out.medio=D(); __run(.5); out.despues=D(); return JSON.stringify(out); })()"""))
    ok(r['antes']>14 and r['cerca']<6.5 and r['mira']>.8 and r['ring'] and abs(r['ringPant'][0])<.6 and abs(r['ringPant'][1])<.6 and r['despues']>14 and r['cerca']<r['medio']<r['despues']+.01,
       'práctica de lanzar: al apretar Rápida la cámara se acerca a la zona de strike (el circulito se ve al centro) y al soltar vuelve detrás del lanzador', r)
    f=json.loads(await ev("""(()=>{ bbPracEnd(); __run(.8); const S=BBS, c=camera.position; const lejos=+Math.hypot(c.x-S.x,c.z-S.z).toFixed(2);
      // sin lanzamiento (caminando) la cámara es la normal
      return JSON.stringify({lejos, k:BBPC.k}); })()"""))
    ok(f['lejos']>8 and f['k']==0, 'sin lanzar, la cámara es la de siempre', f)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
