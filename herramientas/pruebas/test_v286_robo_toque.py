# v286 (ronda B): el toque de bola (práctica y partido; tú, tus amigos y la CPU) y robar base (tú con «Robar», la CPU a veces;
# el catcher tira a la base: out o safe).
# (v286: la alineación ahora se arma sola con las estadísticas; aquí se usa la de siempre, BBM_ORDER, para que los turnos caigan igual)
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
    # 1) práctica de bateo: «Toque» → la pelota sale rodando suave; si falla, es strike
    a=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x+1,S.h+.3,S.z-2); __run(.3); bbPracStart('bat'); __run(.5); bbLabels(true); out.b0=ui('bbB').hidden?'':ui('bbB').textContent;
      bbBtn('B',true); bbBtn('B',false); out.b1=ui('bbB').textContent; out.on=BBG.bunt===true;
      const R0=Math.random; __run(8,()=>BBG.st==='pitch'); const p=BBG.pitch; p.tx=0; p.ty=.8; Math.random=()=>.3; __run(2,()=>BBG.st==='fly'); Math.random=R0;
      out.fly=BBG.st==='fly'; out.sp=+Math.hypot(BBG.V.x,BBG.V.y,BBG.V.z).toFixed(1); out.vy=+BBG.V.y.toFixed(1); out.off=BBG.bunt===false;
      __run(8,()=>BBG.st==='none' && BBG.next<=0 && !BBG.run && BBG.onBase===0); BBG.count={b:0,s:0};
      bbBtn('B',true); bbBtn('B',false); __run(8,()=>BBG.st==='pitch'); const q=BBG.pitch; q.tx=0; q.ty=.8; Math.random=()=>.99; __run(2,()=>q.done); Math.random=R0; out.miss=q.miss; out.s=BBG.count.s;
      bbPracEnd(); return JSON.stringify(out); })()"""))
    ok(a['b0']=='Toque' and a['b1']=='Quitar toque' and a['on'] and a['fly'] and a['sp']<11 and a['vy']<1 and a['off'] and a['miss']=='¡Falló el toque!' and a['s']==1,
       'práctica: «Toque» pone el bate quieto y la pelota sale rodando suave; si falla, cuenta strike', a)
    # 2) partido: tu toque pone la pelota en juego
    b2=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x,S.h+.3,S.z+9); __run(.3); bbmStart({team:1, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(30,()=>{ state='play'; return bbmMyJob()==='bat' && BBM.ph==='pitch'; });
      bbLabels(true); out.lab=ui('bbB').hidden?'':ui('bbB').textContent; bbBtn('B',true); bbBtn('B',false); out.ps=bbnMyPose(); const R0=Math.random;
      __run(8,()=>{ state='play'; if(BBG.st==='pitch' && BBG.pitch){ BBG.pitch.tx=0; BBG.pitch.ty=.8; Math.random=()=>.3; } return BBM.ph==='play'; }); Math.random=R0;
      out.ph=BBM.ph; out.sp=+Math.hypot(BBG.V.x,BBG.V.z).toFixed(1); bbmEnd(true); state='play'; return JSON.stringify(out); })()"""))
    ok(b2['lab']=='Toque' and b2['ps'][0]==7 and b2['ph']=='play' and b2['sp']<11, 'partido: con «Toque» la pelota queda en juego rodando (tus amigos te ven con el bate acostado)', b2)
    # 3) partido: robar 2ª (safe) y luego 3ª (out)
    c=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x,S.h+.3,S.z+9); __run(.3); bbmStart({team:1, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(30,()=>{ state='play'; return bbmMyJob()==='bat' && BBM.ph==='pitch'; });
      const BD0=bbmBatDecide, ST0=bbmStealThrow, R0=Math.random; bbmBatDecide=function(){};
      for(let i=0;i<4;i++) bbmCount('b'); __run(12,()=>{ state='play'; return BBM.ph==='pitch' && bbmMyJob()==='run'; });
      bbLabels(true); out.lab=ui('bbT').hidden?'':ui('bbT').textContent; const r=BBM.runners.find(q=>q.pl.me); out.base0=r&&r.base;
      bbBtn('T',true); bbBtn('T',false); out.req=!!r.stealReq; bbLabels(true); out.lab2=ui('bbT').textContent;
      bbmStealThrow=function(){ Math.random=()=>.99; try{ return ST0(); } finally{ Math.random=R0; } };
      __run(14,()=>{ state='play'; return !r.moving && r.base===2 && !BBM.stealRes; }); out.base1=r.base; out.inList=BBM.runners.includes(r); out.outs1=BBM.outs;
      __run(8,()=>{ state='play'; return BBM.ph==='pitch'; }); bbBtn('T',true); bbBtn('T',false);
      bbmStealThrow=function(){ Math.random=()=>.01; try{ return ST0(); } finally{ Math.random=R0; } };
      __run(14,()=>{ state='play'; return !BBM.runners.includes(r); }); out.gone=!BBM.runners.includes(r); out.outs2=BBM.outs;
      bbmStealThrow=ST0; bbmBatDecide=BD0; bbmEnd(true); state='play'; return JSON.stringify(out); })()"""))
    ok(c['lab']=='Robar' and c['base0']==1 and c['req'] and c['lab2']=='Robando…' and c['base1']==2 and c['inList'] and c['outs1']==0, 'robar: en 1ª sale «Robar»; corres al lanzar y llegas safe a 2ª', c)
    ok(c['gone'] and c['outs2']==1, 'robar 3ª: el catcher tira y te agarran (out)', c)
    # 4) la CPU: a veces roba y a veces toca
    d=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x,S.h+.3,S.z+9); __run(.3); bbmStart({team:0, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(30,()=>{ state='play'; return BBM.ph==='pitch' && !!BBM.bat && !bbmBatter().human; });
      const C=bbmPl(bbmBatT(),'JD'); const r=bbmRunnerFor(C,1); BBM.runners.push(r); const R0=Math.random; Math.random=()=>.05;
      __run(4,()=>{ state='play'; return BBG.st==='pitch'; }); __run(.1,()=>{ state='play'; }); Math.random=R0; out.steal=!!r.steal && r.moving; out.bunt=!!(BBG.pitch && (BBG.pitch.bunt || (BBG.pitch.cpu && BBG.pitch.cpu.miss))); out.pose=BBM.bat.ent && BBM.bat.ent.pose;
      bbmEnd(true); state='play'; return JSON.stringify(out); })()"""))
    ok(d['steal'] and d['bunt'] and d['pose']=='bunt', 'la CPU: con un corredor en 1ª a veces roba y el bateador a veces toca', d)
    e=json.loads(await ev("""(()=>{ I18N.set('en'); const t=[I18N.t('Toque'),I18N.t('Robar'),I18N.t('¡Out robando!')]; I18N.set('es'); return JSON.stringify(t); })()"""))
    ok(e==['Bunt','Steal','Caught stealing!'], 'en inglés', e)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
