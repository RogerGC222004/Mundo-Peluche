# v281: fútbol paso 1: el balón (conducir, pase, pase largo, tiro con fuerza, gol en la red, poste, cabezazo automático, barrida) y sus botones
# (v285: en la práctica hay un solo portero, en la portería de +x; la otra queda libre)
# paso 2: porteros de la CPU (se lanzan, atajan o desvían, despejan, van por el balón suelto) y «Tapar» en tu área chica
# paso 3: partido 11 contra 11 con la CPU (peluches sencillos), «Cambiar» solo a compañeros de la CPU (nunca uno ya tomado) y portero de relevo
# paso 5: placa para empezar (escoger equipo y dificultad), pausa contra la CPU, salir por la placa o yéndote del estadio
# paso 4: reloj de 2 tiempos de 10 min, medio tiempo con cambio de lado, final con monedas, saque de centro, banda, esquina, meta, falta y penal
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
      FB.own=false; player.pos.set(S.x,S.h+.08,S.z+20); FB.p.set(S.x+40,S.h+1,S.z+FB.GW); FB.v.set(20,0,0); FB.cd=1; for(const q of FB.keepers){ q.miss=99; q.cool=99; } __run(1.2); const poste=FB.v.x<0; for(const q of FB.keepers){ q.miss=0; q.cool=0; }
      player.pos.set(S.x-5,S.h+.08,S.z); player.facing=Math.PI/2; player.vel.set(0,0,0); FB.own=false; FB.p.set(S.x-2.2,S.h+.08+FB.r,S.z); FB.v.set(0,0,0); FB.cd=0; FB.lbl=''; __run(.05); const lab=ui('fbC').textContent.trim(); FB.cd=5; fbBtn('C',true); fbBtn('C',false); const dive=!!player.fbsl; FB.cd=0; __run(1);
      return JSON.stringify({cabezazo:hit, poste, lab, dive, bx:+(FB.p.x-S.x).toFixed(1)}); })()"""))
    ok(r['cabezazo'] and r['poste'] and r['lab']=='Barrida' and r['dive'] and r['bx']>-1, 'cabezazo automático, el poste rebota y la barrida (acostado hacia atrás, los pies primero) le pega al balón %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; player.pos.set(S.x,S.h+.08,S.z+S.OZ+20); __run(.3); return JSON.stringify({act:FB.act, tball:ui('tball').hidden, pie:ui('tbtnsFoot').hidden}); })()"""))
    ok(not r['act'] and r['tball'] and not r['pie'], 'fuera de la cancha vuelven los botones de siempre %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; for(const q of FB.keepers){ q.dive=null; q.cool=0; q.miss=0; } let gol=0, salva=0;
      for(let i=0;i<30;i++){ const z=(i%5-2)*4, x=22+(i%4)*3; player.pos.set(S.x+x,S.h+.08,S.z+z); player.facing=Math.PI/2; player.dive=null; FB.goalT=0; FB.kh=null; FB.p.set(S.x+x+.6,S.h+.08+FB.r,S.z+z); FB.v.set(0,0,0); FB.cd=0; FB.own=false; for(const q of FB.keepers){ q.dive=null; q.cool=0; q.plan=null; q.miss=0; } __run(.5);
        const g0=STAD_FX.score[0], k0=FB.keepers[0]; fbBtn('C',true); __run(.15+(i%3)*.3); fbBtn('C',false); let toca=false; __run(2.2,j=>{ if(FB.kh===k0 || k0.dive) toca=true; }); if(STAD_FX.score[0]>g0) gol++; else if(toca) salva++; }
      return JSON.stringify({n:FB.keepers.length, gol, salva}); })()"""))
    ok(r['n']==1 and 6<=r['gol']<=24 and r['salva']>=4, 'los porteros de la CPU tapan varios tiros pero también se les meten goles (30 tiros) %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD, k=FB.keepers[0]; player.pos.set(S.x,S.h+.08,S.z+20); FB.goalT=0; FB.own=false; FB.cd=0; FB.kh=null; FB.p.set(S.x+S.PX-3,S.h+.08+FB.r,S.z+4); FB.v.set(0,0,0); let va=false; __run(2.5,i=>{ if(FB.kh===k) va=true; });
      const k2=FB.kh===k; k.hold=.2; __run(1.5); return JSON.stringify({va, despeja:FB.kh===null && FB.p.x-S.x<S.PX-8}); })()"""))
    ok(r['va'] and r['despeja'], 'el portero va por el balón suelto en su área y luego despeja hacia el campo %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; FB.kh=null; FB.goalT=0; FB.own=false; player.dive=null; player.pos.set(S.x-S.PX+2,S.h+.08,S.z); player.facing=-Math.PI/2; yaw=Math.PI/2; FB.p.set(S.x-20,S.h+.38,S.z); FB.v.set(0,0,0); __run(.3);
      const lab=ui('fbC').textContent.trim(), cls=ui('fbC').classList.contains('tapar'); const z0=player.pos.z; fbSave(1,0); const dv=!!player.dive; __run(.6); const dz=player.pos.z-z0;
      player.dive=null; FB.block=0; __run(.8); player.pos.set(S.x-S.PX+2,S.h+.08,S.z+.5); player.vel.set(0,0,0); player.facing=Math.PI/2; FB.kh=null; FB.own=false; FB.p.set(S.x-25,S.h+.6,S.z+.5); FB.v.set(-14,1,0); FB.cd=.3; const sc=STAD_FX.score[1]; let sv=false; __run(2,i=>{ if(!sv && FB.p.x-S.x<-40.5){ sv=true; fbSave(0,0); } });
      const fuera=(player.pos.set(S.x,S.h+.08,S.z), __run(.1), ui('fbC').textContent.trim());
      return JSON.stringify({lab, cls, dive:dv, dz:+dz.toFixed(2), tapo:STAD_FX.score[1]===sc, fuera}); })()"""))
    ok(r['lab']=='Tapar' and r['cls'] and r['dive'] and abs(r['dz'])>1.5 and r['tapo'] and r['fuera']!='Tapar', 'en tu área chica el botón rojo es «Tapar»: deslizar te lanza de lado, tocar te agacha y tapas el tiro; afuera vuelve a ser normal %s'%r)
    r=json.loads(await ev("""(()=>{ fbMatchStart({team:0}); __run(.3); splTick(); const t0=FB.ents.filter(e=>e.team===0).length, t1=FB.ents.filter(e=>e.team===1).length;
      return JSON.stringify({ents:FB.ents.length, t0, t1, porteros:FB.keepers.length, sencillos:FB.ents.every(e=>e.r.spl), yo:FB.M.teams[0].slots[FB.me.slot].h===myUid, porteria:[FB.GW*2,FB.GH]}); })()"""))
    ok(r['ents']==21 and r['t0']==10 and r['t1']==11 and r['porteros']==2 and r['sencillos'] and r['yo'] and r['porteria']==[8.4,3], 'partido: 10 compañeros + tú contra 11 de la CPU, con sus porteros, todos sencillos; portería de 8.4 × 3 m %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; player.pos.set(S.x+20,S.h+9.58,S.z+S.IZ+18.5); let st=0, lp=FB.p.clone(), mx=0; const sc=STAD_FX.score.slice(); let t=clock.elapsedTime, tu=0, tiros=0, pases=0; const oS=fbCpuShoot, oP=fbCpuPass; fbCpuShoot=e=>{ tiros++; oS(e); }; fbCpuPass=(e,q)=>{ pases++; oP(e,q); };
      for(let i=0;i<4800;i++){ clock.elapsedTime=(t+=.05); const a=performance.now(); update(.05,t); tu+=performance.now()-a; if(FB.p.distanceTo(lp)<.01) st++; else { mx=Math.max(mx,st); st=0; } lp.copy(FB.p); }
      fbCpuShoot=oS; fbCpuPass=oP; return JSON.stringify({tiros, pases, goles:STAD_FX.score[0]+STAD_FX.score[1]-sc[0]-sc[1], quieto_max_s:+(Math.max(mx,st)*.05).toFixed(1), ms:+(tu/4800).toFixed(2)}); })()"""))
    ok(r['quieto_max_s']<8 and r['tiros']>=2 and r['pases']>=10, 'la CPU juega sola 4 minutos: se pasan el balón y tiran a la portería; el balón nunca se queda atorado %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD; fbKickoff(); player.pos.set(S.x-3,S.h+.08,S.z+4); __run(.1); FB.own=false; FB.car=null; const p0=player.pos.clone(), c=fbSwitchPick(0), cp=c.pos.clone(), s0=FB.me.slot; fbSwitch();
      const fue=player.pos.distanceTo(cp)<.5 && c.pos.distanceTo(p0)<.5 && FB.me.slot!==s0, soloMiEquipo=c.team===0;
      const next=fbSwitchPick(0); next.ctl='otro'; const antes=FB.me.slot; fbClaim(myUid,next); const noTomado=FB.M.teams[0].slots[FB.me.slot].h===myUid && FB.me.slot!==next.slot && FB.me.slot!==antes; next.ctl=null;
      const personas=FB.M.teams.flatMap(T=>T.slots.filter(q=>q.h)).length, dobles=FB.M.teams.flatMap(T=>T.slots.filter(q=>q.h&&q.e)).length;
      return JSON.stringify({fue, soloMiEquipo, noTomado, personas, dobles, ents:FB.ents.length}); })()"""))
    ok(r['fue'] and r['soloMiEquipo'] and r['noTomado'] and r['personas']==1 and r['dobles']==0 and r['ents']==21, '«Cambiar»: te pasas al compañero de la CPU más cercano al balón; si ese ya lo tomó alguien, te da el siguiente libre; nunca dos en el mismo %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD, T=FB.M.teams[0]; FB.own=false; FB.car=null; FB.kh=null; const gk=T.slots[0].e; gk.pos.set(S.x-S.PX+2.5,S.h+.08,S.z); FB.p.set(S.x-S.PX+3,S.h+.38,S.z); FB.v.set(0,0,0);
      player.pos.set(S.x-S.PX+6,S.h+.08,S.z+2); fbClaim(myUid,gk); const soy=T.slots[FB.me.slot].role==='GK'; player.pos.set(S.x-S.PX+30,S.h+.08,S.z); __run(.1); const nuevo=T.slots[0].e;
      return JSON.stringify({soy, relevo:!!nuevo && nuevo.role==='GK', miRol:T.slots[FB.me.slot].role, porteros:FB.keepers.length}); })()"""))
    ok(r['soy'] and r['relevo'] and r['miRol']!='GK' and r['porteros']==2, 'si te cambias al portero y sales del área grande, un compañero de la CPU toma la portería %s'%r)
    r=json.loads(await ev("""(()=>{ fbMatchStart({team:0}); __run(.2); const M=FB.M, a={ph:M.ph, kind:M.sp&&M.sp.kind, yo:M.sp&&M.sp.tk==='me', hud:!ui('fbHud').hidden, txt:ui('fbHudS').textContent};
      fbBtn('A',true); fbBtn('A',false); __run(.3); a.juega=FB.M.ph; return JSON.stringify(a); })()"""))
    ok(r['ph']=='dead' and r['kind']=='kick' and r['yo'] and r['hud'] and '00:0' in r['txt'] and r['juega']=='play', 'el partido empieza con tu saque de centro; con un pase arranca y arriba se ven marcador y reloj %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD, out={}; const prueba=(n,lt,x,z,vx,vz)=>{ FB.M.ph='play'; FB.M.sp=null; FB.own=false; FB.car=null; FB.kh=null; FB.goalT=0; FB.lt=lt; for(const k of FB.keepers){ k.miss=99; k.cool=99; } FB.p.set(x,S.h+.4,z); FB.v.set(vx,0,vz); __run(.3);
        const a={kind:FB.M.sp&&FB.M.sp.kind, team:FB.M.sp&&FB.M.sp.team}; __run(2.6); a.sigue=FB.M.ph; for(const k of FB.keepers){ k.miss=0; k.cool=0; } out[n]=a; };
      const def=fbOwnGoalSide(0)===1?0:1; prueba('banda',0,S.x+5,S.z+S.PZ-.5,0,6); prueba('esquina',def,S.x+S.PX-.5,S.z+12,8,0); prueba('meta',1-def,S.x+S.PX-.5,S.z-12,8,0); out.def=def; return JSON.stringify(out); })()"""))
    d=r['def']; ok(r['banda']['kind']=='throw' and r['banda']['team']==1 and r['esquina']['kind']=='corner' and r['esquina']['team']==1-d and r['meta']['kind']=='goal' and r['meta']['team']==d and all(r[k]['sigue']=='play' for k in ['banda','esquina','meta']),
       'balón fuera: saque de banda para el otro equipo, tiro de esquina o saque de meta según quién la tocó al último; la CPU los cobra y sigue el juego %s'%r)
    r=json.loads(await ev("""(()=>{ const S=STAD, out={}; const barrida=(n,ox,px)=>{ const o=FB.ents.find(e=>e.team===1 && e.role!=='GK'); FB.M.ph='play'; FB.M.sp=null; FB.own=false; FB.car=null; FB.kh=null; FB.p.set(S.x,S.h+.38,S.z-20); FB.v.set(0,0,0); player.dive=null; player.pos.set(px,S.h+.08,S.z+2); player.facing=Math.sign(ox-px)>0?Math.PI/2:-Math.PI/2; player.vel.set(0,0,0); __run(.05); fbSlide();
        __run(.6,i=>{ if(FB.M.ph==='play'){ o.pos.set(ox,S.h+.08,S.z+2); o.vel.set(0,0,0); } }); out[n]={kind:FB.M.sp&&FB.M.sp.kind, team:FB.M.sp&&FB.M.sp.team, bx:+(FB.p.x-S.x).toFixed(1)}; __run(3); };
      const og=fbOwnGoalSide(0), gx=S.x+og*S.PX; barrida('falta',S.x,S.x-og*3); barrida('penal',gx-og*8,gx-og*11); out.og=og; return JSON.stringify(out); })()"""))
    ok(r['falta']['kind']=='free' and r['falta']['team']==1 and r['penal']['kind']=='pen' and abs(abs(r['penal']['bx'])-35.6)<.2, 'barrida al rival: tiro libre; si es en tu área, penal desde el punto penal %s'%r)
    r=json.loads(await ev("""(()=>{ window.__mon=0; const oA=addCoins; addCoins=n=>{ __mon+=n; }; window.__oA=oA; __run(3); FB.goalT=0; FB.M.t=600; const d0=FB.M.dir.slice(); __run(.2); fbHudTick(); const a={ph:FB.M.ph, reloj:STAD_FX.clock}; __run(21); a.mitad2=FB.M.half; a.lado=FB.M.dir[0]===-d0[0]; __run(2); FB.goalT=0; FB.M.t=600; __run(.2); a.fin=FB.M.ph; return JSON.stringify(a); })()"""))
    await pg.wait_for_timeout(3200)
    r2=json.loads(await ev("""(()=>{ __run(8); const ov=document.getElementById('onlineOv'); const a={sigue:!!FB.M, monedas:__mon, ents:FB.ents.length, ventana:!!(ov && !ov.hidden && ov.querySelector('.fb-res-x') && ov.querySelector('.res-ad'))}; addCoins=__oA; return JSON.stringify(a); })()"""))
    ok(r['ph']=='half' and r['reloj']=='10:00' and r['mitad2']==2 and r['lado'] and r['fin']=='end' and not r2['sigue'] and r2['monedas']>=10 and r2['ents']==1 and r2['ventana'], 'a los 10 min medio tiempo, luego cambian de lado; al final, resultado, monedas (con su ventana, ✕ y «¿El doble?») y se vuelve a la práctica %s %s'%(r,r2))
    r=json.loads(await ev("""(()=>{ onlineClose(); const [x,z]=FB.plate; player.pos.set(x,STAD.h+.08,z); __run(.3); const a=fbActions(); const lab=a&&a[0].label; a[0].run(); const ov=!ui('fbOv').hidden;
      FB.pick={t:1,d:0}; ui('fbGo').onclick(); __run(.3); const r={lab, ov, cierra:ui('fbOv').hidden, partido:!!FB.M, equipo:FB.me&&FB.me.team, facil:FB.diff===0};
      const t0=FB.M.t; state='pause'; for(let i=0;i<5;i++) frame(); r.pausa=FB.M.t===t0; state='play';
      player.pos.set(x,STAD.h+.08,z); FB.M.ph='play'; FB.M.sp=null; __run(.2); const b=fbActions(); r.salir=b&&b[0].label; b[0].run(); r.salio=!FB.M;
      fbPlay(0,1); player.pos.set(STAD.x+STAD.OX+60,STAD.h,STAD.z); __run(6); r.lejos=!FB.M; return JSON.stringify(r); })()"""))
    ok(r['lab'].endswith('Jugar contra la CPU') and r['ov'] and r['cierra'] and r['partido'] and r['equipo']==1 and r['facil'] and r['pausa'] and r['salir']=='Salir del partido' and r['salio'] and r['lejos'],
       'la placa abre «Jugar contra la CPU»: escoges equipo y dificultad, la pausa detiene el reloj, en la placa sales del partido y si te vas del estadio termina solo %s'%r)
    r=json.loads(await ev("""(()=>{ fbMatchEnd(); __run(.1); return JSON.stringify({ents:FB.ents.length, porteros:FB.keepers.length, partido:!!FB.M}); })()"""))
    ok(r['ents']==1 and r['porteros']==1 and not r['partido'], 'al terminar el partido queda solo el portero de práctica (v285: uno, la otra portería libre) %s'%r)
    ok(not errs, 'sin errores %s'%errs[:3]); await b.close()
asyncio.run(m())
