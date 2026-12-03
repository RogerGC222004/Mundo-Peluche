# v286: ENTRENAR en el estadio: un ejercicio por estadística (al bat, lanzando y defensiva); según cómo te vaya sube (+0 a +3, menos si ya la tienes alta);
# el botón del video ×2 sale como los demás botones ▶ (v287: también en la web con el «ratito de juego»; con los anuncios apagados en la app, no).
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
    # acciones y la ventana
    a=json.loads(await ev("""(()=>{ const o={}, S=BBS; player.pos.set(S.x,S.h+.3,S.z-S.MOUND); __run(.3); const A=bbActions(); o.mound=A && A[1] && A[1].label; bbTrOpen('bat'); o.items=[...ui('bbTrL').querySelectorAll('.bb-tr-i')].map(b=>b.dataset.k); o.open=!ui('bbTr').hidden; return JSON.stringify(o); })()"""))
    await pg.wait_for_timeout(300)
    a.update(json.loads(await ev("""(()=>{ const o={}, S=BBS; player.pos.set(S.x+1,S.h+.3,S.z-2); ui('bbTrL').querySelector('[data-k=contacto]').click(); o.closed=ui('bbTr').hidden; o.mode=BBG.mode; o.tr=BBG.tr && BBG.tr.k; return JSON.stringify(o); })()""")))
    await pg.wait_for_timeout(300)
    a['st']=await ev("state")
    ok(a['mound']=='🏋️ Entrenar' and a['items']==['poder','contacto','vista','velocidad'] and a['open'] and a['closed'] and a['mode']=='bat' and a['tr']=='contacto' and a['st']=='play', 'en el estadio sale «🏋️ Entrenar»; escoges el ejercicio y empieza', a)
    # Contacto: 10 swings al centro
    c=json.loads(await ev("""(()=>{ const o={hits:0}; for(let i=0;i<10;i++){ __run(10,()=>BBG.st==='pitch'); const q=BBG.pitch; if(!q) break; q.tx=0; q.ty=.8; __run(3,()=>BBG.t>=q.t0+q.T*.5); q.t0=BBG.t+BB_CONTACT*BB_SW-q.T; BBG.cur={x:0,y:.8}; bbSwing();
        __run(10,()=>BBG.st==='none' || (BBG.tr && BBG.tr.end)); if(BBG.tr.end) break; }
      __run(4,()=>BBG.tr.end); o.i=BBG.tr.i; o.ok=BBG.tr.ok; o.res=!ui('bbTr').hidden; o.txt=ui('bbTrR').textContent; o.v=BBST.s.contacto; o.ad=ui('bbTrAd').hidden===!ADS.ok(); o.adsOk=ADS.ok(); o.run=BBG.onBase; return JSON.stringify(o); })()"""))
    ok(c['i']==10 and c['ok']>=8 and c['res'] and c['v']>=52 and c['ad'] and c['run']==0, 'Contacto: 10 lanzamientos, cuenta cada hit bueno; al final sube y se ve el resultado (el botón del video sale como los demás ▶: en la web con el «ratito de juego»)', c)
    # Vista: no batear nunca: bien solo las bolas
    v=json.loads(await ev("""(()=>{ const o={balls:0}; ui('bbTrX').click(); state='play'; bbTrStart('vista'); for(let i=0;i<10;i++){ __run(10,()=>BBG.st==='pitch'); if(BBG.tr.zone===false) o.balls++; __run(10,()=>BBG.st==='none' || BBG.tr.end); if(BBG.tr.end) break; }
      __run(4,()=>BBG.tr.end); o.i=BBG.tr.i; o.ok=BBG.tr.ok; return JSON.stringify(o); })()"""))
    ok(v['i']==10 and v['ok']==v['balls'], 'Vista: dejar pasar las bolas cuenta, dejar pasar los strikes no', v)
    # Velocidad: arrancar en primera
    s=json.loads(await ev("""(()=>{ const o={runs:0}; ui('bbTrX').click(); state='play'; bbTrStart('velocidad'); const R=()=>BBG.tr; o.lab=ui('bbM').textContent; __run(1,()=>R().v); bbTrGoPress(); o.early=R().fb;
      for(let i=0;i<12 && !R().end && R().i<10;i++){ __run(8,()=>R().v && R().v.said); bbTrGoPress(); if(BBG.run) o.runs++; __run(8,()=>!BBG.run && BBG.onBase===1); }
      __run(5,()=>R().end); o.i=R().i; o.ok=R().ok; o.end=R().end; return JSON.stringify(o); })()"""))
    ok(s['lab']=='¡Corre!' and '¡Muy pronto!' in s['early'] and s['i']==10 and s['ok']==9 and s['runs']>=9 and s['end'], 'Velocidad: en primera, arrancas al «¡Ya!» (antes no cuenta) y corres a segunda', s)
    # Lanzando: Velocidad, Control, Resistencia
    pv=json.loads(await ev("""(()=>{ const o={}, S=BBS; ui('bbTrX').click(); state='play'; player.pos.set(S.x,S.h+.3,S.z-S.MOUND); __run(.3);
      const thr=(ty,good,aim)=>{ __run(6,()=>BBG.st==='none' && !BBG.myThrow && BBG.next<=0); if(aim) BBG.aim={x:aim.x,y:aim.y}; BBG.charge={type:ty, t0:BBG.t-(good?.605:.1)}; bbRelease(); __run(8,()=>BBG.st==='none' && !BBG.myThrow); };
      bbTrStart('pvel'); o.mode=BBG.mode; thr('c',true); for(let i=0;i<9;i++) thr('r',true); __run(4,()=>BBG.tr.end); o.pvel=[BBG.tr.i,BBG.tr.ok]; o.v1=BBST.s.pvel;
      ui('bbTrX').click(); state='play'; bbTrStart('control'); o.ring=false; for(let i=0;i<10;i++){ __run(.2); o.ring=o.ring||BBG.zoneRing.visible; thr('l',true,BBG.tr.tgt); } __run(4,()=>BBG.tr.end); o.ctl=[BBG.tr.i,BBG.tr.ok];
      ui('bbTrX').click(); state='play'; bbTrStart('resistencia'); for(let i=0;i<15;i++) thr('r',i<7); __run(4,()=>BBG.tr.end); o.res=[BBG.tr.i,BBG.tr.ok];
      ui('bbTrX').click(); state='play'; bbTrStart('movimiento'); for(let i=0;i<10;i++) thr('c',true); __run(8,()=>BBG.tr.end); o.mov=[BBG.tr.i,BBG.tr.end]; return JSON.stringify(o); })()"""))
    ok(pv['mode']=='pitch' and pv['pvel']==[10,9] and pv['v1']>=52 and pv['ctl']==[10,10] and pv['ring'] and pv['res']==[15,7] and pv['mov']==[10,True],
       'Lanzando: Velocidad (Rápidas en lo verde), Control (al círculo amarillo), Resistencia (15 seguidos) y Movimiento (Curvas)', pv)
    # Defensiva
    d=json.loads(await ev("""(()=>{ const o={}, S=BBS; ui('bbTrX').click(); state='play'; player.pos.set(S.x,S.h+.3,S.z-40); __run(.3); bbTrStart('defensiva'); o.mode=BBG.mode;
      for(let i=0;i<10 && !BBG.tr.end;i++){ __run(8,()=>BBG.st==='fly'); __run(12,()=>{ player.pos.set(BBG.P.x,BBG.h0||player.pos.y,BBG.P.z); return BBG.holder==='me'; }); bbThrow(1); __run(6,()=>BBG.st==='none' && BBG.holder!=='me'); }
      __run(4,()=>BBG.tr.end); o.r=[BBG.tr.i,BBG.tr.ok]; return JSON.stringify(o); })()"""))
    ok(d['mode']=='field' and d['r'][0]==10 and d['r'][1]>=8, 'Defensiva: atrapar los batazos del entrenador', d)
    # cuánto sube; el video ×2 solo con anuncios
    g=json.loads(await ev("""(()=>{ const o={}; const fin=(k,v,okN)=>{ BBST.s[k]=v; BBG.tr={k, n:10, i:10, ok:okN, pend:false, end:false, endT:0}; bbTrFinish(); return BBST.s[k]-v; };
      o.hi=[...Array(6)].map(()=>fin('poder',90,10)); o.mid=fin('poder',60,10); o.low=fin('poder',60,3); o.cap=fin('poder',98,10);
      ADS.setTest(true); BBST.s.poder=60; BBG.tr={k:'poder', n:10, i:10, ok:10, pend:false, end:false, endT:0}; bbTrFinish(); o.adBtn=!ui('bbTrAd').hidden; ADS.setTest(false); ui('bbTrX').click(); state='play'; o.saved=JSON.parse(localStorage.getItem('mundoPelucheBeis')).s.poder; return JSON.stringify(o); })()"""))
    ok(g['mid']==3 and g['low']==0 and max(g['hi'])<=2 and g['cap']<=1 and g['adBtn'] and g['saved']==63, 'sube +0 a +3 según cómo te fue (menos con la estadística alta, máximo 99) y se guarda; con anuncios sale «Ver un video para ×2»', g)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
