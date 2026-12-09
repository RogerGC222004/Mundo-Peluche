# v296: la Luna Neón (idea de Roger): una luna negra junto a la isla, con líneas de luz de colores por toda la superficie (se calculan en el suelo),
# adornos propios (torres, pirámides, cráteres con orilla de neón, antenas, cristales, pistas) y una nave nodriza que le da la vuelta.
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
    # 1. la luna: del otro lado de la isla que la Luna de queso, a 62 km, de 6 km de ancho; los planetas al azar nunca salen de neón
    a=json.loads(await ev("""JSON.stringify((()=>{ let rnd=0; for(let i=-3;i<=3;i++) for(let j=-3;j<=3;j++) for(let k=-3;k<=3;k++){ const P=planetAt(i,j,k); if(P && P.type==='neon') rnd++; }
      return {key:NEON.key, type:NEON.type, d:Math.round(NEON.c.length()), R:NEON.R, byKey:planetByKey('neon')===NEON, near:nearbyPlanets(NEON.c).includes(NEON), list:PT_LIST.includes('neon'), rnd, ang:+NEON.c.clone().normalize().dot(MOON.c.clone().normalize()).toFixed(2)}; })())"""))
    ok(a['key']=='neon' and a['type']=='neon' and 60000<a['d']<64000 and a['R']==3000 and a['byKey'] and a['near'] and not a['list'] and a['rnd']==0 and a['ang']<0,
       'la Luna Neón: a 62 km de la isla (del otro lado que la Luna de queso), 6 km de ancho; ningún planeta al azar sale de neón', a)
    # 2. desde el espacio: la esfera negra brilla con sus rayitas de colores
    a=json.loads(await ev("""JSON.stringify((()=>{ const v=new THREE.Vector3(.35,.55,.75).normalize(); enterSpace('fly',{at:NEON.c.clone().addScaledVector(v,NEON.R+9000), dir:v.clone().negate(), noFade:true}); __run(3);
      const m=NEON.mesh&&NEON.mesh.material; return {mesh:!!NEON.mesh, em:!!(m&&m.emissiveMap), ei:m?m.emissiveIntensity:0, calls:__draw()}; })())"""))
    ok(a['mesh'] and a['em'] and a['ei']>=1 and a['calls']<120, 'desde el espacio: la luna negra brilla con sus rayitas', a)
    # 3. caminar en ella: suelo con las líneas de luz, sin lagos, sus adornos, la isla en el cielo y la nave nodriza dando vueltas
    a=json.loads(await ev("""JSON.stringify((()=>{ enterSpace('walk',{P:NEON, d:new THREE.Vector3(.3,.8,.5).normalize(), noFade:true}); __run(6); const S=SURF.S;
      const gm=groundMat(S), q=new THREE.Vector3(); let wet=0; for(let i=0;i<60;i++){ q.set(Math.random()-.5,Math.random()-.5,Math.random()-.5).normalize(); if(liquidR(S,q)>-1e8) wet++; }
      let glow=0, props=0; spaceScene.traverse(o=>{ if(o.isMesh && o.material && o.material.userData){ if(o.material.userData.batchShared) props++; if(o.material.userData.glowV) glow++; } });
      const p0=NSHIP.g&&NSHIP.g.position.clone(); const dn=Date.now; Date.now=()=>dn.call(Date)+20000; __run(.2); Date.now=dn; const p1=NSHIP.g&&NSHIP.g.position.clone(); const calls=__draw();
      return {neon:S.key==='neon', key:gm.customProgramCacheKey(), wet, glow, props, ship:!!NSHIP.g, moved:p0&&p1?Math.round(p0.distanceTo(p1)):0, alt:NSHIP.g?Math.round(NSHIP.g.position.distanceTo(S.c)-S.R):0,
        home:!!(HOME.mesh&&HOME.mesh.visible), fog:Math.round(spaceScene.fog.far), pix:NEON_U.pix.value>0, t:LQ_T.value>0, calls}; })())"""))
    ok(a['neon'] and a['key']=='gNeon' and a['wet']==0 and a['glow']>=1 and a['props']>=4 and a['ship'] and a['moved']>100 and a['alt']>=380 and a['home'] and a['fog']>=150000 and a['pix'] and a['t'] and a['calls']<220,
       'caminar en la Luna Neón: suelo con líneas de luz, sin lagos, sus adornos que brillan, la isla en el cielo y la nave nodriza dando vueltas', a)
    # 4. salir: la nave nodriza se quita; la luna sale en la ventana de la estación y en el mapa del espacio con su dibujito
    a=json.loads(await ev("""JSON.stringify((()=>{ exitSpace(true); __run(.3); const ship=!!NSHIP.g; const G=stnSkyBuild(); let pl=0; G.traverse(o=>{ if(o.isMesh) pl++; });
      const cv=document.createElement('canvas'); cv.width=cv.height=64; drawPlanetThumb(cv,NEON,false); const D=cv.getContext('2d').getImageData(0,0,64,64).data; let col=0; for(let i=0;i<D.length;i+=4) if(Math.max(D[i],D[i+1],D[i+2])-Math.min(D[i],D[i+1],D[i+2])>120) col++;
      return {ship, pl, visited:!!visitedPl['neon'], inList:spmList().some(e=>e.P===NEON), col}; })())"""))
    ok(not a['ship'] and a['pl']>=3 and a['visited'] and a['inList'] and a['col']>10, 'al salir se quita la nave nodriza; la luna sale en la ventana de la estación y en el mapa del espacio con su dibujito de colores', a)
    # 5. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Luna Neón'), txl('chispitas de neón'), txl('neón')]; I18N.set('es'); return r; })())"""))
    ok(a==['Neon Moon','neon sparkles','neon'], 'en inglés', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
