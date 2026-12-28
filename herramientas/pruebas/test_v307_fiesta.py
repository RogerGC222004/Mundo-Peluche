# v307: 🎉 Modo fiesta (idea de Roger). Tablero por turnos: el dado se golpea saltando, casillas azul/roja/sorpresa/tienda, Botón dorado (20 monedas azules),
# bifurcación, objetos, 5 minijuegos con ruleta (todos contra todos o azules contra rojos), final con premios extra, podio y premio en monedas amarillas
# (contra puros bots: la mitad y solo 3 partidas al día). Con amigos: sala de fiesta, el anfitrión manda la partida, si alguien se va juega un bot por él
# y si se va el anfitrión sigue otra persona. La parte de un jugador usa un reloj de mentira (rápida); la de red usa dos ventanas con una sala de mentira.
# v308: el botón está en la pantalla de Jugar; en cada momento solo salen los controles que se usan (Saltar en tu turno del dado; joystick y/o Saltar según el minijuego).
# v309: caminan por el camino con el número que va bajando, cámara siempre del mismo lado, marcador a la derecha con fotos, «Ver tablero» y pradera en vez de mar.
# v310 (Ronda 3): más lento contra la CPU, casillas ⭐ de evento y 🎲 de duelo (con apuesta y minijuegos de duelo), objetos Cambiazo, Escudo y Doble.
# v310: orden al empezar con los dados (empates vuelven a tirar), gestos mientras esperas y resumen de cada ronda.
# v310: reacciones de los peluches, monedas que flotan, confeti, fuegos artificiales y música propia.
# v309: 8 minijuegos (Canasta de frutas, ¡Al número!, Barredora, Globo, Memoria con plataformas, Cojines musicales, Pinta el piso, Plataformas flotantes).
import asyncio, os, json, time
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes
REAL=open('threerepo/build/three.min.js').read()
JUEGO=os.environ.get('JUEGO','/home/claude/mundo-peluche.html')
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(JUEGO).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
BUS=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'test_real_mp.py')).read().split('BUS = """')[1].split('"""')[0]
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    async def route(r):
      if await fuentes(r): return
      u=r.request.url
      if u.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    errs=[]
    async def open_(ctx,name,color,bus=False):
      pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(name+': '+str(e)[:300]))
      if bus: await pg.add_init_script(BUS)
      await pg.add_init_script("localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
      await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000)
      await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
      await pg.evaluate("s=>__T.ev(s)", "profile.name='%s'; profile.color=%d; 1"%(name,color))
      return pg
    # ======== un jugador (contra bots), con reloj de mentira ========
    ctx=await b.new_context(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); await ctx.route("https://**/*", route)
    A=await open_(ctx,'Peluche',0); ev=lambda s: A.evaluate("s=>__T.ev(s)", s)
    a=json.loads(await ev("""JSON.stringify((()=>{ ui('pfBtn').click(); const o=ui('pfStart'), t10=ui('pfPrizeT').textContent; ui('pfTurns').querySelector('[data-t="20"]').click(); const t20=ui('pfPrizeT').textContent; ui('pfTurns').querySelector('[data-t="10"]').click();
      return {btn:!!ui('pfBtn') && ui('pfBtn').closest('#menuModes')!==null && !ui('menuMain').querySelector('#pfBtn'), vis:!o.hidden, t10, t20}; })())"""))
    ok(a['btn'] and a['vis'] and '240' in a['t10'] and '160' in a['t10'] and '120' in a['t10'] and '80' in a['t10'] and '480' in a['t20'], 'botón «Modo fiesta» en la pantalla de Jugar (v308: ya no en el menú principal); la pantalla dice el premio según los turnos (10: 120/80/60/40; 20: 240…)', a)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__ft=0; pfNow=()=>window.__ft;
      window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); window.__ft+=50; update(.05,t); if(fn && fn(i)===true) return true; } return false; };
      window.__until=(ph,sec)=>__run(sec||120,()=>PF.S && PF.S.ph===ph);
      window.__draw=()=>{ renderer.info.reset(); renderer.render(scene,camera); return renderer.info.render.calls; };
      try{ audio.unlock(); }catch(e){} window.__mn=0; const _m=audio.mnote; audio.mnote=function(){ window.__mn++; return _m.apply(this,arguments); }; return 1; })()""")
    a=json.loads(await ev("""JSON.stringify((()=>{ PF.nb=3; ui('pfSolo').click(); const S=PF.S, me=pfMe(); PF.forceOrd=S.pl.map((p,i)=>i===me?6:3);
      const okIntro=S.ph==='int'; const og=__until('ord',10); __run(.6); const obar=PF.ui.bar.textContent, ojp=document.body.classList.contains('pf-jump'); jump(); __run(1.2); const myRoll=S.od.r[me][0];
      const got=__until('rol',40), ord={og, obar, ojp, myRoll, first:S.ord[0]===me, k:S.od.k, meAgain:S.od.nd[me], done:S.od.done, msg:S.msg&&S.msg[0]}; __run(1.5); const d=__draw();
      const hid=['tGest','camChip','coinChip','pauseChip','hudTog'].filter(id=>getComputedStyle(ui(id)).display!=='none'), cl=[...document.body.classList].filter(c=>c==='pf-stick'||c==='pf-jump').join(' ');
      return {n:S.pl.length, bots:S.pl.filter(p=>p.k===1).length, okIntro, got, my:pfMyTurn(), y:Math.round((player.pos.y-PF.Y)*100)/100, built:PF.built && PF.g.visible, d, bar:PF.ui.bar.textContent, hid, cl, ord, pace:{w:PF_WALK, bd:Math.min(...Array.from({length:8},()=>pfBotDelay()))}, sea:[seaSurface.visible,farFloor.visible,deepFloor.visible].some(v=>v), bgq:audio.bgQuiet, mn:window.__mn, raw:!!audio.raw(), note:(()=>{ ui('toast').hidden=true; flashNote('Aviso de la isla de prueba'); return ui('toast').hidden; })(), meadow:!!PF.meadow && PF.meadow.visible, hills:!!PF.hills && PF.hills.count>0}; })())"""))
    ok(a['n']==4 and a['bots']==3 and a['okIntro'] and a['got'] and a['my'] and abs(a['y']-.13)<.2 and a['built'] and 'Salta' in a['bar'], 'contra 3 bots: zona del tablero, empieza tu turno parado en tu casilla y te dice que saltes', a)
    ok(a['d']<260, 'dibujos por cuadro en el tablero (calidad Baja)', a['d'])
    ok(a['pace']['w']==7 and a['pace']['bd']>=1.8, 'v310: más lento contra la CPU (caminan más despacio y los bots piensan antes de golpear el dado)', a['pace'])
    o=a['ord']; ok(o['og'] and 'Salta' in o['obar'] and o['ojp'] and o['myRoll']==6 and o['first'] and o['k']>=1 and o['meAgain']==0 and o['done'] and o['msg']=='ord', 'v310: al empezar todos golpean su dado para ver quién empieza; los que empatan vuelven a tirar (solo ellos) y el que saca más va primero', o)
    ok(a['cl']=='pf-jump' and not a['hid'], 'v308: en tu turno del dado solo sale Saltar (sin joystick, Gestos, cámara, monedas ni la otra pausa)', [a['cl'],a['hid']])
    ok(not a['sea'] and a['meadow'] and a['hills'], 'v309: en la fiesta hay pradera con lomitas y no se dibuja el mar', [a['sea'],a['meadow'],a['hills']])
    ok(a['bgq'] and (a['mn']>0 or not a['raw']), 'v310: en la fiesta se calla la música de la isla y suena la de la fiesta', [a['bgq'],a['mn'],a['raw']])
    ok(a['note'], 'v310: en la fiesta no salen los avisos de la isla (Roger: para no interrumpir la partida)', a['note'])
    a=json.loads(await ev("""JSON.stringify((()=>{ __run(.4); const rows=[...document.querySelectorAll('.pf-sb .pf-sr')], S=PF.S, R=pfRank(), me=pfMe(), sb=document.querySelector('.pf-sb'), r=sb.getBoundingClientRect();
      const y=rows.map(el=>parseFloat((el.style.transform.match(/translateY\\(([-\\d.]+)px/)||[0,'-1'])[1])), byRank=R.ix.map(i=>y[i]);
      return {n:rows.length, vis:!sb.hidden && r.width>0, right:Math.round(innerWidth-r.right), list:!!document.querySelector('.pf-list'), byRank, img:rows.every(el=>el.querySelector('img').src.startsWith('data:image')), me:rows[me].classList.contains('me'), cur:rows[S.ord[S.cur]].classList.contains('cur'), map:!PF.ui.map.hidden, bottom:Math.round(r.bottom), jump:Math.round(ui('tJump').getBoundingClientRect().top)}; })())"""))
    ok(a['n']==4 and a['vis'] and a['right']<30 and not a['list'] and all(a['byRank'][i]<a['byRank'][i+1] for i in range(3)) and a['img'] and a['me'] and a['cur'] and a['bottom']<=a['jump'], 'v309: marcador a la derecha, del 1º al último, con la foto y marco de cada quien (tú y el turno marcados) y sin tapar Saltar', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ PF.ui.map.click(); __run(2.5); const on=PF.view, y=camera.position.y-PF.Y; PF.ui.map.click(); __run(2.5); return {on, y:Math.round(y), off:!PF.view, y2:Math.round(camera.position.y-PF.Y)}; })())"""))
    ok(a['on'] and a['y']>30 and a['off'] and a['y2']<8, 'v309: «Ver tablero» enseña todo el tablero desde arriba y con otro toque regresa', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ const S=PF.S, ps=S.ps, R0=pfRand; pfRand=()=>.99; jump(); let hit=false; __run(1.2,()=>{ if(PF.hitPs===ps) hit=true; return S.ph==='mov'; }); pfRand=R0; return {hit, ph:S.ph, rv:S.rv, cl:[...document.body.classList].filter(c=>c==='pf-stick'||c==='pf-jump').join(' ')}; })())"""))
    ok(a['hit'] and a['ph']=='mov' and a['rv'] and 1<=a['rv'][0]<=6 and a['cl']=='', 'saltas, golpeas el dado de encima y avanzas lo que salió (y Saltar se esconde)', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ const S=PF.S, Y=PF.Y, n0=S.mv.p.length+(S.left|0); let ymax=-9, mv=0, cnts=[], cam=[];
      __run(14,()=>{ if(S.ph!=='mov') return true; const el=pfEl(); if(el>1.0){ ymax=Math.max(ymax,player.pos.y-Y); mv=Math.max(mv,PF.walkMv||0); if(PF.cnt.visible && cnts[cnts.length-1]!==PF.cntN) cnts.push(PF.cntN); }
        if(el>1.8) cam.push([camera.position.x-player.pos.x, camera.position.z-player.pos.z, camera.position.y-Y]); });
      return {n0, ymax:+ymax.toFixed(2), mv, cnts, ncam:cam.length, cx:+Math.max(...cam.map(c=>Math.abs(c[0]))).toFixed(2), cz:+Math.min(...cam.map(c=>c[1])).toFixed(2), cy:+Math.min(...cam.map(c=>c[2])).toFixed(2)}; })())"""))
    ok(a['n0']==6 and a['ymax']<.3 and a['mv']==1 and a['cnts'] and a['cnts'][0]==6 and all(a['cnts'][i]==a['cnts'][i-1]-1 for i in range(1,len(a['cnts']))), 'v309: camina por el camino (ya no brinca) con el número de casillas que le faltan arriba de la cabeza, que baja en cada casilla', a)
    ok(a['ncam']>10 and a['cx']<3.5 and a['cz']>6 and a['cy']>5, 'v309: la cámara lo sigue siempre del mismo lado (de frente y desde arriba, sin dar vueltas)', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __until('rol',60); __run(.5); const mine=pfMyTurn(), cls=document.body.classList.contains('pf-gest'), disp=getComputedStyle(ui('tGest')).display; gestStart('saludar'); const g1=plush.userData.gs&&plush.userData.gs.id; gestStart('aplaudir'); const g2=plush.userData.gs&&plush.userData.gs.id;
      __until('sum',200); __run(.4); const S=PF.S, card=PF.ui.cardIn.textContent, rows=PF.ui.cardIn.querySelectorAll('.pf-sum div').length, okd=S.sm.co.every((c,i)=>c===S.pl[i].co-S.rs.co[i]); PF.ui.cardIn.click(); __run(.3); return {mine, cls, disp, g1, g2, card:card.slice(0,60), rows, okd, ph:S.ph}; })())"""))
    ok(not a['mine'] and a['cls'] and a['disp']!='none' and a['g1']=='saludar' and a['g2']=='saludar', 'v310: mientras esperas tu turno sale el botón de Gestos y tu peluche saluda (un gesto a la vez)', a)
    ok('Resumen de la ronda' in a['card'] and a['rows']==4 and a['okd'] and a['ph']=='whl', 'v310: al terminar la ronda sale el resumen (quién ganó o perdió monedas y quién subió o bajó) y con un toque sigue la ruleta', a)
    # tu turno siguiente, preparado: dado de oro para caer donde se quiere
    prep="""(ti,co,bt,it)=>{ __until('whl',200); const S=PF.S, P=S.pl[pfMe()]; P.ti=ti; P.it=it; S.bt=bt; __until('rol',200); P.co=co; return pfMyTurn(); }"""   # (v309: las monedas se ponen ya en tu turno: en los minijuegos nuevos hay empates y equipos que también te dan monedas)
    await ev("window.__prep="+prep+"; 1")
    a=json.loads(await ev("""JSON.stringify((()=>{ const mine=__prep(0,10,20,[1]); const S=PF.S, P=S.pl[pfMe()]; pfAct({use:[S.ps,0]}); const g=S.ph; pfAct({ch:[S.ps,1]}); __until('til',10); const co=P.co; __run(.5); return {mine, g, ti:P.ti, co, fx:(PF.fxLog||[]).slice(-1)[0], rx:PF.rxLast&&PF.rxLast[pfMe()], coins:PF.M.coin.count, txt:PF.M.txt.some(q=>q.s.visible)}; })())"""))
    ok(a['mine'] and a['g']=='gld' and a['ti']==1 and a['co']==13, 'dado de oro: escoges el número; caer en casilla azul da 3 monedas azules', a)
    ok(a['fx'] and a['fx'][1]=='+3' and a['rx']=='happy' and a['coins']>0 and a['txt'], 'v310: al caer en azul sale «+3» con monedas sobre la cabeza y tu peluche brinca contento', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __prep(1,25,3,[1]); const S=PF.S, P=S.pl[pfMe()]; pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,3]}); const st=__until('buy',10); __run(.3); const bar=PF.ui.bar.textContent; const c0=PF.cfN||0; pfAct({ch:[S.ps,1]}); const b=P.b, co=P.co, bt=S.bt; __run(.4); const cf=(PF.cfN||0)-c0, rx={...PF.rxLast}; __until('til',10); return {st, cf, rx, me:pfMe(), bar:bar.slice(0,60), b, co, bt, ti:P.ti}; })())"""))
    ok(a['st'] and 'Botón dorado' in a['bar'] and a['b']==1 and a['co']==5 and a['bt']!=3 and a['ti']==4, 'al pasar por el Botón dorado te pregunta; lo compras por 20 y se va a otra casilla; sigues avanzando', a)
    ok(a['cf']>0 and a['rx'] and a['rx'].get(str(a['me']))=='cheer' and all(v=='clap' for k,v in a['rx'].items() if k!=str(a['me'])), 'v310: al comprar el Botón dorado sale confeti, tu peluche festeja y los demás aplauden', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __prep(5,10,20,[1]); const S=PF.S, P=S.pl[pfMe()]; pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,3]}); const f=__until('frk',10); __run(.3); const bar=PF.ui.bar.textContent; pfAct({ch:[S.ps,1]}); __until('til',10); return {f, bar:bar.slice(0,80), ti:P.ti}; })())"""))
    ok(a['f'] and 'atajo' in a['bar'] and a['ti']==33, 'en la bifurcación escoges camino (el atajo de en medio)', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __prep(21,40,20,[1]); const S=PF.S, P=S.pl[pfMe()]; pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,3]}); const s=__until('shp',10); __run(.3); const n=PF.ui.bar.querySelectorAll('button').length; pfAct({ch:[S.ps,2]}); return {s, n, it:P.it, co:P.co}; })())"""))
    ok(a['s'] and a['n']==8 and a['it']==[2] and a['co']==30, 'tienda: 7 objetos (v310: con Cambiazo, Escudo y Doble) y «Nada, gracias»; te llevas el Imán por 10', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __prep(4,10,20,[1]); const S=PF.S, P=S.pl[pfMe()]; PF.forceEv=0; pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,1]}); const e=__until('evt',12); const E={...S.ev}; let hi=0; __run(7,()=>{ hi=Math.max(hi,player.pos.y-PF.Y); return S.ph!=='evt'; }); PF.forceEv=-1; return {e, k:E.k, a:E.a, b:E.b, hi:Math.round(hi*100)/100, ti:P.ti, ph:S.ph}; })())"""))
    ok(a['e'] and a['k']=='globo' and a['a']==5 and a['hi']>4 and a['ti']==a['b'] and a['b']!=5 and a['ph']!='evt', 'v310: ⭐ evento «globo viajero»: un globo te lleva volando a otra casilla', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __prep(16,10,20,[1]); const S=PF.S, me=pfMe(), P=S.pl[me]; PF.forceEv=1; const co0=S.pl.map(p=>p.co); pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,1]}); const e=__until('evt',12); const d=S.pl.map((p,i)=>p.co-co0[i]); PF.forceEv=-1; return {e, k:S.ev&&S.ev.k, me, d}; })())"""))
    ok(a['e'] and a['k']=='regalo' and a['d'][a['me']]==6 and all(x==3 for i,x in enumerate(a['d']) if i!=a['me']), 'v310: ⭐ evento «regalo para todos»: tú ganas 6 y los demás 3', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __prep(11,30,20,[6,2,1]); const S=PF.S, me=pfMe(), P=S.pl[me]; const L=S.pl.filter(q=>q!==P).sort((a,b)=>(b.b-a.b)||(b.co-a.co))[0], lco=L.co; L.it=[5];
      pfAct({use:[S.ps,0]}); const x2=P.x2; pfAct({use:[S.ps,0]}); const sh={msg:S.msg&&S.msg[0], lit:L.it.length, ok:L.co===lco && P.co===30};
      PF.forceDu=8; pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,1]}); const ds=__until('dsel',12); __run(.3); const bar=PF.ui.bar.textContent; const R=me===0?1:0; pfAct({ch:[S.ps,100+R]}); const db=__until('dbet',5); __run(.3); const bar2=PF.ui.bar.textContent; const rco=S.pl[R].co, mco=P.co; pfAct({ch:[S.ps,5]});
      const mi=__until('mgi',5); __run(.3); const card=PF.ui.cardIn.textContent; __until('mgp',12); __run(.8); for(let k=0;k<90;k++){ jump(); __run(.05); } const mr=__until('mgr',15); __run(2); const v=S.mg.dv;
      const res={dw:S.mg.dw===me, dv:v, okv:v===Math.min(5,rco) && P.co===mco+v && S.pl[R].co===rco-v}; PF.forceDu=-1; return {x2, sh, ds, bar:bar.slice(0,40), db, bar2:bar2.slice(0,40), mi, card:card.slice(0,40), mr, res}; })())"""))
    ok(a['x2']==1 and a['sh']['msg']=='shield' and a['sh']['lit']==0 and a['sh']['ok'], 'v310: ✨ Doble queda listo y 🛡️ Escudo detiene el Imán (se gasta solo)', a)
    ok(a['ds'] and 'retas' in a['bar'] and a['db'] and 'apuestas' in a['bar2'] and a['mi'] and 'Duelo' in a['card'] and a['mr'] and a['res']['dw'] and a['res']['okv'], 'v310: 🎲 duelo: escoges a quién retar y cuánto apostar, juegan los dos y el que gana se lleva la apuesta', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ __prep(9,10,20,[4,6,1]); const S=PF.S, me=pfMe(), P=S.pl[me], j=me===0?1:0, B=S.pl[j]; B.ti=0; pfAct({use:[S.ps,0]}); const cs=__until('csel',5); __run(.3); const bar=PF.ui.bar.textContent; pfAct({ch:[S.ps,100+j]}); __until('rol',5); const sw={me:P.ti, b:B.ti, ph:S.ph};
      pfAct({use:[S.ps,0]}); const x2=P.x2, co=P.co; pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,1]}); __until('til',12); return {cs, bar:bar.slice(0,40), sw, x2, d:P.co-co, l3:pfLast3()?2:1, ti:P.ti, x2b:P.x2||0}; })())"""))
    ok(a['cs'] and 'cambias' in a['bar'] and a['sw']['me']==0 and a['sw']['b']==9 and a['sw']['ph']=='rol' and a['x2']==1 and a['ti']==1 and a['d']==6*a['l3'] and a['x2b']==0, 'v310: 🔁 Cambiazo: escoges con quién cambiar de lugar; ✨ Doble: la siguiente casilla azul da el doble', a)
    # los 5 minijuegos (la ruleta escoge; aquí se fuerza cada uno)
    CTLMG={'fruta':'pf-stick','numero':'pf-stick','barre':'pf-jump pf-stick','globo':'pf-jump','memo':'pf-jump pf-stick','cojin':'pf-stick','pinta':'pf-stick','plata':'pf-jump pf-stick','papa':'pf-stick'}
    for i,(k,chk) in [(j if j<8 else 11,q) for j,q in enumerate([('fruta',"PF.M.fr.some(m=>m.count>0) || PF.M.sh.count>0"),('numero',"PF.M.sq.visible && PF.M.numQ.visible && PF.M.sign.visible && (()=>{ const p=PF.M.numQ.geometry.attributes.position, [ax,az]=pfArena(), rx=p.getX(1)-p.getX(0), rz=p.getZ(1)-p.getZ(0), cx=camera.position.x-ax, cz=camera.position.z-az, l=Math.hypot(rx,rz)*Math.hypot(cx,cz); return Math.abs((rx*cx+rz*cz)/l)<.2; })()"),('barre',"PF.M.pole.visible && PF.M.bars[0].visible && PF.M.floor.visible"),
      ('globo',"(()=>{ const n=PF.mgL.pumps; for(let j=0;j<5;j++) jump(); __run(.1); const B=PF.M.bal[pfMe()]; return PF.mgL.pumps===n+5 && B.visible && B.position.y>player.pos.y+2; })()"),
      ('memo',"(()=>{ const x=pfX(); if(!x) return false; const k=x.f.findIndex(f=>f===-1), [tx,tz]=pfMmXY(k); player.pos.set(tx,PF.Y+.35,tz); player.vel.set(0,0,0); player.vy=0; __run(.2); jump(); __run(1.1); return PF.M.mmBody.visible && pfX().f[k]===10+pfMe(); })()"),
      ('cojin',"(()=>{ const L=PF.mgL; __run(8,()=>pfCjAt(L.t,L.seed).ph==='s' && L.cjSpots && L.cjSpots.length>0); __run(.2); for(let tr=0;tr<3;tr++){ const x=pfX(); if(x.s[pfMe()]>=0) break; let c=-1, bd=-1; L.cjSpots.forEach((p,k)=>{ if(x.s.includes(k)) return; const d=Math.min(...L.bots.filter((b,i)=>i!==pfMe()).map(b=>Math.hypot(b.x-p[0],b.z-p[1]))); if(d>bd){ bd=d; c=k; } }); if(c<0) break; const p=L.cjSpots[c]; player.pos.x=p[0]; player.pos.z=p[1]; __run(.3); } return pfX().s[pfMe()]>=0 && PF.M.cjB.count>0; })()"),
      ('pinta',"(()=>{ const [ax,az]=pfArena(); for(let k=0;k<30;k++){ player.pos.x=ax+Math.cos(k*.2)*6; player.pos.z=az+Math.sin(k*.2)*6; __run(.05); } return PF.M.floor.visible && PF.mgL.cnt[PF.mgL.tid(pfMe())]>3; })()"),
      ('plata',"PF.M.pl[0].visible && PF.M.pl[1].visible && PF.mgL.pt.length>80 && PF.mgL.pt.some(T=>T.gone)"),
      ('papa',"(()=>{ const x=pfX(); return PF.M.floor.visible && !!x && x.h>=0 && PF.M.papa.visible && PF.M.papa.position.y>PF.Y+2.5; })()")])]:

      a=json.loads(await ev("""JSON.stringify((()=>{ PF.forceMg=%d; PF.S.T=Math.max(PF.S.T,PF.S.t+12); const w=__until('whl',300); const name=PF.ui.cardIn.textContent; const ci=[...document.body.classList].filter(c=>c==='pf-stick'||c==='pf-jump').sort().join(' '); __until('mgp',30); __run(.3); const cl=[...document.body.classList].filter(c=>c==='pf-stick'||c==='pf-jump').sort().join(' '); __run(3.7); const vis=%s, me=pfMe(), [ax,az]=pfArena(), near=Math.hypot(player.pos.x-ax,player.pos.z-az)<16, cam=PF_MG[%d].walk ? !PF.lock : PF.lock; const mh=PF.ui.map.hidden && PF.ui.sb.hidden;
        let fell=null; if(PF_MG[%d].k==='fruta'){ player.pos.set(ax+19,PF.Y+.5,az); player.vel.set(0,0,0); player.vy=0; let low=9; __run(1.6,()=>{ low=Math.min(low,player.pos.y-PF.Y); }); fell={out:PF.mgL.out, low:+low.toFixed(2)}; }
        __until('mgr',80); __run(1.9); const S=PF.S, rxok=S.mg.aw.every((w,i)=>PF.rxLast[i]===(w>0?'cheer':'shrug')); return {w, rxok, k:PF_MG[S.mg.i].k, wheel:name.indexOf('minijuego')>=0, vis, near, cam, sc:S.mg.sc, aw:S.mg.aw, res:PF.ui.cardIn.textContent.indexOf('Resultados')>=0, ci, cl, mh, fell}; })())"""%(i,chk,i,i)))
      if k=='papa': ok(len([v for v in a['sc'] if v<1])>=1 and max(a['sc'])%1==.5, 'v310: 🥔 Papa caliente: la papa explota, el que la tiene queda fuera y gana el último (puntaje: cuántas explosiones aguantaste)', a['sc'])
      ok(a['w'] and a['k']==k and a['vis'] and a['near'] and a['cam'] and a['sc'] and len(a['sc'])==4 and all(isinstance(x,(int,float)) for x in a['sc']) and sum(a['aw'])>0 and a['res'] and a['ci']=='' and a['cl']==CTLMG[k] and a['mh'] and a['rxok'] and (k!='fruta' or (a['fell'] and a['fell']['out'] and a['fell']['low']<-2.5)), 'minijuego %s (v311: en ¡Al número! los números miran a tu cámara): ruleta, se juega en la arena, puntajes y monedas azules para los ganadores; v308: solo sus controles (%s); v309: sin marcador ni «Ver tablero»; v310: los que ganan festejan y los demás se encogen de hombros%s'%(k,CTLMG[k] or 'ninguno',' y si te sales de la arena caes al pasto y quedas fuera' if k=='fruta' else ''), a)
    # v310 (Ronda 4): 2 contra 2 (con 4 jugadores): el que va mejor con el que va peor; cada pareja pinta de su color
    a=json.loads(await ev("""JSON.stringify((()=>{ PF.forceMg=6; PF.forceTm=2; PF.S.T=Math.max(PF.S.T,PF.S.t+12); const w=__until('whl',300); __until('mgi',30); __run(.3); const card=PF.ui.cardIn.textContent; const S=PF.S, pr=S.mg.pr, R=pfRank().ix, bal=pr && pr[R[0]]===pr[R[3]] && pr[R[1]]===pr[R[2]] && pr[R[0]]!==pr[R[1]];
      __until('mgp',30); __run(.5); const [ax,az]=pfArena(), me=pfMe(), L=PF.mgL; for(let k=0;k<40;k++){ player.pos.x=ax+Math.cos(k*.2)*6; player.pos.z=az+Math.sin(k*.2)*6; __run(.05); }
      const ring=PF.M.tring.visible && PF.M.tring.count===4, tcol=L.pcol[L.tid(me)]===PF_PR_COL[pr[me]], mine=L.cnt[L.tid(me)], hud=PF.ui.mg.textContent;
      __until('mgr',60); __run(1.9); const aw=S.mg.aw, same=[0,1,2,3].every(i=>[0,1,2,3].every(j=>pr[i]!==pr[j] || aw[i]===aw[j])); PF.forceTm=-1; PF.forceMg=-1;
      return {w, card:card.slice(0,120), bal, ring, tcol, mine, hud:hud.slice(0,60), ps:S.mg.ps, win:S.mg.win, aw, same, res:PF.ui.cardIn.textContent.slice(0,100)}; })())"""))
    ok(a['w'] and '2 contra 2' in a['card'] and a['bal'] and a['ring'] and a['tcol'] and a['mine']>3 and a['ps'] and len(a['ps'])==2 and a['same'] and sum(a['aw'])>0 and ('pareja' in a['res'] or 'Empate' in a['res']), 'v310: 👥 2 contra 2: parejas parejas (el 1º con el último), aro y pintura del color de tu pareja, y los dos ganan lo mismo', a)
    # el final: premios extra, podio y premio en monedas amarillas (contra puros bots: la mitad)
    a=json.loads(await ev("""JSON.stringify((()=>{ PF.forceMg=-1; const S=PF.S; S.T=S.t; S.pl[pfMe()].b=99; wardrobe.pfw=2; const st0=(wardrobe.stk||{}).botondorado||0, hid0=SHOP_BY['pl_fr_fiesta'].hide; const c0=coins; const f=__until('fin',400); const fin=PF.ui.cardIn.textContent; __until('pod',20); __run(2.6); const R=pfRank(), me=pfMe(), fw=PF.fwN||0;
      return {f, fw, fin:fin.slice(0,80), pod:PF.M.pod.every(m=>m.visible), place:R.pl[me], prize:PF.prize, got:coins-c0, card:PF.ui.cardIn.textContent.slice(0,120), day:JSON.parse(localStorage.getItem('mundoPelucheFiestaBots')||'{}').n,
        pz:{stk:((wardrobe.stk||{}).botondorado||0)-st0, w:wardrobe.pfw, fr:wardrobe.own.includes('pl_fr_fiesta'), hid0, hid1:SHOP_BY['pl_fr_fiesta'].hide, skh:!!SHOP_BY['pl_sk_botondorado'].hide, free:!!(SHOP_BY['pl_fr_fiesta'].free||SHOP_BY['pl_sk_botondorado'].free), txt:/Botón dorado/.test(PF.ui.cardIn.textContent) && /Marco de fiesta/.test(PF.ui.cardIn.textContent),
          draw:(()=>{ try{ const c=document.createElement('canvas'); c.width=c.height=128; const g=c.getContext('2d'); plFrame(g,4,4,110,'fiesta'); plSticker(g,60,60,14,'botondorado'); const st=JSON.parse(localStorage.getItem('mundoPelucheRopa')); return st.pfw===3 && st.stk.botondorado>=1; }catch(e){ return String(e); } })()}}; })())"""))
    want=[12,8,6,4][min(a['place'],4)-1]*7//2 if a.get('place') else -1
    ok(a['f'] and a['fw']>0 and a['pod'] and a['prize'] and a['prize']['half'] and a['got']==a['prize']['n'] and a['day']==1 and 'premio' in a['card'], 'al final: premios extra, podio (v310: con fuegos artificiales) y premio en monedas (contra puros bots, la mitad)', a)
    d=json.loads(await ev("""(async()=>{ const sh=ADS.show; ADS.show=async()=>true; const c0=coins, n=PF.prize.n, q=()=>PF.ui.cardIn.querySelector('.pf-dbl .ad-dbl'), b=q(), t=b&&b.textContent; b&&b.click(); await new Promise(r=>setTimeout(r,60)); const g=coins-c0, li=q().textContent; b.click(); await new Promise(r=>setTimeout(r,60)); PF.ui.card.__k=''; __run(1); PF.ui.card.__k=''; pfCardTick(); ADS.show=sh; return JSON.stringify([t,n,g,coins-c0,li,!q(),PF.ui.card.__k]); })()"""))
    ok(d[0] and str(d[1]) in d[0] and d[2]==d[1]==d[3] and 'Doblado' in d[4] and d[5],'v319: «¿El doble?» en el premio de la fiesta, una sola vez',d)
    p=a['pz']; ok(a['place']==1 and p['stk']==1 and p['w']==3 and p['fr'] and p['hid0'] and not p['hid1'] and p['skh'] and not p['free'] and p['txt'] and p['draw']==True, 'v310: 🎁 premios de la fiesta: al ganar, un sticker de Botón dorado para tu perfil; al ganar 3, el Marco de fiesta (no se venden en la tienda)', p)
    a=json.loads(await ev("""JSON.stringify((()=>{ localStorage.setItem('mundoPelucheFiestaBots',JSON.stringify({d:pfDayKey(), n:3})); PF.ui.cardIn.querySelector('.pf-again').click(); const S=PF.S; const ph=S.ph; S.T=1; const c0=coins; __until('pod',600); __run(2.6); return {ph, prize:PF.prize, got:coins-c0}; })())"""))
    ok(a['ph']=='int' and a['prize'] and a['prize']['none'] and a['got']==0, '«Otra partida» empieza de nuevo; la 4ª partida del día contra bots ya no da monedas', a)
    a=json.loads(await ev("""JSON.stringify((()=>{ ui('toMenuBtn').click(); return {on:PF.on, bots:[...mp.remotes.values()].filter(r=>r.pfBot).length, x:Math.round(player.pos.x), busy:player.busy, cls:document.body.classList.contains('in-pf')||document.body.classList.contains('pf-stick')||document.body.classList.contains('pf-jump'), hud:PF.ui.hud.hidden, sea:seaSurface.visible && farFloor.visible, bgq:audio.bgQuiet}; })())"""))
    ok(not a['on'] and a['bots']==0 and abs(a['x'])<2000 and not a['busy'] and not a['cls'] and a['hud'] and a['sea'] and not a['bgq'], 'al salir: se quitan los bots, la pantalla de la fiesta y regresas a la isla (v309: con su mar)', a)
    # v310 (Ronda 5): el segundo tablero (Dulcelandia) y su puente de caramelo
    a=json.loads(await ev("""JSON.stringify((()=>{ ui('pfBtn').click(); document.querySelector('#pfBoards [data-bo="1"]').click(); PF.nb=3; PF.T=10; ui('pfSolo').click(); const S=PF.S, me=pfMe(); PF.forceOrd=S.pl.map((p,i)=>i===me?6:3);
      const bo={bo:S.bo, g1:PF.gb[1].visible, g0:!PF.gb[0].visible, tiles:PF_TILES===PF_TB[1], shape:PF_TB[1][3].x!==PF_TB[0][3].x};
      __until('ord',30); __run(.3); jump(); const an=__until('anc',60); const msg=S.msg && S.msg.join(','); __run(.3); const ban=PF.ui.ban.textContent; __until('rol',30); const mine=pfMyTurn();
      const P=S.pl[me]; S.brc=1; P.ti=5; P.it=[1]; pfAct({use:[S.ps,0]}); pfAct({ch:[S.ps,2]}); let frk=false; __run(14,()=>{ if(S.ph==='frk') frk=true; return S.ph==='til' || S.ph==='shp'; }); const ti=P.ti; __run(1); const ang=PF.gb[1].userData.bridge.rotation.x;
      ui('toMenuBtn').click(); PF.bo=0; PF.forceOrd=null; return {bo, an, msg, ban:ban.slice(0,70), mine, frk, ti, ang:Math.round(ang*100)/100}; })())"""))
    bb=a['bo']; ok(bb['bo']==1 and bb['g1'] and bb['g0'] and bb['tiles'] and bb['shape'] and a['an'] and a['msg']=='bridge,0' and 'puente' in a['ban'] and a['mine'] and not a['frk'] and a['ti']==7 and a['ang']>1, 'v310: 🍭 tablero Dulcelandia (otra forma y sus dulces); el puente de caramelo del atajo se abre y se cierra cada ronda: cerrado, nadie puede tomar el atajo', a)
    await ctx.close()
    # ======== con amigos: dos ventanas en una sala de mentira ========
    ctx=await b.new_context(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); await ctx.route("https://**/*", route)
    H=await open_(ctx,'Ana',1,True); G=await open_(ctx,'Beto',2,True); eH=lambda s: H.evaluate("s=>__T.ev(s)", s); eG=lambda s: G.evaluate("s=>__T.ev(s)", s)
    await eH("ui('pfBtn').click(); PF.T=10; ui('pfNew').click(); 1"); await H.wait_for_timeout(2500); code=await eH("mp.code")
    await eG("ui('pfBtn').click(); ui('pfCode').value='%s'; ui('pfJoinF').requestSubmit(); 1"%code); await G.wait_for_timeout(4500)
    a=json.loads(await eH("JSON.stringify({ph:PF.S.ph, pl:PF.S.pl.map(p=>p.n+':'+p.k), lob:PF.ui.lob.textContent})")); c=json.loads(await eG("JSON.stringify({host:PF.host, ph:PF.S&&PF.S.ph, lob:PF.ui.lob.textContent})"))
    ok(a['ph']=='lob' and a['pl']==['Ana:0','Beto:0'] and code in a['lob'] and '¡Empezar!' in a['lob'] and not c['host'] and c['ph']=='lob' and 'Esperando' in c['lob'], 'sala de fiesta: Beto entra con el código; Ana (anfitriona) ve a los dos y el botón de empezar; Beto espera', [a,c])
    await eH("PF.S.tot=3; PF.forceMg=4; document.querySelector('.pf-go').click(); 1")
    for e in (eH,eG): await e("pfNow=()=>performance.now()*3; PF.pt0=pfNow()-pfEl()*0; 1")
    await H.wait_for_timeout(3500)
    a=json.loads(await eH("JSON.stringify({g:PF.S.g, ph:PF.S.ph, pl:PF.S.pl.map(p=>p.n+':'+p.k), hm:PF.S.hm})")); c=json.loads(await eG("JSON.stringify({g:PF.S.g, n:PF.S.pl.length, bots:PF.bots.size, sees:[...mp.remotes.values()].some(r=>!r.pfBot && r.uid===PF.S.h)})"))
    ok(a['g']==c['g'] and len(a['pl'])==3 and a['hm']==2 and c['n']==3 and c['bots']==1 and c['sees'], 'empiezan: 2 personas y 1 bot; los dos ven la misma partida (y Beto ve al bot)', [a,c])
    t0=time.time(); same=0; tot=0; wk=[]
    while time.time()-t0<70:
      x=await eH("PF.S.ps+':'+PF.S.ph"); y=await eG("PF.S.ps+':'+PF.S.ph"); tot+=1; same+=x==y
      for e in (eH,eG):
        d=await e("(()=>{ const S=PF.S, i=S.ord[S.cur], P=S.pl[i]; if(S.ph!=='mov' || !P || P.k!==0 || P.u===myUid) return -1; const r=pfRemote(P.u), q=r && r.pfQ; return q ? (clock.elapsedTime-r.pfQt<.3 && r.pfQs ? Math.hypot(r.pos.x-q.x,r.pos.z-q.z) : 9) : -1; })()")
        if d>=0: wk.append(round(d,2))
      if 'mgp' in x: break
      await H.wait_for_timeout(500)
    ok(tot and same/tot>.7 and 'mgp' in x, 'turnos sincronizados hasta el minijuego (fases iguales en las dos ventanas)', [same,tot,x,y])
    ok(len(wk)>0 and max(wk)<.5, 'v311: el amigo que camina por el tablero se ve donde lo calcula tu teléfono (igual que los bots; ya no medio paso atrás)', wk[:12])
    for _ in range(20):
      if 'mgp' in await eG("PF.S&&PF.S.ph||''"): break
      await G.wait_for_timeout(250)
    await G.wait_for_timeout(500)
    a=json.loads(await eG("""JSON.stringify((()=>{ const x=pfX(); if(!x || !PF.mgL || PF.mgL.k!=='memo') return {k:PF.mgL&&PF.mgL.k}; const k=x.f.findIndex(f=>f===-1), [tx,tz]=pfMmXY(k); player.pos.set(tx,PF.Y+.35,tz); player.vel.set(0,0,0); player.vy=0; setTimeout(()=>jump(),150); return {k:'memo', t:k}; })())"""))
    hs=cs=False; h=c={}
    for _ in range(16):
      await G.wait_for_timeout(150)
      h=json.loads(await eH("JSON.stringify({f:pfX()&&pfX().f, b:PF.S.pl.findIndex(p=>p.n==='Beto')})")); c=json.loads(await eG("JSON.stringify({f:pfX()&&pfX().f})"))
      if a.get('k')=='memo' and h['f'] and h['f'][a['t']]==10+h['b']: hs=True
      if a.get('k')=='memo' and c['f'] and c['f'][a['t']]==10+h['b']: cs=True
      if hs and cs: break
    ok(hs and cs, 'v309: Memoria con amigos: Beto salta sobre una plataforma y en las dos ventanas se voltea con su color (lo decide el anfitrión)', [a,h,c])
    # Beto se desconecta (deja de mandar su presencia): juega un bot por él; cuando regresa, vuelve a jugar él
    await eG("window.__sp=sendPresence; sendPresence=()=>{}; mp.room.presence({p:null}); 1"); await H.wait_for_timeout(8000)
    a=json.loads(await eH("JSON.stringify({pl:PF.S.pl.map(p=>p.n+':'+p.k), bot:[...PF.bots.values()].some(r=>r.name==='Beto')})"))
    ok('Beto:2' in a['pl'] and a['bot'], 'si alguien se va, un bot juega por él (con su nombre) hasta que regrese', a)
    await eG("sendPresence=window.__sp; mp.lastPayload=''; sendPresence(true); 1"); await H.wait_for_timeout(3000)
    a=json.loads(await eH("JSON.stringify({pl:PF.S.pl.map(p=>p.n+':'+p.k), bot:[...PF.bots.values()].some(r=>r.name==='Beto')})"))
    ok('Beto:0' in a['pl'] and not a['bot'], 'cuando regresa, vuelve a jugar él', a)
    # Ana (anfitriona) se va: sigue Beto
    await eH("sendPresence=()=>{}; mp.room.presence({p:null}); 1"); await G.wait_for_timeout(10000)
    c=json.loads(await eG("JSON.stringify({host:PF.host, h:PF.S.h===myUid, ana:PF.S.pl.find(p=>p.n==='Ana').k})"))
    ok(c['host'] and c['h'] and c['ana']==2, 'si se va el anfitrión, otra persona sigue llevando la partida', c)
    await ctx.close()
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
