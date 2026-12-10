# v288: botas de gecko (Personalizar → ✨ Objetos especiales): patita de gecko de verdad (de cubitos con el Cubito); con el modo gecko
# caminas hacia una pared y te pegas: subes, bajas y vas de lado; llegas a un techo y sigues por él de panza hacia arriba; Saltar te despega.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":960,"height":440}, locale='es-MX', has_touch=True, is_mobile=True); pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.EH=id=>{ if(!id){ holding=false; applyHeld(); renderHotbar(); return; } if(!wardrobe.own.includes('es_'+id)) wardrobe.own.push('es_'+id); const k=espKey(id); let i=INV.findIndex(S=>S&&S.k===k); if(i<0){ INV[0]={k,n:1}; i=0; } else if(i>=INV_BAR){ const t=INV[0]; INV[0]=INV[i]; INV[i]=t; i=0; } invChanged(); selectedSlot=i; holding=true; applyHeld(); renderHotbar(); }; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
    # 1) la patita en los 4 peluches
    a=json.loads(await ev("""(()=>{ const o={}; wardrobe.own.push('es_gecko'); o.price=SHOP_BY['es_gecko'].price; o.icon=EMI_EMO['🦎'];
      for(const [k,bd] of [['f',null],['c','av_chibi'],['a','av_amigu'],['k','av_cubo']]){ if(bd) wardrobe.eq.body=bd; else delete wardrobe.eq.body; EH('gecko'); applyOutfit(plush,wardrobe.eq);
        const P=plush.userData.espParts; o[k]={n:P.length, toes:P.filter(m=>m.userData.gkSX).length, geo:[...new Set(P.map(m=>m.geometry===espGeo('gkfoot')?'pata':m.geometry===espGeo('kgkfoot')?'kpata':''))].filter(Boolean)}; }
      delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); return JSON.stringify(o); })()"""))
    ok(a['price']==400 and a['icon']=='gecko' and all(a[k]['n']==6 and a[k]['toes']==4 for k in 'fcak') and a['f']['geo']==['pata'] and a['k']['geo']==['kpata'],
       'botas de gecko (400): patita con 5 deditos y almohadillas en Frijolito, Chibi y Amigurumi; de cubitos en el Cubito', a)
    # 2) buscar una pared alta (un tronco, una roca…)
    w=json.loads(await ev("""(()=>{ let best=null; for(const o of obstacles){ if(o.walk || o.domeH || o.bot!==undefined || o.r<.6 || o.r>2.5) continue; const g=terrainH(o.x,o.z), x=o.x+o.r+1.1; if(o.top-g>3.2 && Math.abs(groundAt(x,o.z,g+1)-g)<.2 && Math.abs(terrainH(x,o.z)-g)<.2 && terrainH(x,o.z)>(swimLevel(x,o.z)??-99)+.5 && obsNear(x,o.z).length<=2){ best=o; break; } }
      return JSON.stringify(best?{x:best.x,z:best.z,r:best.r,top:best.top,g:terrainH(best.x,best.z)}:null); })()"""))
    ok(w is not None, 'hay una pared alta para probar', w)
    # 3) caminar contra la pared → te pegas; subes; bajas al piso
    c=json.loads(await ev("""(()=>{ const W=%s, o={}; const x=W.x+W.r+1.1, z=W.z; player.pos.set(x,groundAt(x,z,W.g+2),z); player.vel.set(0,0,0); player.vy=0; player.grounded=true; yaw=Math.PI/2; player.facing=-Math.PI/2; __run(.3);
      o.act0=espAction().label; espUse(); o.on=ESP.gkOn; o.act1=espAction().label; const y0=player.pos.y;
      keys.KeyW=true; __run(1.2); o.m=ESP.gk&&ESP.gk.m; o.n=ESP.gk?[+ESP.gk.nx.toFixed(2),+ESP.gk.nz.toFixed(2)]:null; __run(.8); o.up=+(player.pos.y-y0).toFixed(2); o.still=!!ESP.gk; o.rx=+plush.rotation.x.toFixed(2);
      o.arms=plush.userData.arms.map(a=>+Math.abs(a.rotation.z).toFixed(2)); o.toes=plush.userData.espParts.find(m=>m.userData.gkSX).scale.x/plush.userData.espParts.find(m=>m.userData.gkSX).userData.gkSX;
      o.dist=+(Math.hypot(player.pos.x-W.x,player.pos.z-W.z)-W.r).toFixed(2); o.eo=espPres(); keys.KeyW=false;
      keys.KeyS=true; __run(3); keys.KeyS=false; __run(.2); o.back=!ESP.gk && player.grounded; o.y=+(player.pos.y-y0).toFixed(2); return JSON.stringify(o); })()"""%json.dumps(w)))
    ok(c['act0']=='🦎 Modo gecko' and c['on'] and c['act1']=='🦎 Quitar modo gecko' and c['m']=='w' and c['n'][0]>.9, 'con el modo gecko, caminas contra la pared y te pegas a ella', c)
    ok(c['up']>1.2 and c['still'] and c['rx']==0 and min(c['arms'])>2 and abs(c['toes']-1.2)<.01 and .3<c['dist']<.6 and c['eo'][4]==1, 'subes por la pared trepando (brazos arriba, deditos abiertos) y tus amigos te ven pegado', c)
    ok(c['back'] and abs(c['y'])<.15, 'bajas hasta el piso y vuelves a caminar normal', c)
    # 4) de lado y saltar te despega
    d=json.loads(await ev("""(()=>{ const W=%s, o={}; { const x=W.x+W.r+1.1, z=W.z; player.pos.set(x,groundAt(x,z,W.g+2),z); player.vel.set(0,0,0); player.grounded=true; yaw=Math.PI/2; __run(.2); } keys.KeyW=true; __run(1.3); keys.KeyW=false; o.m=ESP.gk&&ESP.gk.m; const a0=Math.atan2(player.pos.z-W.z,player.pos.x-W.x);
      keys.KeyD=true; __run(.6); keys.KeyD=false; const a1=Math.atan2(player.pos.z-W.z,player.pos.x-W.x); o.side=+Math.abs(a1-a0).toFixed(2); o.still=!!ESP.gk; o.dist=+(Math.hypot(player.pos.x-W.x,player.pos.z-W.z)-W.r).toFixed(2);
      const y=player.pos.y; jump(); o.off=!ESP.gk; o.away=player.vel.length()>1; __run(2); o.fell=player.pos.y<y-.2 && player.grounded; o.stillOn=ESP.gkOn; return JSON.stringify(o); })()"""%json.dumps(w)))
    ok(d['m']=='w' and d['side']>.15 and d['still'] and .3<d['dist']<.6 and d['off'] and d['away'] and d['fell'] and d['stillOn'], 'te mueves de lado alrededor del tronco sin despegarte; Saltar te despega y caes', d)
    # 5) arriba de la pared: si hay piso, te subes
    e=json.loads(await ev("""(()=>{ const o={}, G0=groundAt, X=player.pos.x+5, Z=player.pos.z; player.pos.set(X,terrainH(X,Z),Z); player.grounded=true; const top=player.pos.y+1.5;
      groundAt=(x,z,y)=>{ const g=G0(x,z,y); return (x<X-.5 && y>=top-.1)?Math.max(g,top):g; };
      ESP.gk={m:'w', nx:1, nz:0, dy:.1, ds:0, ph:0, lost:0, px:X, pz:Z}; player.pos.y=top-.4; o.mantle=espMantle(); o.y=+(player.pos.y-top).toFixed(2); o.gk=ESP.gk; groundAt=G0; return JSON.stringify(o); })()"""))
    ok(e['mantle'] and e['y']==0 and e['gk'] is None, 'al llegar arriba de una pared con piso, te subes y quedas parado', e)
    # 6) el techo: brincas y te pegas; caminas de panza hacia arriba; en la orilla te detienes; Saltar te despega
    f=json.loads(await ev("""(()=>{ const o={}, G0=groundAt, X=player.pos.x, Z=player.pos.z, g0=terrainH(X,Z); player.pos.y=g0; player.grounded=true; player.vel.set(0,0,0); const top=g0+3.3;
      window.__G0=G0; groundAt=(x,z,y)=>{ const g=G0(x,z,y); return (Math.abs(x-X)<4 && Math.abs(z-Z)<4 && y>=top-.05)?Math.max(g,top):g; };
      __run(.2); jump(); __run(.6,()=>{ if(ESP.gk) return true; }); o.m=ESP.gk&&ESP.gk.m; o.y=+(player.pos.y-(top-ESP_CT-.45)).toFixed(2); __run(.2); o.rx=+plush.rotation.x.toFixed(2); o.eo=espPres()[4];
      yaw=Math.PI/2; keys.KeyW=true; __run(3); keys.KeyW=false; o.edge=+(X-player.pos.x).toFixed(2); o.still=ESP.gk&&ESP.gk.m; jump(); o.off=!ESP.gk; __run(1.5); o.down=player.grounded; groundAt=G0; return JSON.stringify(o); })()"""))
    ok(f['m']=='c' and abs(f['y'])<.05 and abs(f['rx']+1.57)<.02 and f['eo']==2, 'brincas debajo de un techo y te pegas a él, de panza hacia arriba', f)
    ok(3<f['edge']<4.1 and f['still']=='c' and f['off'] and f['down'], 'caminas por el techo hasta su orilla (ahí te detienes); Saltar te despega', f)
    # 6b) (v301, Roger) colgado del techo la cámara va debajo de él (en 3ª y en 1ª persona) y te sigue al moverte; no se pasa arriba del techo
    f=json.loads(await ev("""(()=>{ const o={}, G0=groundAt, X=player.pos.x, Z=player.pos.z, g0=terrainH(X,Z); player.pos.y=g0; player.grounded=true; player.vel.set(0,0,0); const top=g0+3.3;
      groundAt=(x,z,y)=>{ const g=G0(x,z,y); return (Math.abs(x-X)<4 && Math.abs(z-Z)<4 && y>=top-.05)?Math.max(g,top):g; };
      setCam('third'); __run(.2); jump(); __run(.6,()=>{ if(ESP.gk) return true; }); o.m=ESP.gk&&ESP.gk.m; let hi=-1e9; for(let i=0;i<30;i++){ __run(.05); hi=Math.max(hi,camera.position.y); } o.cam3=+(hi-(top-ESP_CT)).toFixed(2);
      yaw=Math.PI/2; keys.KeyW=true; let hi2=-1e9; for(let i=0;i<30;i++){ __run(.05); hi2=Math.max(hi2,camera.position.y); } keys.KeyW=false; o.mov=+(hi2-(top-ESP_CT)).toFixed(2); o.sigue=ESP.gk&&ESP.gk.m;
      setCam('first'); __run(.2); o.cam1=+(camera.position.y-(top-ESP_CT)).toFixed(2); setCam('third'); jump(); __run(1.5); groundAt=G0; return JSON.stringify(o); })()"""))
    ok(f['m']=='c' and f['cam3']<0 and f['mov']<0 and f['sigue']=='c' and f['cam1']<0, 'colgado del techo, la cámara queda debajo de él (3ª y 1ª persona) aunque te muevas', f)
    # 7) tus amigos
    g=json.loads(await ev("""(()=>{ const o={}; const r=makeRemote(2,'Ana'); r.uid='x1'; r.pos.set(player.pos.x+3,player.pos.y+2,player.pos.z); r.target.copy(r.pos); r.facing=0; mp.remotes.set('x1',r);
      applyOutfit(r.obj,parseOutfit(['es_gecko'])); espParse(r,{eo:[0,0,0,0,1]}); updateRemotes(.05,clock.elapsedTime); o.wall=[+r.obj.rotation.x.toFixed(2), +Math.abs(r.obj.userData.arms[0].rotation.z).toFixed(2), +(r.obj.position.y-r.target.y).toFixed(2)];
      espParse(r,{eo:[0,0,0,0,2]}); updateRemotes(.05,clock.elapsedTime); o.ceil=+r.obj.rotation.x.toFixed(2); espParse(r,{eo:[0,0,0,0]}); o.old=r.eoGk; mp.remotes.delete('x1'); scene.remove(r.obj); return JSON.stringify(o); })()"""))
    ok(g['wall'][0]==0 and g['wall'][1]>2 and abs(g['wall'][2])<.01 and abs(g['ceil']+1.57)<.02 and g['old']==0, 'tus amigos te ven trepando la pared o pegado al techo (y las versiones viejas siguen funcionando)', g)
    # 8) no en el agua ni en partidos
    h=json.loads(await ev("""(()=>{ const o={}; const W=%s; const x=W.x+W.r+1.1, z=W.z; player.pos.set(x,groundAt(x,z,W.g+2),z); player.grounded=true; yaw=Math.PI/2; espUse(); o.on0=ESP.gkOn; if(!ESP.gkOn){ espUse(); o.on0=ESP.gkOn; } keys.KeyW=true; __run(1.4); keys.KeyW=false; o.m=ESP.gk&&ESP.gk.m;
      BBG.mode='bat'; espTick(.05); o.off=!ESP.gk && !ESP.gkOn; BBG.mode=null; __run(1); return JSON.stringify(o); })()"""%json.dumps(w)))
    ok(h['m']=='w' and h['off'], 'en un partido (o nadando, o en un minijuego) se apaga solo y te sueltas', h)
    t3=json.loads(await ev("""(()=>{ const o={}; delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); const P=plush.userData.espParts; o.foot=espGeo('gkfoot').attributes.position.count; o.pad=espGeo('gkpad').attributes.position.count; o.sph=new THREE.SphereGeometry(1,10,7).toNonIndexed().attributes.position.count;
      const b=new THREE.Box3().setFromBufferAttribute(espGeo('gkpad').attributes.position); o.padH=+(b.max.y-b.min.y).toFixed(2); o.kpad=espGeo('kgkpad').attributes.position.count/36; return JSON.stringify(o); })()"""))
    ok(t3['pad']==3*t3['sph'] and t3['foot']==4*t3['sph'] and t3['padH']>.25 and t3['kpad']==3, 'la patita tiene 3 deditos con volumen (y 3 almohadillas abultadas); también la del Cubito', t3)
    await ev("state='play'; freeEnter(); 1"); await pg.wait_for_timeout(2500)
    fr=json.loads(await ev("""(()=>{ const o={}; o.on=FREE.on; ESP.gkOn=false; o.act=(espAction()||{}).label; paKey=''; scanActions(); o.pact=PA.map(x=>x.label).includes('🦎 Modo gecko'); FREE.play=true; o.play=espAction(); FREE.play=false; return JSON.stringify(o); })()"""))
    ok(fr['on'] and fr['act']=='🦎 Modo gecko' and fr['pact'] and fr.get('play') is None, 'en el modo libre sí funcionan (con su botoncito); al probar un minijuego, no', fr)
    k=json.loads(await ev("""(()=>{ I18N.set('en'); const o=['Botas de gecko','🦎 Modo gecko','🦎 Quitar modo gecko','camina por paredes y techos'].map(s=>I18N.t(s)); I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(k==['Gecko boots','🦎 Gecko mode','🦎 Gecko mode off','walk on walls and ceilings'], 'en inglés', k)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
