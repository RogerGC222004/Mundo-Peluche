# v281: la Cancha de fútbol: estadio de 150×110 m con gradas que se suben caminando, barda, túnel, marcador, botón en el mapa y el modo «solo estadio»;
# de noche, luz de estadio con 4 sombritas por peluche (y por el balón), y el túnel oscuro que tapa el cambio de lo que se dibuja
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
    bi=json.loads(await ev("JSON.stringify({ready:STAD.ready, tris:STAD.tris, ms:window.__stadMs, plano:[terrainH(STAD.x,STAD.z),terrainH(STAD.x+70,STAD.z-50),terrainH(STAD.x-70,STAD.z+50)].map(v=>+(v-STAD.h).toFixed(2)), tp:!!TELEPORTS.find(t=>t.id==='futbol' && t.name==='Cancha de fútbol')})"))
    ok(bi['ready'] and bi['tris']<8000 and max(abs(v) for v in bi['plano'])<.05 and bi['tp'], 'el estadio se arma (%d triángulos, %.0f ms), el suelo queda plano y está el botón «Cancha de fútbol» en el mapa %s'%(bi['tris'],bi['ms'],bi))
    walk=lambda x,z,dx,dz,sec: ev(f"""(()=>{{ const S=STAD; player.pos.set({x},groundAt({x},{z},99),{z}); player.vy=0; player.grounded=true; S.lx=undefined; keys.KeyW=true; __run({sec}, i=>{{ yaw=Math.atan2(-({dx}),-({dz})); }}); keys.KeyW=false; return JSON.stringify([player.pos.x-S.x, player.pos.y-S.h, player.pos.z-S.z].map(v=>+v.toFixed(2))); }})()""")
    a=json.loads(await walk('STAD.x+40','STAD.z+3',1,0,14))
    ok(abs(a[1]-9.5)<.05 and 73.5<a[0]<74.1, 'las gradas se suben caminando hasta arriba y la barda no deja pasar %s'%a)
    a=json.loads(await walk('STAD.x','STAD.z+STAD.OZ+9',0,-1,13))
    ok(a[2]<35 and abs(a[1]-.08)<.05, 'por el túnel se entra caminando hasta la cancha %s'%a)
    a=json.loads(await walk('STAD.x-STAD.OX-6','STAD.z+20',1,0,4))
    ok(-76<a[0]<-75.3, 'por fuera, la barda no deja pasar %s'%a)
    a=json.loads(await walk('STAD.x+8','STAD.z+STAD.OZ+6',0,-1,4))
    ok(a[2]>55+.3, 'por fuera, a un lado del túnel tampoco %s'%a)
    s=json.loads(await ev("""(()=>{ const S=STAD; player.pos.set(S.x+8,S.h+.08,S.z+4); __run(.5); camera.position.set(S.x+30,S.h+3,S.z+6); camera.lookAt(S.x-80,S.h+6,S.z); camera.updateMatrixWorld(); updateSky(0); renderer.info.autoReset=true;
      STAD.solo=false; renderer.render(scene,camera); const a=[renderer.info.render.calls, renderer.info.render.triangles];
      stadSoloTick(); stadSoloRender(()=>renderer.render(scene,camera)); stadSoloRender(()=>renderer.render(scene,camera)); const b=[renderer.info.render.calls, renderer.info.render.triangles], n=scene.children.length;
      camera.position.set(S.x+30,S.h+40,S.z+6); camera.updateMatrixWorld(); stadSoloTick(); const alto=STAD.solo; camera.position.set(S.x,S.h+4,S.z+S.OZ+20); camera.updateMatrixWorld(); stadSoloTick(); const fuera=STAD.solo;
      return JSON.stringify({sin:a, con:b, hijos_igual:n===scene.children.length, alto, fuera}); })()"""))
    ok(s['con'][1]<s['sin'][1]*.6 and s['con'][0]<=s['sin'][0] and s['hijos_igual'] and not s['alto'] and not s['fuera'], 'adentro se dibuja solo el estadio (menos dibujos y triángulos); desde arriba o desde fuera se ve todo %s'%s)
    c=json.loads(await ev("""(()=>{ const S=STAD, t=new THREE.Vector3(S.x+S.IX+2.5,S.h+1.5+1.42,S.z), w=new THREE.Vector3(S.x+S.IX+9,S.h+4,S.z), w0=stadSolidPt(w.x,w.y,w.z); stadClampCam(t,w); return JSON.stringify({antes:w0, x:+(w.x-S.x).toFixed(2), dentro:stadSolidPt(w.x,w.y,w.z)}); })()"""))
    ok(c['antes'] and not c['dentro'] and c['x']<55+9, 'la cámara no se mete en las gradas %s'%c)
    L=json.loads(await ev("""(()=>{ const S=STAD, L=DAY_LEN, T0=Date.now; const at=f=>{ const T=(Math.floor(1764400000/L)*L+L*f)*1000; Date.now=()=>T; for(let i=0;i<4;i++) updateSky(.5); }; weatherOfSlot=k=>'clear';
      const R=makeRemote(2,'Amiga'); R.pos.set(S.x+3,S.h+.08,S.z); R.target.copy(R.pos); R.obj.position.copy(R.pos); R.uid='tt'; mp.remotes.set('tt',R);
      player.pos.set(S.x-3,S.h+.08,S.z); __run(.3); const go=(f,cam)=>{ at(f); camera.position.set(S.x+cam[0],S.h+cam[1],S.z+cam[2]); camera.lookAt(S.x,S.h,S.z); camera.updateMatrixWorld(); let hi=0, si=0; for(let i=0;i<40;i++){ updateRemotes(.05,clock.elapsedTime); updateSky(.05); const h0=hemi.intensity; stadLightTick(.05); hi=hemi.intensity-h0; } return {mas_luz:+hi.toFixed(2), sombras:SLT.im&&SLT.im.visible?SLT.im.count:0, sol_arriba:+((sun.position.y-player.pos.y)/Math.max(1,Math.hypot(sun.position.x-player.pos.x,sun.position.z-player.pos.z))).toFixed(1)}; };
      const noche=go(.8,[0,6,12]); S.shadowExtra.push({x:S.x,y:S.h+2,z:S.z+2,r:.22}); const balon=go(.8,[0,6,12]); S.shadowExtra.length=0; const dia=go(.22,[0,6,12]); const afuera=go(.8,[0,6,S.OZ+60]);
      mp.remotes.delete('tt'); scene.remove(R.obj); Date.now=T0; return JSON.stringify({noche, balon, dia, afuera}); })()"""))
    ok(L['noche']['mas_luz']>.15 and L['noche']['sombras']>=8 and L['noche']['sombras']%4==0 and L['noche']['sol_arriba']>2 and L['balon']['sombras']==L['noche']['sombras']+4, 'de noche adentro: más luz, la luz baja casi derecho y cada peluche (y el balón) tiene 4 sombritas %s'%L)
    ok(L['dia']['sombras']==0 and abs(L['dia']['mas_luz'])<.01 and L['afuera']['sombras']==0 and abs(L['afuera']['mas_luz'])<.01, 'de día o desde afuera, la luz es la de siempre %s'%L)
    T=json.loads(await ev("""(()=>{ const S=STAD, c=camera.position, st=(x,y,z)=>{ c.set(S.x+x,S.h+y,S.z+z); camera.updateMatrixWorld(); stadSoloTick(); for(let i=0;i<3;i++) stadLightTick(.05); return [STAD.solo, +(S.curI.visible?S.curI.material.opacity:0).toFixed(2), +(S.curO.visible?S.curO.material.opacity:0).toFixed(2)]; };
      return JSON.stringify({lejos:st(0,2,S.OZ+16), tunel_mitad:st(0,1.7,S.zI+5), tunel_cerca:st(0,1.7,S.zI+1.5), zanja:st(0,1.7,S.zI-2), cancha:st(0,3,0)}); })()"""))
    ok(T['lejos'][1]>.6 and not T['lejos'][0] and T['tunel_cerca'][1]<.05 and not T['tunel_cerca'][0] and T['zanja'][0] and T['zanja'][2]>.6 and T['cancha'][2]>.6, 'túnel: desde afuera se ve oscuro, al acercarte se aclara y desde adentro la salida se ve oscura (el cambio de dibujo pasa adentro del túnel) %s'%T)
    m=await ev("(()=>{ mapWrap.hidden=false; mapFit(); const [mx,my]=toMap(STAD.x,STAD.z); mapView.cx=mx; mapView.cy=my; mapView.z=(MAP_E/MAP_W)*25; clampView(); drawMap(true); mapWrap.hidden=true; return 1; })()")
    ok(m==1, 'el mapa dibuja la cancha sin errores')
    t=await ev("(()=>{ I18N.set('en'); const t=I18N.t('Cancha de fútbol'); I18N.set('es'); return t; })()")
    ok(t=='Soccer field', 'en inglés: %s'%t)
    ok(not errs, 'sin errores %s'%errs[:3]); await b.close()
asyncio.run(m())
