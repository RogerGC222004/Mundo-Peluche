# v281: fútbol paso 1: el balón (conducir, pase, pase largo, tiro con fuerza, gol en la red, poste, cabezazo automático, barrida) y sus botones
# paso 2: porteros de la CPU (se lanzan, atajan o desvían, despejan, van por el balón suelto) y «Tapar» en tu área chica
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
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); updateSky(.05); } }; return 1; })()""")
    r=json.loads(await ev("""(()=>{ const S=STAD; player.pos.set(S.x-4,S.h+.08,S.z); player.facing=Math.PI/2; yaw=-Math.PI/2; __run(.3); const a={act:FB.act, botones:!ui('tball').hidden || ui('touch').hidden, piso:!!ui('tbtnsFoot')};
      keys.KeyW=true; __run(3, i=>{ yaw=-Math.PI/2; }); keys.KeyW=false; a.lleva=FB.own; a.delante=+(FB.p.x-player.pos.x).toFixed(2); return JSON.stringify(a); })()"""))
    ok(r['act'] and r['lleva'] and 0.3<r['delante']<1.2, 'en la cancha salen los botones del fútbol y al correr hacia el balón lo llevas pegadito %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; player.pos.set(S.x+25,S.h+.08,S.z+2); player.facing=Math.PI/2; FB.goalT=0; FB.p.set(S.x+25.6,S.h+.08+FB.r,S.z+2); FB.v.set(0,0,0); FB.cd=0; for(const q of FB.keepers){ q.miss=99; q.cool=99; } __run(.2); const g0=STAD_FX.score.slice(), own=FB.own;
      fbBtn('C',true); __run(.6); fbBtn('C',false); let gol=false, maxX=0; __run(3, i=>{ if(STAD_FX.score[0]!==g0[0]) gol=true; maxX=Math.max(maxX,FB.p.x-S.x); }); for(const q of FB.keepers){ q.miss=0; q.cool=0; } return JSON.stringify({own, gol, marcador:STAD_FX.score, maxX:+maxX.toFixed(2)}); })()"""))
    ok(r['own'] and r['gol'] and r['maxX']<45+1.8, 'tiro con fuerza (sin portero): gol, la red lo detiene y el marcador lo cuenta %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; const r={}; for(const L of [false,true]){ player.pos.set(S.x-10,S.h+.08,S.z); player.facing=Math.PI/2; FB.goalT=0; FB.p.set(S.x-9.4,S.h+.08+FB.r,S.z); FB.v.set(0,0,0); FB.cd=0; __run(.2); fbBtn(L?'B':'A',true); fbBtn(L?'B':'A',false); let maxY=0; __run(3,i=>{ maxY=Math.max(maxY,FB.p.y-S.h); }); r[L?'largo':'pase']={x:+(FB.p.x-S.x).toFixed(1), maxY:+maxY.toFixed(1)}; } return JSON.stringify(r); })()"""))
    ok(r['pase']['maxY']<.6 and r['pase']['x']>5 and r['largo']['maxY']>1.5 and r['largo']['x']>r['pase']['x'], 'el pase va por el piso y el pase largo va por el aire y más lejos %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; player.pos.set(S.x,S.h+.08,S.z); player.facing=Math.PI/2; FB.own=false; FB.cd=0; FB.hcd=0; FB.p.set(S.x-2,S.h+2.5,S.z); FB.v.set(5,1,0); let hit=false; __run(1,i=>{ if(FB.hcd>0) hit=true; });
      FB.own=false; player.pos.set(S.x,S.h+.08,S.z+20); FB.p.set(S.x+40,S.h+1,S.z+3.15); FB.v.set(20,0,0); FB.cd=1; __run(1.2); const poste=FB.v.x<0;
      player.pos.set(S.x-5,S.h+.08,S.z); player.facing=Math.PI/2; player.vel.set(0,0,0); FB.own=false; FB.p.set(S.x-2.2,S.h+.08+FB.r,S.z); FB.v.set(0,0,0); FB.cd=0; FB.lbl=''; __run(.05); const lab=ui('fbC').textContent.trim(); FB.cd=5; fbBtn('C',true); fbBtn('C',false); const dive=!!player.dive; FB.cd=0; __run(1);
      return JSON.stringify({cabezazo:hit, poste, lab, dive, bx:+(FB.p.x-S.x).toFixed(1)}); })()"""))
    ok(r['cabezazo'] and r['poste'] and r['lab']=='Barrida' and r['dive'] and r['bx']>-1, 'cabezazo automático, el poste rebota y la barrida le pega al balón %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; player.pos.set(S.x,S.h+.08,S.z+S.OZ+20); __run(.3); return JSON.stringify({act:FB.act, tball:ui('tball').hidden, pie:ui('tbtnsFoot').hidden}); })()"""))
    ok(not r['act'] and r['tball'] and not r['pie'], 'fuera de la cancha vuelven los botones de siempre %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; for(const q of FB.keepers){ q.dive=null; q.cool=0; q.miss=0; } let gol=0, salva=0;
      for(let i=0;i<30;i++){ const z=(i%5-2)*4, x=22+(i%4)*3; player.pos.set(S.x+x,S.h+.08,S.z+z); player.facing=Math.PI/2; player.dive=null; FB.goalT=0; FB.kh=null; FB.p.set(S.x+x+.6,S.h+.08+FB.r,S.z+z); FB.v.set(0,0,0); FB.cd=0; FB.own=false; for(const q of FB.keepers){ q.dive=null; q.cool=0; q.plan=null; q.miss=0; } __run(.5);
        const g0=STAD_FX.score[0], k0=FB.keepers[0]; fbBtn('C',true); __run(.15+(i%3)*.3); fbBtn('C',false); let toca=false; __run(2.2,j=>{ if(FB.kh===k0 || k0.dive) toca=true; }); if(STAD_FX.score[0]>g0) gol++; else if(toca) salva++; }
      return JSON.stringify({n:FB.keepers.length, gol, salva}); })()"""))
    ok(r['n']==2 and 6<=r['gol']<=24 and r['salva']>=4, 'los porteros de la CPU tapan varios tiros pero también se les meten goles (30 tiros) %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD, k=FB.keepers[0]; player.pos.set(S.x,S.h+.08,S.z+20); FB.goalT=0; FB.own=false; FB.cd=0; FB.kh=null; FB.p.set(S.x+S.PX-3,S.h+.08+FB.r,S.z+4); FB.v.set(0,0,0); let va=false; __run(2.5,i=>{ if(FB.kh===k) va=true; });
      const k2=FB.kh===k; k.hold=.2; __run(1.5); return JSON.stringify({va, despeja:FB.kh===null && FB.p.x-S.x<S.PX-8}); })()"""))
    ok(r['va'] and r['despeja'], 'el portero va por el balón suelto en su área y luego despeja hacia el campo %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; FB.kh=null; FB.goalT=0; FB.own=false; player.dive=null; player.pos.set(S.x-S.PX+2,S.h+.08,S.z); player.facing=-Math.PI/2; yaw=Math.PI/2; FB.p.set(S.x-20,S.h+.38,S.z); FB.v.set(0,0,0); __run(.3);
      const lab=ui('fbC').textContent.trim(), cls=ui('fbC').classList.contains('tapar'); const z0=player.pos.z; fbSave(1,0); const dv=!!player.dive; __run(.6); const dz=player.pos.z-z0;
      player.dive=null; FB.block=0; __run(.8); player.pos.set(S.x-S.PX+2,S.h+.08,S.z); FB.keepers[1].pos.set(S.x-S.PX+.9,S.h+.08,S.z+3); FB.keepers[1].cool=5; FB.p.set(S.x-25,S.h+.6,S.z+1.2); FB.v.set(-14,1,-.05); FB.cd=.3; const sc=STAD_FX.score[1]; fbSave(0,0); __run(2);
      const fuera=(player.pos.set(S.x,S.h+.08,S.z), __run(.1), ui('fbC').textContent.trim());
      return JSON.stringify({lab, cls, dive:dv, dz:+dz.toFixed(2), tapo:STAD_FX.score[1]===sc, fuera}); })()"""))
    ok(r['lab']=='Tapar' and r['cls'] and r['dive'] and abs(r['dz'])>1.5 and r['tapo'] and r['fuera']!='Tapar', 'en tu área chica el botón rojo es «Tapar»: deslizar te lanza de lado, tocar te agacha y tapas el tiro; afuera vuelve a ser normal %s'%r)
    ok(not errs, 'sin errores %s'%errs[:3]); await b.close()
asyncio.run(m())
