# v283: Béisbol pasos 2.2 y 2.3: partido contra la CPU (14 por equipo, escoges tu posición).
# La placa y la ventana (equipo, entradas, posición, dificultad), tú bateando, lanzando, de receptor y en el campo,
# «Adelantar» cuando no te toca, qué lanzador lanza en cada entrada, el final con monedas y salir del partido.
# v283b (pulido): cámara de la tele y que sigue la jugada, pelota con estela/sombra/círculo, la CPU lanza con calma, no caminar libre, letrero de la jugada.
# 2.3: presentación al empezar, ventana de estadísticas (🔢, todo se queda quieto), resumen al final con «Otra vez», la ✕ sale del partido.
# (v286: la alineación ahora se arma sola con las estadísticas; aquí se usa la de siempre, BBM_ORDER, para que los turnos caigan igual)
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
R=[]
def ok(c,t,x=''):
  R.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); window.__autoListo=1; localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, cons:'siempre', wxMsg:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__btns=()=>['M','T','L','R','B'].map(k=>ui('bb'+k).hidden?'':ui('bb'+k).textContent).join('|'); return 1; })()""")
    B="['M','T','L','R','B'].map(k=>ui('bb'+k).hidden?'':ui('bb'+k).textContent).join('|')"
    await ev("window.__B=()=>"+B+"; window.__coins=[]; const _ac=addCoins; addCoins=function(n,f){ __coins.push(n); return _ac.apply(this,arguments); }; 1")
    # 1) la placa y la ventana del partido
    a=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x,S.h+.3,S.z+9); __run(.3); const a=bbActions(); a[0].run(); const o={act:a[0].label, ov:!ui('bbOv').hidden};
      ui('bbOT').querySelector('[data-v="1"]').click(); ui('bbON').querySelector('[data-v="6"]').click(); const btn=r=>ui('bbOP').querySelector('[data-v="'+r+'"]');
      o.n=ui('bbOP').children.length; o.li=btn('LI').querySelector('small').textContent; o.lr3=btn('LR3').disabled; o.lc=btn('LC').querySelector('small').textContent; btn('LR2').click(); o.lr2=btn('LR2').getAttribute('aria-pressed');
      ui('bbGo').click(); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); state='play'; __run(.2); o.on=BBM.on; o.N=BBM.N; o.team=BBM.me.team; o.role=BBM.me.role; o.saved=JSON.parse(localStorage.getItem('mpBeisbol')); o.salir=bbActions()[0].label; bbmEnd(true); state='play'; return JSON.stringify(o); })()"""))
    ok(a['act']=='🤖 Jugar contra la CPU' and a['ov'] and a['n']==14 and a['li'].endswith('1ª–3ª') and a['lr3'] and a['lc'].endswith('6ª') and a['lr2']=='true' and a['on'] and a['N']==6 and a['team']==1 and a['role']=='LR2' and a['saved']['r']=='LR2' and a['salir']=='Salir del partido',
       'la placa abre la ventana: 14 posiciones, el lanzador inicialista lanza de la 1ª a la 3ª en 6 entradas (el 3er relevista no lanza), «¡A jugar!» empieza y se guarda lo que escogiste', a)
    # 2) tú bateas (campocorto de los Azules, primero al bat): jonrón, das la vuelta y cuenta en tus estadísticas
    h=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x,S.h+.3,S.z+9); __run(.3); bbmStart({team:1, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(30,()=>{ state='play'; return bbmMyJob()==='bat' && BBM.ph==='pitch'; });
      const o={job:bbmMyJob(), btn:__B(), pos:bbLoc(player.pos).map(v=>Math.round(v)), lock:BBG.lock, ents:BBG.ents.length}; __run(8,()=>{ state='play'; return BBG.st==='pitch'; }); o.ring=BBG.curRing.visible;
      const p=BBG.pitch; p.tx=0; p.ty=.8; __run(3,()=>BBG.t>=p.t0+p.T*.5); p.t0=BBG.t+BB_CONTACT*BB_SW-p.T; BBG.cur={x:p.tx,y:p.ty-.13}; bbSwing(); let hr=false, run=false;
      __run(30,i=>{ state='play'; if(BBG.hr) hr=true; if(BBM.runners.some(r=>r.pl.human)) run=true; return BBM.ph==='pa' && i>20; }); o.hr=hr; o.run=run; o.sc=BB_FX.score.slice(); o.st=bbmPl(1,'CC').st; return JSON.stringify(o); })()"""))
    ok(h['job']=='bat' and h['btn'].startswith('Batear') and h['ring'] and h['hr'] and h['run'] and h['sc'][1]>=1 and h['st']['hr']==1 and h['st']['h']==1 and h['st']['ab']==1 and h['st']['rbi']>=1 and h['st']['r']==1,
       'bateando en el partido: la CPU te lanza, bateas a tiempo → ¡jonrón!, das la vuelta y cuenta en tus estadísticas (hit, jonrón, carrera)', h)
    # 3) Adelantar: de bateador designado (Rojos) no haces nada mientras los Azules batean → «Adelantar» y para cuando te toca batear
    f=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'BD'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(2.5,()=>{ state='play'; }); const o={job:bbmMyJob(), btn:ui('bbM').hidden?'':ui('bbM').textContent};
      bbBtn('M',true); bbBtn('M',false); o.fast=BBM.fast; __run(90,()=>{ state='play'; return !BBM.fast; }); o.after=[bbmMyJob(), BBM.fast, BBM.ph]; __run(6,()=>{ state='play'; return BBM.ph==='pitch'; });
      o.turno=[bbmMyJob(), BBM.top, BBM_ORDER[BBM.teams[0].bat%9]]; return JSON.stringify(o); })()"""))
    ok(f['job']=='idle' and f['btn']=='Adelantar' and f['fast'] and f['after'][1]==False and f['turno'][0]=='bat' and f['turno'][1]==False and f['turno'][2]=='BD',
       'cuando no te toca: botón «Adelantar»; se juega rápido y para justo cuando te toca batear', f)
    # 4) de lanzador: medidor y apuntar; si la CPU no le tira, 3 strikes = ponche
    t=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'LI'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(6,()=>{ state='play'; return BBM.ph==='pitch'; }); const o={job:bbmMyJob(), btn:__B(), pit:BBM.pit};
      const R0=Math.random; Math.random=()=>.995; const res=[];
      for(let k=0;k<3;k++){ __run(5,()=>{ state='play'; return BBM.ph==='pitch' && BBG.st==='none' && !(BBM.pitWait>0) && !BBG.myThrow; }); BBG.aim={x:0,y:.8}; bbBtn('L',true); __run(1,()=>{ state='play'; return BBG.charge && Math.abs(bbMeterAt(BBG.t-BBG.charge.t0)-.55)<.03; }); bbBtn('L',false);
        __run(5,()=>{ state='play'; return !!BBG.pitch && BBG.st==='pitch'; }); const p=BBG.pitch; res.push([p.type, +p.tx.toFixed(2), +p.ty.toFixed(2)]);
        __run(10,()=>{ state='play'; return (BBM.ph==='pitch' && BBG.st==='none' && !BBG.myThrow) || BBM.ph==='after'; }); res.push([BBM.outs, BBM.s]); }
      Math.random=R0; o.res=res; o.st=bbmPl(0,'LI').st; return JSON.stringify(o); })()"""))
    r=t['res']
    ok(t['job']=='pitch' and t['pit']=='LI' and t['btn']=='|Curva|Rápida|Lenta|' and r[0]==['r',0,.8] and r[1]==[0,1] and r[3]==[0,2] and r[5][0]==1 and t['st']['pk']==1 and t['st']['np']==3,
       'de lanzador: Rápida/Curva/Lenta con el medidor; va a donde apuntas y con 3 strikes ponchas (cuenta en tus ponches)', t)
    # 5) de receptor: pides el lanzamiento y a dónde, y el lanzador de la CPU lo tira así
    c=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'R'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(6,()=>{ state='play'; return BBM.ph==='pitch'; }); const o={job:bbmMyJob(), btn:__B()}; const res=[];
      for(const [k,x,y] of [['T',.2,.6],['R',-.25,1.0]]){ __run(6,()=>{ state='play'; return BBM.ph==='pitch' && BBG.st==='none' && !(BBM.pitWait>0) && !BBM.call; }); BBG.aim={x,y}; bbBtn(k,true); bbBtn(k,false); const cl=BBM.call&&BBM.call.type;
        __run(4,()=>{ state='play'; return BBG.st==='pitch'; }); const p=BBG.pitch; res.push([cl, p&&p.type, p&&+p.tx.toFixed(2), p&&+p.ty.toFixed(2)]); __run(8,()=>{ state='play'; return BBG.st==='none' || BBM.ph!=='pitch'; }); }
      o.res=res; return JSON.stringify(o); })()"""))
    ok(c['job']=='catch' and c['btn']=='|Curva|Rápida|Lenta|' and c['res'][0][0]=='c' and c['res'][0][1:]==['c',.2,.6] and c['res'][1][0]=='l' and c['res'][1][1:]==['l',-.25,1.0],
       'de receptor: pides Curva/Rápida/Lenta y a dónde; el lanzador de la CPU lo tira tal cual', c)
    # 6) en el campo (campocorto): rola → la agarras y tiras a 1ª (out); elevado → la atrapas (out)
    g=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); const o={};
      const go=(phi,el,sp)=>{ __run(6,()=>{ state='play'; return BBM.ph==='pitch' && BBG.st==='none'; }); BBG.P.copy(bbW(0,.8,0)); BBG.ball.visible=true; BBM.bat=bbmBatter(); bbLaunch(phi,el,sp); bbmInPlay();
        const ring=BBG.landRing.visible, L=[BBG.landRing.position.x,BBG.landRing.position.z]; let got=false;
        __run(8,()=>{ state='play'; const dx=L[0]-player.pos.x, dz=L[1]-player.pos.z, d=Math.hypot(dx,dz); if(d>.25){ player.pos.x+=dx/d*Math.min(d,.37); player.pos.z+=dz/d*Math.min(d,.37); player.facing=Math.atan2(dx,dz); } if(BBG.holder==='me'){ got=true; return true; } });
        return {ring, got, btn:__B()}; };
      o.rola=go(-.25,-.05,22); bbBtn('R',true); __run(4,()=>{ state='play'; return BBM.ph!=='play'; }); o.rola.res=BBG.res; o.rola.outs=BBM.outs;
      o.elev=go(-.2,.75,24); o.elev.res=BBG.res; o.elev.outs=BBM.outs; __run(6,()=>{ state='play'; return BBM.ph!=='play'; }); return JSON.stringify(o); })()"""))
    ok(g['rola']['ring'] and g['rola']['got'] and g['rola']['btn']=='|2ª|3ª|1ª|Home' and g['rola']['res']=='¡Out en la base!' and g['rola']['outs']==1, 'en el campo: rola → el círculo, la agarras y tiras a 1ª → ¡Out en la base!', g['rola'])
    ok(g['elev']['got'] and g['elev']['res']=='¡Atrapada! ¡Out!' and g['elev']['outs']==2, 'en el campo: elevado → lo atrapas → ¡Out!', g['elev'])
    # 7) la CPU sola un rato: hay hits, outs, corredores y cambia de entrada sin errores
    s=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'BD'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); let plays=0, lp='', maxR=0, halves=new Set();
      __run(320,()=>{ state='play'; if(BBM.ph==='play' && lp!=='play') plays++; lp=BBM.ph; maxR=Math.max(maxR,BBM.runners.length); halves.add(BBM.inn+(BBM.top?'T':'B')); if(window.__bbmE) return true; return bbmMyJob()==='bat' || BBM.ph==='end'; });
      const h=BBM.teams[1].bat; return JSON.stringify({plays, maxR, halves:[...halves], azulesAlBat:h, err:window.__bbmE||null}); })()"""))
    ok(s['plays']>=2 and s['azulesAlBat']>=2 and '1B' in s['halves'] and not s['err'], 'la CPU juega sola (pelotas en juego, outs, cambio de entrada) sin errores', s)
    # 8) qué lanzador lanza en cada entrada (3 entradas: LI, LR, LC) y el final: ganas → +80 monedas
    e=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:1, d:1, N:3, role:'LC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); const pits={}; __run(2,()=>{ state='play'; }); bbBtn('M',true); bbBtn('M',false);
      __run(120,()=>{ state='play'; pits[BBM.inn+(BBM.top?'T':'B')]=BBM.pit; return !BBM.fast || BBM.ph==='end'; }); const o={pits, job:bbmMyJob(), ph:BBM.ph, inn:BBM.inn, top:BBM.top};
      if(BBM.ph!=='end'){ BBM.teams[0].runs=1; BBM.teams[1].runs=3; BB_FX.score=[1,3]; BBM.teams[0].line=[0,0]; BBM.teams[1].line=[1,1,1]; bbmOut(); bbmOut(); bbmOut(); __run(6,()=>{ state='play'; return BBM.ph==='end'; }); }
      o.fin=BBM.ph; o.sc=BB_FX.score.slice(); return JSON.stringify(o); })()"""))
    import time as _t; _t0=_t.time()
    for _ in range(20):   # (con el navegador muy ocupado, el reloj de 1.6 s de las monedas llega tarde)
      await pg.wait_for_timeout(500); co=json.loads(await ev("JSON.stringify(__coins)"))
      if co: break
    print('  monedas a los %.1f s'%(_t.time()-_t0), await ev("JSON.stringify([BBM.on,BBM.ph,BBM.coins,document.hidden])"))
    sc=e['sc']; esp=80 if sc[1]>sc[0] else 50 if sc[1]==sc[0] else 30
    ok(e['pits'].get('1B')=='LI' and e['pits'].get('2B')=='LR1' and (e['ph']=='end' or (e['job']=='pitch' and e['inn']==3 and e['top']==False and e['pits']['3B']=='LC')),
       'en 3 entradas lanzan LI (1ª), LR (2ª) y LC (3ª): «Adelantar» para cuando le toca al cerrador', e)
    ok(e['fin']=='end' and co[-1:]==[esp], 'al terminar: «¡Ganaste!» y monedas (80 ganando, 50 empate, 30 perdiendo)', [e['fin'], sc, co])
    # 2.3) el resumen al final: carreras por entrada, «Otra vez» empieza igual
    z=json.loads(await ev("""(()=>{ __run(5,()=>{ state='play'; return !ui('bbSt').hidden; }); const o={open:!ui('bbSt').hidden, t:ui('bbStT').textContent, go:ui('bbStGo').textContent, out:ui('bbStOut').textContent,
      lines:BBM.teams.map(T=>T.line.reduce((a,b)=>a+(b||0),0)), runs:BBM.teams.map(T=>T.runs), rows:ui('bbStBox').querySelectorAll('tr').length, me:ui('bbStMe').textContent};
      ui('bbStGo').click(); state='play'; __run(.3,()=>{ state='play'; }); o.otra=[BBM.on, BBM.ph, BBM.inn, BBM.N, BBM.me.team, BBM.me.role, BB_FX.score.join('-'), ui('bbSt').hidden, ui('arBig').textContent.includes('¡A jugar!')]; return JSON.stringify(o); })()"""))
    ok(z['open'] and z['t']==('¡Ganaste! 🏆' if z['runs'][1]>z['runs'][0] else '¡Empate!' if z['runs'][1]==z['runs'][0] else '¡Buen partido!') and z['go']=='🔁 Otra vez' and z['out']=='Salir' and z['lines']==z['runs'] and z['rows']==14 and 'Tú (LC' in z['me'] and z['otra']==[True,'half',1,3,1,'LC','0-0',True,True],
       'al final sale el resumen (carreras por entrada, tus números y los de cada equipo); «Otra vez» empieza otro partido igual', z)
    # 2.3) a media partida: 🔢 abre las estadísticas y todo se queda quieto; «Seguir jugando» sigue; la ✕ sale del partido
    y=json.loads(await ev("""(()=>{ __run(8,()=>{ state='play'; return BBM.ph==='pitch'; }); const o={btn:!ui('bbStat').hidden, x:ui('bbExit').title}; ui('bbStat').click(); o.open=!ui('bbSt').hidden; o.t=ui('bbStT').textContent; o.me=ui('bbStMe').textContent;
      const t0=BBG.t, ph=BBM.ph, k=JSON.stringify([BBM.outs,BBM.b,BBM.s,BBM.top]); __run(3,()=>{ state='play'; }); o.quieto=BBG.t===t0 && BBM.ph===ph && k===JSON.stringify([BBM.outs,BBM.b,BBM.s,BBM.top]);
      ui('bbStGo').click(); state='play'; __run(1,()=>{ state='play'; }); o.sigue=ui('bbSt').hidden && BBG.t>t0; ui('bbExit').click(); o.sale=[BBM.on, BBG.mode, BBG.ents.length, ui('tbb').hidden]; return JSON.stringify(o); })()"""))
    ok(y['btn'] and y['x']=='Salir del partido' and y['open'] and y['t']=='Estadísticas del partido' and 'Aún no lanzas' in y['me'] and y['quieto'] and y['sigue'] and y['sale']==[False,None,0,True],
       'a media partida: 🔢 abre las estadísticas y el juego se queda quieto; «Seguir jugando» sigue; la ✕ sale del partido (antes lo dejaba a medias)', y)
    # v283b) en la banca: cámara de la tele, quieto, letrero «Al bat»; la CPU lanza con calma; un elevado: la cámara lo sigue, estela, sombrita y círculo
    w=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'BD'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(8,()=>{ state='play'; return BBM.ph==='pitch'; }); const o={cam:BBC.mode, lock:BBG.lock, job:bbmMyJob()}; __run(.2,()=>{ state='play'; });
      ui('arBig').hidden=true; BBM.pbpT=0; bbmPbpTick(0); o.pbp=ui('bbPbp').textContent; const R0=Math.random; Math.random=()=>.995; const ts=[]; let last=-1;
      __run(14,()=>{ state='play'; const n=BBM.pn; if(n!==last && BBG.st==='pitch'){ last=n; ts.push(BBG.t); } return ts.length>=3; }); Math.random=R0; o.gaps=ts.slice(1).map((t,i)=>+(t-ts[i]).toFixed(2));
      __run(6,()=>{ state='play'; return BBM.ph==='pitch' && BBG.st==='none'; }); BBG.P.copy(bbW(0,.8,0)); BBG.ball.visible=true; BBM.bat=bbmBatter(); bbLaunch(-.35,.6,27); bbmInPlay(); __run(.8,()=>{ state='play'; });
      o.play={cam:BBC.mode, trail:BBG.trail.count, dot:BBG.dot.visible, ring:BBG.landRing.visible, pbp:ui('bbPbp').textContent, fov:Math.round(BBC.fov), sc:+BBG.ball.scale.x.toFixed(2)}; return JSON.stringify(o); })()"""))
    ok(w['cam']=='tv' and w['lock'] and w['job']=='idle' and w['pbp'].startswith('⚾ Al bat: Azules') and len(w['gaps'])==2 and min(w['gaps'])>=2.6 and w['play']['cam']=='follow' and w['play']['trail']>3 and w['play']['dot'] and w['play']['ring'] and w['play']['pbp'].startswith('Elevado al jardín izquierdo') and w['play']['sc']>=1.6,
       'en la banca: cámara de la tele y no caminas; la CPU lanza con calma (~3 s entre lanzamientos); un elevado: la cámara lo sigue, la pelota con estela, sombrita y el círculo de dónde cae, y el letrero dice qué pasa', w)
    # v283b) en el campo: quieto en tu lugar hasta que le pegan; si viene hacia ti, tu cámara; al terminar regresas caminando
    x=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(30,()=>{ state='play'; return BBM.ph==='pitch' && BBG.st==='none'; }); const o={lock:BBG.lock}; const p0=player.pos.clone();
      keys.KeyW=true; __run(.5,()=>{ state='play'; }); keys.KeyW=false; o.quieto=player.pos.distanceTo(p0)<.05;
      BBG.P.copy(bbW(0,.8,0)); BBG.ball.visible=true; BBM.bat=bbmBatter(); bbLaunch(-.25,-.05,22); bbmInPlay(); __run(.4,()=>{ state='play'; }); ui('arBig').hidden=true; bbmPbpTick(0); o.play={lock:BBG.lock, cam:BBC.mode, own:BBC.own, pbp:ui('bbPbp').textContent};
      const p1=player.pos.clone(); keys.KeyW=true; __run(.4,()=>{ state='play'; }); keys.KeyW=false; o.mueve=player.pos.distanceTo(p1)>.5;
      __run(8,()=>{ state='play'; return BBM.ph==='after'; }); __run(.2,()=>{ state='play'; }); o.after={lock:BBG.lock, wb:BBG.walkBack}; __run(5,()=>{ state='play'; return BBM.ph==='pitch'; }); const xz=BBM_DEF.CC, l=bbLoc(player.pos); o.casa=Math.hypot(l[0]-xz[0],l[2]-xz[1])<.3; return JSON.stringify(o); })()"""))
    ok(x['lock'] and x['quieto'] and not x['play']['lock'] and x['play']['cam'] is None and x['play']['own'] and x['play']['pbp'].startswith('Rola hacia el campocorto') and x['mueve'] and x['after']['lock'] and x['casa'],
       'en el campo: quieto en tu lugar hasta que le pegan; la rola viene hacia ti: tu cámara y ya te mueves; al terminar regresas a tu lugar', x)
    # v283b) más claro: aviso la primera vez que te toca algo, «Adelantar» no sale si ya te toca batear, letrerito de corredor y del lanzamiento que pides, sin círculo en rolas lejanas
    c=json.loads(await ev("""(()=>{ bbmEnd(true); state='play'; const o={}; BBG.swingT=900; bbmStart({team:1, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); o.sw=BBG.swingT; __run(.3,()=>{ state='play'; }); o.fast=bbmCanFast();
      __run(8,()=>{ state='play'; return BBM.ph==='pitch'; }); __run(.2,()=>{ state='play'; }); o.hBat=ui('toast').textContent;
      __run(6,()=>{ state='play'; return BBG.st==='pitch'; }); const p=BBG.pitch; p.tx=0; p.ty=.8; __run(3,()=>BBG.t>=p.t0+p.T*.5); p.t0=BBG.t+BB_CONTACT*BB_SW-p.T; BBG.cur={x:p.tx,y:p.ty+.18}; bbSwing(); __run(1.2,()=>{ state='play'; }); o.run=ui('bbAim').hidden?'':ui('bbAim').textContent; o.hRun=ui('toast').textContent;
      bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'R'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(8,()=>{ state='play'; return BBM.ph==='pitch' && !(BBM.pitWait>0); }); __run(.1,()=>{ state='play'; }); o.hCat=ui('toast').textContent; bbBtn('R',true); bbBtn('R',false); __run(.1,()=>{ state='play'; }); o.cat=ui('bbAim').hidden?'':ui('bbAim').textContent;
      bbmEnd(true); state='play'; bbmStart({team:0, d:1, N:3, role:'JC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(30,()=>{ state='play'; return BBM.ph==='pitch' && BBG.st==='none'; }); BBG.P.copy(bbW(0,.8,0)); BBG.ball.visible=true; BBM.bat=bbmBatter(); bbLaunch(.6,-.05,22); bbmInPlay(); o.ring=BBG.landRing.visible; return JSON.stringify(o); })()"""))
    ok(c['sw']<0 and not c['fast'] and (c['hBat'].startswith('Toca «Batear»') or c['hBat'].startswith('Batear: J o Espacio') or c['hBat'].startswith('«Toque»') or c['hBat'].startswith('Mueve el circulito azul')) and c['run'].startswith('🏃') and c['hRun'].startswith('«Avanzar»') and c['hCat'].startswith('Escoge el lanzamiento') and c['cat']=='🧤 Lenta' and not c['ring'],
       'más claro: avisos de qué hacer la primera vez (y ya se puede batear en un partido nuevo aunque antes jugaras mucho), sin «Adelantar» antes de tu turno, «🏃 Corriendo a 1ª», «🧤 Lenta» chiquito y sin círculo en rolas que no van hacia ti', c)
    # 9) salir: alejándote del estadio se acaba y todo vuelve a la normalidad
    q=json.loads(await ev("""(()=>{ __run(5,()=>{ state='play'; return false; }); const S=BBS; if(!BBM.on){ bbmStart({team:0, d:1, N:3, role:'JC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); __run(.5,()=>{ state='play'; }); } const on=BBM.on;
      BBG.lock=false; player.pos.set(S.x,S.h+.3,S.z+S.F+S.WALL+30); __run(.3,()=>{ state='play'; }); return JSON.stringify([on, BBM.on, BBG.mode, BBG.ents.length, ui('tbb').hidden, ui('bbHudW').hidden, BBG.lock]); })()"""))
    ok(q==[True,False,None,0,True,True,False], 'al salirte del estadio se acaba el partido y todo vuelve a la normalidad', q)
    en=await ev("(()=>{ I18N.set('en'); const t=[I18N.t('Adelantar'),I18N.t('¡Out en la base!'),I18N.t('⚾ Partido de béisbol'),I18N.t('Campocorto'),I18N.t('Al bat')]; I18N.set('es'); return JSON.stringify(t); })()")
    ok(json.loads(en)==['Skip ahead','Out at the base!','⚾ Baseball game','Shortstop','At bat'], 'en inglés', en)
    ok(not errs and not await ev("window.__bbmE||window.__bbE||null"), 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
