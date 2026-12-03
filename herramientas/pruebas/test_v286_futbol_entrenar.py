# v286: ENTRENAR en el fútbol (solo, en la cancha): Velocidad (aro a tiempo), Tiro (contra el portero), Pase (compañero que se mueve), Regate (al aro con el balón),
# Defensa (quitarle el balón a un rival), Reflejos (de portero). Sube según cómo te fue; se guarda.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":960,"height":440}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
    a=json.loads(await ev("""(()=>{ const o={}; const [x,z]=FB.plate; player.pos.set(x,fbGround(),z); __run(.4); const A=fbActions(); o.lab=A && A[1] && A[1].label; fbTrOpen(); o.items=[...ui('bbTrL').querySelectorAll('.bb-tr-i')].map(b=>b.dataset.k); o.open=!ui('bbTr').hidden; return JSON.stringify(o); })()"""))
    await pg.wait_for_timeout(300)
    a.update(json.loads(await ev("""(()=>{ const o={}, S=STAD; player.pos.set(S.x,fbGround(),S.z); ui('bbTrL').querySelector('[data-k=fvel]').click(); o.tr=FB.tr && FB.tr.k; return JSON.stringify(o); })()""")))
    await pg.wait_for_timeout(300)
    ok(a['lab']=='🏋️ Entrenar' and a['items']==['fvel','tiro','pase','regate','defensa','reflejos'] and a['open'] and a['tr']=='fvel', 'en la placa del fútbol sale «🏋️ Entrenar» con los 6 ejercicios', a)
    # el ayudante: corre un ejercicio; 'act' es lo que se hace en cada intento
    await ev("""window.__drill=(k,act,ms)=>{ state='play'; if(!FB.tr || FB.tr.k!==k) fbTrStart(k); const R=()=>FB.tr; let guard=0;
      while(R() && !R().end && guard++<40){ __run(4,()=>{ state='play'; return R().ph==='go' || R().end; }); if(R().end) break; const i0=R().i; act(R()); __run(ms||14,()=>{ state='play'; return R().i>i0 || R().end; }); }
      __run(3,()=>{ state='play'; return R().end; }); const r=R(); return {k, i:r.i, ok:r.ok, end:r.end, v:FBST.s[k], hud:ui('fbTrTxt').textContent, res:!ui('bbTr').hidden}; }; 1""")
    v=json.loads(await ev("""JSON.stringify(__drill('fvel',R=>{ player.pos.set(R.tx,fbGround(),R.tz); }))"""))
    ok(v['i']==10 and v['ok']==10 and v['end'] and v['v']==53 and v['res'] and '🏋️' in v['hud'], 'Velocidad: llegar al aro a tiempo; al final sube (+3) y sale el resultado', v)
    await ev("ui('bbTrX').click(); 1"); await pg.wait_for_timeout(200)
    t=json.loads(await ev("""JSON.stringify(__drill('tiro',R=>{ const S=STAD; player.facing=Math.atan2(S.x+S.PX-player.pos.x,S.z+(Math.random()<.5?-3:3)-player.pos.z); fbShoot(.9); }))"""))
    ok(t['i']==10 and t['end'], 'Tiro: 10 tiros contra el portero (cuenta si es gol)', t)
    await ev("ui('bbTrX').click(); 1"); await pg.wait_for_timeout(200)
    p=json.loads(await ev("""JSON.stringify(__drill('pase',R=>{ fbPass(false); }))"""))
    ok(p['i']==10 and p['ok']>=6 and p['end'], 'Pase: el pase le llega a tu compañero que se mueve', p)
    await ev("ui('bbTrX').click(); 1"); await pg.wait_for_timeout(200)
    r=json.loads(await ev("""JSON.stringify(__drill('regate',R=>{ for(let j=0;j<80;j++){ const p=player.pos, dx=R.tx-p.x, dz=R.tz-p.z, d=Math.hypot(dx,dz); if(d<1) break; const st=Math.min(d,.35); p.x+=dx/d*st; p.z+=dz/d*st; player.facing=Math.atan2(dx,dz); __run(.05); } }))"""))
    ok(r['i']==10 and r['ok']>=8 and r['end'], 'Regate: llevar el balón al aro sin perderlo', r)
    await ev("ui('bbTrX').click(); 1"); await pg.wait_for_timeout(200)
    d=json.loads(await ev("""JSON.stringify(__drill('defensa',R=>{ for(let j=0;j<60 && FB.car===R.e;j++){ const e=R.e; player.pos.set(FB.p.x-.3,fbGround(),FB.p.z+.2); __run(.05); } },4))"""))
    ok(d['i']==10 and d['ok']>=7 and d['end'], 'Defensa: le quitas el balón al rival antes de que tire', d)
    await ev("ui('bbTrX').click(); 1"); await pg.wait_for_timeout(200)
    k=json.loads(await ev("""(()=>{ const r=__drill('reflejos',R=>{}); r.keeper=FB.ents.filter(e=>e.role==='GK' && e.trOff).length; ui('bbTrX').click(); state='play'; r.after=FB.ents.some(e=>e.role==='GK' && !e.trOff && e.obj.visible) && !FB.ents.some(e=>e.tr); r.hud=ui('fbTrHud').hidden; r.ls=JSON.parse(localStorage.getItem('mundoPelucheFut')).s.fvel; return JSON.stringify(r); })()"""))
    ok(k['i']==10 and k['end'] and k['keeper']==1 and k['after'] and k['hud'] and k['ls']==53, 'Reflejos: eres el portero (el de la CPU se quita); al terminar todo vuelve como estaba y se guarda', k)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
