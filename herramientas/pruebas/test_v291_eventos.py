# v291 (ronda E): 6 biomas nuevos (tela, flores, otoño, juguetes, playa tropical y noche de luciérnagas; un solo bioma por planeta)
# y los eventos con el reloj: volcán (piedras de volcán), aurora (quieto 5 s = monedas), géiseres (te lanzan), lluvia de meteoritos
# (fragmentos en los cráteres) y el planeta dorado del día. Los botones de acción con su dibujito.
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
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if await fuentes(r): return
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    # el reloj de los eventos avanza con el juego (y se puede adelantar)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; };
      const RN0=Date.now(), c0=clock.elapsedTime; window.__toff=0; Date.now=()=>RN0+(clock.elapsedTime-c0)*1000+window.__toff*1000;
      window.__phase=(P,W,salt,x)=>{ const w=evWin(P,W,salt); __toff+=x-w.x; return Math.round(evWin(P,W,salt).x); };
      window.__all=()=>{ const L=[]; for(let i=-4;i<=4;i++) for(let j=-4;j<=4;j++) for(let k=-4;k<=4;k++){ const P=planetAt(i,j,k); if(P) L.push(P); } return L; };
      window.__find=f=>__all().find(P=>P.R>8000 && P.R<40000 && (surfPrep(P),f(P)));
      window.__dry=(P,seed)=>{ const q=new THREE.Vector3(), R=rngOf(seed||5); for(let i=0;i<5000;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); if(liquidR(P,q)<surfBase(P,q)-3) return q.clone(); } return q.clone(); };
      window.__walk=(P,d)=>{ if(SP.on) exitSpace(true); ATM.k=0; ATM.ph=''; enterSpace('walk',{P,d}); __run(1); return SURF.S; }; return 1; })()""")
    # 1. biomas nuevos: salen seguido, cada planeta con uno solo; sus adornos y telas se arman sin errores
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=__all(), cnt={}; L.forEach(P=>cnt[P.type]=(cnt[P.type]||0)+1); const out={n:L.length, cnt:PT_NEW.map(t=>cnt[t]||0), old:PT_LIST.length, bad:[]};
      for(const t of PT_NEW){ try{ groundTex(t); planetTex(L.find(P=>P.type===t)); const P=L.find(P=>P.type===t), S=makeSurf(P); let n=0; for(const k in AD[t].m){ const m=adMolde(t,k,1); if(m.G[0]&&m.G[1]) n++; } if(n<8) out.bad.push(t+':'+n);   // v316: los moldes de AD
       
        if(!STY[t] || !STY[t].lq || !CRIT_THEME[t] || !PART_K[PTYPES[t].part] || !STY_ZC[t]) out.bad.push(t+':datos'); }catch(e){ out.bad.push(t+':'+e.message); } }
      out.types=new Set(L.map(P=>typeof P.type)).size; return out; })())"""))
    ok(all(c>=6 for c in a['cnt']) and a['old']==22 and not a['bad'] and a['types']==1, 'biomas nuevos (tela, flores, otoño, juguetes, playa, luciérnagas): salen seguido, uno por planeta, con sus adornos, telas, líquidos y criaturas', a)
    # 2. el volcán: está en el relieve (se ve desde el espacio igual que al bajar); hace erupción con el reloj; deja piedras que se recogen
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=__all(); const lava=L.filter(P=>P.type==='lava' && (surfPrep(P),true)), wv=lava.filter(P=>P.rf.vol).length, roca=L.filter(P=>P.type==='roca'&&(surfPrep(P),P.rf.vol)).length, otros=L.filter(P=>P.type!=='lava'&&P.type!=='roca'&&(surfPrep(P),P.rf&&P.rf.vol)).length;
      const P=__find(P=>P.type==='lava' && P.rf.vol), V=P.rf.vol, vd=new THREE.Vector3(V[0],V[1],V[2]), e=new THREE.Vector3(1,0,0).addScaledVector(vd,-vd.x).normalize();
      const rim=reliefAt(P,vd.clone().applyAxisAngle(e,V[3]*.11)), foot=reliefAt(P,vd.clone().applyAxisAngle(e,V[3]*1.5)), crater=reliefAt(P,vd);
      __phase(P,EV_VOL,31,140); const S=__walk(P,vd.clone().applyAxisAngle(e,V[3]*1.4)); __run(2);
      const o={lava:lava.length, wv, roca, otros, alto:Math.round(rim-foot), crater:Math.round(rim-crater), on:!!(EV.vw&&EV.vw.on), glow:EV.vol.glow.visible, rocas:EV.vol.fnt.count, hud:EV.hud, piedras:EV.all.filter(i=>i.k==='volcan').length};
      const it=EV.all.find(i=>i.k==='volcan'); SP.pos.copy(S.c).addScaledVector(it.d,surfR(S,it.d)); SP.vel.set(0,0,0); __run(.6); const ac=evAction(); o.label=ac&&ac.label; o.icon=ac&&pactIcon(ac);
      const n0=invCount('volcan'); ac.run(); __run(.6); o.got=invCount('volcan')-n0; o.again=EV.all.some(i=>i.id===it.id); EV.scan=0; __run(.6); o.again2=EV.all.some(i=>i.id===it.id);
      __phase(P,EV_VOL,31,1100); for(let k=0;k<3 && evWin(P,EV_MET,77).x<900;k++) __toff+=1200; __run(1); o.off=!EV.vw.on; PCV.hint=null; o.hudOff=evHudTxt(SURF.S); o.glowOff=EV.vol.glow.visible; return o; })())"""))
    ok(a['wv']==a['lava'] and a['roca']>0 and a['otros']==0 and a['alto']>100 and a['crater']>30 and a['on'] and a['glow'] and a['rocas']>5 and a['hud'].startswith(' · 🌋') and a['piedras']>=3
       and a['label']=='Recoger piedra de volcán' and a['icon']=='volcan' and a['got']==1 and not a['again'] and not a['again2'] and a['off'] and not a['glowOff'] and '⏱' in a['hudOff'],
       'volcán: en todos los planetas de lava (y algunos de roca), con cráter; hace erupción con el reloj, deja piedras que recoges una vez (botón con su dibujo); después avisa cuánto falta', a)
    # 3. lluvia de meteoritos: caen, dejan cráteres con fragmentos; se acaban un rato después
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__find(P=>P.type==='bosque'); __phase(P,EV_MET,77,40); const S=__walk(P,__dry(P,3)); let inc=0; for(let tr=0; tr<8 && !inc; tr++){ if(tr){ __toff+=EV_MET.per; __phase(P,EV_MET,77,40); EV.scan=0; } __run(30,()=>{ if(EV.inc.length) inc++; }); }
      const o={hud:EV.hud, frag:EV.all.filter(i=>i.k==='meteo').length, inc, cr:EV.cr.count, vis:EV.mv.some(m=>m.o.visible)||inc>0};
      const it=EV.items.find(i=>i.k==='meteo'); if(it){ SP.pos.copy(S.c).addScaledVector(it.d,surfR(S,it.d)); SP.vel.set(0,0,0); __run(.6); const ac=evAction(); o.label=ac&&ac.label; o.icon=ac&&pactIcon(ac); const n0=invCount('meteo'); ac.run(); o.got=invCount('meteo')-n0; }
      __phase(P,EV_MET,77,400); EV.scan=0; __run(.6); o.after=EV.all.length>0 && EV.hud.includes('☄'); __phase(P,EV_MET,77,1000); EV.scan=0; __run(.6); o.gone=EV.all.length===0 && !EV.hud.includes('☄');
      return o; })())"""))
    ok(a['hud'].startswith(' · ☄') and a['frag']>=2 and a['inc']>0 and a['cr']>0 and a.get('label')=='Sacar fragmento de meteorito' and a.get('icon')=='meteoro' and a.get('got')==1 and a['after'] and a['gone'],
       'lluvia de meteoritos: caen cerca de ti, dejan cráteres con fragmentos que sacas; quedan un rato y luego se acaban', a)
    # 4. géiseres y aurora (en hielo): el chorro te lanza alto; quieto 5 s mirando la aurora = 30 monedas una vez al día
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__find(P=>P.type==='hielo'); __phase(P,EV_AUR,53,30); if(evWin(P,EV_MET,77).x<900) __toff+=900; const S=__walk(P,__dry(P,9)); __run(.6); const g=EV.gey[0]; const o={gey:EV.gey.length};
      if(g){ SP.pos.copy(S.c).addScaledVector(g.d,surfR(S,g.d)); SP.vel.set(0,0,0); let mh=0; __run(16,()=>{ mh=Math.max(mh,SP.hv); }); o.maxH=Math.round(mh); }
      { const d=SP.pos.clone().sub(S.c).normalize(), t=new THREE.Vector3(1,0,0).addScaledVector(d,-d.x).normalize(); const w=d.clone().addScaledVector(t,40/S.R).normalize(); SP.pos.copy(S.c).addScaledVector(w,surfR(S,w)); SP.hv=0; SP.vy=0; __run(1); }
      const sv=evLoad(); sv.au={d:'',k:[]}; const c0=coins; EV.still=0; EV.auDone=false; let hudQ=''; __run(7,i=>{ SP.vel.set(0,0,0); if(i===10) hudQ=EV.hud; }); o.coins=coins-c0; o.hudQ=hudQ; o.aur=EV_AURM.visible;
      const c1=coins; stick.y=-1; __run(.5); stick.y=0; __run(6,()=>{ SP.vel.set(0,0,0); }); o.again=coins-c1; sv.au={d:today(),k:['a','b','c']}; EV.still=0; EV.auDone=false; stick.y=-1; __run(.5); stick.y=0; const c2=coins; __run(6,()=>{ SP.vel.set(0,0,0); }); o.tope=coins-c2; o.hudT=evHudTxt(SURF.S); sv.au={d:'',k:[]}; return o; })())"""))
    ok(a['gey']>0 and a.get('maxH',0)>10 and a['coins']==30 and a['again']==0 and a['tope']==0 and a['aur'] and ('aurora' in a['hudQ']),
       'géiseres: el chorro te lanza por los aires; aurora: cortinas en el cielo y 30 monedas por mirarla quieto (una vez al día)', a)
    # 5. planeta dorado: el mismo para todos (sale de la fecha), 200 monedas la primera vez del día; brilla desde el espacio y sale en el mapa
    a=json.loads(await ev("""JSON.stringify((()=>{ const G=evGoldP(), day=evDay(); EV.goldDay=-1; const G2=evGoldP(); const L=[]; for(let i=-2;i<=2;i++) for(let j=-2;j<=2;j++) for(let k=-2;k<=2;k++){ const P=planetAt(i,j,k); if(P) L.push(P); }
      const o={same:G===G2 && G===L[hash3(day,7,11)%L.length], home:!!G.home}; __phase(G,EV_MET,77,1500); exitSpace(true); const c0=coins; enterSpace('walk',{P:G,d:__dry(G,4)}); __run(3); o.got=coins-c0; o.hud=EV.hud; const c1=coins; exitSpace(true); enterSpace('walk',{P:G,d:__dry(G,4)}); __run(3); o.again=coins-c1;
      exitSpace(true); enterSpace('fly'); SP.pos.copy(G.c).add(new THREE.Vector3(G.R*2.5,G.R,G.R*2.5)); myRocket.g.position.copy(SP.pos); spCheckT=0; __run(1.2); o.halo=EV.halos.some(s=>s.visible && s.position.distanceTo(G.c)<1); o.icons=evIcons(G); o.svg=['volcan','meteoro','espacio','estrella'].every(k=>!!EMI_SVG[k]); exitSpace(true); return o; })())"""))
    ok(a['same'] and not a['home'] and a['got']==200 and a['again']==0 and '✨' in a['hud'] and a['halo'] and 'estrella' in a['icons'] and a['svg'],
       'planeta dorado: igual para todos, 200 monedas la primera vez del día; brilla desde el espacio y tiene su estrella en el mapa', a)
    # 6. lo mismo para todos: dos jugadores (dos copias del planeta) calculan los mismos géiseres, meteoritos y horarios
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__find(P=>P.type==='oceano'||P.type==='playa'||P.type==='pantano'), A=makeSurf(P), B=makeSurf(P), d=__dry(P,2); const ga=evGeyScan(A,d).map(g=>g.d.toArray().map(x=>x.toFixed(6)).join()), gb=evGeyScan(B,d).map(g=>g.d.toArray().map(x=>x.toFixed(6)).join());
      __phase(P,EV_MET,77,200); const ma=[], mb=[], ia=[], ib=[]; evMetScan(A,d,ma,ia); evMetScan(B,d,mb,ib); return {gey:ga.length, sameG:ga.join('|')===gb.join('|'), met:ma.length, sameM:ma.map(i=>i.id).join()===mb.map(i=>i.id).join(), win:evWin(A,EV_VOL,31).cyc===evWin(B,EV_VOL,31).cyc}; })())"""))
    ok(a['gey']>0 and a['sameG'] and a['met']>0 and a['sameM'] and a['win'], 'todos en la sala ven lo mismo: los géiseres, los meteoritos y los horarios salen del planeta y del reloj', a)
    # 7. vender: el Topo y el Michi galáctico compran las piedras de volcán y los fragmentos
    a=json.loads(await ev("""JSON.stringify((()=>{ return {v:ITEMS.volcan.sell, m:ITEMS.meteo.sell, stack:itStack('volcan')&&itStack('meteo'), who:IT_SELL_WHO.volcan===IT_SELL_WHO.polvo, stn:stnSell.toString().includes("'volcan','meteo'"), topo:renderMineOv.toString().includes("'volcan','meteo'"), ic:/svg/.test(ITEMS.volcan.icon)&&/svg/.test(ITEMS.meteo.icon), mod:itModel('volcan').children.length>0&&itModel('meteo').children.length>0}; })())"""))
    ok(a['v']==25 and a['m']==35 and a['stack'] and a['who'] and a['stn'] and a['topo'] and a['ic'] and a['mod'], 'piedras de volcán (25) y fragmentos de meteorito (35): se juntan en el inventario y se venden al Topo y al Michi galáctico', a)
    # 8. rendimiento: con el volcán en erupción y la lluvia de meteoritos, los eventos tardan poquito por cuadro
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__find(P=>P.type==='lava' && P.rf.vol), V=P.rf.vol, vd=new THREE.Vector3(V[0],V[1],V[2]), e=new THREE.Vector3(1,0,0).addScaledVector(vd,-vd.x).normalize(); __phase(P,EV_VOL,31,100); __phase(P,EV_MET,77,100);
      const S=__walk(P,vd.clone().applyAxisAngle(e,V[3]*1.3)); __run(3); const t0=performance.now(); for(let i=0;i<200;i++){ clock.elapsedTime+=.05; evTick(.05,clock.elapsedTime); } const ms=(performance.now()-t0)/200;
      const calls=__draw(); exitSpace(true); return {ms:+ms.toFixed(3), calls}; })())"""))
    ok(a['ms']<.6 and a['calls']<230, 'rendimiento: los eventos cuestan poquito por cuadro (con volcán y meteoritos a la vez)', a)
    # 10. (v292) límite de 15 fragmentos y 15 piedras al día; lluvias cada hora
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__find(P=>P.type==='bosque'); __phase(P,EV_MET,77,120); const S=__walk(P,__dry(P,3)); __run(1.5); const o={per:EV_MET.per, frag:EV.all.filter(i=>i.k==='meteo').length};
      const it=EV.items.find(i=>i.k==='meteo'); SP.pos.copy(S.c).addScaledVector(it.d,surfR(S,it.d)); SP.vel.set(0,0,0); __run(.4); const sv=evLoad(); evCnt('meteo'); sv.cn.meteo=14; let note=''; const fn=flashNote; flashNote=m=>{ note=String(m); }; evAction().run(); flashNote=fn; o.nota=note; o.cuenta=evCnt('meteo');
      const it2=EV.items.find(i=>i.k==='meteo'); if(it2){ SP.pos.copy(S.c).addScaledVector(it2.d,surfR(S,it2.d)); __run(.4); const a2=evAction(); o.lim=a2&&a2.label; o.apagado=!!(a2&&a2.disabled); } sv.cn.meteo=0; I18N.set('en'); o.en=[txl('Fragmentos de hoy: 7/15'),txl('Ya juntaste tus 15 fragmentos de hoy (vuelve mañana)')]; I18N.set('es'); return o; })())"""))
    ok(a['per']==3600 and a['nota'].endswith('Fragmentos de hoy: 15/15') and a['cuenta']==15 and a.get('lim')=='Ya juntaste tus 15 fragmentos de hoy (vuelve mañana)' and a.get('apagado') and a['en']==['Fragments today: 7/15','You already collected your 15 fragments today (come back tomorrow)'],
       'límite del día: 15 fragmentos (y 15 piedras); al recoger dice cuántos llevas; lluvias de meteoritos cada hora', a)
    # 9. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=['tela','flores','otoño','juguetes','playa tropical','noche de luciérnagas','Piedra de volcán','Fragmento de meteorito','Recoger piedra de volcán','Sacar fragmento de meteorito','🌋 ¡Volcán en erupción!','☄ ¡Lluvia de meteoritos!','🌌 ¡Aurora! Quédate quieto','💦 Géiser','✨ ¡Planeta dorado!','¡Qué bonita aurora!'].map(t=>txl(t)); I18N.set('es'); return r; })())"""))
    ok(a==['fabric','flowers','autumn','toys','tropical beach','firefly night','Volcano rock','Meteorite fragment','Pick up volcano rock','Dig out meteorite fragment','🌋 Volcano erupting!','☄ Meteor shower!','🌌 Aurora! Stand still','💦 Geyser','✨ Golden planet!','What a pretty aurora!'], 'en inglés', a)
    e=[x for x in errs if 'WebGL' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
