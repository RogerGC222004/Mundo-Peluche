# v296: la Luna Neón (idea de Roger): una luna negra junto a la isla, con líneas de luz de colores por toda la superficie (se calculan en el suelo),
# adornos propios (torres, pirámides, cráteres con orilla de neón, antenas, cristales, pistas) y una nave nodriza que le da la vuelta.
# Y 300 edificios (8 mini ciudades y sueltos) a los que se entra y se sube por escaleras o elevador hasta el techo; 5 cofres al día en techos.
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
    # 1. la luna: junto a la Luna de queso (v302, idea de Roger; antes del otro lado), a 62 km, de 6 km de ancho; los planetas al azar nunca salen de neón
    a=json.loads(await ev("""JSON.stringify((()=>{ let rnd=0; for(let i=-3;i<=3;i++) for(let j=-3;j<=3;j++) for(let k=-3;k<=3;k++){ const P=planetAt(i,j,k); if(P && P.type==='neon') rnd++; }
      return {key:NEON.key, type:NEON.type, d:Math.round(NEON.c.length()), R:NEON.R, byKey:planetByKey('neon')===NEON, near:nearbyPlanets(NEON.c).includes(NEON), list:PT_LIST.includes('neon'), rnd, ang:+NEON.c.clone().normalize().dot(MOON.c.clone().normalize()).toFixed(2)}; })())"""))
    ok(a['key']=='neon' and a['type']=='neon' and 60000<a['d']<64000 and a['R']==3000 and a['byKey'] and a['near'] and not a['list'] and a['rnd']==0 and a['ang']>.3,
       'la Luna Neón: a 62 km de la isla (junto a la Luna de queso), 6 km de ancho; ningún planeta al azar sale de neón', a)
    # 2. desde el espacio: la esfera negra brilla con sus rayitas de colores
    a=json.loads(await ev("""JSON.stringify((()=>{ const v=new THREE.Vector3(.35,.55,.75).normalize(); enterSpace('fly',{at:NEON.c.clone().addScaledVector(v,NEON.R+9000), dir:v.clone().negate(), noFade:true}); __run(3);
      const m=NEON.mesh&&NEON.mesh.material; return {mesh:!!NEON.mesh, em:!!(m&&m.emissiveMap), ei:m?m.emissiveIntensity:0, calls:__draw()}; })())"""))
    for _ in range(60):   # v318: los planetas de alrededor se arman por partes y esperan a que su dibujo esté listo (hay que dejar respirar al navegador)
      if await ev("__run(.4); !!(HOME.mesh && HOME.mesh.visible)"): break
      await pg.wait_for_timeout(120)
    ok(a['mesh'] and a['em'] and a['ei']>=1 and a['calls']<120, 'desde el espacio: la luna negra brilla con sus rayitas', a)
    # 3. caminar en ella: suelo con las líneas de luz, sin lagos, sus adornos, la isla en el cielo y la nave nodriza dando vueltas
    a=json.loads(await ev("""JSON.stringify((()=>{ enterSpace('walk',{P:NEON, d:new THREE.Vector3(.3,.8,.5).normalize(), noFade:true}); __run(6); const S=SURF.S;
      const gm=groundMat(S), q=new THREE.Vector3(); let wet=0; for(let i=0;i<60;i++){ q.set(Math.random()-.5,Math.random()-.5,Math.random()-.5).normalize(); if(liquidR(S,q)>-1e8) wet++; }
      let glow=0, props=0; for(const n of QT.live) props+=(n.ads||[]).length;   /* v316: los adornos nuevos (AD) */
      spaceScene.traverse(o=>{ if(o.isMesh && o.material && o.material.userData){ if(o.material.userData.batchShared) props++; if(o.material.userData.glowV) glow++; } });
      const p0=NSHIP.g&&NSHIP.g.position.clone(); const dn=Date.now; Date.now=()=>dn.call(Date)+20000; __run(.2); Date.now=dn; const p1=NSHIP.g&&NSHIP.g.position.clone(); const calls=__draw();
      return {neon:S.key==='neon', key:gm.customProgramCacheKey(), wet, glow, props, ship:!!NSHIP.g, moved:p0&&p1?Math.round(p0.distanceTo(p1)):0, alt:NSHIP.g?Math.round(NSHIP.g.position.distanceTo(S.c)-S.R):0,
        home:!!(HOME.mesh&&HOME.mesh.visible), fog:Math.round(spaceScene.fog.far), pix:NEON_U.pix.value>0, t:LQ_T.value>0, calls}; })())"""))
    ok(a['neon'] and a['key']=='gNeon' and a['wet']==0 and a['glow']>=1 and a['props']>=4 and a['ship'] and a['moved']>100 and a['alt']>=380 and a['home'] and a['fog']>=150000 and a['pix'] and a['t'] and a['calls']<220,
       'caminar en la Luna Neón: suelo con líneas de luz, sin lagos, sus adornos que brillan, la isla en el cielo y la nave nodriza dando vueltas', a)
    # 3b. los edificios: 300 (8 mini ciudades y sueltos), entrar por la puerta, subir la escalera, el elevador hasta el techo, las paredes no se atraviesan
    a=json.loads(await ev("""JSON.stringify((()=>{ const S=SURF.S, o={n:NB.L.length, cities:NB.C.length, inCity:NB.L.filter(b=>b.city>=0).length, floors:[Math.min(...NB.L.map(b=>b.N)),Math.max(...NB.L.map(b=>b.N))]};
      enterSpace('walk',{P:NEON, d:NB.C[0].d.clone(), noFade:true}); __run(8); o.near=NB.near.size; o.calls=__draw();
      let b=null, bd=1e9; for(const q of NB.L){ if(!nbPlan(q).sh) continue; const d=nbDist(q,SP.pos); if(d<bd){ bd=d; b=q; } }
      const place=(x,y,z,fx,fz)=>{ SP.pos.copy(b.O).addScaledVector(b.e1,x).addScaledVector(b.e2,z).addScaledVector(b.n,y); SP.hv=0; SP.vy=0; SP.camFwd.copy(b.e1).multiplyScalar(fx).addScaledVector(b.e2,fz).normalize(); SP.face.copy(SP.camFwd); };
      const L=()=>nbLocal(b,SP.pos,new THREE.Vector3());
      place(0,0,-b.D/2-5,0,1); __run(4); keys.KeyW=true; __run(2.5); keys.KeyW=false; __run(.5); o.door=NB.inB===b && Math.abs(L().y)<.2;
      const s=nbPlan(b).st[0]; place(s.x0-1,0,(s.z0+s.z1)/2,1,0); __run(.5); keys.KeyW=true; __run(2.2); keys.KeyW=false; __run(.3); o.stair=+L().y.toFixed(2);
      const h=nbPlan(b).sh; place(h.x0-1.5,0,(h.z0+h.z1)/2,1,0); __run(.5); keys.KeyW=true; __run(.6); keys.KeyW=false; let mx=0; for(let i=0;i<40;i++){ __run(.5); mx=Math.max(mx,L().y); } o.elev=[+mx.toFixed(1), b.N*NB_FH];
      o.hud=nbHud().includes('Techo');   // (v315: de donde se arma el letrero; el de la pantalla se refresca cada tanto y a veces la prueba lo leía antes)
      place(b.W/2-2,0,0,1,0); keys.KeyW=true; __run(2); keys.KeyW=false; o.wall=+(b.W/2-L().x).toFixed(2);
      return o; })())"""))
    ok(a['n']==300 and a['cities']==8 and a['inCity']>=100 and a['floors'][0]>=3 and a['floors'][1]<=12 and a['near']>=1 and a['door'] and abs(a['stair']-4)<.3 and a['elev'][0]==a['elev'][1] and a['hud'] and a['wall']>=.5 and a['calls']<200,
       'edificios: 300 (8 mini ciudades); entras por la puerta, subes la escalera, el elevador te lleva al techo y las paredes no se atraviesan', a)
    # 3c. el cofre del día en un techo: se abre una vez y cuenta para los 5 de hoy
    a=json.loads(await ev("""JSON.stringify((()=>{ const i=nbChestToday()[0], b=NB.L[i]; enterSpace('walk',{P:NEON, d:b.n.clone(), noFade:true}); __run(6);
      SP.pos.copy(b.O).addScaledVector(b.n,b.N*NB_FH).addScaledVector(b.e2,-1.2+1.5); SP.hv=0; __run(1); const act=nbChestNear(), c0=coins; if(act && !act.disabled) act.run(); __run(.3);
      return {five:nbChestToday().length, label:act&&act.label, got:coins-c0, n:nbSave().o.length, again:(nbChestNear()||{}).label, beams:NB.beams.children.length}; })())"""))
    ok(a['five']==5 and a['label']=='Abrir cofre' and a['got']>=20 and a['n']==1 and a['again']=='Cofre vacío (vuelve mañana)' and a['beams']==4,
       'el cofre del día en un techo: se abre una vez (monedas), cuenta para los 5 de hoy y su rayo dorado se apaga', a)
    # 4. salir: la nave nodriza se quita; la luna sale en la ventana de la estación y en el mapa del espacio con su dibujito
    a=json.loads(await ev("""JSON.stringify((()=>{ exitSpace(true); __run(.3); const ship=!!NSHIP.g; const G=stnSkyBuild(); let pl=0; G.traverse(o=>{ if(o.isMesh) pl++; });
      const cv=document.createElement('canvas'); cv.width=cv.height=64; drawPlanetThumb(cv,NEON,false); const D=cv.getContext('2d').getImageData(0,0,64,64).data; let col=0; for(let i=0;i<D.length;i+=4) if(Math.max(D[i],D[i+1],D[i+2])-Math.min(D[i],D[i+1],D[i+2])>120) col++;
      return {ship, pl, visited:!!visitedPl['neon'], inList:spmList().some(e=>e.P===NEON), col}; })())"""))
    ok(not a['ship'] and a['pl']>=3 and a['visited'] and a['inList'] and a['col']>10, 'al salir se quita la nave nodriza; la luna sale en la ventana de la estación y en el mapa del espacio con su dibujito de colores', a)
    # 4b. (v298) el aro de luz del techo es más chico y no tapa la escalera ni el elevador en ninguno de los 300 edificios
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:NEON, d:new THREE.Vector3(0,1,0)}); __run(1); const src=[...document.scripts].map(x=>x.text).join('\\n'), m=src.match(/rg=rr\\*([\\d.]+);/); o.k=m?+m[1]:null; let bad=0;
      const hit=(cx,cz,r,R)=>{ if(!R) return false; const x=Math.max(R.x0,Math.min(cx,R.x1)), z=Math.max(R.z0,Math.min(cz,R.z1)); return Math.hypot(cx-x,cz-z)<r; };
      for(const B of NB.L){ const pl=nbPlan(B), [hx,hz]=nbFoot(B,B.N-1), r=Math.min(hx,hz)*.55*(o.k||1)*1.32, cx=hx*.25, cz=-hz*.2; if(hit(cx,cz,r,pl.st[B.N-1])||hit(cx,cz,r,pl.sh)) bad++; }
      o.n=NB.L.length; o.bad=bad; exitSpace(true); __run(.3); return o; })())"""))
    ok(a['k'] is not None and a['k']<=.5 and a['n']==300 and a['bad']==0, 'el aro del techo es más chico y no tapa la escalera ni el elevador en ningún edificio', a)
    # 4c. (v299) la barra de arriba nunca se sale de la pantalla (si no cabe, lo demás va cambiando); sin «neón» repetido; con el inventario abierto no sale el botón de lo que traes en la mano
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:NEON, d:NB.C&&NB.C[0]?NB.C[0].d.clone():new THREE.Vector3(0,1,0)}); __run(1.5); const el=ui('spHud'); const seen=new Set(); let over=0;
      for(let i=0;i<8;i++){ __run(.5); SPH.lk=''; renderSpaceHud(true); const t0=performance.now(); while(performance.now()-t0<20){} renderSpaceHud(); if(el.scrollWidth>el.clientWidth+2) over++; seen.add(ui('spTxt').textContent); }
      o.over=over; o.txt=[...seen].slice(0,3); o.dup=/Luna Neón · neón/.test([...seen].join('|'));
      setActionsUI({label:'⚡ Turbo', run:()=>{}},null,null); openInv(); o.inv=[document.body.classList.contains('inv-open'), getComputedStyle(ui('actions')).display]; o.mira=[crossCovered()]; closeInv(); o.inv.push(getComputedStyle(ui('actions')).display); o.mira.push(crossCovered()); setActionsUI(null,null,null);
      exitSpace(true); __run(.3); return o; })())"""))
    ok(a['over']==0 and not a['dup'] and a['inv'][:2]==[True,'none'] and a['inv'][2]!='none' and a['mira']==[True,False], 'la barra de arriba no se sale de la pantalla (sin «neón» repetido); con el inventario abierto se esconden el botón de lo que traes y la mira de 1ª persona', a)
    # 5. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Luna Neón'), txl('chispitas de neón'), txl('neón')]; I18N.set('es'); return r; })())"""))
    ok(a==['Neon Moon','neon sparkles','neon'], 'en inglés', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
