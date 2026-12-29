# v301 (idea de Roger): los objetos especiales en planetas y lunas (ronda 2: pelota, bumerán, brocha, gecko en la Luna Neón y jetpack; ronda 1: botas saltarinas y veloces, paraguas, globo, burbujas, confeti, chispitas, cajita y trompetita).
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
    pg.on("console",lambda m: errs.append(m.text) if m.type=='error' or (m.type=='warning' and ('Shader' in m.text or 'WebGLProgram' in m.text)) else None)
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
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; }; return 1; })()""")
    await ev("""(()=>{ window.__hold=id=>{ INV[0]={k:'es:'+id, n:1}; invChanged(); if(espMine()!==id) useSlot(0); scanActions(); return espMine(); }; return 1; })()""")
    # 1. en la Luna de queso: el botón del objeto sale en el grande; botas veloces, saltarinas, globo y paraguas cambian cómo te mueves
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:MOON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(2);
      __hold('veloz'); o.boton=(spaceActions()[0]||{}).label; const p0=SP.pos.clone(); stick.y=-1; __run(1); const d0=SP.pos.distanceTo(p0); espUse(); const p1=SP.pos.clone(); __run(1); stick.y=0; o.veloz=[ESP.turboOn, SP.pos.distanceTo(p1)>d0*1.5]; espUse();
      __hold('saltar'); espUse(); touchHold.up=true; __run(.05); touchHold.up=false; let mx=0; for(let i=0;i<40;i++){ __run(.05); mx=Math.max(mx,SP.hv); } o.saltar=[ESP.sjOn, mx>3.5]; espUse();
      __hold('globo'); espUse(); let gx=0; for(let i=0;i<60;i++){ __run(.05); gx=Math.max(gx,SP.hv); } __run(8); o.globo=[gx>4, ESP.bl, SP.hv<.05];
      __hold('paraguas'); espUse(); SP.hv=10; SP.vy=0; __run(1); o.paraguas=[ESP.open, SP.hv>7]; espUse(); SP.hv=0; SP.vy=0; __run(.5); return o; })())"""))
    ok(a['boton']=='⚡ Turbo' and a['veloz']==[True,True] and a['saltar']==[True,True] and a['globo']==[True,False,True] and a['paraguas']==[True,True],
       'en la luna: botón del objeto; botas veloces (turbo), saltarinas (súper salto), globo (subes y bajas flotando) y paraguas (caes despacito)', a)
    # 2. burbujas, confeti, chispitas y notitas salen en el planeta (con «arriba» hacia afuera del planeta)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; const up=SP.up.clone();
      __hold('burbujas'); espUse(); __run(1.2); o.burbujas=[ESPB.L.length>0, ESPF.on, ESPB.im&&ESPB.im.parent===ESPF.g];
      if(ESPB.L.length){ const b=ESPB.L[0], w=new THREE.Vector3(b.x,b.y,b.z).applyMatrix4(ESPF.g.matrix); o.cerca=w.distanceTo(SP.pos)<6; }
      __hold('confeti'); espUse(); __run(.1); o.confeti=ESPC.L.length>20;
      __hold('chispitas'); espUse(); for(let i=0;i<10;i++){ SP.face.applyAxisAngle(SP.up,.3); spacePose(clock.elapsedTime,.05); __run(.05); } o.chispitas=[ESP.spk, ESPS.L.length>0]; espUse();
      __hold('cajita'); espUse(); espPlay(3); o.cajita=[ESP.inst, ESPN.L.length>0]; espUse();
      __hold('gecko'); o.gecko=(spaceActions()[0]||{}).label||''; espUse(); o.nota=ui('toast').textContent; if(ESP.gkOn) espUse();
      exitSpace(true); __run(.5); o.isla=[ESPF.on, ESPB.im.parent===scene]; return o; })())"""))
    ok(a['burbujas']==[True,True,True] and a.get('cerca') and a['confeti'] and a['chispitas']==[True,True] and a['cajita']==[True,True] and 'gecko' in a['gecko'].lower() and 'gecko' in a['nota'].lower() and a['isla']==[False,True],
       'burbujas, confeti, chispitas y notitas en el planeta; el gecko te dice cómo usarlo (v321: ya sirve en cualquier planeta); de vuelta en la isla todo sale en la isla', a)
    # 3. un amigo en la misma luna: ves su confeti
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:MOON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(1.5); __hold('confeti'); ESPC.L.length=0; const u=SP.up;
      const pr={p:[0,0,0], n:'Amigo', id:'~~esp1', sp:[2,SP.pos.x+2,SP.pos.y,SP.pos.z,1,0,0,u.x,u.y,u.z,'luna',0], eo:[0,0,0,0,0,0,1,0,0,0,0,0,0], es:'confeti'};
      onPeers({peers:[{peer:'X', presence:pr}]}); for(let i=0;i<4;i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); }
      pr.eo=[0,0,0,0,0,0,2,0,0,0,0,0,0]; onPeers({peers:[{peer:'X', presence:pr}]}); for(let i=0;i<4;i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); }
      o.conf=ESPC.L.length; onPeers({peers:[]}); exitSpace(true); __run(.3); return o; })())"""))
    ok(a['conf']>0, 'en la misma luna ves el confeti de tu amigo', a)
    # 4. (ronda 2) pelota (rebota sobre el suelo de verdad y regresa), bumerán (va y vuelve), brocha (huellitas pegadas al suelo) y jetpack (sube y se recarga)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:MOON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(2); const S=SURF.S, alt=w=>{ const d=w.clone().sub(S.c).normalize(); return w.distanceTo(S.c)-surfSR(S,d); };
      __hold('pelota'); espUse(); let mx=0, mn=9; const t0=SP.pos.clone(); for(let i=0;i<80;i++){ __run(.05); const b=ESPP.L[0]; if(b){ const w=new THREE.Vector3(b.x,b.y,b.z).applyMatrix4(ESPF.g.matrix); mx=Math.max(mx,w.distanceTo(t0)); mn=Math.min(mn,alt(w)); } } __run(8); o.pelota=[mx>5, mn>-.1, ESP.ballOut, ESPP.L.length];
      __hold('bumeran'); espUse(); let bx=0; for(let i=0;i<30;i++){ __run(.05); const b=ESPR.L[0]; if(b) bx=Math.max(bx,b.m.getWorldPosition(new THREE.Vector3()).distanceTo(SP.pos)); } __run(1); o.bum=[bx>5, ESP.boomOut, ESPR.L.length];
      __hold('brocha'); espUse(); stick.y=-1; __run(2); stick.y=0; const h=ESPH.L[ESPH.L.length-1]; o.brocha=[ESP.paint, ESPH.L.length>5, h?Math.abs(alt(new THREE.Vector3(h.x,h.y,h.z).applyMatrix4(ESPF.g.matrix)))<.15:false]; espUse();
      __hold('jetpack'); touchHold.up=true; __run(.05); let jx=0; for(let i=0;i<40;i++){ __run(.05); jx=Math.max(jx,SP.hv); } touchHold.up=false; const f1=ESP.jpFuel; __run(4); o.jet=[jx>5, jx<14, SP.hv<.05, ESP.jpFuel>f1];
      exitSpace(true); __run(.5); return o; })())"""))
    ok(a['pelota']==[True,True,False,0] and a['bum']==[True,False,0] and a['brocha']==[True,True,True] and a['jet']==[True,True,True,True],
       'en la luna: la pelota rebota sobre el suelo y regresa; el bumerán va y vuelve; las huellitas quedan pegadas al suelo; el jetpack sube (máx. 13 m) y se recarga', a)
    # 5. (ronda 2) gecko en la Luna Neón: empujas la pared de un edificio, te pegas, trepas y te subes al techo (o a la cornisa)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:NEON, d:new THREE.Vector3(0,1,0)}); __run(1); const S=SURF.S, C=NB.C[0]; SP.pos.copy(S.c).addScaledVector(C.d,surfSR(S,C.d)+1); __run(1.5); __hold('gecko'); if(!ESP.gkOn) espUse();
      const b=NB.close[0]||NB.L[0], [hx,hz]=nbFoot(b,0); SP.pos.copy(b.O).addScaledVector(b.e1,hx+3); __run(.5); SP.camFwd.copy(b.e1).negate(); stick.y=-1; let got=false; for(let i=0;i<60 && !got;i++){ __run(.05); got=!!SPG.b; } o.pega=[got, espPres()[4]];
      let top=0; for(let i=0;i<400 && SPG.b;i++){ __run(.05); top=Math.max(top,SPG.y); } stick.y=0; __run(1); const L=nbLocal(b,SP.pos,new THREE.Vector3()); o.arriba=[!SPG.b, L.y>NB_FH*2, Math.abs(L.x)<b.W/2 && Math.abs(L.z)<b.D/2];
      espUse(); exitSpace(true); __run(.5); return o; })())"""))
    ok(a['pega']==[True,1] and a['arriba']==[True,True,True], 'gecko en la Luna Neón: te pegas a la pared de un edificio, trepas y te subes arriba', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
