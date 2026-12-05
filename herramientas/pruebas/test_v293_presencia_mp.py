# v293: claves de la presencia que se pisaban (2 jugadores en la misma sala: Ana y Beto).
# - «fl»: la barrida del fútbol usaba la misma clave que las banderas del espacio → ahora «fsl».
# - «hp»: sentarse en la casita y tu cohete en el hangar usaban la misma → el hangar ahora usa «hgp».
# - «pb»: el globo de pintura y los bloques rotos del Pogo usaban la misma → el Pogo ahora usa «pgb».
# Ana hace todo a la vez y Beto debe ver cada cosa (antes se borraban unas a otras).
# Uso: python3 test_v293_presencia_mp.py   (JUEGO=/ruta/otro.html para probar otra copia)
import asyncio, os
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
SRC=open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read()
HTML=('<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+SRC.replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)).encode()
BUS = open('test_v215_amigos.py').read().split('BUS = """')[1].split('"""')[0]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":560,"height":320})
    await ctx.add_init_script("localStorage.setItem('mundoPelucheEnLinea','{\"on\":true,\"tip\":true}'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min', qDef:1, hints:false, weather:false})); localStorage.setItem('mundoPelucheEcon124','1');")
    async def route(r):
      u=r.request.url
      if u.startswith("https://test.local"): await r.fulfill(body=HTML, content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    async def open_game(name):
      pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); await pg.add_init_script(BUS)
      await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
      await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=120000)
      await pg.evaluate("n=>__T.ev(`profile.name=${JSON.stringify(n)}; window.requestAnimationFrame=()=>0; window.__S=(k)=>{ let t=clock.elapsedTime; for(let i=0;i<k;i++){ clock.elapsedTime=(t+=.05); update(.05,t); updateRemotes(.05,t); } sendPresence(true); }; 1`)", name)
      return pg, errs
    A,ea=await open_game('Ana'); B,eb=await open_game('Beto')
    ev=lambda P,s: asyncio.wait_for(P.evaluate("s=>__T.ev(s)", s), 300)
    bad=[0]
    def ok(c,t):
      if not c: bad[0]+=1
      print(('BIEN ' if c else 'MAL  ')+t, flush=True)
    async def sync(n=6, who=None):
      for i in range(n):
        for P in (who or (A,B)): await ev(P,"__S(2); 1"); await P.wait_for_timeout(40)
    for P in (A,B): await ev(P,"startGame(); 1")
    await A.wait_for_timeout(800)
    await ev(A,"joinRoom('CLAVES',false); 1"); await A.wait_for_timeout(800); await ev(B,"joinRoom('CLAVES',false); 1"); await B.wait_for_timeout(800)
    for P,dx in ((A,0),(B,3)): await ev(P,"player.pos.set(START.x+%d,START.top+.05,START.z+8); player.vel.set(0,0,0); 1"%dx)
    await sync(6)
    ok(await ev(B,"mp.remotes.size")==1, '0 Ana y Beto están en la misma sala')
    # Beto anota lo que le llega del Pogo
    await ev(B,"window.__pgb=[]; const _pp=pogoParse; pogoParse=function(r,pr){ if(pr.pgb) __pgb.push(pr.pgb); return _pp.apply(this,arguments); }; 1")
    # Ana, todo a la vez: lanza un globo de pintura, va barriéndose, está sentada en la casita, tiene su cohete en el hangar y rompió un bloque del Pogo
    sent=await ev(A,"""(()=>{ paintThrow(PAINTS[0].id); const pa=PBALL.sent.a.slice(0,2);
      const _ar=arenaPresence, p0=player.pos.clone(); player.pos.set(STN.X, STN_Y+1, STN.Z); STN.hgPad=2;   // (Ana parada en la estación: su cohete en el hangar 3)
     
      arenaPresence=()=>({..._ar(), pgb:['g7',5,9]});
      player.fbsl={t:.4}; player.hpose={k:HPOSE_K[0], x:1.5, y:.5, z:-2, f:1};
      const pl=[]; const _pr=mp.room.presence.bind(mp.room); mp.room.presence=x=>{ pl.push(JSON.parse(JSON.stringify(x))); return _pr(x); };
      sendPresence(true); mp.room.presence=_pr; player.pos.copy(p0); arenaPresence=_ar; STN.hgPad=-1; player.fbsl=null;
      const P=pl[0]||{}; return {pa, pb:P.pb&&P.pb.slice(0,2), fsl:P.fsl, fl:P.fl===undefined?'nada':P.fl, hp:P.hp, hgp:P.hgp, pgb:P.pgb}; })()""")
    ok(sent['pb']==sent['pa'] and sent['fsl']==4 and sent['hgp']==[2,0,0] and sent['pgb']==['g7',5,9] and isinstance(sent['hp'],list) and len(sent['hp'])==5,
       '1 Ana manda todo junto sin que una cosa borre a otra: globo %s, barrida %s, casita %s, hangar %s, Pogo %s'%(sent['pb'],sent['fsl'],sent['hp'],sent['hgp'],sent['pgb']))
    for i in range(6):
      await ev(B,"__S(1); 1"); await B.wait_for_timeout(60)
    r=await ev(B,"""(()=>{ const r=[...mp.remotes.values()][0]; return {pbKey:r.pbKey||null, flT:Number.isFinite(r.flT), hp:r.hp&&r.hp.k||null, hgp:r.hgp||null, taken:[...hgTaken()], pgb:__pgb.length?__pgb[__pgb.length-1]:null}; })()""")
    ok(r['pbKey']=='%s.%s'%tuple(sent['pa']), '2 Beto ve el globo de pintura de Ana (antes el Pogo lo borraba) %s'%r['pbKey'])
    ok(r['flT'], '3 Beto ve a Ana barriéndose (antes las banderas del espacio lo borraban)')
    ok(r['hp']==await ev(A,"HPOSE_K[0]"), '4 Beto ve a Ana sentada en la casita (antes el hangar lo borraba) %s'%r['hp'])
    ok(r['hgp']==[2,0,0] and r['taken']==[2], '5 Beto ve el cohete de Ana en el hangar 3 y sabe que está ocupado %s %s'%(r['hgp'],r['taken']))
    ok(r['pgb']==['g7',5,9], '6 a Beto le llegan los bloques del Pogo que rompió Ana %s'%r['pgb'])
    # Ana se levanta y se va del hangar: Beto deja de verla sentada y el hangar queda libre
    await ev(A,"player.hpose=null; 1"); await sync(4)
    r=await ev(B,"(()=>{ const r=[...mp.remotes.values()][0]; return [r.hp||null, r.hgp||null, [...hgTaken()]]; })()")
    ok(r==[None,None,[]], '7 cuando Ana se levanta y deja el hangar, Beto ya no la ve sentada y el hangar queda libre %s'%r)
    ok(not ea and not eb, '8 sin errores en la página %s %s'%(ea[:2],eb[:2]))
    print('-- %s mal'%bad[0])
    await b.close()
asyncio.run(m())
