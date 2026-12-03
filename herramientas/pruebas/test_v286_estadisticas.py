# v286: estadísticas de béisbol del 1 al 99: las tuyas (empiezan en 50, se guardan con tu progreso) y las de cada jugador de la CPU;
# se notan en el juego (Contacto, Control, Velocidad del lanzamiento, Poder, Velocidad al correr, Defensiva); en el partido, tu posición usa las tuyas;
# el marcador como en la tele, la barra del duelo (v287: como en la tele, con la placa de cada quien) al empezar cada turno al bat (ℹ️ las vuelve a mostrar), la ventana «Mis estadísticas» y tu historial.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":960,"height":440}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); window.__autoListo=1; localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
    # 1) las tuyas y las de la CPU
    a=json.loads(await ev("""(()=>{ const o={}; o.mine=BBK.map(k=>BBST.s[k]); o.save=SAVE_KEYS.includes('Beis');
      const A=bbmCpuStats(0,'1B'), B=bbmCpuStats(0,'1B'), C=bbmCpuStats(1,'1B'), all=[]; for(const t of [0,1]) for(const r of BBM_ROLES){ const s=bbmCpuStats(t,r); BBK.forEach(k=>all.push(s[k])); }
      o.same=JSON.stringify(A)===JSON.stringify(B); o.diff=JSON.stringify(A)!==JSON.stringify(C); o.min=Math.min(...all); o.max=Math.max(...all);
      const avg=(r,k)=>(bbmCpuStats(0,r)[k]+bbmCpuStats(1,r)[k])/2; o.fl=[avg('BD','poder')>avg('CC','poder'), avg('JC','velocidad')>avg('R','velocidad'), avg('LC','pvel')>avg('LI','pvel'), avg('LI','resistencia')>avg('LC','resistencia')];
      o.tier=[bbmTier(50),bbmTier(65),bbmTier(80),bbmTier(92)]; o.names=new Set(BBM_ROLES.map(r=>bbmCpuName(0,r))).size; return JSON.stringify(o); })()"""))
    ok(a['mine']==[50]*9 and a['save'], 'tus 9 estadísticas empiezan en 50 y se guardan con tu progreso', a['mine'])
    ok(a['same'] and a['diff'] and a['min']>=25 and a['max']<=88 and all(a['fl']) and a['tier']==['br','ag','au','pt'] and a['names']>=12,
       'cada jugador de la CPU tiene las suyas (siempre las mismas, según su posición), con nombre y marco por nivel', a)
    # 2) se notan en el juego
    e=json.loads(await ev("""(()=>{ const o={}, S=BBST.s, set=(k,v)=>{ S[k]=v; };
      set('contacto',99); o.r99=bbCurR(); set('contacto',1); o.r1=bbCurR(); set('contacto',50);
      set('vista',99); o.v99=bbCurSpeed(); set('vista',50); o.v50=bbCurSpeed();
      set('control',99); let G=bbGreen(); o.g99=G[1]-G[0]; set('control',1); G=bbGreen(); o.g1=G[1]-G[0]; set('control',50); G=bbGreen(); o.g50=+(G[1]-G[0]).toFixed(3);
      bbPitch('r',0,.8,[-.15,1.6,-18]); o.t0=BBG.pitch.T; bbPitch('r',0,.8,[-.15,1.6,-18],Object.assign({},S,{pvel:99})); o.t99=BBG.pitch.T; bbPitch('r',0,.8,[-.15,1.6,-18],Object.assign({},S,{pvel:50}),1); o.tTired=BBG.pitch.T;
      bbPitch('c',0,.8,[-.15,1.6,-18],Object.assign({},S,{movimiento:99})); o.side99=Math.abs(BBG.pitch.side); bbPitch('c',0,.8,[-.15,1.6,-18],S); o.side50=Math.abs(BBG.pitch.side);
      BBG.st='none'; BBG.ball.visible=false; BBG.pitch=null;
      o.th=[bbmThDef('me'), (S.defensiva=99, bbCatchK()), (S.defensiva=50, bbCatchK())]; return JSON.stringify(o); })()"""))
    ok(e['r99']>e['r1']*1.6 and e['v99']>e['v50']*1.2 and e['g99']>e['g1']*2.5 and e['g50']==.16,
       'Contacto agranda el circulito, Vista lo mueve más rápido y Control ensancha lo verde (con 50, igual que antes)', e)
    ok(e['t99']<e['t0']*.92 and e['tTired']>e['t0']*1.05 and e['side99']>e['side50']*1.3 and e['th'][1]>1.1 and e['th'][2]==1,
       'Velocidad del lanzador (más rápida), el cansancio (más lenta), Movimiento (la curva quiebra más) y Defensiva (atrapas más lejos)', e)
    # Poder: el mismo batazo sale más fuerte
    pw=json.loads(await ev("""(()=>{ const o={}, S=BBST.s, S0=BBS; player.pos.set(S0.x+1,S0.h+.3,S0.z-2); __run(.3); bbPracStart('bat'); __run(.3);
      const go=(v)=>{ S.poder=v; BBG.pitch=null; bbPitch('r',0,.8,[-.15,1.6,-18]); bbContact({err:0, elv:.24, q2:1}); const sp=BBG.V.length(); BBG.st='none'; BBG.ball.visible=false; return +sp.toFixed(2); };
      o.p1=go(1); o.p50=go(50); o.p99=go(99); S.poder=50; bbPracEnd(); __run(.3); return JSON.stringify(o); })()"""))
    ok(pw['p99']>pw['p50']*1.1 and pw['p1']<pw['p50']*.9, 'Poder: con más poder la pelota sale más fuerte (más lejos)', pw)
    # 3) el partido: tu posición usa tus estadísticas; marcador; tarjetas
    mt=json.loads(await ev("""(()=>{ const o={}, S=BBS; player.pos.set(S.x,S.h+.3,S.z+9); __run(.5); BBST.s.velocidad=90; bbmStart({team:1, d:1, N:3, role:'CC'});
      __run(6,()=>BBM.ph==='pa'); __run(.2); const me=bbmPl(1,'CC'), cpu=bbmPl(0,'CC'); o.mineUsed=bbmSt(me,'velocidad')===90 && bbmSt(cpu,'velocidad')===bbmCpuStats(0,'CC').velocidad;
      o.sb=!ui('bbSb').hidden && ui('bbHud').hidden; o.at=ui('bbSb1').classList.contains('at') && !ui('bbSb0').classList.contains('at'); o.inn=ui('bbSbN').textContent;
      o.alone=ui('bbDuel').hidden; ui('bbInfo').click(); o.duel=!ui('bbDuel').hidden; const H=ui('bbDuel').querySelectorAll('.dz-h'), Pc=ui('bbDuel').querySelectorAll('.dz-pic img'); o.pName=Pc.length===2 && /^data:image/.test(Pc[0].src); o.bName=/^data:image/.test(Pc[1].src); o.chipsP=H[0].querySelectorAll('.dz-s span').length; o.chipsB=H[1].querySelectorAll('.dz-s span').length; o.bar=!!H[0].querySelector('.dz-bar');
      __run(7); o.gone=ui('bbDuel').hidden; ui('bbInfo').click(); o.back=!ui('bbDuel').hidden; ui('bbInfo').click(); o.hide2=ui('bbDuel').hidden;
      BBM.b=2; BBM.s=1; BBM.outs=1; bbSbTick(); o.dots=['b','s','o'].map(c=>ui('bbSb').querySelectorAll('.'+c+' i.on').length); return JSON.stringify(o); })()"""))
    ok(mt['mineUsed'], 'en el partido tu posición usa tus estadísticas (y la CPU las suyas)', mt)
    ok(mt['sb'] and mt['at'] and mt['inn']=='1' and mt['dots']==[2,1,1], 'el marcador de arriba: equipos, carreras, quién batea, entrada, bases y B-S-O', mt)
    ok(mt['alone'] and mt['duel'] and mt['pName'] and mt['bName'] and mt['chipsP']==4 and mt['chipsB']==5 and mt['bar'] and mt['gone'] and mt['back'] and mt['hide2'],
       'la barra del duelo (lanzador con su resistencia, bateador) ya no sale sola: con ℹ️ sale y se esconde sola', mt)
    # 4) la ventana de estadísticas del partido (toca un renglón: su tarjeta) y «Mis estadísticas»
    w=json.loads(await ev("""(()=>{ const o={}; bbmStatOpen(); o.star=ui('bbStBox').querySelectorAll('tr.pk').length; ui('bbStBox').querySelector('tr.pk').click(); o.card=!ui('bbStCard').hidden && !!ui('bbStCard').querySelector('.bbd-n');
      ui('bbStMy').click(); o.my=!ui('bbMy').hidden; o.rows=[ui('bbMyBat').querySelectorAll('.bb-my-r').length, ui('bbMyPit').querySelectorAll('.bb-my-r').length]; ui('bbMyX').click(); o.myX=ui('bbMy').hidden && !ui('bbSt').hidden; bbmStatClose(false); return JSON.stringify(o); })()"""))
    ok(w['star']>=12 and w['card'] and w['my'] and w['rows']==[5,4] and w['myX'], 'en las estadísticas del partido se ve la media de cada uno y su tarjeta; «Mis estadísticas» con las 9', w)
    # 5) tu historial: al terminar se suma; presencia con tus estadísticas
    h=json.loads(await ev("""(()=>{ const o={}, me=bbmPl(1,'CC'); Object.assign(me.st,{ab:4,h:2,hr:1,rbi:3,sb:1,r:1}); bbmEnd(true); o.c=BBST.c; o.ls=JSON.parse(localStorage.getItem('mundoPelucheBeis')).c.h;
      BBM.on=true; BBM.net=true; BBM.me={team:0, role:'CC'}; BBN.gid='t'; const pr=bbnPresence0(); o.sk=pr.bbp && pr.bbp.sk; BBM.on=false; BBM.net=false;
      const fake={uid:'zz1', bbp:{sk:[70,71,72,73,74,75,76,77,78]}, pos:new THREE.Vector3()}; mp.remotes.set('fake',fake); const st=bbmStats({human:true, u:'zz1', t:0, role:'1B'}); mp.remotes.delete('fake'); o.rem=[st.poder,st.resistencia];
      state='play'; bbMyOpen(); o.car=ui('bbMyCar').textContent.includes('.500'); o.carT=ui('bbMyCar').textContent.slice(0,120); o.st=state; bbMyClose(); return JSON.stringify(o); })()"""))
    ok(h['c']['g']==1 and h['c']['h']==2 and h['c']['hr']==1 and h['c']['sb']==1 and h['ls']==2 and h['car'], 'al terminar el partido lo que hiciste se suma a tu historial (y se guarda)', h)
    ok(isinstance(h['sk'],list) and len(h['sk'])==9 and h['sk'][3]==90 and h['rem']==[70,78], 'con amigos: mandas tus estadísticas y se usan las de cada quien', h)
    # v287: contra la CPU, cuando tú bateas sale la pantalla de descanso y el juego espera a que toques «Listo»
    await ev("state='play'; window.__autoListo=0; 1")
    rd=json.loads(await ev("""(()=>{ const o={}, S=BBS; player.pos.set(S.x,S.h+.3,S.z+9); __run(.5); bbmStart({team:1, d:1, N:3, role:'CC'}); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice());
      __run(8,()=>{ state='play'; return !!BBM.rd; }); o.rd=!!BBM.rd; o.ov=!ui('bbRd').hidden; o.hid=document.body.classList.contains('fish-open'); o.bar=ui('bbRdBar').querySelectorAll('.dz-pic').length;
      __run(4,()=>{ state='play'; }); o.waits=BBM.ph==='pa'; ui('bbRdGo').click(); __run(4,()=>{ state='play'; return BBM.ph==='pitch'; }); o.go=BBM.ph==='pitch' && !BBM.rd && ui('bbRd').hidden; o.duel=ui('bbDuel').hidden; bbmEnd(true); state='play'; return JSON.stringify(o); })()"""))
    await ev("window.__autoListo=1; 1")
    ok(rd['rd'] and rd['ov'] and rd['hid'] and rd['bar']==2 and rd['waits'] and rd['go'] and rd['duel'], 'contra la CPU: cuando bateas sale la pantalla de descanso (barra del duelo, sin botones); el juego espera tu «Listo»', rd)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
