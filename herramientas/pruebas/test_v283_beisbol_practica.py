# (v286: el ampáyer «U» también sale en las prácticas de bateo y lanzamiento; batear apuntando: el circulito azul BBG.cur abajo de la pelota = elevada, arriba = rodando)
# v283: Béisbol paso 2.1: la pelota y los controles en las 3 prácticas del campo de béisbol:
# bateo (la CPU lanza; batear a tiempo, elevada/rodando, foul, jonrón, correr las bases con Avanzar/Regresar), lanzamiento (medidor y apuntar; la CPU batea)
# y fildeo (la CPU batea; el círculo marca dónde cae; atrapas sola y tiras a las bases).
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
    # 1) las 3 prácticas salen en su lugar
    a=json.loads(await ev("""(()=>{ const S=BBS, at=(x,z)=>{ player.pos.set(S.x+x,S.h+.3,S.z+z); __run(.2); const a=bbActions(); return a&&a[0].label; };
      return JSON.stringify([at(1,-2), at(0,-S.MOUND+1), at(5,-50), at(30,-5), at(0,S.F+S.WALL+20)]); })()"""))
    ok(a==['⚾ Practicar bateo','⚾ Practicar lanzamiento','🧤 Practicar fildeo',None,None], 'las prácticas salen en la caja de bateo, en el montículo y en el jardín (y no en otros lados)', a)
    # 2) bateo: entras, no te mueves, la CPU lanza
    s=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x+1,S.h+.3,S.z-2); __run(.3); bbPracStart('bat'); __run(.3); const x0=player.pos.x, z0=player.pos.z; keys.KeyW=true; __run(.8); keys.KeyW=false;
      const out={mode:BBG.mode, ents:BBG.ents.map(e=>e.role).join(','), btn:__btns(), act:bbActions()[0].label, quieto:Math.hypot(player.pos.x-x0,player.pos.z-z0)<.05, hud:ui('bbHud').textContent, hudOn:!ui('bbHudW').hidden};
      __run(6,()=>!!BBG.pitch && BBG.st==='pitch'); out.pitch=!!BBG.pitch && BBG.curRing.visible; return JSON.stringify(out); })()"""))
    ok(s['mode']=='bat' and s['ents']=='P,C,U' and s['btn']=='Batear||||Toque' and s['act']=='Dejar la práctica' and s['quieto'] and s['hudOn'] and 'Práctica de bateo' in s['hud'] and s['pitch'],
       'práctica de bateo: lanzador y receptor de la CPU, botón «Batear», te quedas en la caja y sale el circulito de dónde va a pasar la pelota', s)
    # 3) bateo perfecto hacia arriba: jonrón y das la vuelta a las bases
    h=json.loads(await ev("""(()=>{ const p=BBG.pitch; p.tx=0; p.ty=.8; __run(3,()=>BBG.t>=p.t0+p.T*.5); p.t0=BBG.t+BB_CONTACT*BB_SW-p.T; BBG.cur={x:p.tx,y:p.ty-.13}; bbSwing(); const hit=!!BBG.hitAt; let hr=false, bases=new Set(), btn='';
      __run(30,i=>{ if(BBG.hr) hr=true; if(BBG.run) bases.add(BBG.run.to); if(BBG.run && !btn) btn=__btns(); return BBG.st==='none'; }); return JSON.stringify({hit, hr, bases:[...bases], res:BBG.res, btn, fin:[BBG.onBase, BBG.st]}); })()"""))
    ok(h['hit'] and h['hr'] and h['bases']==[1,2,3,4] and h['res']=='¡Carrera!' and h['fin']==[0,'none'], 'bateo a tiempo y elevado: ¡jonrón! y tu peluche da la vuelta a las bases', h)
    # 4) sin batear: strike si pasa por la zona, bola si no
    c=json.loads(await ev("""(()=>{ BBG.count={b:0,s:0}; const out=[]; for(const [x,y] of [[0,.8],[.7,.8],[0,1.6]]){ __run(8,()=>!!BBG.pitch && BBG.st==='pitch'); const p=BBG.pitch; p.tx=x; p.ty=y; __run(3,()=>BBG.st==='none'); out.push([BBG.res, BBG.count.b, BBG.count.s]); } return JSON.stringify(out); })()"""))
    ok(c==[['¡Strike!',0,1],['Bola',1,1],['Bola',2,1]], 'si no bateas: strike cuando pasa por la zona y bola cuando no (el conteo sube)', c)
    # 5) bateas muy pronto: abanicas
    e=json.loads(await ev("""(()=>{ __run(8,()=>!!BBG.pitch && BBG.st==='pitch'); const p=BBG.pitch; p.tx=0; p.ty=.8; const tS=p.t0+p.T-BB_CONTACT*BB_SW; __run(3,()=>BBG.t>=tS-.3); bbSwing(); __run(3,()=>BBG.st==='none'); return JSON.stringify([BBG.res, BBG.count.s]); })()"""))
    ok(e==['¡Muy pronto!',2], 'si bateas muy pronto, abanicas (strike)', e)
    # 6) rola: hit y corres a primera; los botones cambian a Avanzar/Regresar; Regresar te devuelve
    g=json.loads(await ev("""(()=>{ BBG.count={b:0,s:0}; __run(8,()=>!!BBG.pitch && BBG.st==='pitch'); const p=BBG.pitch; p.tx=0; p.ty=.8; const tS=p.t0+p.T-BB_CONTACT*BB_SW; __run(3,()=>BBG.t>=tS-.005); BBG.cur={x:p.tx,y:p.ty+.18}; bbSwing();
      const out={}; __run(8,()=>BBG.st==='fly' && BBG.landed); out.v=+BBG.V.y.toFixed(1); out.fair=BBG.fair; __run(6,()=>BBG.onBase===1 || BBG.st==='none'); out.base=BBG.onBase; out.btn=__btns();
      bbBtn('T',true); __run(.6); out.va=BBG.run&&BBG.run.to; bbBtn('B',true); __run(.2); out.regresa=BBG.run&&BBG.run.to; __run(5,()=>!BBG.run); out.otra_vez=BBG.onBase; __run(14,()=>BBG.st==='none'); out.res=BBG.res; out.fin=BBG.onBase; return JSON.stringify(out); })()"""))
    ok(g['fair'] and g['base']==1 and g['btn']=='|Avanzar|||Regresar' and g['va']==2 and g['regresa']==1 and g['otra_vez']==1 and g['res']=='¡Sencillo!' and g['fin']==0,
       'rola: hit, corres a primera; con «Avanzar» vas a segunda y con «Regresar» vuelves; termina en ¡Sencillo!', g)
    # 7) práctica de lanzamiento: el medidor y apuntar; la CPU no le tira (Math.random alto) y los strikes hacen ponche
    t=json.loads(await ev("""(()=>{ bbPracEnd(); const S=BBS; player.pos.set(S.x,S.h+.3,S.z-S.MOUND+1); __run(.3); bbPracStart('pitch'); __run(2); const out={btn:__btns(), ents:BBG.ents.map(e=>e.role).join(','), aim:BBG.aimRing.visible};
      const R0=Math.random; Math.random=()=>.995; const res=[];
      for(let k=0;k<3;k++){ __run(4,()=>BBG.st==='none' && BBG.next<=0 && !BBG.myThrow); BBG.aim={x:0,y:.8}; bbBtn('L',true); const t0=BBG.t; __run(.5); out.meter=!ui('bbMeter').hidden; __run(1,()=>Math.abs(bbMeterAt(BBG.t-BBG.charge.t0)-.55)<.03); bbBtn('L',false);
        const mt=BBG.myThrow; res.push([mt.perfect, +mt.tx.toFixed(2), +mt.ty.toFixed(2)]); __run(6,()=>BBG.st==='none' && !BBG.myThrow && BBG.t-t0>1.5); res.push(BBG.res); }
      Math.random=R0; out.res=res; __run(4,()=>BBG.st==='none' && BBG.next<=0 && !BBG.myThrow); bbBtn('R',true); __run(.1); bbBtn('R',false); const bad=BBG.myThrow; out.bad=bad?[bad.perfect, +Math.hypot(bad.tx-BBG.aim.x,bad.ty-BBG.aim.y).toFixed(2)]:null; return JSON.stringify(out); })()"""))
    ok(t['btn']=='|Curva|Rápida|Lenta|' and t['ents']=='C,Bt,U' and t['meter'] and t['res'][0]==[True,0,.8] and t['res'][1]=='¡Strike!' and t['res'][5]=='¡Ponche! 🔥' and t['bad'][0]==False and t['bad'][1]>.3,
       'práctica de lanzamiento: Rápida/Curva/Lenta; soltando en lo verde va justo a donde apuntas; 3 strikes = ponche; soltando fuera de lo verde se desvía', t)
    # 8) práctica de fildeo: elevado → el círculo, la atrapas (out) y tiras a primera; rola → la agarras
    f=json.loads(await ev("""(()=>{ bbPracEnd(); const S=BBS; player.pos.set(S.x+5,S.h+.3,S.z-50); __run(.3); bbPracStart('field'); const out={ents:BBG.ents.map(e=>e.role).join(','), r:[]};
      for(let k=0;k<2;k++){ __run(8,()=>BBG.st==='fly'); const L=[BBG.landRing.position.x,BBG.landRing.position.z], ring=BBG.landRing.visible; let got=false;
        __run(12,i=>{ const dx=L[0]-player.pos.x, dz=L[1]-player.pos.z, d=Math.hypot(dx,dz); if(d>.25){ player.pos.x+=dx/d*Math.min(d,.36); player.pos.z+=dz/d*Math.min(d,.36); player.facing=Math.atan2(dx,dz); } if(BBG.holder==='me'){ got=true; return true; } return BBG.st==='none'; });
        const res=BBG.res, btn=__btns(); let thr=null, rec=null; if(got){ bbBtn('R',true); __run(4,()=>BBG.st==='none'); thr=BBG.res; rec=bbEnt('B1').k>=0; } out.r.push([ring, got, res, btn, thr, rec]); }
      return JSON.stringify(out); })()"""))
    r=f['r']
    ok(f['ents']=='F,C,B1,B2,B3' and r[0][0] and r[0][1] and r[0][2]=='¡Atrapada! ¡Out!' and r[0][3]=='|2ª|3ª|1ª|Home' and r[0][4]=='¡Buen tiro!' and r[0][5], 'fildeo: elevado → el círculo marca dónde cae, la atrapas (¡Out!) y tiras a 1ª (la recibe el de primera)', f)
    ok(r[1][0] and r[1][1] and r[1][2]=='¡La agarraste!', 'fildeo: rola → el círculo marca dónde alcanzarla y la agarras', r[1])
    # 9) salir de la práctica: botón o alejándote
    q=json.loads(await ev("""(()=>{ bbPracEnd(); const a=[BBG.mode, BBG.ents.length, ui('tbb').hidden, ui('bbHudW').hidden, BBG.lock]; bbPracStart('bat'); __run(.2); const S=BBS; player.pos.set(S.x,S.h+.3,S.z+S.F+S.WALL+30); BBG.lock=false; __run(.3); return JSON.stringify([a, BBG.mode]); })()"""))
    ok(q[0]==[None,0,True,True,False] and q[1] is None, 'al dejar la práctica (o salirte del campo) todo vuelve a la normalidad', q)
    en=await ev("(()=>{ I18N.set('en'); const t=[I18N.t('Batear'),I18N.t('¡Jonrón! 🎉'),I18N.t('🧤 Practicar fildeo')]; I18N.set('es'); return JSON.stringify(t); })()")
    ok(json.loads(en)==['Swing','Home run! 🎉','🧤 Fielding practice'], 'en inglés', en)
    ok(not errs and not await ev("window.__bbE||null"), 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
