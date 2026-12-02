# v285 (fútbol): juego libre en la cancha con amigos (ver test_v285_libre_red.py para el béisbol).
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
    bu=J(await G(B,"myUid"))
    await A.wait_for_timeout(2500)
    # ================= FÚTBOL =================
    ponF=lambda P,lx,lz,f=0: G(P,"(()=>{ state='play'; const x=STAD.x+(%s), z=STAD.z+(%s); player.pos.set(x,groundAt(x,z,99),z); player.vel.set(0,0,0); player.vy=0; player.facing=%s; STAD.lx=undefined; return 1; })()"%(lx,lz,f))
    await ponF(A,-10,0); await corre(.7,[A]); await ponF(B,10,0)
    await corre(6, hasta=(B,"FB.act && !BBM.on"))
    await corre(1)
    f1=J(await G(A,"({act:FB.act, gk:FB.ents.filter(e=>e.role==='GK').length, side:FB.ents.filter(e=>e.role==='GK').map(e=>Math.sign(e.pos.x-STAD.x))})"))
    ok(f1['act'] and f1['gk']==1, 'en la cancha de fútbol (sin partido) hay un solo portero de la CPU', f1)
    # 8) Ana lleva el balón: Beto lo ve pegado a Ana; Beto se lo quita y Ana lo ve
    await G(A,"(()=>{ const P=FB.p; player.pos.set(P.x-.4,groundAt(P.x,P.z,99),P.z); player.facing=Math.PI/2; return 1; })()")
    await corre(3, hasta=(B,"FB.ownU!==null && FB.ownU!==undefined"))
    f2=J(await G(A,"({own:FB.own, u:FBF.u===myUid, n:FBF.n})")); au=J(await G(A,"myUid"))
    f3=J(await G(B,"({ownU:FB.ownU, d:+Math.hypot(FB.p.x-fbRemoteByUid(FB.ownU).obj.position.x, FB.p.z-fbRemoteByUid(FB.ownU).obj.position.z).toFixed(2)})"))
    ok(f2['own'] and f2['u'] and f3['ownU']==au and f3['d']<1.6, 'Ana lleva el balón y Beto lo ve pegado a Ana', [f2,f3])
    await G(B,"(()=>{ const P=FB.p; player.pos.set(P.x+.3,groundAt(P.x,P.z,99),P.z); return 1; })()")
    await corre(4, hasta=(A,"!FB.own && FBF.u!==myUid"))
    f4=J(await G(A,"({own:FB.own, u:FBF.u})")); f5=J(await G(B,"({own:FB.own, u:FBF.u===myUid})"))
    ok(not f4['own'] and f4['u']==bu and f5['own'] and f5['u'], 'Beto le quita el balón a Ana y Ana lo ve', [f4,f5])
    # 9) la placa del fútbol y el aviso
    await G(A,"(()=>{ const [x,z]=FB.plate; player.pos.set(x,groundAt(x,z,99),z); return 1; })()"); await corre(1.2)
    q1=J(await G(A,"(()=>{ const a=fbActions(); return a&&[a[0].label, !!a[0].disabled]; })()"))
    q2=J(await G(A,"(()=>{ "+FAKE%("STAD.x+60","STAD.z+45")+" const a=fbActions(); "+UNFAKE+" return a&&[a[0].label, !!a[0].disabled]; })()"))
    ok(q1==['La cancha está ocupada (juego libre)',True] and q2==['⚽ Empezar partido',False], 'la placa del fútbol: ocupada con 5 o menos; con más de 5 se puede empezar', [q1,q2])
    await G(A,"(()=>{ fbPlay(0,1); state='play'; return 1; })()")
    await corre(9, hasta=(B,"!ui('libOv').hidden"))
    q3=J(await G(B,"({ov:!ui('libOv').hidden, s:ui('libOvS').textContent})"))
    await G(B,"(()=>{ LIBG.until=performance.now()-1; LIBG.acc=1; return 1; })()"); await corre(.5,[B])
    q4=J(await G(B,"({ov:!ui('libOv').hidden, pitch:fbInPitch(player.pos.x,player.pos.z), lz:+(player.pos.z-STAD.z).toFixed(1), act:FB.act})"))
    ok(q3['ov'] and not q4['ov'] and not q4['pitch'] and q4['lz']>55, 'Ana empieza un partido de fútbol: a Beto le sale «¿te unes?» y, si no, sale por el túnel', [q3,q4])
    en=J(await G(B,"(()=>{ I18N.set('en'); const t=[I18N.t('Juego libre'),I18N.t('La cancha está ocupada (juego libre)'),I18N.t('Va a empezar un partido, ¿te unes?'),I18N.t('Tirar')]; I18N.set('es'); return t; })()"))
    ok(en==['Free play','The field is busy (free play)','A game is about to start. Join in?','Throw'], 'en inglés', en)
    errs=J(await G(A,"[window.__bbfE||null, window.__libE||null, window.__bbmE||null]"))+J(await G(B,"[window.__bbfE||null, window.__libE||null, window.__bbmE||null]"))
    print('errores', ea[:3], eb[:3], errs); ok(not ea and not eb and not any(errs), 'sin errores')
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
