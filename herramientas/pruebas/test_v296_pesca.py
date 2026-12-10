# v296: minijuegos de la Luna Neón, etapa 5 parte 2 (idea de Roger): «Pesca de peluches»: caja de vidrio gigante junto a la Ciudad Láser llena de peluches;
# con la garra de la nave (prestada) los agarras (a veces se resbalan) y los sueltas en TU hoyo: animalitos 1, brillantes 3, dorados 5. Chocar le tira el peluche al otro.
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
    # 1. en la lista de minijuegos y en el mapa de la Luna Neón; adentro de la caja no hay adornos
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; o.ppi=PPI; o.pic=[!!MGQ_PIC.aros, !!MGQ_PIC.pesca]; o.how=[(window.__howtoCanvases('aros')||[]).length, (window.__howtoCanvases('pesca')||[]).length]; openMgq(); const b=[...ui('mgqList').children].find(b=>b.querySelector('b').textContent.includes('Pesca de peluches')); o.btn=b?[...b.querySelectorAll('button')].map(x=>x.textContent):[]; closeMgq();
      openMapBtn(); ui('mapMoon').click(); ui('mapMoonList').children[0].click(); drawMap(true); o.chips=[...ui('spmBar').querySelectorAll('.spm-chip')].map(c=>c.textContent); const v=LM.xy.get('pesca'); lmTap(v[0],v[1],true); __run(1.5); o.near=ppPlateNear(); o.lab=(spaceActions()[0]||{}).label;
      const F=ppFrame(SURF.S); o.block=[nbBlocked(SURF.S,lrDir(F,0,0)), nbBlocked(SURF.S,lrDir(F,60,0))]; return o; })())"""))
    ok(a['pic']==[True,True] and a['how']==[2,2] and a['btn']==['🙂 Tú solo','🤖 CPU','👥 Jugadores'] and '🧸Pesca de peluches' in a['chips'] and a['near'] and a['lab']=='🤖 Jugar contra la CPU' and a['block']==[True,False],
       'Pesca de peluches (y Atrapa aros) con su foto en el menú y sus dibujos de «cómo se juega»; en Jugar → Minijuegos y en el mapa de la Luna Neón (te lleva a su placa); en la caja no salen adornos', a)
    # 2. tú solo: nave garra prestada (derecha), agarrar con la garra, soltar en tu hoyo (+1 y sale otro), soltar en otro lado (se queda ahí), premio y récord
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}, G=AR.G[PPI]; mgqLocal(PPI,0,1); MENU_MG.a=-1; __run(12,()=>G.ph===3); o.st=[G.ph, PP.fly, myRk(), myRocket.ship&&myRocket.ship.kind, myRocket.flyHint, Object.values(PP.site.meshes).reduce((a,m)=>a+m.count,0)];
      const F=ppFrame(SURF.S), grab=i=>{ const w=ppWhere(F,G,i,new THREE.Vector3()); PP.p.set(w.x,8,w.z); PP.v.set(0,0,0); let t=0; while(!PP.hold && t<10){ t++; spaceActions()[0].run(); __run(2.2); } return PP.hold&&PP.hold.s; };
      const s0=grab(0); o.g1=[s0, G.pg[s0*4+1]]; const h=PP_HOLE[ppMyHole(G)]; PP.p.set(h[0],8,h[1]); __run(.3); o.lab=spaceActions()[0].label; spaceActions()[0].run(); __run(.3); o.sc=ppScore(myUid); o.gen=G.pg[s0*4];
      const s1=grab(1); PP.p.set(5,8,5); __run(.3); spaceActions()[0].run(); __run(1); o.drop=[G.pg[s1*4+1], G.pg[s1*4+2], G.pg[s1*4+3]]; o.hud=ui('arHud').textContent;
      __run(200,()=>G.ph===4); __run(.5); o.res=ui('arResText').textContent; o.coins=+ui('arResCoins').textContent.replace('+',''); o.rec=soloRecs()[soloKey(PPI,G)]; __run(8); o.after=[SP.mode, PP.fly, AR.me.a, myRk()]; return o; })())"""))
    ok(a['st'][:5]==[3,True,'v:garra','garra',False] and a['st'][5]==40 and a['g1'][1]==0 and a['lab']=='🫳 Soltar' and a['sc']==1 and a['gen']==1 and a['drop'][0]==-1 and abs(a['drop'][1]-5)<1 and '🧸 1' in a['hud'] and 'Puntos: 1' in a['res'] and a['coins']>=3 and a['rec']==1 and a['after']==['walk',False,-1,''],
       'tú solo: con la nave garra agarras un peluche, en tu hoyo da puntos y sale otro; soltado en otro lado se queda ahí; premio, récord y de vuelta a la placa', a)
    # (v299) la placa es como las de la isla (dorada, con su costura y el triangulito), no se entierra ni flota; la caja de la Pesca llega hasta el suelo por todos lados
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; if(!lrOnMoon()){ enterSpace('walk',{P:NEON, d:new THREE.Vector3(0,1,0)}); __run(1); } ppSite(SURF.S); const G=PP.site.g; const pm=[]; G.traverse(m=>{ if(m.isMesh && Array.isArray(m.material) && m.material.some(x=>x.map===padTex)) pm.push(m); }); o.placa=pm.length===1; if(pm[0]){ const m=pm[0], F=ppFrame(SURF.S), x=PP_PL.x, z=PP_PL.z; let ok=true; for(let k=0;k<12;k++){ const a=k/12*6.283; if(lrGround(F,x+Math.cos(a)*1.1,z+Math.sin(a)*1.1)>m.userData.top-.02) ok=false; if(lrGround(F,x+Math.cos(a)*1.1,z+Math.sin(a)*1.1)<m.userData.low) ok=false; } o.placaSuelo=ok; } let base=null; G.traverse(m=>{ if(m.isMesh && m.geometry.type==='BoxGeometry' && m.geometry.parameters.width>2*PP_HALF) base=m; }); o.caja=!!base && base.geometry.parameters.height>=-(ppFrame(SURF.S).low); return o; })())"""))
    ok(a['placa'] and a.get('placaSuelo') and a['caja'], 'la placa es como las de la isla y está bien puesta sobre el suelo (y la caja no flota)', a)
    # 3. contra la CPU: juntan peluches; chocar te tira el que llevas; su nave se ve derecha (como la tuya)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}, G=AR.G[PPI]; cpuStart(PPI,3,2); __run(12,()=>G.ph===3); __run(50); for(let i=0;i<4;i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); }
      o.bots=cpuBots().map(r=>ppScore(r.uid)); o.up=cpuBots().map(r=>{ const R=remoteRockets.get(r); return !!(R && R.g.visible && R.ship && R.ship.kind==='garra' && !R.flyHint); });
      const F=ppFrame(SURF.S); let s=-1; for(let i=0;i<PP_N;i++) if(G.pg[i*4+1]===-1){ s=i; break; } PP.hold={s, g:G.pg[s*4], t:performance.now()}; ppAct(G,myUid,1,s,G.pg[s*4],0); const b=cpuBots()[0]; PP.p.copy(b.pp.p).add(new THREE.Vector3(2,0,0)); PP.bumpT=0; __run(.05); o.lost=[!PP.hold, G.pg[s*4+1]];
      PP.v.set(0,0,0); PP.bv.set(0,0,0); __run(.3); const pr=spacePresence(); onPeers({peers:[{peer:'X', presence:{p:[0,0,0], n:'Remo', id:'~~remo98', sp:pr.sp, rs:'v:garra', az:[PPI,2]}}]}); for(let i=0;i<6;i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); }
      const rr=remoteRockets.get([...mp.remotes.values()].find(r=>uidOf(r)==='~~remo98')); o.ang=rr?+rr.g.quaternion.angleTo(myRocket.g.quaternion).toFixed(3):null; o.flat=rr?rr.flyHint:null; onPeers({peers:[]});
      __run(200,()=>G.ph===4); __run(.5); o.rank=!ui('arResRank').hidden && ui('arResRank').textContent.includes('🧸'); __run(8); return o; })())"""))
    ok(sum(a['bots'])>0 and all(a['up']) and a['lost']==[True,-1] and a['ang'] is not None and a['ang']<.05 and a['flat']==False and a['rank'],
       'contra la CPU: sus naves juntan peluches y se ven derechas; si te chocan se te cae el peluche; lugares con sus puntos', a)
    # 4. con jugadores: el líder decide (agarrar, no dos a la vez, entregar) y los demás copian
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}, G=AR.G[PPI]; cpuEnd(); AR.me.a=-1; AR.me.st=0; Object.assign(G,{ph:3, ms:PP_DUR-5000, gid:'pp1', pl:[myUid,'~~amiga5'], el:[], sd:5}); ppNew(G);
      const peer=az=>onPeers({peers:[{peer:'Y', presence:{p:[0,0,0], n:'Amiga', id:'~~amiga5', az}}]});
      peer([PPI,2,1,1,3,0,0]); __run(.1); ppLead(G); o.h=G.pg[3*4+1]; peer([PPI,2,2,1,4,0,0]); __run(.1); ppLead(G); o.two=G.pg[4*4+1]; PP.act=[1,1,3,0,0]; ppLead(G); o.mine=G.pg[3*4+1];
      peer([PPI,2,3,3,3,0,0]); __run(.1); ppLead(G); o.sc=[G.ps[0],G.ps[1], G.pg[3*4]]; PP.act=null;
      const r=[...mp.remotes.values()].find(r=>uidOf(r)==='~~amiga5'), pp=[]; for(let i=0;i<PP_N;i++) pp.push(2,-1,9999,9999); pp.push(4,6); parseArena(r,{az:[PPI,2], ag:{a:PPI, ph:3, ms:9000, gid:'pp2', pl:[myUid,'~~amiga5'], el:[], pp}}); AR.recvAt[PPI]=-1; arFollow(PPI,'~~amiga5'); o.f=[G.pg[0], G.ps[0], G.ps[1], G.ppGid];
      onPeers({peers:[]}); Object.assign(G,{ph:0, ms:-1, pl:[], el:[]}); return o; })())"""))
    ok(a['h']==1 and a['two']==-1 and a['mine']==1 and a['sc']==[0,1,1] and a['f']==[2,4,6,'pp2'], 'con jugadores: el líder da el peluche al primero, uno a la vez, cuenta lo entregado y los demás copian', a)
    # 5. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Pesca de peluches'), txl('🫳 Soltar'), txl('🧸 3 · 2º lugar · Tu hoyo: 🔴 · 1:30')]; I18N.set('es'); return r; })())"""))
    ok(a==['Plush Fishing','🫳 Drop','🧸 3 · 2nd place · Your hole: 🔴 · 1:30'], 'en inglés', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
