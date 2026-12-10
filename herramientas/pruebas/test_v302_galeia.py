# v302 (ideas de Roger): ronda B: el mapa del Sistema Galeia (vista completa, resaltados, 3D con transición, teletransporte, menú desplegable, ficha de Galeia). Ronda A: Galeia (la estrella azul del centro del Sistema Galeia), la Luna Neón junto a la de queso y en el cielo de noche, el sol azulado, la luz del espacio desde Galeia, el letrerito al apuntar, el salto hiperespacial, el calor de Galeia y la cámara que sigue a la nave de cerca.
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
    # 1. dónde quedan: la Luna Neón junto a la de queso (a 62 km, 6 km de ancho); Galeia de 30 000 km a 860 000 km; ningún planeta encimado con Galeia
    a=json.loads(await ev("""JSON.stringify((()=>{ const g=GALEIA, ci=Math.floor(g.c.x/SPACE_CELL), cj=Math.floor(g.c.y/SPACE_CELL), ck=Math.floor(g.c.z/SPACE_CELL); let near=0;
      for(let i=-3;i<=3;i++) for(let j=-3;j<=3;j++) for(let k=-3;k<=3;k++){ const P=planetAt(ci+i,cj+j,ck+k); if(P && P.c.distanceTo(g.c)<g.R*4) near++; }
      return {nd:Math.round(NEON.c.length()), nr:NEON.R, ang:+NEON.c.clone().normalize().dot(MOON.c.clone().normalize()).toFixed(2), sep:Math.round(NEON.c.distanceTo(MOON.c)), gd:Math.round(g.c.length()/1000), gw:g.R*2/1000, near}; })())"""))
    ok(60000<a['nd']<64000 and a['nr']==3000 and a['ang']>.3 and a['sep']>20000 and a['gd']==860000 and a['gw']==30000 and a['near']==0,
       'la Luna Neón junto a la de queso (sin tocarse); Galeia de 30 000 km a 860 000 km; ningún planeta encimado con ella', a)
    # 2. en la isla, de noche: la Luna Neón sale en el cielo junto a la de queso; el sol es blanco azulado
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=DAY_LEN*1000, n=Date.now(); const base=Math.floor(n/L)*L; Date.now=()=>base+.75*L; __run(.2); updateSky(.05);
      const m=moonSprite.position.clone().normalize(), q=neonSkySprite.position.clone().normalize(); const night=[moonSprite.visible, neonSkySprite.visible, +m.angleTo(q).toFixed(2), +(neonSkySprite.scale.x/moonSprite.scale.x).toFixed(2)];
      Date.now=()=>base+.25*L; __run(.2); updateSky(.05); const day=[sunSprite.visible, neonSkySprite.visible];
      const c=document.createElement('canvas'); c.width=c.height=64; const g=c.getContext('2d'); g.drawImage(sunSprite.material.map.image,0,0,64,64); const px=g.getImageData(32,32,1,1).data, rim=g.getImageData(32,15,1,1).data;
      Date.now=()=>base+.75*L+n%1000; return {night, day, centro:[...px].slice(0,3), orilla:[...rim].slice(0,3), noon:'#'+C.sunNoon.getHexString()}; })())"""))
    ok(a['night'][0] and a['night'][1] and .15<a['night'][2]<.5 and a['night'][3]>1.2 and a['day']==[True,False] and a['orilla'][2]>a['orilla'][0] and a['centro'][2]>=a['centro'][0],
       'de noche la Luna Neón sale junto a la de queso (un poco más grande); de día no; el sol es blanco azulado', a)
    # 3. en el espacio: la luz y el sol vienen de Galeia; apuntas a Galeia y sale su letrerito con el botón 🌀 Salto
    a=json.loads(await ev("""JSON.stringify((()=>{ const v=new THREE.Vector3(.2,.9,.3).normalize(); enterSpace('fly',{at:HOME.c.clone().addScaledVector(v,HOME.R+40000), dir:v, noFade:true}); __run(2);
      const gdir=GALEIA.c.clone().sub(SP.pos).normalize(); const luz=+spSun.position.clone().normalize().dot(gdir).toFixed(4), sol=+spSunSprite.position.clone().sub(camera.position).normalize().dot(gdir).toFixed(4);
      const t=__aim(GALEIA); const e=document.getElementById('spAim'); const acts=spaceActions().map(x=>x&&x.label);
      return {luz, sol, tgt:t&&t.key, vis:!!e && !e.hidden, txt:e?e.innerText:'', acts}; })())"""))
    ok(a['luz']>.999 and a['sol']>.999 and a['tgt']=='galeia' and a['vis'] and 'Galeia' in a['txt'] and 'Estrella azul' in a['txt'] and 'salto de' in a['txt'] and '🌀 Salto' in a['acts'],
       'en el espacio la luz y el sol vienen de Galeia; al apuntarla sale su letrerito y el botón 🌀 Salto', a)
    # 4. salto a un planeta: gira, entra al túnel (solo se arma el destino) y llega frente a él en 4 a 30 s
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=spVisible.filter(Q=>!Q.home && !Q.ast && Q!==MOON && Q!==NEON && Q.c.distanceTo(SP.pos)-Q.R>150000).sort((x,y)=>x.c.distanceTo(SP.pos)-y.c.distanceTo(SP.pos))[0];
      __aim(P); const before=planets.size, acts=spaceActions().map(x=>x&&x.label); spJumpGo(P); const dur=SP.jump.dur; let maxVis=0, t=0, fov=0;
      while(SP.jump && t<40){ __run(.25); t+=.25; if(SP.jump && SP.jump.t>.6){ maxVis=Math.max(maxVis,spVisible.length); fov=Math.max(fov,camera.fov); } }
      __run(1); const d=SP.pos.distanceTo(P.c)-P.R; return {name:P.name, acts, dur:+dur.toFixed(1), t, maxVis, made:planets.size-before, d:Math.round(d), off:Math.round(spJumpOff(P)-P.R), fov:Math.round(fov), fov0:camera.fov, ar:SP.arrived===P.key, calls:__draw()}; })())"""))
    ok('🌀 Salto' in a['acts'] and 4<=a['dur']<=30 and a['t']<=a['dur']+2 and a['maxVis']<=1 and a['made']<200 and abs(a['d']-a['off'])<a['off']*.2+3000 and a['fov']>a['fov0'] and a['ar'] and a['calls']<150,
       'salto a un planeta: túnel de luz sin armar planetas en el camino, llega frente a él y dice «Llegando a»', a)
    # 5. salto a Galeia: 30 s; llegas lejos de su calor; si vuelas hacia ella: «¡Demasiado calor!» y no pasas
    a=json.loads(await ev("""JSON.stringify((()=>{ const v=new THREE.Vector3(.2,.9,.3).normalize(); SP.pos.copy(HOME.c).addScaledVector(v,HOME.R+40000); __run(1); __aim(GALEIA); spJumpGo(GALEIA); const dur=SP.jump.dur; let t=0;
      while(SP.jump && t<40){ __run(.5); t+=.5; } const k=+(SP.pos.distanceTo(GALEIA.c)/GALEIA.R).toFixed(2); const sc=+spSunSprite.scale.x.toFixed(0);
      SP.pos.copy(GALEIA.c).addScaledVector(SP.pos.clone().sub(GALEIA.c).normalize(),GALEIA.R*3.003); __aim(GALEIA); touchHold.up=true; __run(6); touchHold.up=false; const k2=+(SP.pos.distanceTo(GALEIA.c)/GALEIA.R).toFixed(3);
      return {dur:+dur.toFixed(1), k, k2, toast:ui('toast').textContent, big:sc>camera.far*.6*1.5, calls:__draw()}; })())"""))
    ok(a['dur']>=29 and 3.9<a['k']<4.1 and a['k2']>=2.999 and 'Demasiado calor' in a['toast'] and a['big'] and a['calls']<150,
       'salto a Galeia en 30 s; se ve enorme; si te acercas mucho: «¡Demasiado calor!» y la nave no pasa', a)
    # 6. a toda velocidad la cámara sigue a la nave de cerca
    a=json.loads(await ev("""JSON.stringify((()=>{ const v=new THREE.Vector3(.5,.5,.7).normalize(); SP.pos.copy(HOME.c).addScaledVector(v,HOME.R+300000); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),v); SP.speed=25000; touchHold.up=true;
      let mx=0; for(let i=0;i<40;i++){ __run(.05); spaceCamera(.05); mx=Math.max(mx,camera.position.distanceTo(myRocket.g.position)); } touchHold.up=false; return {mx:Math.round(mx), v:Math.round(SP.speed)}; })())"""))
    ok(a['v']>5000 and a['mx']<120, 'a toda velocidad la cámara sigue a la nave de cerca', a)
    await ev("exitSpace(true); 1")
    # 7. (ronda B) el mapa del espacio abre con el Sistema Galeia completo; la lista es un menú desplegable con Galeia; lo descubierto sale resaltado con su nombre
    a=json.loads(await ev("""JSON.stringify((()=>{ let P=null; for(let i=1;i<6 && !P;i++){ const Q=planetAt(i,0,0); if(Q) P=Q; } window.__P=P; visitedPl[P.key]=[0,1,0];
      openMapBtn(); spmSet(true); drawMap(true); const bar=ui('spmBar'), L=bar.querySelector('.spm-wrap'), t=bar.querySelector('.spm-tog'); const t0=t.textContent; const closed=!!L && L.hidden; t.click(); const open=!L.hidden;
      const chips=[...L.querySelectorAll('.spm-chip span')].map(x=>x.textContent); const t1=t.textContent; for(let i=0;i<40;i++){ const Q=planetAt(-2-i,0,2); if(Q) visitedPl[Q.key]=[0,1,0]; } SPM.barK=''; spmBar(); const row=bar.querySelector('.spm-row'); const ind=[!bar.querySelector('.spm-ind').hidden, !bar.querySelector('.spm-fade.r').hidden, bar.querySelector('.spm-fade.l').hidden]; ind.push(row.scrollWidth, row.clientWidth); row.scrollLeft=row.scrollWidth; spmScrollInd(); ind.push(bar.querySelector('.spm-fade.r').hidden, !bar.querySelector('.spm-fade.l').hidden); t.click();
      return {t0, t1, ind, s:SPM.s, gal:!!SPM.gal, title:ui('mapTitle').textContent, closed, open, chips, labs:(SPM.lab||[]).map(l=>l.P.name||l.P.key), hasP:spmList().some(e=>e.P===P), name:P.name}; })())"""))
    ok(a['s']<2e-6 and a['gal'] and a['title']=='Sistema Galeia' and a['closed'] and a['open'] and a['t0']=='🌌 ▶' and a['t1']=='🌌 ◀' and a['ind'][:3]+a['ind'][5:]==[True,True,True,True,True] and a['chips'][0]=='Galeia' and a['name'] in a['chips'] and 'Galeia' in a['labs'] and a['hasP'],
       'mapa del espacio: abre con todo el Sistema Galeia (Galeia con su nombre); la barrita de lugares empieza plegada en «🌌 ▶» y se abre (Galeia primero); con muchos planetas, rayita y flechita para deslizar', a)
    # 8. tocar un planeta descubierto: el mapa se acerca solo, luego lo ves en 3D con «✨ Teletransportarse», que te lleva ahí
    await ev("spmFocus(__P); drawMap(true); 1"); await pg.wait_for_timeout(1400); await ev("drawMap(true); 1"); await pg.wait_for_timeout(200)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={globe:VIEW.moonMap, p:glbP()===__P, btn:!ui('glbGo').hidden, txt:ui('glbGo').textContent}; ui('glbGo').click(); __run(1); o.on=SP.on && !!SP.planet && (SP.planet===__P || SP.planet.parent===__P); o.map=VIEW.map; return o; })())"""))
    ok(a['globe'] and a['p'] and a['btn'] and 'Teletransportarse' in a['txt'] and a['on'] and not a['map'], 'tocar un planeta descubierto: se acerca solo, lo ves en 3D y «✨ Teletransportarse» te lleva', a)
    # 9. Galeia en el mapa: se ve en 3D (bola con su brillo) y «✨ Ir cerca de Galeia» te deja a 4 radios; su ficha va primero en el libro
    await ev("exitSpace(true); __run(.5); openMapBtn(); spmSet(true); drawMap(true); spmFocus(GALEIA); drawMap(true); 1"); await pg.wait_for_timeout(1400); await ev("drawMap(true); 1"); await pg.wait_for_timeout(200)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={globe:VIEW.moonMap, star:!!glbP().star, txt:ui('glbGo').hidden?'':ui('glbGo').textContent, calls:0};
      renderer.info.reset(); glbRender(.05); o.calls=renderer.info.render.calls; o.mesh=GLB.mesh===GLB.galM; ui('glbGo').click(); __run(1); o.k=+(SP.pos.distanceTo(GALEIA.c)/GALEIA.R).toFixed(2); o.fly=SP.mode;
      exitSpace(true); __run(.5); VIEW.book=true; applyHeld(); BOOK.view='list'; renderBook(); o.tapa=!touchEl.hidden; const first=ui('bookList').firstChild; o.card=first?first.querySelector('b').textContent:''; first.click(); o.det=ui('bookDetail').innerText; o.titulo=ui('bookTitle').textContent; closeBook(false); applyHeld(); o.vuelven=!touchEl.hidden; return o; })())"""))
    ok(a['globe'] and a['star'] and a['mesh'] and 'Ir cerca de Galeia' in a['txt'] and a['calls']<12 and 3.9<a['k']<4.1 and a['fly']=='fly' and a['card']=='Galeia' and 'Estrella azul tipo O' in a['det'] and a['titulo']=='Galeia' and a['tapa']==False and a['vuelven'],
       'Galeia en el mapa en 3D; «✨ Ir cerca de Galeia» te deja cerca (no encima); su ficha va primero en el libro (y con el libro abierto los botones del juego no tapan el texto)', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
