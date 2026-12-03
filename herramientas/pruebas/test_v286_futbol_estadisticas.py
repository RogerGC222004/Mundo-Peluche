# v286: estadísticas de fútbol (Velocidad, Tiro, Pase, Regate, Defensa, Reflejos): las tuyas (empiezan en 50, se guardan) y las de cada jugador de la CPU según su puesto;
# se notan (correr, tiro, pase); tus goles y partidos van a tu historial; pestaña de fútbol en «Mis estadísticas»; la barrida de verdad (los pies primero).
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
    a=json.loads(await ev("""(()=>{ const o={}; o.mine=FBK.map(k=>FBST.s[k]); o.save=SAVE_KEYS.includes('Fut'); const g=fbCpuStats(0,0,'GK'), d=fbCpuStats(0,1,'DF'), f=fbCpuStats(1,9,'FW');
      o.same=JSON.stringify(fbCpuStats(1,9,'FW'))===JSON.stringify(f); o.flv=[g.reflejos>d.reflejos+15, d.defensa>f.defensa, f.tiro>g.tiro]; return JSON.stringify(o); })()"""))
    ok(a['mine']==[50]*6 and a['save'] and a['same'] and all(a['flv']), 'tus 6 estadísticas de fútbol empiezan en 50 (se guardan); la CPU las suyas según su puesto (el portero con reflejos)', a)
    e=json.loads(await ev("""(()=>{ const o={}, S=STAD, s=FBST.s; player.pos.set(S.x-10,S.h+.1,S.z); player.facing=Math.PI/2; player.vel.set(0,0,0); __run(.5);
      const spd=v=>{ s.fvel=v; __run(.1); return FB.spdK; }; o.v50=spd(50); o.v99=spd(99); s.fvel=50;
      const shot=v=>{ s.tiro=v; FB.own=true; FB.p.set(player.pos.x+.6,fbGround()+FB.r,player.pos.z); fbShoot(1); const r=Math.hypot(FB.v.x,FB.v.z); FB.v.set(0,0,0); return +r.toFixed(2); }; o.t50=shot(50); o.t99=shot(99); s.tiro=50;
      const pas=v=>{ s.pase=v; FB.own=true; FB.p.set(player.pos.x+.6,fbGround()+FB.r,player.pos.z); fbPass(false); const r=Math.hypot(FB.v.x,FB.v.z); FB.v.set(0,0,0); return +r.toFixed(2); }; o.p50=pas(50); o.p99=pas(99); s.pase=50;
      FB.own=false; return JSON.stringify(o); })()"""))
    ok(e['v99']>e['v50']*1.05 and e['t99']>e['t50']*1.08 and e['p99']>e['p50']*1.04, 'Velocidad (corres más), Tiro (más fuerte) y Pase (más rápido) se notan', e)
    h=json.loads(await ev("""(()=>{ const o={}; fbMatchStart({team:0}); fbGoalWatch(); FB.myKickT=performance.now(); STAD_FX.score[0]++; fbGoalWatch(); o.gol=FBST.c.gol; STAD_FX.score[1]++; fbGoalWatch(); o.gol2=FBST.c.gol;
      fbEndResult(); o.g=FBST.c.g; o.ls=JSON.parse(localStorage.getItem('mundoPelucheFut')).c;
      FB.M.net=true; FB.N.gid='t'; const pr=fbPresence(); o.fk=pr.fbp && pr.fbp.fk; FB.M.net=false; fbMatchEnd(); return JSON.stringify(o); })()"""))
    ok(h['gol']==1 and h['gol2']==1 and h['g']==1 and h['ls']['gol']==1 and isinstance(h['fk'],list) and len(h['fk'])==6, 'tus goles y partidos se suman a tu historial; con amigos mandas tus estadísticas', h)
    w=json.loads(await ev("""(()=>{ const o={}; state='play'; bbMyOpen('f'); o.f=!ui('bbMyF').hidden && ui('bbMyB').hidden; o.rows=ui('bbMyFut').querySelectorAll('.bb-my-r').length; o.car=ui('bbMyFCar').textContent.includes('1');
      ui('bbMyTab').querySelector('[data-v=b]').click(); o.b=!ui('bbMyB').hidden && ui('bbMyF').hidden; bbMyClose(); return JSON.stringify(o); })()"""))
    ok(w['f'] and w['rows']==6 and w['car'] and w['b'], '«Mis estadísticas» tiene la pestaña de fútbol (6 barras e historial)', w)
    sl=json.loads(await ev("""(()=>{ state='play'; const o={}, S=STAD; player.pos.set(S.x+5,S.h+.1,S.z); player.facing=Math.PI/2; player.vel.set(0,0,0); __run(.5); fbSlide(); __run(.3); plush.updateMatrixWorld(true);
      const top=plush.localToWorld(new THREE.Vector3(0,1.6,0)).sub(plush.position); o.back=top.x<-.8; o.on=!!player.fbsl && !player.dive; o.ground=player.grounded; o.speed=+Math.hypot(player.vel.x,player.vel.z).toFixed(1); __run(1.2); o.end=!player.fbsl; return JSON.stringify(o); })()"""))
    ok(sl['on'] and sl['back'] and sl['speed']>3 and sl['end'], 'la barrida: resbalas acostado hacia atrás con los pies primero (no de panza) y te levantas', sl)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
