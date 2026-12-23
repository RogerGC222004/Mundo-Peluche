# pone cada mascota nueva, camina y nada con ella: sin errores, y que sus huesitos se muevan
import asyncio, sys, json
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(sys.argv[1]).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":640,"height":360}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: errs.append(m.text[:200]) if m.type=='warning' and ('mascota' in m.text or 'ojitos' in m.text) else None)
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("""(()=>{ window.__run=(sec)=>{ let t=clock.elapsedTime; const n=Math.round(sec/.05); for(let i=0;i<n;i++){ clock.elapsedTime=(t+=.05); update(.05,t); petsUpdate(.05,t); } }; startGame(); return 1; })()""")
    await pg.wait_for_timeout(2500); await ev("window.requestAnimationFrame=()=>0; 1")
    for id in ['pt_panda','pt_hamster','pt_raton','pt_zorro','pt_perro','pt_conejo','pt_gato','pt_cerdito','pt_oveja','pt_pato','pt_pinguino','pt_rana','pt_buho']:
      r=await ev("""(()=>{ pets.eq='%s'; if(!pets.own.includes('%s')) pets.own.push('%s'); __run(.3); const I=myPet.inst; if(!I||!I.P.nw) return 'sin figura nueva';
        const B=Object.values(I.P.nw.sk.b), rot=()=>B.map(b=>b.rotation.x+b.rotation.y+b.rotation.z).reduce((a,c)=>a+Math.abs(c),0);
        const x0=player.pos.x; let mx=0; for(let i=0;i<30;i++){ player.pos.x+=.15; __run(.05); mx=Math.max(mx,rot()); } renderer.render(scene,camera);
        const d=Math.hypot(I.x-player.pos.x,I.z-player.pos.z); const bv=I.P.nw.bi?(' bigotes cerca '+I.P.nw.bi.visible+(()=>{ const c0=camera.position.clone(); camera.position.x+=40; petsUpdate(.05,clock.elapsedTime); const v=I.P.nw.bi.visible; camera.position.copy(c0); petsUpdate(.05,clock.elapsedTime); return ', lejos '+v; })()):''; return 'camina: giros '+mx.toFixed(2)+bv+', lejos de ti '+d.toFixed(1)+', se ve '+I.P.root.visible+', ojitos '+GOOGLY.list.filter(e=>{ let q=e.g; while(q.parent) q=q.parent; return q===scene && (()=>{ let w=e.g; while(w && w!==I.P.root) w=w.parent; return !!w; })(); }).length; })()""" % (id,id,id))
      print(id, r)
    # en el estudio de la tienda: abrir y cerrar varias veces
    r=await ev("""(()=>{ const n0=GOOGLY.list.length; for(const id of ['pt_conejo','pt_rana','pt_buho','pt_pollito','pt_conejo']){ petTry={id}; window.shopOpen=()=>true; petStudio(.016,1); } petTry=null; window.shopOpen=()=>false; petStudio(.016,1); return 'ojitos en la lista antes '+n0+' después '+GOOGLY.list.length; })()""")
    print('estudio', r); print('errs', errs[:4]); await b.close()
asyncio.run(m())
