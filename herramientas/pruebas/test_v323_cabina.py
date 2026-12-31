# v323 (ideas de Roger, 30 dic): LA CABINA del cohete: entras caminando y te sientas solo, te puedes levantar (también en pleno vuelo: si nadie maneja, el cohete frena y flota),
# ventanas de verdad, luces, bocina, radio, el libro, las tres vistas (por fuera, cabina, tus ojos) y que al salir todo quede como antes.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low')
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    await ev(r"""GXT.foto=1; window.BOTS=()=>(SP.on?spaceActions():rocketActions()||[]).map(a=>a&&a.label); window.TOCAB=t=>{ const a=(SP.on?spaceActions():rocketActions()).find(a=>a&&a.label.includes(t)); a.run(); }; window.ENTRAC=q=>{ player.pos.copy(rkLocal(0,0,RK_LADDER_Z+.9,new THREE.Vector3())); player.vel.set(0,0,0); paso(5); rocketActions()[0].run(); if(!q) paso(205); };
      window.CUADC=()=>{ const S=SP.on?spaceScene:scene; if(!SP.on){ icullTick(); jpTick(); lejosVe(); } dibS(S,camera); const gl=renderer.getContext(), W=gl.drawingBufferWidth, H=gl.drawingBufferHeight, px=new Uint8Array(W*H*4); gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,px); return {W,H,px}; }; player.pos.copy(rkLocal(0,0,16,new THREE.Vector3())); paso(30); poco(6000); 1""")
    # 1. entrar
    a=await j("window.CAM0=camMode; ENTRAC(); const o={ph:player.rk.ph,on:CBN.on,v:CBN.v,par:plush.parent===cabScene,sit:CBN.sit}; paso(110); o.fin=[CBN.sit,+CBN.sk.toFixed(2),plush.visible]; o.b=BOTS(); o.y=+(plush.position.y+sitButt(plush)).toFixed(2); o.t=[CBN.geo.cuarto.index.count/3,CBN.geo.luces.index.count/3]; o.nan=[...CBN.geo.cuarto.attributes.position.array].every(Number.isFinite); return o;")
    ok(a['on'] and a['v']=='cabina' and a['par'] and a['fin']==[0,1,True] and a['b']==['¡Despegar!','Levantarse','Bajar'], 'entras por la puerta, caminas solito al asiento del piloto y salen los botones', a)
    ok(a['t'][0]<11500 and a['nan'], 'el cuarto está completo y pesa poco', a['t'])
    # 2. ventanas de verdad: lo de afuera se ve por el hueco y no en las paredes
    a=await j("""CBN.yaw=Math.PI; pitch=-.06; paso(10); const A=CUADC(), q=cabHueco().slice(), vis=islandRocket.g.visible; const c=scene.background, f=scene.fog; let n=0, fuera=0; const S0=sun.intensity, H0=hemi.intensity; scene.traverse(o=>{}); const g=islandRocket.g; const malla=[]; scene.children.forEach(o=>{ if(o.visible && !o.isLight){ malla.push(o); o.visible=false; } }); const B=CUADC(); malla.forEach(o=>o.visible=true);
      const W=A.W, H=A.H, x0=(q[0]*.5+.5)*W-3, x1=(q[2]*.5+.5)*W+3, y0=(q[1]*.5+.5)*H-3, y1=(q[3]*.5+.5)*H+3; for(let i=0;i<W*H;i++){ if(Math.abs(A.px[i*4]-B.px[i*4])+Math.abs(A.px[i*4+1]-B.px[i*4+1])>12){ n++; const x=i%W, y=i/W|0; if(x<x0||x>x1||y<y0||y>y1) fuera++; } } return {n:+(n/(W*H)).toFixed(3), fuera, vis, vuelve:g.visible, vista:camera.view?camera.view.enabled:false};""")
    ok(a['n']>.04 and a['n']<.6 and a['fuera']==0, 'por las ventanas se ve el mundo de verdad y solo se dibuja ahí', a)
    ok(a['vis'] and a['vuelve'] and not a['vista'], 'después de dibujar, el cohete y la cámara quedan como estaban', a)
    a=await j("cabLevanta(); CBN.vis.parado='ojos'; CBN.p.set(0,0,-1.5); CBN.yaw=0; pitch=0; paso(20); const h=cabHueco(); renderer.info.reset(); dibS(scene,camera); const o=[h===null,renderer.info.render.calls]; CBN.vis.parado='cabina'; CBN.yaw=Math.PI; paso(3); return o;")
    ok(a[0] and a[1]<8, 'viendo hacia la puerta no se ve ninguna ventana y no se dibuja nada de afuera', a)
    # 3. caminar sin salirse ni atravesar
    a=await j("""const o={max:0,mete:0,n:0}; for(let k=0;k<16;k++){ CBN.p.set(.2,0,-1.2); CBN.yaw=k*Math.PI/8; keys.KeyW=true; for(let i=0;i<60;i++){ paso(1); const p=CBN.p, d=Math.hypot(p.x,p.z); o.n++; o.max=Math.max(o.max,d); for(const [x,z,r] of CABN_OB) if(Math.hypot(p.x-x,p.z-z)<r-.12) o.mete++; } keys.KeyW=false; } o.max=+o.max.toFixed(2); o.cam=+Math.hypot(CBN.cam.position.x,CBN.cam.position.z).toFixed(2); return o;""")
    ok(a['max']<3.75 and a['mete']==0, 'caminas por todo el cuarto sin salirte ni atravesar los muebles', a)
    a=await j("""let r=0, y=0; for(let k=0;k<24;k++){ CBN.p.set(Math.sin(k)*2.3,0,-1+Math.cos(k)); CBN.yaw=k*.7; pitch=-.9+k%5*.35; paso(12); const c=CBN.cam.position; r=Math.max(r,Math.hypot(c.x,c.z)); y=Math.max(y,c.y); } pitch=-.06; return [+r.toFixed(2),+y.toFixed(2)];""")
    ok(a[0]<4.05 and a[1]<4.7, 'la cámara nunca atraviesa las paredes ni el techo', a)
    # 4. botones de adentro
    a=await j("""const o={}; CBN.p.set(-1.5,0,2.05); CBN.yaw=Math.PI; paso(3); o.tab=BOTS(); TOCAB('Prender radio'); paso(5); o.radio=[CBN.radio,!!BA.on||true]; TOCAB('Apagar radio'); paso(2); o.radio.push(CBN.radio); const i0=cabHemi.intensity; TOCAB('Luces'); TOCAB('Luces'); TOCAB('Luces'); o.luz=[CBN.luz,cabHemi.intensity<i0]; TOCAB('Luces'); o.luz0=CBN.luz; let bocina=1; try{ TOCAB('Bocina'); }catch(e){ bocina=0; } o.boc=bocina;
      CBN.p.set(CABN_LIBRO[0]-1,0,CABN_LIBRO[1]-1.1); paso(3); o.lib=BOTS(); TOCAB('Leer'); paso(3); o.book=VIEW.book; VIEW.book=false; applyHeld(); paso(2); CBN.p.set(CABN_S[3].s[0],0,CABN_S[3].s[1]); paso(3); o.sofa=BOTS(); TOCAB('Sentarse'); paso(40); o.sit=CBN.sit; o.lejos=+Math.hypot(plush.position.x-CABN_S[CBN.sit].x,plush.position.z-CABN_S[CBN.sit].z).toFixed(2); return o;""")
    ok(a['tab']==['💡 Luces','📯 Bocina','📻 Prender radio'] and a['radio'][0] and not a['radio'][2] and a['luz']==[3,True] and a['luz0']==0 and a['boc'], 'en el tablero: 4 luces, bocina y radio', a)
    ok(a['lib'][0]=='📖 Leer el libro' and a['book'], 'junto al atril se abre el libro de planetas', a['lib'])
    ok('Sentarse' in a['sofa'] and a['sit']>0 and a['lejos']<.1, 'te puedes sentar en el sofá', [a['sofa'],a['sit']])
    # 5. las tres vistas
    a=await j("""cabSienta(0); paso(20); const o=[]; for(let i=0;i<3;i++){ o.push([CBN.v,camMode,plush.visible]); camBoton(); paso(4); } o.push(CBN.v); return o;""")
    ok([q[0] for q in a[:3]]==['cabina','ojos','fuera'] and a[3]=='cabina' and a[1][2]==False, 'el botón de la cámara cambia: cabina, tus ojos, por fuera', a)
    # 6. bajar
    a=await j("TOCAB('Bajar'); paso(4); return {on:CBN.on,par:plush.parent===scene,vis:plush.visible,cam:camMode===CAM0,rx:+plush.rotation.x.toFixed(2),rk:!player.rk,d:+Math.hypot(player.pos.x-RK.x,player.pos.z-RK.z).toFixed(1)};")
    ok(not a['on'] and a['par'] and a['vis'] and a['cam'] and a['rx']==0 and a['rk'], 'al bajar todo queda como antes', a)
    # 7. despegar viendo desde adentro y llegar al espacio
    a=await j("""const o={}; ENTRAC(1); for(let i=0;i<200 && !(CBN.on && CBN.auto);i++) paso(1); paso(5); o.cam=[!!CBN.auto,CBN.sit,BOTS()]; TOCAB('Despegar'); o.ya=[player.rk.ph]; paso(60); o.lan=[player.rk.ph,CBN.on,CBN.sit]; const y0=camera.position.y; paso(40); o.sube=camera.position.y-y0>4; paso(150); poco(3000); paso(20); o.esp=[SP.on,SP.mode,CBN.on,CBN.th,CBN.v]; return o;""")
    ok(a['cam'][0] and a['cam'][1]==-1 and a['cam'][2][:1]==['¡Despegar!'] and a['ya']==['launch'], 'desde que entras ya puedes despegar, sin esperar a sentarte', [a['cam'],a['ya']])
    ok(a['lan']==['launch',True,0] and a['sube'] and a['esp']==[True,'fly',True,1,'fuera'], 'despegas viendo por la ventana y al llegar al espacio manejas por fuera, como siempre', a)
    # 8. volando: el frente es la punta; levantarse frena; sin nadie no gira
    a=await j("""CBN.vis.vuelo='cabina'; CBN.yaw=Math.PI; pitch=0; keys.Space=true; paso(60); keys.Space=false; const o={v0:Math.round(SP.speed)}; const F=new THREE.Vector3(0,0,1).applyQuaternion(CBN.q), N=new THREE.Vector3(0,1,0).applyQuaternion(SP.q), U=new THREE.Vector3(0,1,0).applyQuaternion(CBN.q), Z=new THREE.Vector3(0,0,1).applyQuaternion(SP.q); o.frente=+F.dot(N).toFixed(3); o.arriba=+U.dot(Z).toFixed(3); o.b=BOTS(); TOCAB('Levantarse'); paso(110); o.v1=SP.speed; o.v=CBN.v; const q0=SP.q.clone(), p0=SP.pos.clone(); keys.KeyA=true; keys.KeyW=true; keys.Space=true; paso(30); keys.KeyA=keys.KeyW=keys.Space=false; paso(20); o.gira=+q0.angleTo(SP.q).toFixed(4); o.mueve=+p0.distanceTo(SP.pos).toFixed(2); CBN.p.set(-1.4,0,1.2); paso(2); o.b2=BOTS(); TOCAB('Sentarse a manejar'); paso(15); keys.Space=true; paso(30); keys.KeyA=true; paso(15); keys.Space=keys.KeyA=false; o.v2=Math.round(SP.speed); o.gira2=+q0.angleTo(SP.q).toFixed(2); return o;""")
    ok(a['frente']>.999 and a['arriba']>.999 and 'Levantarse' in a['b'], 'volando, el frente de la cabina es la punta del cohete', [a['frente'],a['arriba'],a['b']])
    ok(a['v0']>60 and a['v1']==0 and a['gira']==0 and a['mueve']==0, 'si te levantas en pleno vuelo, el cohete frena y se queda flotando quieto', a)
    ok(a['b2'][0]=='Sentarse a manejar' and a['v2']>50 and a['gira2']>.1, 'te vuelves a sentar y vuelve a obedecer', [a['v2'],a['gira2']])
    # 9. en un planeta (también volando bajito) y en el hangar
    a=await j("""const P=tipos('galleta',8)[1], o={}; pon(P,D0,{noRocket:1}); poco(2500); o.sale=[CBN.on,plush.parent===spaceScene]; const S=SURF.S, d=SP.pos.clone().sub(S.c).normalize(); parkRocket(S,rkSeco(S,d,SP.camFwd,14)); myRocket.g.visible=true; paso(20); rkJunto(S,SP.rocketAt.d,8.2); paso(3); TOCAB('Subir'); paso(110); const up=arribaDe(S,SP.rocketAt.d,new THREE.Vector3()); o.b=BOTS(); o.up=+new THREE.Vector3(0,1,0).applyQuaternion(CBN.q).dot(up).toFixed(3); TOCAB('Despegar'); paso(20); o.anim=[SP.anim.kind,CBN.on,CBN.v,CBN.th]; paso(170); o.vuela=[SP.mode,CBN.th]; cabLevanta(); paso(120); const a0=altOf(S,SP.pos); paso(60); o.flota=[+SP.speed.toFixed(2),+(altOf(S,SP.pos)-a0).toFixed(2),CBN.v]; cabSienta(0); paso(5); startVLand(); o.baja=[SP.anim&&SP.anim.kind]; for(let i=0;i<900&&SP.anim;i++) paso(1); paso(3); o.fin=[CBN.on,plush.parent===spaceScene,plush.visible,SP.mode]; return o;""")
    ok(a['sale']==[False,True] and a['b']==['¡Despegar!','Levantarse','Bajar'] and a['up']>.999, 'en un planeta el piso de la cabina queda derecho', a)
    ok(a['anim']==['off',True,'cabina',0] and a['vuela']==['fly',1] and abs(a['flota'][1])<.3 and a['flota'][0]==0, 'volando bajito en un planeta también se queda flotando', [a['anim'],a['vuela'],a['flota']])
    ok(a['baja']==['descend'] and a['fin']==[False,True,True,'walk'], 'aterrizas y sales caminando', a['fin'])
    a=await j("""exitSpace(true); hgBuild(); stnSkyBuild(); stnShow(true); hgPadAt(0,player.pos).z-=9; hgCall(0); paso(20); hgBoard(); paso(110); const o=[CBN.on,CBN.k,CBN.sit,(stnActions()||[]).map(a=>a&&a.label)]; hgGetOff(); paso(3); o.push(CBN.on,plush.parent===scene,plush.visible); return o;""")
    ok(a[:3]==[True,'hangar',0] and a[3]==['¡Despegar!','Levantarse','Bajar'] and a[4:]==[False,True,True], 'en el hangar de la estación, igual', a)
    # 10. de pasajero, y si el piloto se va
    a=await j("""stnShow(false); enterSpace('fly',{noFade:1}); paso(5); window.RA=makeRemote(1,'Ana'); RA.uid='ana'; mp.remotes.set('ana',RA); const q=SP.pos; RA.rs=''; RA.sp=[1,q.x+300,q.y,q.z,1,0,0,0,1,0]; updateSpaceRemotes(.03,1); enterSpace('ride',{pilot:'ana',noFade:1}); paso(10); const o={r:[SP.mode,CBN.on,CBN.sit>0]}; cabLevanta(); paso(20); o.pie=[SP.mode,CBN.v,BOTS()]; cabSienta(2); paso(5); mp.remotes.delete('ana'); updateSpaceRemotes(.03,1); paso(5); o.solo=[SP.mode,CBN.sit,CBN.on]; return o;""")
    ok(a['r']==['ride',True,True] and a['pie'][0]=='ride' and a['pie'][1]=='cabina' and '🚪 Abrir puerta' in a['pie'][2], 'de pasajero vas en el sofá y te puedes levantar', a)
    ok(a['solo']==['fly',0,True], 'si el piloto se va de la sala, pasas al volante', a['solo'])
    # 11. una nave de la tienda y salir al menú desde adentro
    a=await j("""exitSpace(true); wardrobe.veh='platillo'; rkMine(); paso(3); player.pos.set(RK.x+3,RK.h,RK.z+3); paso(3); rocketActions()[0].run(); paso(260); const o={n:[CBN.on,CBN.v,CBN.sit]}; wardrobe.veh=''; ui('toMenuBtn').onclick(); o.menu=[state,CBN.on,plush.parent===scene,cabVe()]; return o;""")
    ok(a['n']==[True,'cabina',0], 'las naves de la tienda tienen la misma cabina', a['n'])
    ok(a['menu']==['menu',False,True,False], 'salir al menú desde la cabina no deja nada trabado', a['menu'])
    ok(not er, 'sin errores', er[:3]); await b.close()
  print('RESUMEN %d de %d'%(sum(RES),len(RES)))
asyncio.run(m())
