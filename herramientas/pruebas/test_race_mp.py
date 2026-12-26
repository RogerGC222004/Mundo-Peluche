# Carrera de obstáculos con 3 jugadores en la misma sala: formarse, salir, caerse, llegar a la meta y ver el mismo resultado (rehecha el 26 dic 2026).
import asyncio, re, sys, json
exec(open('mp_base.py').read())
REAL=open('threerepo/build/three.min.js').read()
def cam(a,b):
  global page_html
  assert page_html.count(a)==1,a; page_html=page_html.replace(a,b)   # si el juego cambia, avisa en vez de quedarse sin efecto
cam('var arenaReady=true;','var arenaReady=true; window.__AR={RC, rcW, rcL, AR, AR_SPOTS, get remotes(){return mp.remotes}, myUid, terrainH};')
cam("function frame(){","renderer.render=()=>{}; function frame(){")   # no hace falta dibujar: así los tres juegos van rápido
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
STATE="""(()=>{ const R=window.__AR, me=R.AR.me, G=R.AR.G[3], P=__P(), h=id=>document.getElementById(id); return JSON.stringify({a:me.a, st:me.st, ph:G.ph, ms:Math.round(G.ms), pl:G.pl.length, gid:G.gid, fin:G.fin||[], rk:G.rk||[], ft:G.ft||{}, mio:me.finMs||0, uid:R.myUid, lead:!!R.AR.lead[3], sw:R.rcL(P.pos.x,P.pos.z).map(v=>+v.toFixed(1)), y:+(P.pos.y-R.RC.Y).toFixed(2), agua:!!P.swim, hud:h('arTxt').textContent, res:h('arRes').hidden?null:[h('arResTitle').textContent,h('arResText').textContent,h('arResCoins').textContent]}); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":500,"height":300}, locale='es-MX')
    await ctx.add_init_script("window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16); localStorage.setItem('mundoPelucheEnLinea','{\"on\":true,\"tip\":true}'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min', qDef:1, hints:false, weather:false, shadows:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=page_html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    A,ea=await open_game(ctx,'Ana'); await A.evaluate("document.getElementById('mpCreate').click()"); await A.wait_for_timeout(500)
    code=re.search(r'Código (\w{6})', await A.text_content('#roomDiag')).group(1); P=[A]; E=[ea]
    for n in ['Beto','Caro']:
      X,ex=await open_game(ctx,n); await X.fill('#mpCode',code); await X.evaluate("document.getElementById('mpJoin').click()"); await X.wait_for_timeout(1200); P.append(X); E.append(ex)
    st=lambda: asyncio.gather(*[X.evaluate(STATE) for X in P])
    async def hasta(f,seg):
      for _ in range(seg*2):
        S=[json.loads(x) for x in await st()]
        if f(S): return S,True
        await A.wait_for_timeout(500)
      return S,False
    pon=lambda X,s,w,y: X.evaluate("([s,w,y])=>{ const R=window.__AR, q=R.rcW(s,w,R.RC.Y+y), P=__P(); P.pos.copy(q); P.vel.set(0,0,0); P.vy=0; return 1; }",[s,w,y])
    N=['Ana','Beto','Caro']
    for orden,cae in (([1,0,2],False),([0,1],True)):
      print('— carrera', 'con una caída' if cae else 'donde llegan los tres', flush=True)
      for X in P: await X.evaluate("document.getElementById('arRes').hidden=true")
      # 1. formarse
      for k,X in enumerate(P): await X.evaluate("k=>{ const R=window.__AR, [x,z]=R.AR_SPOTS[3].plate; __P().pos.set(x+Math.cos(k*2.1)*.8,R.terrainH(x,z)+.05,z+Math.sin(k*2.1)*.8); return 1; }",k)   # cada quien en su lugar de la placa (encimados se empujan fuera)
      await A.wait_for_timeout(500); bot=[await X.evaluate("document.getElementById('act1').textContent") for X in P]
      for X in P: await X.evaluate("document.getElementById('act1').click()")
      S,v=await hasta(lambda S: all('Fila: 3' in s['hud'] for s in S),60); ok(v,'los 3 se forman y los 3 ven «Fila: 3»',[bot,[s['hud'] for s in S]])
      # 2. la salida
      S,v=await hasta(lambda S: all(s['ph']==3 and s['st']==2 for s in S),150)
      ok(v and all(s['pl']==3 for s in S) and len({s['gid'] for s in S})==1 and sum(s['lead'] for s in S)==1,'los 3 arrancan la misma carrera, y solo uno lleva la cuenta',[[s['ph'],s['st'],s['pl'],s['gid'],s['lead']] for s in S])
      ok(all(-3<s['sw'][0]<12 for s in S) and len({tuple(s['sw']) for s in S})==3,'cada quien sale de su lugar en la línea de salida',[s['sw'] for s in S])
      ve=[await X.evaluate("[...window.__AR.remotes.values()].filter(r=>r.az&&r.az[0]===3&&r.az[1]===2).length") for X in P]; ok(ve==[2,2,2],'cada quien ve correr a los otros dos',ve)
      # 3. la meta (y en la segunda carrera, Caro se cae al agua: queda fuera)
      if cae:
        await pon(P[2],100,15,0); S,v=await hasta(lambda S: S[2]['st']==3,40); ok(v and all(s['ph']==3 for s in S) and S[0]['st']==S[1]['st']==2,'Caro se cae al agua y queda fuera; los otros siguen corriendo',[[s['st'],s['ph']] for s in S])
      MT=[]
      for k,i in enumerate(orden):
        ult=k==len(orden)-1; await pon(P[i],388,k-1,.1); S,v=await hasta(lambda S: all(len(s['fin'])>=k+1 for s in S) and all((s['ph']==4)==ult for s in S),40)
        ok(v and all(S[i]['uid'] in s['fin'] and len(s['fin'])==k+1 for s in S) and S[i]['mio']>0 and (ult or f'llegaron {k+1}/3' in S[i]['hud']),f'{N[i]} cruza la meta y los 3 se enteran'+(' (con él se acaba la carrera)' if ult else ''),[S[i]['hud'],S[i]['mio'],[len(s['fin']) for s in S]])
        MT.append(S[i]['mio']); await A.wait_for_timeout(700)
      # 4. el resultado
      S,v=await hasta(lambda S: all(s['res'] for s in S),60); u=[s['uid'] for s in S]; L=orden+([2] if cae else [])
      ok(v and all(s['rk']==[u[i] for i in L] for s in S),'los 3 ven el mismo orden: '+', '.join(N[i] for i in L),[[N[u.index(q)] for q in s['rk']] for s in S])
      T=[next(s['ft'] for s in S if s['ft']).get(u[i],0) for i in orden] if any(s['ft'] for s in S) else []; ok(T==MT and T==sorted(T) and T[0]>0,'quien lleva la cuenta recibió el mismo tiempo que vio cada jugador',[T,MT])
      c=[int(re.sub(r'\D','',s['res'][2]) or 0) for s in S]; ok(c[L[0]]>c[L[1]]>c[L[2]]>0 and 'Ganaste' in S[L[0]]['res'][0] and '2º' in S[L[1]]['res'][0] and '3er' in S[L[2]]['res'][0] and all('3 jugadores' in s['res'][1] for s in S),'a cada quien le sale su lugar y sus monedas',[s['res'] for s in S])
      # 5. al terminar
      S,v=await hasta(lambda S: all(s['a']<0 or s['st']==0 for s in S) and all(s['ph']==0 for s in S),60); ok(v and all(s['sw'][0]<0 or abs(s['sw'][1])>14 or s['sw'][0]>406 for s in S),'al terminar los 3 salen de la pista y queda libre para otra',[[s['a'],s['st'],s['ph'],s['sw']] for s in S])
    ok(not any(E),'sin errores en los 3 juegos',[e[:3] for e in E]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
