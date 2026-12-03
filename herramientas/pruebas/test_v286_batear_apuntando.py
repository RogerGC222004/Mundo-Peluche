# v286: batear apuntando: el circulito azul se mueve con la palanca; le pegas si la pelota pasa dentro y a tiempo; abajo de la pelota = elevada,
# arriba = rodando; en el centro sale más fuerte; el amarillo aparece a medio camino; la dificultad cambia el tamaño.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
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
    a=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x+1,S.h+.3,S.z-2); __run(.3); bbPracStart('bat'); __run(.3);
      __run(8,()=>BBG.st==='pitch'); const p=BBG.pitch; __run(.05); out.cur=BBG.curRing.visible; out.yel0=BBG.zoneRing.visible; __run(2,()=>(BBG.t-p.t0)/p.T>=.55); out.yel1=BBG.zoneRing.visible;
      BBG.cur={x:0,y:.8}; stick.x=1; __run(.5); stick.x=0; out.dx=+BBG.cur.x.toFixed(2); out.R=+bbCurR().toFixed(3); __run(3,()=>BBG.st==='none' && BBG.next<=0);
      const sw=(cy)=>{ BBG.count={b:0,s:0}; __run(8,()=>BBG.st==='pitch'); const q=BBG.pitch; q.tx=0; q.ty=.8; __run(3,()=>BBG.t>=q.t0+q.T*.5); q.t0=BBG.t+BB_CONTACT*BB_SW-q.T; BBG.cur={x:0,y:cy}; bbSwing();
        const h=BBG.hitAt?{elv:+BBG.hitAt.elv.toFixed(2), q2:+BBG.hitAt.q2.toFixed(2)}:{miss:q.miss}; __run(.5); if(BBG.st==='fly') h.sp=+BBG.V.length().toFixed(1); __run(15,()=>BBG.st==='none' && BBG.next<=0 && !BBG.run && BBG.onBase===0); return h; };
      out.alto=sw(1.25); out.fly=sw(.8-.12); out.rola=sw(.8+.12); out.centro=sw(.8); bbPracEnd(); return JSON.stringify(out); })()"""))
    ok(a['cur'] and not a['yel0'] and a['yel1'] and .6<a['dx']<1 and .15<a['R']<.2, 'el circulito azul sale al batear y se mueve con la palanca; el amarillo aparece a medio camino', a)
    ok(a['alto'].get('miss')=='¡Le pasaste por encima!' and a['fly']['elv']>.4 and a['rola']['elv']<.1 and a['centro']['q2']>.9 and a['centro']['sp']>a['rola']['sp'],
       'si no le atinas abanicas (por encima); abajo de la pelota sale elevada, arriba sale rodando; en el centro sale más fuerte', a)
    b2=json.loads(await ev("""(()=>{ const o={}; BBG.mode='match'; BBM.on=true; BBM.diff=0; o.f=bbCurR(); o.rf=bbRevealU(); BBM.diff=2; o.d=bbCurR(); BBM.diff=1; BBM.on=false; BBG.mode=null;
      o.args=bbHitArgs({err:0,elv:.5,q2:1}).map(v=>+v.toFixed(2)); o.foul=Math.abs(bbHitArgs({err:0,elv:.2,q2:.1})[0])>.9; return JSON.stringify(o); })()"""))
    ok(b2['f']>b2['d']*1.3 and b2['rf']==.35 and b2['args'][1]==.5 and b2['args'][2]==33 and b2['foul'], 'la dificultad cambia el tamaño del circulito y cuándo aparece el amarillo; el batazo de un amigo llega con su altura y fuerza', b2)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
