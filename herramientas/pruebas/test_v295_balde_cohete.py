# v295: en el hangar de la estación, junto a una «H» libre, el botón «Llamar a mi cohete» lo trae desde donde esté (si un amigo ocupa esa H, no sale);
# ya no hay botón para volver a la isla; en la estación no hay lluvia ni nieve; fuera de la isla no salen avisos de estrellas que caen (el contador sí);
# lo que pescas va al balde más cercano (el de tu caña o el que cargas), con el balde lleno no se pesca; 4 baldes en el estanque del bosque.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__SH=s=>{ const t=Date.now()/1000, x=t%1800; SHW.off=-(x-s)*1000; }; __SH(1200); return 1; })()""")
    # 1. llamar a tu cohete
    a=json.loads(await ev("""(()=>{ const o={}; stnGo(); __run(.3); o.pad0=STN.hgPad; player.pos.set(STN.X,STN_Y,STN.Z+14); o.door=(stnActions()||[]).map(a=>a&&a.label);
      hgPadAt(2,player.pos).z-=6; o.a=(stnActions()||[]).map(a=>a&&a.label); stnActions()[1].run(); __run(.2); const R=STN.hr, q=hgPadAt(2,new THREE.Vector3()); o.pad=STN.hgPad; o.at=+R.g.position.distanceTo(q).toFixed(2); o.vis=R.g.visible; o.b=(stnActions()||[]).map(a=>a&&a.label);
      const r=makeRemote(0,'Lola'); r.hgp=[3,0,0]; mp.remotes.set('lola_h',r); hgPadAt(3,player.pos).z-=6; o.taken=(stnActions()||[]).map(a=>a&&a.label);
      hgPadAt(0,player.pos).z-=6; o.c=(stnActions()||[]).map(a=>a&&a.label); stnActions()[1].run(); __run(.2); o.pad2=STN.hgPad; o.at2=+R.g.position.distanceTo(hgPadAt(0,new THREE.Vector3())).toFixed(2); o.d=(stnActions()||[]).map(a=>a&&a.label); mp.remotes.delete('lola_h');
      return JSON.stringify(o); })()"""))
    ok(a['door']==[None,None], 'v295: junto a la puerta de la estación ya no sale «Volver a la isla»', a)
    ok(a['a']==[None,'🚀 Llamar a mi cohete'] and a['pad']==2 and a['at']<.1 and a['vis'] and a['b'][0]=='🚀 Subir a mi cohete', 'junto a una «H» libre: «Llamar a mi cohete» y tu cohete llega a esa H; ya puedes subirte', a)
    ok(a['taken']==[None,None], 'si un amigo tiene su cohete en esa «H», no sale el botón', a)
    ok(a['c']==[None,'🚀 Llamar a mi cohete'] and a['pad2']==0 and a['at2']<.1 and a['d'][0]=='🚀 Subir a mi cohete', 'en otra «H» libre lo vuelves a llamar y viene desde donde estaba', a)
    # 2. sin nieve ni lluvia en la estación
    w=json.loads(await ev("""JSON.stringify([STN_Y, document.documentElement.innerHTML.includes('vWxP.y<2000.0'), precipCovers(STN.X,STN_Y+2,STN.Z)])"""))
    ok(w[0]>2000 and w[1] and w[2]=='all', 'v295: la nieve y lo mojado del peluche no llegan a la estación (está a más de 2 km de altura)', w)
    # 3. avisos de estrellas: fuera de la isla no, el contador sí
    s=json.loads(await ev("""(()=>{ const o={}; player.pos.set(STN.X,STN_Y,STN.Z); __SH(30); __run(.5); o.chip=!ui('shChip').hidden; __SH(120.2); __run(.3); o.stn=!ui('sfNote').hidden; o.fell=SHW.isl.length>0;
      enterSpace('fly'); __run(.2); __SH(300.2); __run(.3); o.sp=!ui('sfNote').hidden; o.chip2=!ui('shChip').hidden; exitSpace(true); __run(.3); __SH(480.2); __run(.3); o.isl=!ui('sfNote').hidden; __SH(1000); __run(.3); return JSON.stringify(o); })()"""))
    ok(s['chip'] and not s['stn'] and s['fell'] and not s['sp'] and s['chip2'] and s['isl'], 'v295: en la estación y en el espacio no salen avisos de estrellas que caen en la isla (el contador 🌠 sí); en la isla, sí', s)
    # 4. pesca: al balde más cercano
    f=json.loads(await ev("""(()=>{ const o={}; o.n=PIER.buckets.length; const PB=PIER.buckets.filter(b=>b.pond); o.np=PB.length; const pr=PIER.rods.filter(r=>r.pond); o.near=pr.map(r=>{ player.pos.set(r.stand[0],r.Y,r.stand[1]); const b=myBucket(3.2); return b?b.pond:null; });
      const catchIt=()=>{ const F=player.fish; if(!F) return false; F.ph='bite'; F.t=0; for(let k=0;k<F.N;k++) reelFish(); __run(1.5,()=>!player.fish); return true; };
      const inv=()=>INV.reduce((n,S)=>n+(S&&S.k.startsWith('pz:')?S.n:0),0);
      const r=pr[0]; player.pos.set(r.stand[0],r.Y,r.stand[1]); fishBait=0; o.act=(pondActions()||[]).map(a=>a&&a.label); const i0=inv(); startFishing(r); const b=PIER.buckets[player.fish.b]; o.pb=b.pond; catchIt(); o.got=b.items.length; o.inv=inv()-i0; o.note=ui('toast').textContent;
      const small=FISH.find(x=>x.s===0).id; while(bucketUsed(b)<BUCKET_CAP) b.items.push(small); startFishing(r); o.full=[!!player.fish, ui('toast').textContent];
      openFishOv('bucket',b); o.bucketSell=[...ui('fishBody').querySelectorAll('button')].some(x=>x.textContent.startsWith('Vender')); closeFishOv(false);
      const V=FOR.gavin; player.pos.copy(b.pos); takeBucket(b); player.pos.set(V.fx,V.y,V.fz); __run(.2); o.gact=(pondActions()||[]).map(a=>a&&a.label); pondActions()[0].run(); o.gt=[ui('fishTitle').textContent, [...ui('fishTabs').querySelectorAll('button')].filter(x=>!x.hidden).map(x=>x.dataset.tab)];
      const c0=coins, btn=[...ui('fishBody').querySelectorAll('button')].find(x=>x.textContent.startsWith('Vender todo')); o.sellBtn=!!btn; btn&&btn.click(); o.sold=[b.items.length, coins-c0>0, V.flap>0]; closeFishOv(false);
      player.pos.set(V.x+40,V.y,V.z); camera.position.set(V.fx,V.y+2,V.fz); gavinTick(.05,1); gavinTick(.05,1); V.waveCD=0; player.pos.set(V.fx,V.y,V.fz); gavinTick(.05,1); gavinTick(.3,1.3); o.wave=[V.wave>0, +V.wings[1].rotation.z.toFixed(1)]; V.blinkT=-1; gavinTick(.02,2); o.blink=+V.eyes.scale.y.toFixed(2); gavinTick(.3,2.3); o.open=V.eyes.scale.y; gavinSnd('kiak'); gavinSnd('bell');
      o.plat=+(groundAt(V.x,V.z,V.y+.5)-V.y).toFixed(2); camera.position.set(V.fx,V.y+2,V.fz); const dk=sky.dayK; sky.dayK=0; gavinTick(.05,1); o.night=V.glow.visible && V.lamp.visible; sky.dayK=1; gavinTick(.05,1); o.day=!V.glow.visible; sky.dayK=dk; camera.position.set(V.x+200,V.y+5,V.z); gavinTick(.05,1); o.farHide=!V.g.visible && !V.glow.visible;
      player.pos.set(V.x,V.y,V.z+.1); o.gfar=(pondActions()||[]).map(a=>a&&a.label)[0]!=='Hablar con Gavin'; fishMode='shop'; openFishOv('shop'); o.tortuTabs=[...ui('fishTabs').querySelectorAll('button')].filter(x=>!x.hidden).length; closeFishOv(false); player.pos.copy(b.home); dropBucket(); b.o.position.copy(b.home); b.pos.copy(b.home);
      player.pos.set(b.pos.x+.3,b.pos.y,b.pos.z); o.bact=(pondActions()||[]).map(a=>a&&a.label);
      const pr0=PIER.rods.find(x=>!x.pond); const [sx,sz]=pW(...pr0.stand); player.pos.set(sx,PIER.Y,sz); startFishing(pr0); const b2=PIER.buckets[player.fish.b]; o.pier=!b2.pond; const n2=b2.items.length; catchIt(); o.pierGot=b2.items.length-n2;
      const b3=PB[2]; b3.items.length=0; player.pos.copy(b3.pos); takeBucket(b3); const r3=pr[0]; player.pos.set(r3.stand[0],r3.Y,r3.stand[1]); startFishing(r3); o.carried=player.fish.b===b3.i; catchIt(); o.carGot=b3.items.length; dropBucket();
      saveFish(); o.saved=JSON.parse(localStorage.getItem('mundoPelucheBaldes')).b.length; return JSON.stringify(o); })()"""))
    ok(f['n']==14 and f['np']==4 and f['near']==[True]*4, 'v295: 4 baldes nuevos en el estanque del bosque, uno junto a cada caña (14 en total)', f)
    ok(f['act'][0].startswith('Pescar con') and f['pb'] and f['got']==1 and f['inv']==0 and 'al balde' in f['note'], 'lo que pescas en el estanque cae en el balde de tu caña (no en tu inventario)', f)
    ok(not f['full'][0] and 'Tu balde está lleno' in f['full'][1], 'con el balde lleno sale el aviso «Tu balde está lleno» y no te deja pescar', f)
    ok(not f['bucketSell'] and f['gact'][0]=='Hablar con Gavin' and f['gact'][1]=='Dejar el balde' and f['gt'][0]=='Gavin, la gaviota del estanque' and f['gt'][1]==['sell','dex'], 'el balde ya no vende; llevas el balde con Gavin (la gaviota del puesto del estanque): «Hablar con Gavin» abre «Vender peces» y el catálogo', f)
    ok(f['sellBtn'] and f['sold']==[0,True,True] and f['gfar'] and f['tortuTabs']==5 and f['bact']==['Tomar el balde','Ver el balde (0/30)'], 'Gavin te compra todo lo del balde (aletea); Tortu sigue con sus 5 pestañas; junto a un balde del estanque: «Tomar el balde» y «Ver el balde»', f)
    ok(f['plat']==.1 and f['night'] and f['day'] and f['farHide'], 'el puesto de Gavin: la tarima se pisa, el farolito brilla de noche (de día no) y de lejos Gavin no se dibuja', f)
    ok(f['wave'][0] and f['wave'][1]>2 and f['blink']<.2 and f['open']==1, 'Gavin te saluda con el ala al acercarte y parpadea', f)
    ok(f['pier'] and f['pierGot']==1 and f['carried'] and f['carGot']==1 and f['saved']==14, 'en el muelle también va a su balde; si cargas un balde, va al tuyo; se guardan los 14', f)
    ok(not errs, 'sin errores en la página', errs[:3])
    await b.close()
  print('RESUMEN %d bien de %d'%(sum(RES),len(RES)))
import sys; asyncio.run(m())
