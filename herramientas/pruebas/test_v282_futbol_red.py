# v282: fútbol con amigos en línea: el líder lleva el partido, los demás se unen por la placa, ven el mismo balón y marcador,
# sus patadas llegan al líder, «Cambiar» al mismo tiempo nunca deja a dos en el mismo peluche y, si el líder se va, otro toma su lugar.
import asyncio, re, sys, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # v293: su propia carpeta (antes, la de un chat viejo)
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("function wiMapDraw(g){","window.__G=s=>eval(s); function wiMapDraw(g){",1)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":500,"height":300}); await ctx.add_init_script("window.__NOR=true; localStorage.setItem('mundoPelucheEnLinea','{\"on\":true,\"tip\":true}')")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=page_html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    A,ea=await open_game(ctx,'Ana'); await A.evaluate("document.getElementById('mpCreate').click()"); await A.wait_for_timeout(500)
    code=re.search(r'Código (\w{6})', await A.text_content('#roomDiag')).group(1)
    async def entra(n):
      X,ex=await open_game(ctx,n); await X.wait_for_selector('#mpCode',state='visible',timeout=120000); await X.fill('#mpCode',code,timeout=120000); await X.evaluate("document.getElementById('mpJoin').click()"); await X.wait_for_timeout(1500); return X,ex
    B,eb=await entra('Beto')
    G=lambda P,s: P.evaluate("s=>{ try{ const v=__G(s); return JSON.stringify(v===undefined?null:v); }catch(e){ return JSON.stringify('ERR '+e); } }", s)
    J=lambda x: json.loads(x)
    ok=lambda c,t: print(('BIEN ' if c else 'MAL  ')+t)
    STEP="(()=>{ let t=clock.elapsedTime; for(let i=0;i<%d;i++){ t+=.05; clock.elapsedTime=t; update(.05,t); updateRemotes(.05,t); } sendPresence(true); return 1; })()"
    async def corre(seg, pags=None):
      pags=pags or [A,B]
      for i in range(int(seg/0.35)):
        for P in pags: await G(P,STEP%3)
        await A.wait_for_timeout(120)
    pos="(()=>{ const [x,z]=FB.plate; player.pos.set(x+%s,STAD.h+.08,z-2); player.vel.set(0,0,0); sendPresence(true); return 1; })()"
    for P,dx in [(A,0),(B,2)]: await G(P,pos%dx)
    await A.wait_for_timeout(1500)
    # 1) Ana empieza
    r=J(await G(A,"(()=>{ fbPlay(0,1); sendPresence(true); return {net:!!(FB.M&&FB.M.net), lead:FB.N.lead, bytes:mp.presBytes, ents:FB.ents.length, uid:myUid}; })()"))
    await corre(1.5); r['bytes']=J(await G(A,"mp.presBytes"))
    ok(r['net'] and r['lead'] and r['ents']==21 and r['bytes']<3400, 'Ana empieza un partido en la sala y lleva la cuenta (presencia %s bytes) %s'%(r['bytes'],r))
    # 2) Beto se une a los rojos (el equipo de Ana)
    print('ve', await G(B,"(()=>{ const m=fbFindNetMatch(); if(m) fbJoin(m,0); return !!m; })()"))
    await corre(3.5)
    rb=J(await G(B,"({m:!!FB.M, mirror:fbMirror(), team:FB.me&&FB.me.team, ents:FB.ents.length, uid:myUid})"))
    ra=J(await G(A,"({hum:fbHumans().length, ents:FB.ents.length, rojos:FB.M.teams[0].slots.filter(s=>s.h).length})"))
    ok(rb['m'] and rb['mirror'] and rb['team']==0 and ra['hum']==2 and ra['ents']==20 and ra['rojos']==2 and rb['ents']==20, 'Beto se une a los rojos con Ana: toma el lugar de uno de la CPU y ve a los mismos 20 %s %s'%(ra,rb))
    # 3) el balón se ve igual
    await G(A,"(()=>{ FB.M.ph='play'; FB.M.sp=null; FB.own=false; FB.car=null; FB.kh=null; FB.ownU=null; FB.p.set(STAD.x+5,STAD.h+.38,STAD.z+8); FB.v.set(0,0,0); for(const e of FB.ents){ e.kcd=99; } return 1; })()")
    await corre(1.5)
    ra=J(await G(A,"[FB.p.x-STAD.x,FB.p.z-STAD.z]")); rb=J(await G(B,"[FB.p.x-STAD.x,FB.p.z-STAD.z]"))
    ok(abs(ra[0]-rb[0])<.6 and abs(ra[1]-rb[1])<.6, 'Beto ve el balón donde lo tiene Ana %s %s'%(ra,rb))
    # 4) Beto lo agarra y patea: Ana lo ve
    await G(B,"(()=>{ player.pos.set(FB.p.x-.5,STAD.h+.08,FB.p.z); player.facing=Math.PI/2; player.vel.set(0,0,0); return 1; })()")
    await corre(1.5)
    r1=J(await G(B,"({own:FB.own})")); r2=J(await G(A,"({ownU:FB.ownU, beto:fbHumans().find(h=>!h.me && h.team===0 && h.u===FB.ownU)?1:0})"))
    await G(B,"(()=>{ FB.own=true; fbKick(14,2,0); sendPresence(true); return 1; })()"); await corre(.7)
    r3=J(await G(A,"({vx:FB.v.x, x:FB.p.x-STAD.x, ownU:FB.ownU})"))
    ok(r1['own'] and r2['beto']==1 and (r3['vx']>3 or r3['x']>ra[0]+4) and r3['ownU'] is None, 'Beto agarra el balón (Ana lo ve con él) y su patada llega a Ana %s %s %s'%(r1,r2,r3))
    # 5) Ana y Beto tocan «Cambiar» al mismo tiempo por el mismo compañero
    await A.wait_for_timeout(500)
    tgt=J(await G(A,"(()=>{ FB.own=false; FB.ownU=null; FB.car=null; const e=FB.ents.find(q=>q.team===0 && q.role==='MF'); return e.id; })()"))
    await asyncio.gather(G(B,"(()=>{ FB.own=false; FB.N.sw=[++FB.N.ss,%d]; sendPresence(true); return 1; })()"%tgt), G(A,"(()=>{ FB.own=false; fbClaim(myUid,FB.ents.find(q=>q.id===%d)); return 1; })()"%tgt))
    await corre(2.5)
    r=J(await G(A,"(()=>{ const T=FB.M.teams[0]; const hs=T.slots.filter(s=>s.h); const both=T.slots.filter(s=>s.h&&s.e).length; return {humanos:hs.length, distintos:new Set(hs.map(s=>s.h)).size, dobles:both, ents:FB.ents.length, enLugar:FB.ents.every(e=>FB.M.teams[e.team].slots[e.slot].e===e), ana:FB.me.slot}; })()"))
    rb=J(await G(B,"FB.me.slot"))
    ok(r['humanos']==2 and r['distintos']==2 and r['dobles']==0 and r['ents']==20 and r['enLugar'] and r['ana']!=rb, '«Cambiar» al mismo tiempo por el mismo compañero: el primero se lo queda y el otro recibe a otro; nadie comparte peluche (Ana %s, Beto %s) %s'%(r['ana'],rb,r))
    # 6) gol: todos ven el marcador
    await G(A,"(()=>{ FB.M.ph='play'; FB.M.sp=null; FB.own=false; FB.ownU=null; FB.car=null; FB.kh=null; for(const k of FB.keepers){ k.miss=99; k.cool=99; } FB.p.set(STAD.x+STAD.PX-1,STAD.h+.5,STAD.z); FB.v.set(15,0,0); return 1; })()")
    await corre(2)
    ra=J(await G(A,"STAD_FX.score")); rb=J(await G(B,"STAD_FX.score"))
    ok(sum(ra)>=1 and ra==rb, 'gol: los dos ven el mismo marcador %s %s'%(ra,rb))
    # 7) Ana se va: Beto toma el partido y sigue
    await G(A,"(()=>{ fbMatchEnd(); sendPresence(true); return 1; })()")
    await corre(4.5)
    rb=J(await G(B,"({m:!!FB.M, lead:FB.N.lead, ents:FB.ents.length, ph:FB.M&&FB.M.ph, t:FB.M&&FB.M.t})"))
    await corre(1.5,[B]); rb2=J(await G(B,"({t:FB.M&&FB.M.t})"))
    ok(rb['m'] and rb['lead'] and rb['ents']==21 and rb2['t']>rb['t'], 'Ana se va: Beto toma el partido, el lugar de Ana vuelve a la CPU y sigue el juego %s %s'%(rb,rb2))
    print('errores', ea[:3], eb[:3]); ok(not ea and not eb, 'sin errores')
    await b.close()
asyncio.run(m())
