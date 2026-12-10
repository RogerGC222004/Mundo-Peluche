# v303 (arreglos de Roger): el letrerito y el salto usan el centro de la pantalla (mira en tercera persona), el salto va a lo que apuntas al tocarlo, y las criaturas de la Luna de queso (hoyos de verdad, se esconden solo muy de cerca, el ratoncito se asoma, montoncito del gusanito, caracol con más cuerpo).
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
    await ev("""(()=>{ window.__aim=P=>{ const d=P.c.clone().sub(SP.pos).normalize(); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),d); for(let k=0;k<4;k++){ SP.speed=0; __run(.05); for(let j=0;j<30;j++) spaceCamera(.05); const cd=camera.getWorldDirection(new THREE.Vector3()), td=P.c.clone().sub(camera.position).normalize(); SP.q.premultiply(new THREE.Quaternion().setFromUnitVectors(cd,td)); } SP.speed=0; __run(.05); for(let j=0;j<30;j++) spaceCamera(.05); SPJ.chkT=0; spaceCamera(.05); scanActions(); return SPJ.tgt; }; return 1; })()""")
    await ev("""(()=>{ window.__aim=P=>{ const d=P.c.clone().sub(SP.pos).normalize(); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),d); for(let k=0;k<4;k++){ SP.speed=0; __run(.05); for(let j=0;j<30;j++) spaceCamera(.05); const cd=camera.getWorldDirection(new THREE.Vector3()), td=P.c.clone().sub(camera.position).normalize(); SP.q.premultiply(new THREE.Quaternion().setFromUnitVectors(cd,td)); } SP.speed=0; __run(.05); for(let j=0;j<30;j++) spaceCamera(.05); SPJ.chkT=0; spaceCamera(.05); scanActions(); return SPJ.tgt; }; return 1; })()""")
    # 1. apuntar con el centro de la pantalla (no con la punta de la nave) y la mira en tercera persona
    a=json.loads(await ev("""JSON.stringify((()=>{ const v=new THREE.Vector3(.2,.9,.3).normalize(); enterSpace('fly',{at:HOME.c.clone().addScaledVector(v,HOME.R+40000), dir:v, noFade:true}); __run(1);
      const P=spVisible.filter(Q=>!Q.home && !Q.ast && Q!==MOON && Q!==NEON && Q.c.distanceTo(SP.pos)-Q.R>150000)[0]; window.__P=P; camMode='third'; const t=__aim(P);
      const nose=new THREE.Vector3(0,1,0).applyQuaternion(SP.q), off=THREE.MathUtils.radToDeg(nose.angleTo(P.c.clone().sub(SP.pos).normalize()));
      const cross=!!document.getElementById('spCross') && !document.getElementById('spCross').hidden; camMode='first'; spaceCamera(.05); const cross1=!document.getElementById('spCross').hidden; camMode='third'; spaceCamera(.05);
      return {tgt:t===P, off:+off.toFixed(1), cross, cross1}; })())"""))
    ok(a['tgt'] and a['off']>4 and a['cross'] and not a['cross1'], 'el letrerito sale con lo que está en el centro de la pantalla (la punta de la nave va más arriba); mira en tercera persona, en primera el puntero de siempre', a)
    # 2. el salto va a lo que apuntas al tocar el botón (antes se quedaba con el primer destino)
    a=json.loads(await ev("""JSON.stringify((()=>{ const J=()=>[actA,actB,...PA].find(x=>x && x.label==='🌀 Salto'); __aim(__P); const j1=J(), b1=(j1||{}).label; __aim(GALEIA); const b2=(J()||{}).label; j1.run(); const o={b1, b2, dest:SP.jump && SP.jump.P.key}; if(SP.jump) spJumpEnd(true); exitSpace(true); __run(.3); return o; })())"""))
    ok(a['b1']=='🌀 Salto' and a['b2']=='🌀 Salto' and a['dest']=='galeia', 'el botón 🌀 Salto lleva a lo que apuntas al tocarlo (Galeia), aunque el botón sea el de antes (antes iba al planeta anterior)', a)
    # 3. Luna de queso: los hoyos se ven hundidos (adentro oscuro y orilla de queso); las criaturas se esconden solo muy de cerca
    a=json.loads(await ev("""JSON.stringify((()=>{ enterSpace('walk',{P:MOON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(2); const S=SURF.S, o={};
      const find=k=>{ for(let tries=0;tries<12;tries++){ for(const c of LC.act.values()) if(c.k===k) return c; { const u=new THREE.Vector3(Math.random()-.5,Math.random()-.5,Math.random()-.5).normalize(); SP.pos.copy(S.c).addScaledVector(u,surfSR(S,u)+.3); SP.up.copy(u); SP.vel.set(0,0,0); SP.vy=0; } __run(.6); } return null; };
      const near=(c,m)=>{ const d=c.o.position.clone().sub(S.c).normalize(), t=new THREE.Vector3(1,0,0).addScaledVector(d,-d.x).normalize(); SP.pos.copy(c.o.position).addScaledVector(t,m); const u=SP.pos.clone().sub(S.c).normalize(); SP.pos.copy(S.c).addScaledVector(u,surfSR(S,u)+.3); SP.up.copy(u); SP.vel.set(0,0,0); SP.vy=0; SP.hv=0; };
      o.kinds=[...new Set([...LC.act.values()].map(c=>c.k))];
      const m=find('raton'); if(m){ m.cool=0; near(m,4.5*Math.max(1,m.s)); __run(.5); o.ratonLejos=m.st; near(m,.8); __run(.3); o.ratonCerca=m.st; for(let i=0;i<120 && m.st!=='peek';i++){ near(m,.8); __run(.05); } __run(.8); o.asoma=[m.st, +m.hide.toFixed(2)];
        o.hoyos=[LC.holes.count, LC.rim.count, LC.holes.material.type, '#'+LC.holes.material.color.getHexString()]; }
      const g=find('gusano'); if(g){ g.cool=0; near(g,4*Math.max(1,g.s)); __run(.3); o.gusLejos=g.st; near(g,.6); __run(.2); o.gusCerca=[g.st, LC.mound.count]; }
      const c=find('caracol'); if(c){ near(c,3.5*Math.max(1,c.s)); __run(.4); o.carLejos=c.st; near(c,.5); __run(.4); o.carCerca=[c.st, +c.hide.toFixed(2)]; o.cuerpo=c.B.parts.soft.children.length>0; }
      o.calls=__draw(); exitSpace(true); return o; })())"""))
    ok(a.get('ratonLejos')=='walk' and a.get('ratonCerca') in ('run','in') and a.get('asoma',[0])[0]=='peek' and .35<a['asoma'][1]<.65 and a['hoyos'][0]>0 and a['hoyos'][0]==a['hoyos'][1] and a['hoyos'][2]=='MeshBasicMaterial',
       'ratoncito: a unos metros sigue caminando; muy cerca corre a su hoyo (hundido, con orilla de queso) y luego se asoma', a)
    ok(a.get('gusLejos')=='walk' and a.get('gusCerca',[0])[0]=='dig' and a['gusCerca'][1]>=1, 'gusanito: a unos metros sigue; muy cerca se mete y deja su montoncito de tierra', a)
    ok(a.get('carLejos')=='walk' and a.get('carCerca',[0])[0]=='shell' and a['cuerpo'] and a['calls']<200, 'caracol: a unos metros se le ve el cuerpo; solo si casi lo tocas se mete en su concha', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
