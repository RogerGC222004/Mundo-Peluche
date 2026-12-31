# v281: «Otros jugadores sencillos»: los demás se ven como peluches base de su color, dibujados juntos (copias); al apagarlo vuelven con su ropa
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
ok=lambda c,t: print(('BIEN ' if c else 'MAL  ')+t)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ const bodies=SHOP.filter(it=>it.slot==='body').map(it=>it.id), hats=SHOP.filter(it=>it.slot==='hat').map(it=>it.id), tops=SHOP.filter(it=>it.slot==='top').map(it=>it.id);
      window.__R=[]; for(let i=0;i<8;i++){ const r=makeRemote(i%8,'Amigo '+i); const x=START.x+(i%4-1.5)*2, z=START.z-6-Math.floor(i/4)*2; r.pos.set(x,groundAt(x,z,999),z); r.target.copy(r.pos); r.obj.position.copy(r.pos); r.uid='t'+i; mp.remotes.set('t'+i,r);
        const ou={body:bodies[i%bodies.length]}; if(hats.length) ou.hat=hats[i%hats.length]; if(tops.length) ou.top=tops[i%tops.length]; r.ou=ou; r.ouKey=JSON.stringify(ou); applyOutfit(r.obj,ou); __R.push(r); }
      updateRemotes(.05,clock.elapsedTime); splTick(); return 1; })()""")
    cnt="(()=>{ let piezas=0, capa0=0; const vis=(o,root)=>{ for(let q=o;q;q=q.parent){ if(!q.visible) return false; if(q===root) return true; } return false; }; for(const r of __R) r.obj.traverse(o=>{ if(o.isMesh && vis(o,r.obj)){ piezas++; if(o.layers.test(camera.layers)) capa0++; } }); const n=[...SPL.G.values()].reduce((a,G)=>a+G.im.count,0); return JSON.stringify({spl:__R.filter(r=>r.spl).length, piezas, visibles:capa0, copias:n, grupos:SPL.G.size}); })()"
    r0=json.loads(await ev(cnt))
    ok(r0['spl']==0 and r0['copias']==0 and r0['visibles']>8*10, 'apagado: los demás se ven con su ropa como siempre %s'%r0)
    await ev("settings.simpleOthers=true; updateRemotes(.05,clock.elapsedTime); splTick(); 1")
    r1=json.loads(await ev(cnt))
    # (v323: 9 grupos y no 8: de lejos la boquita usa su figura ligera y de cerca la detallada)
    ok(r1['spl']==8 and r1['visibles']==0 and r1['copias']==8*14 and r1['grupos']<=9, 'prendido: los 8 se ven sencillos, todas sus piezas se dibujan juntas (%d copias en %d grupos) %s'%(r1['copias'],r1['grupos'],r1))
    r=json.loads(await ev("(()=>{ const lab=__R.every(r=>r.label.layers.test(camera.layers)); const G=[...SPL.G.values()].find(G=>G.kind==='b'); const c=new THREE.Color().fromArray(G.im.instanceColor.array,3*0), c2=new THREE.Color().fromArray(G.im.instanceColor.array,3); return JSON.stringify({nombres:lab, color1:c.getHexString(), color2:c2.getHexString(), distintos:c.getHexString()!==c2.getHexString(), cuerpo:G.im.geometry===fjBodyGeoLo()}); })()"))
    ok(r['nombres'] and r['distintos'] and r['cuerpo'], 'cada uno con su color y su nombre arriba, con el cuerpo ligero %s'%r)
    a=json.loads(await ev("(()=>{ const r=__R[0], G=[...SPL.G.values()].find(G=>G.kind==='b'); r.target.x+=3; r.moving=1; for(let i=0;i<20;i++){ updateRemotes(.05,clock.elapsedTime+i*.05); splTick(); } const x=G.im.instanceMatrix.array[12]; return JSON.stringify({x:+x.toFixed(2), real:+r.obj.position.x.toFixed(2)}); })()"))
    ok(abs(a['x']-a['real'])<.05, 'se siguen moviendo: la copia va donde está el jugador %s'%a)
    h=json.loads(await ev("(()=>{ __R[1].obj.visible=false; splTick(); const n=[...SPL.G.values()].reduce((a,G)=>a+G.im.count,0); __R[1].obj.visible=true; return JSON.stringify({copias:n}); })()"))
    ok(h['copias']==7*14, 'si un jugador no se ve (por ejemplo, va en coche), su copia tampoco %s'%h)
    await ev("(()=>{ const ou={}; __R[2].ou=ou; return 1; })()")
    await ev("settings.simpleOthers=false; updateRemotes(.05,clock.elapsedTime); splTick(); 1")
    r2=json.loads(await ev(cnt))
    ok(r2['spl']==0 and r2['copias']==0 and r2['piezas']==r2['visibles'] and abs(r2['piezas']-r0['piezas'])<40, 'al apagarlo vuelven con su ropa y se dibujan como antes %s'%r2)
    t=await ev("(()=>{ I18N.set('en'); const t=document.querySelector('label[for=optSimple]').firstChild.textContent; I18N.set('es'); return t; })()")
    ok('Simple other players' in t, 'la opción también en inglés: %s'%t)
    ok(not errs, 'sin errores %s'%errs[:3]); await b.close()
asyncio.run(m())
