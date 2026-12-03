# v283: el Campo de béisbol (estadio en forma de abanico en el bosque): gradas que se suben caminando, barda del jardín, túnel detrás de home,
# dugouts, bullpens, marcador, botón en el mapa, modo «solo estadio» y, de noche, luz de estadio con una sombrita por torre (6).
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
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); updateSky(.05); } };
      const s2=Math.SQRT1_2; window.__Lp=(sd,t,off)=>[BBS.x+sd*s2*(t+off), BBS.z+s2*(off-t)]; window.__Ap=(ph,s)=>{ const r=bbRf(ph)+s; return [BBS.x+r*Math.sin(ph), BBS.z-r*Math.cos(ph)]; }; return 1; })()""")
    # 1) se arma, el suelo queda plano y está en el mapa
    bi=json.loads(await ev("JSON.stringify({ready:BBS.ready, tris:BBS.tris, ms:window.__bbMs, plano:[[0,-40],[60,-60],[-60,-60],[0,20],[0,-110]].map(([a,b])=>+(terrainH(BBS.x+a,BBS.z+b)-BBS.h).toFixed(2)), tp:!!TELEPORTS.find(t=>t.id==='beisbol' && t.name==='Campo de béisbol')})"))
    ok(bi['ready'] and bi['tris']<9000 and max(abs(v) for v in bi['plano'])<.05 and bi['tp'], 'el campo se arma (%d triángulos, %.0f ms), el suelo queda plano y está el botón «Campo de béisbol» en el mapa'%(bi['tris'],bi['ms']), bi)
    # 2) alturas: el campo, el montículo, las gradas, la terraza del jardín y el piso del túnel
    g=json.loads(await ev("""(()=>{ const S=BBS, G=(p,y)=>+((groundAt(p[0],p[1],y===undefined?99:y))-S.h).toFixed(2), F=S.F;
      return JSON.stringify({campo:G([S.x,S.z-40]), monticulo:G([S.x,S.z-S.MOUND]), grada:G(__Lp(1,30,F+5.5)), terraza:G(__Ap(0,2)), grada_jardin:G(__Ap(0,8.5)), arriba:G(__Lp(-1,30,F+S.WALL+.3)), tunel:G([S.x,S.z+F+10],S.h+.1)}); })()"""))
    ok(abs(g['campo']-.08)<.02 and abs(g['monticulo']-.33)<.03 and abs(g['grada']-4.5)<.02 and abs(g['terraza']-2.4)<.02 and abs(g['grada_jardin']-6.75)<.02 and abs(g['arriba']-14.1)<.02 and abs(g['tunel']-.05)<.02,
       'alturas: campo, montículo (25 cm), gradas de 75 cm (v283b: más altas), terraza del jardín a 2.4 m, barda de atrás (14.1 m) y el piso del túnel', g)
    walk=lambda x,z,dx,dz,sec,y='99': ev(f"""(()=>{{ const S=BBS; player.pos.set({x},groundAt({x},{z},{y}),{z}); player.vy=0; player.grounded=true; S.lx=undefined; keys.KeyW=true; __run({sec}, i=>{{ yaw=Math.atan2(-({dx}),-({dz})); }}); keys.KeyW=false;
      const lx=player.pos.x-S.x, lz=player.pos.z-S.z; return JSON.stringify([+lx.toFixed(2), +(player.pos.y-S.h).toFixed(2), +lz.toFixed(2), +bbSP(lx,lz).s.toFixed(2)]); }})()""")
    # 3) se entra caminando por el túnel (detrás de home) hasta el campo
    a=json.loads(await walk('BBS.x','BBS.z+BBS.F+BBS.WALL+BBS.OUT+9',0,-1,9))
    ok(a[3]<-1 and abs(a[1]-.08)<.05, 'por el túnel se entra caminando hasta el campo', a)
    # 4) la barda del jardín no deja salir del campo
    a=json.loads(await walk('BBS.x','BBS.z-85',0,-1,5))
    ok(-.6<a[3]<0 and abs(a[1]-.08)<.05, 'la barda del jardín (2.4 m) no deja pasar', a)
    # 5) v283b: el barandal no deja subir a las gradas (solo se sale por el túnel)
    a=json.loads(await walk('__Lp(1,40,BBS.F-4)[0]','__Lp(1,40,BBS.F-4)[1]',.7071,.7071,14))
    ok(abs(a[1]-.08)<.05 and -.6<a[3]<0, 'el barandal no deja subir a las gradas (solo se sale por el túnel)', a)
    # 5b) v283b: y por el túnel se sale caminando hasta la plaza
    a=json.loads(await walk('BBS.x','BBS.z-3',0,1,9))
    ok(a[3]>.5 and abs(a[1])<.4, 'por el túnel se sale caminando hasta afuera', a)
    # 6) por fuera, la barda de atrás no deja entrar
    a=json.loads(await walk('__Lp(-1,40,BBS.F+BBS.WALL+5)[0]','__Lp(-1,40,BBS.F+BBS.WALL+5)[1]',.7071,-.7071,4))
    ok(a[3]>15, 'por fuera, la barda de atrás no deja pasar', a)
    # 7) el dugout: se entra por delante, la pared de atrás no deja pasar y la banca se puede pisar
    a=json.loads(await walk('__Lp(1,15,BBS.F-6)[0]','__Lp(1,15,BBS.F-6)[1]',.7071,.7071,4))
    off=(a[0]*.7071+a[2]*.7071)
    ok(a[3]<-.2 and off<14-.3 and a[1]<.6, 'en el dugout: entras por delante y la pared de atrás no deja pasar (ni la banca te atora)', [a, round(off,2)])
    a=json.loads(await walk('__Lp(1,15,BBS.F-2)[0]','__Lp(1,15,BBS.F-2)[1]',.7071,-.7071,5,'BBS.h+.5'))   # (desde el piso: con y=99 te pondría en el techo)
    ok(a[3]<0 and 19.5<(a[0]*.7071-a[2]*.7071)<21, 'la pared del lado del dugout tampoco deja pasar', [a, round(a[0]*.7071-a[2]*.7071,2)])
    # 8) la cámara no se mete en las gradas
    c=json.loads(await ev("""(()=>{ const S=BBS, p=__Lp(1,40,S.F-1.5), q=__Lp(1,40,S.F+8), t=new THREE.Vector3(p[0],S.h+1.5+1.42,p[1]), w=new THREE.Vector3(q[0],S.h+3,q[1]), w0=bbSolidPt(w.x,w.y,w.z); bbClampCam(t,w); return JSON.stringify({antes:w0, dentro:bbSolidPt(w.x,w.y,w.z), s:+bbSP(w.x-S.x,w.z-S.z).s.toFixed(2)}); })()"""))
    ok(c['antes'] and not c['dentro'] and c['s']<7, 'la cámara no se mete en las gradas (se acerca hasta quedar arriba de los escalones)', c)
    # 9) modo «solo estadio»
    s=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x+3,S.h+.08,S.z-10); __run(1); camera.position.set(S.x+2,S.h+3.5,S.z+4); camera.lookAt(S.x,S.h+1,S.z-30); camera.updateMatrixWorld(); updateSky(0); renderer.info.autoReset=true;
      STAD.solo=false; S.solo=false; renderer.render(scene,camera); const a=[renderer.info.render.calls, renderer.info.render.triangles];
      stadSoloTick(); stadSoloRender(()=>renderer.render(scene,camera)); stadSoloRender(()=>renderer.render(scene,camera)); const b=[renderer.info.render.calls, renderer.info.render.triangles], n=scene.children.length, adentro=S.solo, fut=STAD.solo;
      camera.position.set(S.x,S.h+40,S.z-40); camera.updateMatrixWorld(); stadSoloTick(); const alto=S.solo; camera.position.set(S.x,S.h+4,S.z+S.F+S.WALL+20); camera.updateMatrixWorld(); stadSoloTick(); const fuera=S.solo;
      camera.position.set(S.x+2,S.h+3.5,S.z+4); camera.updateMatrixWorld(); stadSoloTick(); const big=stadSoloKeep().filter(o=>!o.userData.solo && o.geometry && (o.geometry.boundingSphere||(o.geometry.computeBoundingSphere(),o.geometry.boundingSphere)).radius*o.matrixWorld.getMaxScaleOnAxis()>100 && o!==skyDome).length;
      const W=new THREE.Vector3(S.x+5,S.h+40,S.z-30); bbClampCam(new THREE.Vector3(S.x,S.h+1.5,S.z-30),W);
      return JSON.stringify({sin:a, con:b, hijos_igual:n===scene.children.length, adentro, fut, alto, fuera, big, camY:+(W.y-S.h).toFixed(1)}); })()"""))
    ok(s['adentro'] and not s['fut'] and s['con'][0]<s['sin'][0] and s['con'][1]<s['sin'][1]*.6 and s['hijos_igual'] and not s['alto'] and not s['fuera'] and s['big']==0 and s['camY']<14.1, 'adentro se dibuja solo el campo (menos dibujos y triángulos; v283b: sin el suelo de la isla ni los grupos de árboles, y la cámara no pasa arriba de la barda); desde arriba o desde fuera se ve todo', s)
    # 10) de noche: luz de estadio y una sombrita por torre; de día o desde afuera, la luz de siempre
    L=json.loads(await ev("""(()=>{ const S=BBS, L=DAY_LEN, T0=Date.now; const at=f=>{ const T=(Math.floor(1764400000/L)*L+L*f)*1000; Date.now=()=>T; for(let i=0;i<4;i++) updateSky(.5); }; weatherOfSlot=k=>'clear';
      const R=makeRemote(2,'Amiga'); R.pos.set(S.x+3,S.h+.08,S.z-12); R.target.copy(R.pos); R.obj.position.copy(R.pos); R.uid='tt'; mp.remotes.set('tt',R);
      player.pos.set(S.x-3,S.h+.08,S.z-12); __run(.3); const go=(f,cam)=>{ at(f); camera.position.set(S.x+cam[0],S.h+cam[1],S.z+cam[2]); camera.lookAt(S.x,S.h,S.z-30); camera.updateMatrixWorld(); let hi=0, si=0; for(let i=0;i<40;i++){ updateRemotes(.05,clock.elapsedTime); updateSky(.05); const h0=hemi.intensity; stadLightTick(.05); hi=hemi.intensity-h0; } return {mas_luz:+hi.toFixed(2), sombras:SLT.im&&SLT.im.visible?SLT.im.count:0, cual:SLT.S===BBS?'beisbol':'futbol'}; };
      const noche=go(.8,[0,6,2]); const dia=go(.22,[0,6,2]); const afuera=go(.8,[0,6,S.F+S.WALL+60]);
      mp.remotes.delete('tt'); scene.remove(R.obj); Date.now=T0; return JSON.stringify({noche, dia, afuera}); })()"""))
    ok(L['noche']['mas_luz']>.15 and L['noche']['sombras']>=12 and L['noche']['sombras']%6==0 and L['noche']['cual']=='beisbol', 'de noche adentro: más luz y cada peluche tiene 6 sombritas (una por torre)', L)
    ok(L['dia']['sombras']==0 and abs(L['dia']['mas_luz'])<.01 and L['afuera']['sombras']==0 and abs(L['afuera']['mas_luz'])<.01, 'de día o desde afuera, la luz es la de siempre', L)
    # 11) el túnel: oscuro desde afuera, se aclara al acercarte, y desde adentro la salida se ve oscura
    T=json.loads(await ev("""(()=>{ const S=BBS, c=camera.position, st=(x,y,z)=>{ c.set(S.x+x,S.h+y,S.z+z); camera.updateMatrixWorld(); stadSoloTick(); for(let i=0;i<3;i++) stadLightTick(.05); return [S.solo, +(S.curI.visible?S.curI.material.opacity:0).toFixed(2), +(S.curO.visible?S.curO.material.opacity:0).toFixed(2)]; };
      return JSON.stringify({lejos:st(0,2,S.F+S.WALL+16), tunel_cerca:st(0,1.7,S.zI+1.5), zanja:st(0,1.7,S.zI-2), campo:st(0,3,-20)}); })()"""))
    ok(T['lejos'][1]>.6 and not T['lejos'][0] and T['tunel_cerca'][1]<.05 and not T['tunel_cerca'][0] and T['zanja'][0] and T['zanja'][2]>.6 and T['campo'][2]>.6, 'túnel: desde afuera se ve oscuro, al acercarte se aclara y desde adentro la salida se ve oscura', T)
    # 12) adentro no hay helechos ni animalitos del bosque
    n=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x,S.h+.08,S.z-40); __run(8); const inn=(x,z)=>bbInBox(x-S.x,z-S.z) && bbSP(x-S.x,z-S.z).s<S.WALL; let an=0; for(const A of FORA.list) if(inn(A.x,A.z)) an++;
      return JSON.stringify({animales:an, spot:forOkSpot(S.x,S.z-40), arbustos:[...scene.children].filter(o=>o.isInstancedMesh && o.userData.ic).reduce((n,o)=>{ const M=new THREE.Matrix4(), V=new THREE.Vector3(); for(let i=0;i<o.count;i++){ o.getMatrixAt(i,M); V.setFromMatrixPosition(M); if(inn(V.x,V.z)) n++; } return n; },0)}); })()"""))
    ok(n['animales']==0 and not n['spot'] and n['arbustos']==0, 'adentro no hay arbustos ni animalitos del bosque', n)
    m=await ev("(()=>{ mapWrap.hidden=false; mapFit(); const [mx,my]=toMap(BBS.x,BBS.z); mapView.cx=mx; mapView.cy=my; mapView.z=(MAP_E/MAP_W)*25; clampView(); drawMap(true); mapWrap.hidden=true; return 1; })()")
    ok(m==1, 'el mapa dibuja el campo sin errores')
    t=await ev("(()=>{ I18N.set('en'); const t=I18N.t('Campo de béisbol'); I18N.set('es'); return t; })()")
    ok(t=='Baseball field', 'en inglés', t)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
