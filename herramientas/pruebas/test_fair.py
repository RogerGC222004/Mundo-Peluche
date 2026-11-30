# Feria: las 6 placas dicen su juego y un «bot» juega una ronda corta de Canasta, Bateo, Baile y Topos
# (con tiempo de mentira que avanza paso a paso, así no depende de qué tan rápido va la computadora).
# Revisa que se pueda anotar en cada uno, que el juego termine solo y que den monedas.
import asyncio, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
src=open('/home/claude/mundo-peluche.html').read()
for a,b in [("const ML=.62, mallet=new THREE.Group();","window.__MOLES=moles; const ML=.62, mallet=new THREE.Group();"),
            ("function swingAt(age,t){","window.__BATC=()=>CONTACT*SW; function swingAt(age,t){"),
            ("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){")]:
  assert src.count(a)==1, a; src=src.replace(a,b,1)
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+src
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    ctx=await b.new_context(viewport={"width":640,"height":300}, locale='es-MX'); pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("if(!sessionStorage.getItem('tfair')){ sessionStorage.setItem('tfair','1'); localStorage.clear(); } localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false, autoRes:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route)
    ev=lambda s: asyncio.wait_for(pg.evaluate("s=>__T.ev(s)", s), 600)
    R=[]
    def ok(c,t,x=''):
      R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
    await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    await ev("startGame()"); await pg.wait_for_timeout(1500)
    # reloj de mentira: performance.now y el reloj del juego avanzan 0.05 s por paso
    await ev("""window.requestAnimationFrame=()=>0; window.__vt=performance.now()/1000; performance.now=()=>window.__vt*1000;
      window.__run=(sec,fn)=>{ let t=clock.elapsedTime; const n=Math.round(sec/.05); for(let i=0;i<n;i++){ clock.elapsedTime=(t+=.05); window.__vt+=.05; if(fn && fn(i)===true) return true; update(.05,t); } return false; };
      window.__play=(i,setup,bot,sec)=>{ startMini(MINIS[i]); const M=player.mg; if(!M) return null; setup(M);
        __run(sec,()=>{ if(M.over) return true; bot(M); }); return M; }; 1""")
    # 1) las placas
    want=['Jugar Canasta','Jugar Bateo','Jugar Baile','Jugar Topos','Jugar hockey','Subir a la rueda']
    labs=await ev("""(()=>{ const out=[]; for(let i=0;i<6;i++){ const d=MINIS[i], pd=d.pads[0], q=bW(d.e,pd[0],0,pd[1]); player.pos.set(q.x,groundAt(q.x,q.z,99),q.z); player.vel.set(0,0,0); __run(.3);
      const a=mgActions(); out.push(a&&a[0]&&a[0].label); } return out; })()""")
    ok(labs==want, 'las 6 placas de la feria dicen su juego', labs)
    async def result(c0):
      r=json.loads(await ev("JSON.stringify({over:!!(player.mg&&player.mg.over), d:player.mg&&player.mg.data, res:document.getElementById('mgResText').textContent})"))
      await pg.wait_for_timeout(600)   # las monedas llegan un ratito después
      c1=await ev("coins"); await ev("document.getElementById('mgDone').click(); 1"); await pg.wait_for_timeout(200)
      r['ganó']=c1-c0; r['d']=r['d'] or {}; return r
    # 2) Canasta: 12 s; tira cuando el medidor está en el punto bueno
    c0=await ev("coins")
    await ev("""__play(0, M=>{ M.t0-=28; }, M=>{ const p=.5+.5*Math.sin(M.t*2.7); if(Math.abs(p-.62)<.03 && !(M.__l>M.t-.7)){ M.__l=M.t; mgInput('shoot',true); } }, 40) && 1""")
    r=await result(c0)
    ok(r['over'] and r['d'].get('baskets',0)>=2 and r['ganó']>0, 'Canasta: mete canastas, termina sola y da monedas', [r['res'], 'monedas +%d'%r['ganó']])
    # 3) Bateo: 4 lanzamientos; batea justo cuando llega la pelota
    c0=await ev("coins")
    await ev("""__play(1, M=>{ M.data.total=4; M.data.next=.3; }, M=>{ const b=M.data.ball, now=performance.now()/1000; if(b && !b.hit && !b.hitAt && Math.abs(now+__BATC()-b.tArr)<.027) mgInput('swing',true); }, 60) && 1""")
    r=await result(c0)
    ok(r['over'] and r['d'].get('hits',0)>=3 and r['ganó']>0, 'Bateo: le pega a la pelota, termina solo y da monedas', [r['res'], 'monedas +%d'%r['ganó']])
    # 4) Baile: los últimos 12 s de la canción; pisa cada flecha a tiempo
    c0=await ev("coins")
    await ev("""__play(2, M=>{ delete M.data.a0; M.t0-=22; M.data.notes=M.data.notes.filter(n=>n.t>22.5); window.__nN=M.data.notes.length; },
      M=>{ const T=M.t; for(const n of M.data.notes) if(!n.done && Math.abs(n.t-T)<.03) mgInput(n.lane,true); }, 30) && 1""")
    nN=await ev("__nN"); r=await result(c0); d=r['d']
    ok(r['over'] and nN>=8 and d.get('perfect',0)+d.get('good',0)>=nN-1 and r['ganó']>0, 'Baile: pisa las flechas a tiempo, termina solo y da monedas', [r['res'], 'flechas', nN, 'monedas +%d'%r['ganó']])
    # 5) Topos: 8 s; golpea solo los topos que están arriba
    c0=await ev("coins")
    await ev("""__play(3, M=>{ M.t0-=22; }, M=>{ __MOLES.forEach((o,k)=>{ if(o.want && o.up>.5 && !o.bonk) mgInput(k,true); }); }, 30) && 1""")
    r=await result(c0)
    ok(r['over'] and r['d'].get('hits',0)>=5 and r['ganó']>0, 'Topos: golpea topos, termina solo y da monedas', [r['res'], 'monedas +%d'%r['ganó']])
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
