# v295: personajes más bonitos. Ronda 1: Tortu (panza con placas, orilla del caparazón, colita, garritas, campanita; parpadea solo con los ojitos del peluchito),
# Topo (ojitos que parpadean, overol, bigotes, lámpara que se prende de noche, mesita con piedras y carretilla; muchas menos piezas) y Fresita (detrás de su mostrador, semillitas en filas, canasta).
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__SH=s=>{ const t=Date.now()/1000, x=t%1800; SHW.off=-(x-s)*1000; }; __SH(1200); return 1; })()""")
    r=json.loads(await ev("""(()=>{ const o={}; const T=PIER.tortu, tu=T.o.userData; const hood=[]; T.o.traverse(m=>{ if(m.isMesh && m.material && m.material.color && m.material.color.getHex()===0xfbf6ee) hood.push(m.scale.y); });
      const [x,z]=pW(0,PIER.HZ); player.pos.set(x,PIER.Y,z); __run(.5); T.blinkT=-1; __run(.05); o.tb=tu.eyes.map(e=>+e.scale.y.toFixed(3)); const hood2=[]; T.o.traverse(m=>{ if(m.isMesh && m.material && m.material.color && m.material.color.getHex()===0xfbf6ee) hood2.push(m.scale.y); }); o.hood=JSON.stringify(hood)===JSON.stringify(hood2) && hood.length===2; __run(.4); o.to=tu.eyes.map(e=>+e.scale.y.toFixed(3));
      T.sold=1; __run(.1); o.tw=T.wave>clock.elapsedTime;
      const U=MS.topo.userData; let n=0; MS.topo.traverse(m=>{ if(m.isMesh) n++; }); o.topoPiezas=n; player.pos.set(MS.topoX+3,MS.topoY,MS.topoZ+3); const dk=sky.dayK; sky.dayK=0; __run(.1); o.lamp=[U.glow.visible, U.lens.emissiveIntensity>1.5]; sky.dayK=1; __run(.1); o.day=!U.glow.visible; sky.dayK=dk; U.blinkT=-1; __run(.05); o.topoBlink=U.eyes.scale.y<.2;
      const v=FARM.vendor; const sp=FARM.vx!==undefined; v.updateMatrixWorld(true); const fp=v.getWorldPosition(new THREE.Vector3()); o.behind=+Math.hypot(fp.x-FARM.vx,fp.z-FARM.vz).toFixed(2); let nf=0; v.traverse(m=>{ if(m.isMesh) nf++; }); o.frePiezas=nf;
      player.pos.set(fp.x+3,fp.y,fp.z+3); __run(.3); v.userData.blinkT=-1; __run(.05); o.freBlink=v.userData.eyes.scale.y<.2; return JSON.stringify(o); })()"""))
    ok(r['tb'][0]<.02 and r['to'][0]==.085 and r['hood'], 'Tortu parpadea solo con los ojitos del peluchito (los del gorro de tortuga se quedan abiertos)', r)
    ok(r['tw'], 'Tortu saluda cuando le vendes (con la campanita)', r)
    ok(r['topoPiezas']<=7 and r['lamp']==[True,True] and r['day'] and r['topoBlink'], 'el Topo: en pocas piezas, parpadea y la lámpara de su casco se prende de noche', r)
    ok(.8<r['behind']<1.1 and r['frePiezas']<=4 and r['freBlink'], 'Fresita atiende detrás de su mostrador, en pocas piezas, y parpadea', r)
    ok(not errs, 'sin errores en la página', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
