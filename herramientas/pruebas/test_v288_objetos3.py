# v288: pelota para tu mascota (te la trae; sin mascota regresa rodando), varita de chispitas (estrellitas), cajita musical y trompetita
# (8 notas en la pantalla o teclas 1–8; tus amigos las escuchan). También en el modo libre.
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
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.EH=id=>{ if(!id){ holding=false; applyHeld(); renderHotbar(); return; } if(!wardrobe.own.includes('es_'+id)) wardrobe.own.push('es_'+id); const k=espKey(id); let i=INV.findIndex(S=>S&&S.k===k); if(i<0){ INV[0]={k,n:1}; i=0; } else if(i>=INV_BAR){ const t=INV[0]; INV[0]=INV[i]; INV[i]=t; i=0; } invChanged(); selectedSlot=i; holding=true; applyHeld(); renderHotbar(); }; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); petsUpdate(.05,t); } }; wardrobe.own.push('es_pelota','es_chispitas','es_cajita','es_trompeta'); return 1; })()""")
    put=lambda id_: ev("EH('%s'); applyOutfit(plush,wardrobe.eq); player.pos.set(30,terrainH(30,30),30); player.vel.set(0,0,0); player.vy=0; player.grounded=true; player.facing=0; __run(.2); 1"%id_)
    # 1) pelota sin mascota: regresa rodando
    await put('pelota')
    a=json.loads(await ev("""(()=>{ const o={}; o.a=espAction().label; espUse(); o.a2=espAction(); let far=0, sts=new Set(); __run(6,()=>{ const B=ESPP.L.find(q=>q.own==='me'); if(B){ sts.add(B.st); far=Math.max(far,Math.hypot(B.x-player.pos.x,B.z-player.pos.z)); } });
      o.far=+far.toFixed(1); o.sts=[...sts]; o.back=!ESP.ballOut && !ESPP.L.length; o.a3=espAction().label; o.seq=espPres()[9]; return JSON.stringify(o); })()"""))
    ok(a['a']=='🎾 Lanzar pelota' and a['a2']['disabled'] and 4<a['far']<12 and 'back' in a['sts'] and a['back'] and a['a3']=='🎾 Lanzar pelota' and a['seq']==1, 'pelota: la lanzas, rebota y, si no traes mascota, regresa rodando a ti', a)
    # 2) con mascota: va por ella y te la trae
    c=json.loads(await ev("""(()=>{ const o={}; pets.own.push('pt_pollito'); pets.eq='pt_pollito'; __run(1.5); o.pet=!!myPet.inst; espUse(); let sts=new Set(), near=9; __run(9,()=>{ const B=ESPP.L.find(q=>q.own==='me'); if(B){ sts.add(B.st); if(B.st==='rest'||B.st==='fly') near=Math.min(near,Math.hypot(myPet.inst.x-B.x,myPet.inst.z-B.z)); } else return true; });
      o.sts=[...sts]; o.near=+near.toFixed(2); o.back=!ESP.ballOut; o.petD=+Math.hypot(myPet.inst.x-player.pos.x,myPet.inst.z-player.pos.z).toFixed(1); pets.eq=''; __run(.2); return JSON.stringify(o); })()"""))
    ok(c['pet'] and 'carry' in c['sts'] and 'back' not in c['sts'] and c['back'] and c['petD']<3, 'con tu mascota: corre por la pelota, la agarra con la boca y te la trae', c)
    # 3) varita de chispitas
    await put('chispitas')
    d=json.loads(await ev("""(()=>{ const o={}; o.a=espAction().label; espUse(); o.a2=espAction().label; yaw=Math.PI; keys.KeyW=true; __run(1.5); keys.KeyW=false; o.n=ESPS.L.length; o.im=ESPS.im.count; o.vis=plush.userData.espRig.spk.visible; o.eo=espPres()[10];
      espUse(); __run(2); o.off=ESPS.L.length===0 && !plush.userData.espRig.spk.visible; return JSON.stringify(o); })()"""))
    ok(d['a']=='✨ Sacar varita' and d['a2']=='✨ Guardar varita' and d['n']>15 and d['im']>=d['n']-10 and d['vis'] and d['eo']==1 and d['off'], 'varita de chispitas: al moverla deja estrellitas (un solo dibujo); al guardarla se acaban', d)
    # 4) cajita musical: 8 notas en la pantalla y con teclado
    await put('cajita')
    e=json.loads(await ev("""(()=>{ const o={}; o.a=espAction().label; espUse(); __run(.1); const el=document.getElementById('espNotes'); o.ui=!!el && !el.hidden; o.btn=el?el.querySelectorAll('button').length:0; o.lbl=el?[...el.querySelectorAll('b')].map(b=>b.textContent).join(' '):''; o.nums=el?el.querySelectorAll('small').length:-1;
      el.querySelector('[data-n="4"]').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})); o.s1=ESP.ns; espPlay(2); o.s2=ESP.ns; o.last=ESP.nq[ESP.nq.length-1][1]; const n0=ESP.ns; document.body.dispatchEvent(new KeyboardEvent('keydown',{code:'Digit6',bubbles:true})); o.nokey=ESP.ns===n0;
      o.float=ESPN.L.length; o.box=plush.userData.espRig.box.visible; o.mn=espPresN(); o.eo=espPres()[11]; espUse(); __run(.1); o.hid=el.hidden; o.slot2=true; return JSON.stringify(o); })()"""))
    ok(e['a']=='🎵 Sacar cajita musical' and e['ui'] and e['btn']==8 and e['lbl']=='Do Re Mi Fa Sol La Si Do' and e['s1']==1 and e['s2']==2 and e['nokey'] and e['nums']==0 and e['last']==2 and e['float']==2 and e['box'] and e['mn']==[[1,4],[2,2]] and e['eo']==1,
       'cajita musical: sale la filita de 8 notas (sin numeritos); cada nota suena y sale una notita; las teclas no tocan notas', e)
    ok(e['hid'] and e['slot2'], 'al guardarla se va la filita', e)
    # 5) trompetita
    await put('trompeta')
    f=json.loads(await ev("""(()=>{ const o={}; o.a=espAction().label; espUse(); __run(.1); for(let n=0;n<8;n++) espPlay(n); o.ns=ESP.nq.length; o.tru=plush.userData.espRig.tru.visible; espUse(); __run(.1); o.off=!plush.userData.espRig.tru.visible; return JSON.stringify(o); })()"""))
    ok(f['a']=='🎺 Sacar trompetita' and f['ns']==8 and f['tru'] and f['off'], 'trompetita: la sacas, tocas las 8 notas y la guardas', f)
    # 6) tus amigos
    g=json.loads(await ev("""(()=>{ const o={}; const RU=()=>updateRemotes(.05,clock.elapsedTime); const r=makeRemote(2,'Ana'); r.uid='x1'; r.pos.set(player.pos.x+3,player.pos.y,player.pos.z); r.target.copy(r.pos); r.facing=0; mp.remotes.set('x1',r);
      applyOutfit(r.obj,parseOutfit(['es_pelota'])); const z=[0,0,0,0,0,0,0,0,0]; espParse(r,{eo:[...z,0,0,0]}); __run(.1,RU); espParse(r,{eo:[...z,1,0,0]}); __run(.1,RU); o.ball=ESPP.L.some(q=>q.own==='x1');
      applyOutfit(r.obj,parseOutfit(['es_trompeta'])); espParse(r,{eo:[...z,1,0,1], mn:[[5,0]]}); __run(.1,RU); const n0=ESPN.L.length; espParse(r,{eo:[...z,1,0,1], mn:[[5,0],[6,3],[7,5]]}); __run(.1,RU); o.notes=ESPN.L.length-n0; o.tru=r.obj.userData.espRig.tru.visible;
      applyOutfit(r.obj,parseOutfit(['es_chispitas'])); espParse(r,{eo:[...z,1,1,0]}); __run(.6,RU); o.spk=r.obj.userData.espRig.spk.visible; espParse(r,{eo:[0,0,0,0,0,0,0,0,0]}); o.old=r.eoInst===false && r.eoSpk===false;
      mp.remotes.delete('x1'); scene.remove(r.obj); __run(4); return JSON.stringify(o); })()"""))
    ok(g['ball'] and g['notes']==2 and g['tru'] and g['spk'] and g['old'], 'tus amigos ven tu pelota, escuchan tus notas (solo las nuevas) y ven tu trompetita y tu varita', g)
    # 7) Cubito
    k=json.loads(await ev("""(()=>{ const o={}; wardrobe.eq.body='av_cubo'; EH('chispitas'); applyOutfit(plush,wardrobe.eq); ESP.spk=false; espUse(); __run(.3); const R=plush.userData.espRig; o.star=R.spk.children[1].geometry===espGeo('kstar'); o.fist=plush.userData.cb.hands.some(h=>h.scale.y<.9); espUse();
      EH('trompeta'); applyOutfit(plush,wardrobe.eq); espUse(); __run(.2); o.ktru=plush.userData.espRig.tru.children[0].geometry===espGeo('kbox'); espUse(); delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); __run(.2); return JSON.stringify(o); })()"""))
    ok(k['star'] and k['fist'] and k['ktru'], 'con el Cubito: varita con estrella de cubitos y trompetita de cubitos, agarradas con el puño', k)
    # 8) modo libre
    await ev("EH('cajita'); applyOutfit(plush,wardrobe.eq); state='play'; freeEnter(); 1"); await pg.wait_for_timeout(2500)
    h=json.loads(await ev("""(()=>{ const o={}; o.on=FREE.on; o.a=(espAction()||{}).label; espUse(); espPlay(2); o.ns=ESP.ns>0; espUse(); return JSON.stringify(o); })()"""))
    ok(h['on'] and h['a']=='🎵 Sacar cajita musical' and h['ns'], 'en el modo libre también se puede tocar', h)
    l=json.loads(await ev("""(()=>{ I18N.set('en'); const o=['Pelota para tu mascota','Varita de chispitas','Cajita musical','Trompetita','🎾 Lanzar pelota','🎵 Sacar cajita musical'].map(s=>I18N.t(s)); I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(l==['Ball for your pet','Sparkle wand','Music box','Little trumpet','🎾 Throw ball','🎵 Take out music box'], 'en inglés', l)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
