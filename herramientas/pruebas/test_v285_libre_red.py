# v285: juego libre en los estadios con amigos.
# Béisbol: si hay otro jugador en el campo entras solo al juego libre (una pelota para todos): Ana la agarra, lanza desde el montículo
# con el medidor, Beto batea en el home y su batazo le llega a Ana; Ana se la tira a Beto (al que mira) y Beto la atrapa.
# La placa: con alguien jugando libre y 5 o menos en el estadio dice «La cancha está ocupada (juego libre)»; con más de 5 se puede
# empezar el partido y al que juega libre le sale «Va a empezar un partido, ¿te unes?» (10 s): si no, sale por el túnel.
# Fútbol: el balón libre es de todos (Ana lo lleva, Beto se lo quita), un solo portero de la CPU, y las mismas reglas de la placa.
import asyncio, re, sys, json, os
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("function wiMapDraw(g){","window.__G=s=>eval(s); function wiMapDraw(g){",1)
FAKE="""const fk=[]; for(let i=0;i<4;i++){ const k='fake'+i; fk.push(k); mp.remotes.set(k,{pos:new THREE.Vector3(%s,0,%s)}); }"""
UNFAKE="for(const k of fk) mp.remotes.delete(k);"
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":640,"height":300}, locale="es-MX"); await ctx.add_init_script("window.__NOR=true; localStorage.setItem('mundoPelucheEnLinea','{\"on\":true}');")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=page_html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    A,ea=await open_game(ctx,"Ana"); await A.evaluate("document.getElementById('mpCreate').click()"); await A.wait_for_timeout(1500)
    code=re.search(r'Código (\w{6})', await A.text_content('#roomDiag')).group(1)
    B,eb=await open_game(ctx,'Beto'); await B.wait_for_selector('#mpCode',state='visible',timeout=120000); await B.fill('#mpCode',code,timeout=120000); await B.evaluate("document.getElementById('mpJoin').click()"); await B.wait_for_timeout(1500)
    G=lambda P,s: P.evaluate("s=>{ try{ const v=__G(s); return JSON.stringify(v===undefined?null:v); }catch(e){ return JSON.stringify('ERR '+e); } }", s)
    J=lambda x: json.loads(x)
    STEP="(()=>{ state='play'; let t=clock.elapsedTime; for(let i=0;i<%d;i++){ t+=.05; clock.elapsedTime=t; update(.05,t); updateRemotes(.05,t); } sendPresence(true); return 1; })()"
    async def corre(seg, pags=None, hasta=None):
      pags=pags or [A,B]
      for i in range(int(seg/0.35)):
        for P in pags: await G(P,STEP%3)
        await A.wait_for_timeout(110)
        if hasta and J(await G(hasta[0],hasta[1])): return True
      return False
    pon=lambda P,lx,lz,f=0: G(P,"(()=>{ state='play'; const x=BBS.x+(%s), z=BBS.z+(%s); player.pos.set(x,groundAt(x,z,99),z); player.vel.set(0,0,0); player.vy=0; player.facing=%s; BBS.lx=undefined; return 1; })()"%(lx,lz,f))
    # ================= BÉISBOL =================
    # 1) los dos en el campo: entran solos al juego libre
    await A.wait_for_timeout(2500)
    await pon(A,6,-22); await corre(.7,[A]); await pon(B,-6,-22)
    vio=await corre(8, hasta=(B,"BBG.mode==='free'"))
    await corre(.8)
    r1=J(await G(A,"({mode:BBG.mode, hud:ui('bbHud').textContent, exit:ui('bbExit').hidden, act:bbActions(), bytes:mp.presBytes, ball:BBG.ball.visible, st:BBG.st})"))
    r2=J(await G(B,"({mode:BBG.mode, ball:BBG.ball.visible, inv:document.body.classList.contains('ar-noinv')})"))
    ok(r1['mode']=='free' and r2['mode']=='free' and r1['hud']=='Juego libre' and r1['exit'] and r1['act'] is None and r1['ball'] and r2['ball'] and r1['bytes']<3400,
       'los dos en el campo entran solos al juego libre (letrero «Juego libre», la pelota en el montículo; presencia %s bytes)'%r1['bytes'], [r1,r2])
    # 2) Ana va por la pelota y la agarra: Beto la ve en la mano de Ana
    await G(A,"(()=>{ const P=BBG.P; player.pos.set(P.x+.3,groundAt(P.x,P.z,99),P.z); return 1; })()")
    await corre(3, hasta=(B,"BBG.st==='held' && !!BBG.holder && !!BBG.holder.rem"))
    a2=J(await G(A,"({st:BBG.st, h:BBG.holder, u:BBF.u===myUid, lab:ui('bbM').hidden?'':ui('bbM').textContent})"))
    b2=J(await G(B,"({st:BBG.st, rem:BBG.holder&&BBG.holder.rem, d:+(BBG.P.distanceTo(fbRemoteByUid(BBG.holder.rem).obj.position)).toFixed(2)})"))
    ok(a2['st']=='held' and a2['h']=='me' and a2['u'] and a2['lab']=='Tirar' and b2['st']=='held' and b2['rem'] and b2['d']<1.6, 'Ana agarra la pelota (botón «Tirar») y Beto la ve en su mano', [a2,b2])
    # 3) Beto al home, Ana al montículo: a Ana le salen los lanzamientos; Ana lanza con el medidor en lo verde
    await pon(B,.95,.1,-1.5708); await G(A,"(()=>{ bbPlace(0,-BBS.MOUND,0); return 1; })()")
    await corre(2, hasta=(A,"bbfCanPitch()"))
    await corre(.5)
    a3=J(await G(A,"({can:bbfCanPitch(), btn:['M','T','L','R','B'].map(k=>ui('bb'+k).hidden?'':ui('bb'+k).textContent).join('|')})"))
    b3=J(await G(B,"({lab:ui('bbM').hidden?'':ui('bbM').textContent, box:BBG.zoneBox.visible})"))
    await G(A,"(()=>{ bbBtn('L',true); BBG.charge.t0=BBG.t-.605; bbBtn('L',false); return 1; })()")
    await corre(4, hasta=(B,"BBG.st==='pitch' && !!BBG.pitch && !!BBG.pitch.rem"))
    # (Ana se hace a un lado para no atrapar el batazo ella misma: la pelota puede ir directo al montículo)
    await pon(A,25,-40)
    a4=J(await G(A,"({st:BBG.st, type:BBG.pitch&&BBG.pitch.type, n:BBF.n})"))
    b4=J(await G(B,"({st:BBG.st, type:BBG.pitch&&BBG.pitch.type, tx:BBG.pitch&&+BBG.pitch.tx.toFixed(2), ty:BBG.pitch&&+BBG.pitch.ty.toFixed(2), n:BBF.n})"))
    ok(a3['can'] and a3['btn']=='|Curva|Rápida|Lenta|' and b3['lab']=='Batear' and b3['box'] and a4['type']=='r' and b4['st']=='pitch' and b4['type']=='r' and abs(b4['tx'])<.05 and abs(b4['ty']-.8)<.05,
       'con Beto en el home, a Ana le salen Rápida/Curva/Lenta; su lanzamiento (Rápida, al centro) le llega a Beto, que tiene «Batear»', [a3,b3,a4,b4])
    # 4) Beto batea a tiempo: su batazo llega a Ana (ahora la pelota la manda Beto)
    # (en la prueba los cuadros van lentos y sin red en medio: se marca la presencia de Ana como reciente para que no cuente como «se fue»)
    h4=J(await G(B,"""(()=>{ const pt=BBG.pitch; let i=0; for(;i<200;i++){ if(BBG.t+BB_CONTACT*BB_SW>=pt.t0+pt.T-.01) break; const t=clock.elapsedTime+.01; clock.elapsedTime=t; update(.01,t); for(const r of mp.remotes.values()) if(r.bbf) r.bbfT=performance.now(); }
      bbBtn('M',true); bbBtn('M',false); for(let j=0;j<20;j++){ const t=clock.elapsedTime+.03; clock.elapsedTime=t; update(.03,t); for(const r of mp.remotes.values()) if(r.bbf) r.bbfT=performance.now(); } sendPresence(true); return {i, st:BBG.st, u:BBF.u===myUid, n:BBF.n, vy:+BBG.V.y.toFixed(1)}; })()"""))
    await corre(3, hasta=(A,"BBG.st==='fly' && BBF.u!==myUid"))
    a5=J(await G(A,"({st:BBG.st, n:BBF.n, u:BBF.u, ring:BBG.landRing.visible})")); bu=J(await G(B,"myUid"))
    ok(h4['st']=='fly' and h4['u'] and a5['st']=='fly' and a5['u']==bu and a5['n']==h4['n'], 'Beto le pega a tiempo y su batazo le llega a Ana (la pelota ahora la manda Beto)', [h4,a5])
    # 5) Ana la recoge y se la tira a Beto (al que mira): Beto la atrapa
    got=await corre(12, hasta=(A,"(()=>{ if(BBG.holder==='me') return true; const P=BBG.P; if(BBG.st==='fly' && P.y<BBS.h+2) { player.pos.set(P.x+.3,groundAt(P.x,P.z,99),P.z); player.vel.set(0,0,0); } return false; })()"))
    if not got: print('   (Ana no la recoge)', await G(A,"({st:BBG.st, h:BBG.holder, P:[BBG.P.x-BBS.x,BBG.P.y-BBS.h,BBG.P.z-BBS.z].map(v=>+v.toFixed(1)), me:[player.pos.x-BBS.x,player.pos.z-BBS.z].map(v=>+v.toFixed(1)), u:BBF.u, n:BBF.n, mode:BBG.mode, landed:BBG.landed})"))
    await pon(A,0,-30,3.1416); await pon(B,0,-50,0)
    await corre(1.5)
    await G(A,"(()=>{ player.facing=Math.PI; bbBtn('M',true); bbBtn('M',false); sendPresence(true); return 1; })()")
    t5=J(await G(A,"({st:BBG.st, vz:+BBG.V.z.toFixed(1), u:BBF.u===myUid})"))
    await corre(5, hasta=(B,"BBG.holder==='me'"))
    b5=J(await G(B,"({st:BBG.st, h:BBG.holder, u:BBF.u===myUid, lab:ui('bbM').textContent})"))
    await corre(5, hasta=(A,"!!BBG.holder && !!BBG.holder.rem"))
    a6=J(await G(A,"({st:BBG.st, rem:BBG.holder&&BBG.holder.rem})"))
    ok(t5['st']=='fly' and t5['vz']<-5 and b5['h']=='me' and b5['u'] and b5['lab']=='Tirar' and a6['rem']==bu, 'Ana se la tira a Beto (al que mira) y Beto la atrapa', [t5,b5,a6])
    # 5b) si Beto se queda quieto con la pelota (su presencia no cambia, no manda nada nuevo), sigue siendo suya
    await corre(4.5); a7=J(await G(A,"({st:BBG.st, rem:BBG.holder&&BBG.holder.rem})"))
    ok(a7['st']=='held' and a7['rem']==bu, 'si Beto se queda quieto con la pelota, Ana la sigue viendo en su mano', a7)
    # 6) la placa: con Beto jugando libre y 2 en el estadio, no se puede empezar; con más de 5, sí
    await G(A,"(()=>{ const [x,z]=BBM.plate; player.pos.set(x,groundAt(x,z,99),z); return 1; })()"); await corre(1.2)
    p6=J(await G(A,"(()=>{ const a=bbActions(); return a&&[a[0].label, !!a[0].disabled]; })()"))
    p7=J(await G(A,"(()=>{ "+FAKE%("BBS.x+30","BBS.z+25")+" const a=bbActions(); "+UNFAKE+" return a&&[a[0].label, !!a[0].disabled]; })()"))
    ok(p6==['La cancha está ocupada (juego libre)',True] and p7==['⚾ Empezar partido',False], 'la placa: con alguien jugando libre y 5 o menos en el estadio está ocupada; con más de 5 se puede empezar', [p6,p7])
    # 7) Ana empieza el partido: a Beto le sale «Va a empezar un partido, ¿te unes?» y, si no, sale por el túnel
    await G(A,"(()=>{ bbmOvOpen(); BBM.pick={t:0,d:1,n:3,r:'LI'}; bbmOvRender(); ui('bbGo').click(); state='play'; return 1; })()")
    await corre(9, hasta=(B,"!ui('libOv').hidden"))
    b7=J(await G(B,"({ov:!ui('libOv').hidden, t:ui('libOvT').textContent, s:ui('libOvS').textContent, mode:BBG.mode})"))
    await G(B,"(()=>{ LIBG.until=performance.now()-1; LIBG.acc=1; return 1; })()"); await corre(.5,[B])
    b8=J(await G(B,"(()=>{ const lx=player.pos.x-BBS.x, lz=player.pos.z-BBS.z; return {ov:!ui('libOv').hidden, mode:BBG.mode, field:bbInField(player.pos.x,player.pos.z), box:bbInBox(lx,lz), lz:+lz.toFixed(1)}; })()"))
    ok(b7['ov'] and b7['t']=='Va a empezar un partido, ¿te unes?' and re.match(r'Si no, sales por el túnel en \d+ s',b7['s']) and b7['mode'] is None and not b8['ov'] and b8['mode'] is None and not b8['field'] and not b8['box'],
       'Ana empieza el partido: a Beto le sale «¿te unes?» (10 s) y, si no, sale por el túnel', [b7,b8])
    # 7b) si Beto vuelve a entrar al campo, otra vez la pregunta; «Unirme» abre la ventana del partido
    await pon(B,-6,-22); await corre(3, hasta=(B,"!ui('libOv').hidden"))
    j7=J(await G(B,"(()=>{ const o=!ui('libOv').hidden; ui('libUnir').click(); return {o, ov:!ui('libOv').hidden, bb:!ui('bbOv').hidden}; })()"))
    await G(B,"(()=>{ bbmOvClose(false); return 1; })()")
    ok(j7['o'] and not j7['ov'] and j7['bb'], 'si vuelve a entrar al campo, otra vez la pregunta; «Unirme» abre la ventana para escoger equipo', j7)
    await G(A,"(()=>{ bbmEnd(true); sendPresence(true); return 1; })()"); await G(B,"(()=>{ LIBG.join=0; LIBG.k=null; libHide(); return 1; })()")
    en=J(await G(B,"(()=>{ I18N.set('en'); const t=[I18N.t('Juego libre'),I18N.t('La cancha está ocupada (juego libre)'),I18N.t('Va a empezar un partido, ¿te unes?'),I18N.t('Tirar')]; I18N.set('es'); return t; })()"))
    ok(en==['Free play','The field is busy (free play)','A game is about to start. Join in?','Throw'], 'en inglés', en)
    errs=J(await G(A,"[window.__bbfE||null, window.__libE||null, window.__bbmE||null]"))+J(await G(B,"[window.__bbfE||null, window.__libE||null, window.__bbmE||null]"))
    print('errores', ea[:3], eb[:3], errs); ok(not ea and not eb and not any(errs), 'sin errores')
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
