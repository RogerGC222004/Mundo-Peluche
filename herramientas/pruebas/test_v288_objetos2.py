# v288: más objetos especiales: globo de mano (subes y bajas flotando), lanzador de confeti, bumerán (regresa a tu mano) y brocha mágica
# (huellitas de colores que se borran solas). Tus amigos los ven; también funcionan en el modo libre.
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
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.EH=id=>{ if(!id){ holding=false; applyHeld(); renderHotbar(); return; } if(!wardrobe.own.includes('es_'+id)) wardrobe.own.push('es_'+id); const k=espKey(id); let i=INV.findIndex(S=>S&&S.k===k); if(i<0){ INV[0]={k,n:1}; i=0; } else if(i>=INV_BAR){ const t=INV[0]; INV[0]=INV[i]; INV[i]=t; i=0; } invChanged(); selectedSlot=i; holding=true; applyHeld(); renderHotbar(); }; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; wardrobe.own.push('es_globo','es_confeti','es_bumeran','es_brocha'); return 1; })()""")
    put=lambda id_: ev("EH('%s'); applyOutfit(plush,wardrobe.eq); player.pos.set(30,terrainH(30,30),30); player.vel.set(0,0,0); player.vy=0; player.grounded=true; player.facing=0; __run(.2); 1"%id_)
    # 1) globo
    await put('globo')
    a=json.loads(await ev("""(()=>{ const o={}; o.a0=espAction().label; const y0=player.pos.y; espUse(); o.a1=espAction(); let top=y0; __run(2.2,()=>{ top=Math.max(top,player.pos.y); }); o.up=+(top-y0).toFixed(1); o.vis=plush.userData.espRig.bal.visible; o.eo=espPres()[5];
      let vmin=0; __run(1.5,()=>{ vmin=Math.min(vmin,player.vy); }); o.vmin=+vmin.toFixed(2); __run(8); o.landed=player.grounded && !ESP.bl; __run(.1); o.gone=!plush.userData.espRig.bal.visible; return JSON.stringify(o); })()"""))
    ok(a['a0']=='🎈 Inflar globo' and a['a1']['disabled'] and 6<a['up']<8 and a['vis'] and a['eo']==1 and a['vmin']>=-1.51 and a['landed'] and a['gone'], 'globo de mano: subes unos 7 m con el globo en la mano, bajas flotando y al tocar el piso se va', a)
    # 2) confeti
    await put('confeti')
    c=json.loads(await ev("""(()=>{ const o={}; o.a=espAction().label; espUse(); o.n=ESPC.L.length; o.pop=plush.userData.espRig.pop.visible||ESP.popT>0; espUse(); o.n2=ESPC.L.length; __run(1); o.im=ESPC.im.count; o.calls=1; o.seq=espPres()[6]; __run(5); o.gone=ESPC.L.length+ESPC.im.count; return JSON.stringify(o); })()"""))
    ok(c['a']=='🎉 Lanzar confeti' and c['n']==45 and c['n2']==45 and c['pop'] and c['im']>30 and c['seq']==1 and c['gone']==0, 'confeti: 45 papelitos de colores (un solo dibujo), hay que esperar un segundito entre uno y otro, y luego se van', c)
    # 3) bumerán
    await put('bumeran')
    d=json.loads(await ev("""(()=>{ const o={}; o.a=espAction().label; espBubInit(); ESPB.L.push({x:player.pos.x,y:player.pos.y+1.5,z:player.pos.z+8,vx:0,vy:0,vz:0,r:.1,t:0,life:99,seed:0,own:'x',h:0}); espUse(); o.a2=espAction(); let far=0;
      __run(2.4,()=>{ const B=ESPR.L[0]; if(B) far=Math.max(far,Math.hypot(B.m.position.x-player.pos.x,B.m.position.z-player.pos.z)); }); o.far=+far.toFixed(1); o.back=ESPR.L.length===0 && !ESP.boomOut; o.bub=ESPB.L.filter(b=>b.own==='x').length; o.seq=espPres()[7]; o.a3=espAction().label; return JSON.stringify(o); })()"""))
    ok(d['a']=='🪃 Lanzar bumerán' and d['a2']['disabled'] and 6<d['far']<9 and d['back'] and d['bub']==0 and d['seq']==1 and d['a3']=='🪃 Lanzar bumerán', 'bumerán: vuela unos 8 m, da la vuelta, regresa a tu mano y revienta las burbujas que toca', d)
    # 4) brocha
    await put('brocha')
    e=json.loads(await ev("""(()=>{ const o={}; o.a=espAction().label; espUse(); o.a2=espAction().label; yaw=Math.PI; keys.KeyW=true; __run(2); keys.KeyW=false; o.n=ESPH.L.length; o.im=ESPH.im.count; o.cols=new Set(ESPH.L.map(p=>p.c)).size; o.ground=ESPH.L.every(p=>Math.abs(p.y-groundAt(p.x,p.z,p.y+.4)-.025)<.01);
      espUse(); keys.KeyW=true; __run(1); keys.KeyW=false; o.stop=ESPH.L.length===o.n; __run(8); o.gone=ESPH.L.length+ESPH.im.count; return JSON.stringify(o); })()"""))
    ok(e['a']=='🖌️ Pintar huellitas' and e['a2']=='🖌️ Dejar de pintar' and e['n']>=10 and e['im']==e['n'] and e['cols']>=5 and e['ground'] and e['stop'] and e['gone']==0, 'brocha mágica: dejas huellitas de colores en el piso al caminar; al apagarla ya no; se borran solas', e)
    # 5) de cubitos con el Cubito
    f=json.loads(await ev("""(()=>{ const o={}; wardrobe.eq.body='av_cubo'; EH('brocha'); applyOutfit(plush,wardrobe.eq); espUse(); keys.KeyW=true; __run(1.2); keys.KeyW=false; o.sq=ESPH.imK.count; espUse();
      EH('bumeran'); applyOutfit(plush,wardrobe.eq); espUse(); o.kb=ESPR.L[0] && ESPR.L[0].m.geometry===espGeo('kboom'); __run(2.5); EH('globo'); applyOutfit(plush,wardrobe.eq); espUse(); __run(.2); o.kbal=plush.userData.espRig.bal.children[1].geometry===espGeo('kbox');
      __run(12); delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); return JSON.stringify(o); })()"""))
    ok(f['sq']>=4 and f['kb'] and f['kbal'], 'con el Cubito: huellitas cuadradas, bumerán y globo de cubitos', f)
    # 6) tus amigos
    g=json.loads(await ev("""(()=>{ const o={}; const RU=()=>updateRemotes(.05,clock.elapsedTime); const r=makeRemote(2,'Ana'); r.uid='x1'; r.pos.set(player.pos.x+3,player.pos.y,player.pos.z); r.target.copy(r.pos); r.facing=0; mp.remotes.set('x1',r);
      applyOutfit(r.obj,parseOutfit(['es_confeti'])); espParse(r,{eo:[0,0,0,0,0,0,0,0,0]}); __run(.1,RU); const c0=ESPC.L.length; espParse(r,{eo:[0,0,0,0,0,0,1,0,0]}); __run(.1,RU); o.conf=ESPC.L.length-c0;
      applyOutfit(r.obj,parseOutfit(['es_bumeran'])); espParse(r,{eo:[0,0,0,0,0,0,1,1,0]}); __run(.1,RU); o.boom=ESPR.L.some(b=>b.own==='x1');
      applyOutfit(r.obj,parseOutfit(['es_globo'])); espParse(r,{eo:[0,0,0,0,0,1,1,1,0]}); __run(.1,RU); o.bal=r.obj.userData.espRig.bal.visible;
      applyOutfit(r.obj,parseOutfit(['es_brocha'])); espParse(r,{eo:[0,0,0,0,0,0,1,1,1]}); const n0=ESPH.L.length; __run(1.2,i=>{ r.target.z+=.1; r.pos.z+=.1; r.moving=1; RU(); }); o.prints=ESPH.L.length-n0;
      espParse(r,{eo:[0,0,0,0,0]}); o.old=r.eoPaint===false; mp.remotes.delete('x1'); scene.remove(r.obj); __run(3); return JSON.stringify(o); })()"""))
    ok(g['conf']==45 and g['boom'] and g['bal'] and g['prints']>=4 and g['old'], 'tus amigos ven tu confeti, tu bumerán, tu globo y tus huellitas (y las versiones de antes siguen funcionando)', g)
    # 7) modo libre
    await ev("EH('globo'); applyOutfit(plush,wardrobe.eq); state='play'; freeEnter(); 1"); await pg.wait_for_timeout(2500)
    h=json.loads(await ev("""(()=>{ const o={}; o.on=FREE.on; o.a=(espAction()||{}).label; paKey=''; scanActions(); o.pact=PA.map(x=>x.label).includes('🎈 Inflar globo'); FREE.play=true; o.play=espAction(); FREE.play=false; return JSON.stringify(o); })()"""))
    ok(h['on'] and h['a']=='🎈 Inflar globo' and h['pact'] and h.get('play') is None, 'en el modo libre también funcionan (con su botoncito); al probar un minijuego, no', h)
    k=json.loads(await ev("""(()=>{ I18N.set('en'); const o=['Globo de mano','Lanzador de confeti','Bumerán','Brocha mágica','🎈 Inflar globo','🖌️ Pintar huellitas'].map(s=>I18N.t(s)); I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(k==['Hand balloon','Confetti popper','Boomerang','Magic brush','🎈 Blow up balloon','🖌️ Paint footprints'], 'en inglés', k)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
