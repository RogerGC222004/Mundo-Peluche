# v290 (rondas A1 y A2): planetas de tamaño de verdad (de 3 a 150 km), atmósfera al entrar (niebla de su color mientras se arma
# el suelo), suelo con niveles de detalle, velocidad según la altura, aterrizar donde quieras y despegar volando sin pantalla negra.
import asyncio, os, json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: errs.append(m.text) if m.type=='warning' and ('especiales' in m.text or 'estacion' in m.text) else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if await fuentes(r): return
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; };
      window.__find=(f)=>{ for(let r=1;r<=4;r++) for(let i=-r;i<=r;i++) for(let j=-r;j<=r;j++) for(let k=-r;k<=r;k++){ const P=planetAt(i,j,k); if(P && f(P)) return P; } return null; };
      return 1; })()""")
    # 1. tamaños de verdad
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=[]; for(let i=-3;i<=3;i++) for(let j=-3;j<=3;j++) for(let k=-3;k<=3;k++){ const P=planetAt(i,j,k); if(P) L.push(P); }
      let dmin=1e12; for(const A of L) for(const B of L) if(A!==B) dmin=Math.min(dmin,A.c.distanceTo(B.c)-A.R-B.R);
      return {home:HOME.R, moon:MOON.R, md:Math.round(MOON.c.length()), n:L.length, rmin:Math.min(...L.map(P=>P.R)), rmax:Math.max(...L.map(P=>P.R)), gap:Math.round(dmin), r0:L.every(P=>P.R0>=22 && P.R0<=480), stn:Math.round(STN.c.length()-HOME.R)}; })())"""))
    ok(a['home']==8000 and a['moon']==2500 and 60000<a['md']<80000 and a['n']>100 and 1500<=a['rmin']<5000 and 50000<a['rmax']<=75000 and a['gap']>20000 and a['r0'] and 3000<a['stn']<4000,
       'tamaños de verdad: la isla 16 km, la luna 5 km (a 70 km), planetas de 3 a 150 km de ancho bien separados; la estación arriba de la isla', a)
    # 2. en el espacio: los lejanos son puntitos, pocos dibujos
    a=json.loads(await ev("""JSON.stringify((()=>{ enterSpace('fly'); __run(3); const c=__draw(); return {calls:c, dots:planetDots.geometry.drawRange.count, meshes:spVisible.filter(P=>P.mesh&&P.mesh.visible).length, n:spVisible.length, far:camera.far, alt:Math.round(SP.nearD)}; })())"""))
    ok(a['calls']<70 and a['dots']>5 and a['meshes']>=2 and a['far']>=3e6 and 1000<a['alt']<2000, 'en el espacio: los planetas lejanos son puntitos (pocos dibujos) y se ve hasta lejísimos', a)
    # 3. acercarse a un planeta: frena solo y al entrar a la atmósfera la pantalla se pinta de su cielo; luego aparece el suelo
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__find(P=>P.t.atm && P.t.sky && P.R>9000 && P.R<25000); window.__P=P; surfPrep(P); const d=new THREE.Vector3(.3,.8,.5).normalize();
      SP.pos.copy(P.c).addScaledVector(d,P.R+P.atmH*8); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().negate()); SP.speed=6000; spCheckT=0; keys.KeyW=true;
      const o={key:P.key, R:P.R, atmH:Math.round(P.atmH), ph:[], maxK:0, tIn:-1, tClear:-1, vAt:[]}; let t=0;
      __run(25,i=>{ t=i*.05; if(ATM.ph && o.ph[o.ph.length-1]!==ATM.ph) o.ph.push(ATM.ph); o.maxK=Math.max(o.maxK,ATM.k); if(o.tIn<0 && ATM.ph==='in') o.tIn=t; if(o.tIn>=0 && o.tClear<0 && SURF.on && ATM.ph===''){ o.tClear=t; return true; } if(i%20===0) o.vAt.push([Math.round(SP.nearD),Math.round(SP.speed)]); });
      o.surf=SURF.on; o.ready=qtReady(); o.holes=QT.holes; o.fog=Math.round(spaceScene.fog.far); o.near=camera.near; o.hidden=spVisible.every(Q=>!Q.mesh||!Q.mesh.visible); return o; })())"""))
    ok(a['ph'][:3]==['in','hold','clear'] and a['maxK']==1 and a['surf'] and a['ready'] and a['holes']==0 and a['tClear']-a['tIn']<7 and a['fog']>1500 and a['hidden'],
       'al entrar a la atmósfera: la pantalla se pinta de su cielo, se arma el suelo sin hoyos y se aclara (sin pantalla negra)', {k:a[k] for k in ['key','R','ph','maxK','tIn','tClear','holes','fog','surf']})
    vs=a['vAt']; ok(all(v<=1.25*(0.5*h+300)+50 for h,v in vs[2:]) and vs[1][1]>vs[-1][1] and vs[-1][1]<=320, 'al acercarte al planeta frenas solo (la velocidad depende de qué tan lejos estás)', vs)
    # 4. en la atmósfera: velocidad según la altura, el cohete no se mete al suelo y el horizonte no se ladea
    a=json.loads(await ev("""JSON.stringify((()=>{ const S=SURF.S, up=()=>arribaEn(S,SP.pos,new THREE.Vector3()); const u=up(), fw=new THREE.Vector3(1,0,0).addScaledVector(u,-u.x).normalize();
      SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),fw.clone().addScaledVector(u,-3).normalize()); SP.q.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0,1,0),2.2)); keys.KeyW=true; let lo=1e9; const vs=[];
      __run(40,i=>{ lo=Math.min(lo,SP.nearD); if(i%40===0) vs.push([Math.round(SP.nearD),Math.round(SP.speed)]); });
      keys.KeyW=false; const cu=new THREE.Vector3(0,0,1).applyQuaternion(SP.q), nose=new THREE.Vector3(0,1,0).applyQuaternion(SP.q), U=up(), w=U.clone().addScaledVector(nose,-U.dot(nose)).normalize();
      return {lo:Math.round(lo*10)/10, vs, alt:Math.round(SP.nearD), sp:Math.round(SP.speed), lvl:+cu.dot(w).toFixed(2), acts:spaceActions().map(a=>a&&a.label), calls:__draw(), hud:(()=>{ const pn=performance.now, L=[]; for(let k=0;k<3;k++){ performance.now=()=>k*3000+9; renderSpaceHud(true); L.push(ui('spTxt').textContent); } delete performance.now; if(performance.now!==pn) performance.now=pn; return L.join(' | '); })()}; })())"""))
    ok(a['lo']>=2.5 and a['alt']<350 and a['sp']<=80 and a['lvl']>.9 and a['acts'][0]=='Aterrizar' and '⬆' in a['hud'] and a['calls']<200,
       'en la atmósfera: abajo vas despacio, el cohete no se mete al suelo, se endereza solito, sale «Aterrizar» y la barra dice tu altura', a)
    # 5. aterrizar donde quieras
    a=json.loads(await ev("""JSON.stringify((()=>{ const fe=ui('spFade'); startVLand(); const o={anim:SP.anim&&SP.anim.kind}; let fadeSeen=false; __run(14,()=>{ if(!fe.hidden && +getComputedStyle(fe).opacity>.3) fadeSeen=true; if(!SP.anim) return true; });
      __run(.5); const S=SURF.S; o.mode=SP.mode; o.park=!!SP.rocketAt; o.dr=Math.round(SP.pos.distanceTo(myRocket.g.position)); o.ground=Math.round((SP.pos.distanceTo(S.c)-surfR(S,SP.pos.clone().sub(S.c).normalize()))*10)/10;
      o.visited=!!visitedPl[__P.key]; o.fade=fadeSeen; o.acts=spaceActions().map(a=>a&&a.label); o.calls=__draw(); o.near=camera.near; return o; })())"""))
    ok(a['anim']=='descend' and a['mode']=='walk' and a['park'] and 4<a['dr']<14 and abs(a['ground'])<1.5 and a['visited'] and not a['fade'] and a['acts'][0]=='Subir al cohete' and a['calls']<170 and a['near']<=.3,
       'aterrizar: el cohete baja ahí mismo (sin pantalla negra), te bajas junto a él y el planeta queda en tu libro', a)
    # 6. caminar: el suelo se arma solo al avanzar (v315: primero te das la vuelta, porque al bajar miras al cohete y ya no se atraviesa)
    a=json.loads(await ev("""JSON.stringify((()=>{ yaw+=Math.PI; __run(.1); stick.y=-1; const p0=SP.pos.clone(); __run(10); stick.y=0; __run(1); return {d:Math.round(SP.pos.distanceTo(p0)), holes:QT.holes, ready:qtReady(), live:QT.live.size, draw:QT.draw.length}; })())"""))
    ok(a['d']>25 and a['holes']==0 and a['ready'], 'caminando: el suelo de alrededor siempre está listo', a)
    # 7. despegar volando y salir al espacio
    a=json.loads(await ev("""JSON.stringify((()=>{ const fe=ui("spFade"); SP.seat=null; SP.pos.copy(myRocket.g.position); startTakeoff(); let fadeSeen=false; const o={};
      __run(6,()=>{ if(!fe.hidden && +getComputedStyle(fe).opacity>.3) fadeSeen=true; if(SP.mode==='fly' && !SP.anim) return true; }); o.mode=SP.mode; o.surf=SURF.on; o.fade=fadeSeen;
      const S=SURF.S, u=SP.pos.clone().sub(S.c).normalize(); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),u); keys.KeyW=true; const ph=[];
      __run(120,()=>{ if(ATM.ph && ph[ph.length-1]!==ATM.ph) ph.push(ATM.ph); if(!SURF.on && ATM.ph==='') return true; }); keys.KeyW=false;
      o.ph=ph; o.surf2=SURF.on; o.live=QT.live.size; o.alt=Math.round(SP.nearD); o.far=camera.far; o.calls=__draw(); return o; })())"""))
    ok(a['mode']=='fly' and a['surf'] and not a['fade'] and a['ph'][:2]==['out','clear'] and not a['surf2'] and a['live']==0 and a['far']>=3e6 and a['calls']<70,
       'despegar: ya en el aire manejas tú (sin pantalla negra); al salir de la atmósfera vuelve el espacio y el suelo se borra', a)
    # 8. viajar a una bandera (o llegar de pasajero): todo listo de una vez (los dibujos se cuentan sin las criaturas: cuántas se ven es al azar, de 5 a 22, y cada una son 3)
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__find(P=>P.R>40000); enterSpace('walk',{P, d:new THREE.Vector3(-.2,.5,.84).normalize()}); __run(.3); const o={R:P.R, ready:qtReady(), holes:QT.holes, k:ATM.k};
      __run(6); o.k2=ATM.k; o.walk=SP.mode; o.near=Math.round(SP.nearD*10)/10; (SURF.S.critters||[]).forEach(c=>{ c.o.visible=false; }); o.calls=__draw(); exitSpace(true); __run(.3); o.out=[SP.on, SURF.on, QT.live.size, camera.near, camera.far<5000]; return o; })())"""))
    ok(a['ready'] and a['holes']==0 and a['k2']==0 and a['walk']=='walk' and abs(a['near'])<1.5 and a['calls']<160 and a['out']==[False,False,0,.1,True],
       'en un planeta colosal (de bandera o de pasajero) llegas con el suelo listo; al volver a la isla todo se limpia', a)
    # 9. mordidas y banderas viajan con precisión de menos de un metro
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=MOON, d=new THREE.Vector3(.123456,.654321,.2).normalize(), b={d:d.clone(), s:5}; const n0=P.bites.length; addBite(P,b,false); const e=[...knownBites.values()].pop();
      const d2=new THREE.Vector3(e[1],e[2],e[3]).normalize(); addBite(P,{d:d2.clone(), s:5},false,[e[1],e[2],e[3]]); return {n:P.bites.length-n0, err:+(d.angleTo(d2)*P.R).toFixed(3), scale:Math.abs(e[1])>1000}; })())"""))
    ok(a['n']==1 and a['err']<.1 and a['scale'], 'las mordidas viajan con precisión (menos de 1 m) y no se duplican al regresar', a)
    # 10. (A2) mapa de colores: al acercarte a un planeta grande se pinta, y lo que ves desde el espacio es lo que hay al bajar
    a=json.loads(await ev("""JSON.stringify((()=>{ OBR.ok=false; CM.job=CM.P=null; /* v317: sin el ayudante, que contesta después; test_v317_planetas revisa que haga lo mismo */ enterSpace('fly'); __run(.3); const P=__find(P=>P.R>35000 && P.sty!==undefined || P.R>35000); surfPrep(P); const d=new THREE.Vector3(.2,.9,.4).normalize();
      SP.pos.copy(P.c).addScaledVector(d,P.R*2.4); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().negate()); SP.speed=0; spCheckT=0; keys.KeyS=true; let n=0; __run(40,()=>{ n++; SP.pos.copy(P.c).addScaledVector(d,P.R*2.4); return !!P.cm; }); if(CM.esp) CM.esp.t=-1e9; __run(.2,()=>{ SP.pos.copy(P.c).addScaledVector(d,P.R*2.4); }); keys.KeyS=false;
      const S=makeSurf(P), W=CM.W||512, sp=Math.PI*2*P.R/W, R=rngOf(77), q=new THREE.Vector3(); let farW=0, ok=0, zs=[0,0];
      for(let i=0;i<1500;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); const x=q.x*P.R, y=q.y*P.R, z=q.z*P.R, zn=zoneAt(P,x,y,z); if(zn<.1) zs[0]++; if(zn>.9) zs[1]++;
        if(surfBase(P,q)+surfMid(P,x,y,z,sp)+surfFine(P,x,y,z,sp)>=liquidR(P,q)) continue; farW++; let any=surfSR(S,q)<liquidR(S,q);
        for(let k=0;k<10 && !any;k++){ const w=q.clone().add(new THREE.Vector3(R()-.5,R()-.5,R()-.5).multiplyScalar(700/P.R)).normalize(); if(surfSR(S,w)<liquidR(S,w)) any=true; } if(any) ok++; }
      return {key:P.key, R:P.R, cm:!!P.cm, steps:n, mat:P.mesh&&P.mesh.material===P.cmMat, farW, ok, zs}; })())"""))
    ok(a['cm'] and a['mat'] and a['steps']<200 and a['farW']>20 and a['ok']>=a['farW']*.85 and a['zs'][0]>100 and a['zs'][1]>100,
       'mapa de colores: un planeta grande se pinta al acercarte y donde ves líquido desde el espacio hay líquido al bajar; hay zonas tupidas y claros', a)
    # 11. (A2) la Isla Peluche: sales arriba de la plataforma, la isla se ve pintada en el planeta y al entrar a su atmósfera bajas a la isla en el cohete
    a=json.loads(await ev("""JSON.stringify((()=>{ enterSpace('fly'); __run(.5); const hd=homeDir(RK.x,RK.z,new THREE.Vector3()), o={start:+SP.pos.clone().normalize().dot(hd).toFixed(4), alt:Math.round(SP.nearD), prog:HOME.mesh&&HOME.mesh.material.customProgramCacheKey&&HOME.mesh.material.customProgramCacheKey()};
      const d=hd.clone(); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().negate()); SP.pos.copy(d).multiplyScalar(HOME.R+HOME.atmH+200); SP.speed=200; keys.KeyW=true; __run(8,()=>!SP.on); keys.KeyW=false;
      o.on=SP.on; o.rk=player.rk&&player.rk.ph; o.hRock=Math.round(islandRocket.g.position.y-RK.h); __run(7); o.rk2=player.rk; o.pad=Math.round(Math.hypot(player.pos.x-RK.x,player.pos.z-RK.z)); o.vis=plush.visible; o.hRock2=Math.round(islandRocket.g.position.y-RK.h);
      return o; })())"""))
    ok(a['start']>.9999 and 1000<a['alt']<1500 and a['prog']=='homePlanet' and a['on']==False and a['rk']=='land' and a['hRock']>150 and a['rk2'] is None and a['pad']<10 and a['vis'] and a['hRock2']==0,
       'Isla Peluche: sales arriba de la plataforma, la isla está pintada en su planeta y al entrar a su atmósfera el cohete baja a la plataforma', a)
    # 12. (A2) amigos lejos: su nombre flota donde están; turbo con estrellitas estiradas
    a=json.loads(await ev("""JSON.stringify((()=>{ enterSpace('fly'); __run(.3); const r=makeRemote(0,'Lola'); const p=SP.pos.clone().add(new THREE.Vector3(3000,500,0)); r.sp=[1,p.x,p.y,p.z,0,1,0,0,0,1,'',0]; mp.remotes.set('lola_prueba',r);
      updateSpaceRemotes(.05,1); const o={mark:!!r.spMark&&r.spMark.visible, sz:r.spMark?Math.round(r.spMark.scale.x):0};
      r.sp=[1,SP.pos.x+60,SP.pos.y,SP.pos.z,0,1,0,0,0,1,'',0]; r.spPos=null; updateSpaceRemotes(.05,1.1); o.near=r.spMark.visible; mp.remotes.delete('lola_prueba'); updateSpaceRemotes(.05,1.2); o.gone=!r.spMark && !SP_MARKS.has(r);
      SP.speed=20000; keys.KeyW=true; __run(.3); keys.KeyW=false; o.streak=spStreaks.visible; o.op=+spStreaks.material.opacity.toFixed(2); exitSpace(true); __run(.2); return o; })())"""))
    ok(a['mark'] and a['sz']>150 and not a['near'] and a['gone'] and a['streak'] and a['op']>.2, 'amigos lejos: su nombre flota donde están (y se quita al irse); en el turbo pasan estrellitas estiradas', a)
    e=[x for x in errs if 'WebGL' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
