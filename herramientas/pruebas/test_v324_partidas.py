# v324, partidas sin estorbos: las naves no atrapan a quien juega un partido o pesca, no te jalan con la cuerda mientras juegas, el hockey sin goles no paga,
# los globos en la cancha y el campo (botones en el teléfono y partido de béisbol) y la pared invisible del fútbol y el béisbol.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def '+'m():'),globals())
U=r"""window.zAmigo=()=>{ const A=makeRemote(1,'Ana'); A.uid='ana1'; mp.remotes.set('ana1',A); return A; }; window.zJala=()=>{ const A=zAmigo(), p=player.pos.clone(); A.pos.set(p.x+12,p.y,p.z); A.target.copy(A.pos); for(let i=0;i<30;i++){ A.goneAt=0; A.bw=[4,0,0,0,1]; A.bwT=myUid; update(1/30,clock.elapsedTime+=1/30); } mp.remotes.delete('ana1'); return +Math.hypot(player.pos.x-p.x,player.pos.z-p.z).toFixed(1); };
window.zVe=i=>{ const q=ui(i).getBoundingClientRect(); return q.width>5?[q.left,q.top,q.right,q.bottom]:null; }; window.zEncima=()=>{ const L=['tJump','tDive','fbA','fbB','fbC','fbD','bbM','bbT','bbL','bbR','bbB','stick','hotbar'].map(i=>[i,zVe(i)]).filter(q=>q[1]), o=[]; L.forEach(([a,p],i)=>L.slice(i+1).forEach(([b,q])=>{ if(p[0]<q[2]-2&&q[0]<p[2]-2&&p[1]<q[3]-2&&q[1]<p[3]-2&&(/^t[JD]/.test(a)||/^t[JD]/.test(b))) o.push(a+'-'+b); })); return o; };
window.zGlobo=(x,y,z)=>{ const g=BL.find(b=>!b.pilot&&!b.remote); g.x=x; g.y=y; g.z=z; blEnter(g); paso(3); return !!player.balloon; }; 1"""
async def m():
  async with async_playwright() as p:
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await B.new_context(viewport={"width":740,"height":340},locale='es-MX',has_touch=True); pg=await ctx.new_page(); er=[]; pg.on('pageerror',lambda e: er.append(str(e)[:300]))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min',qDef:1,hints:false,weather:false,autoRes:false}));")
    async def ruta(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", ruta); await pg.goto("https://test.local/",timeout=240000); await pg.wait_for_function("window.__T&&window.__LD&&__LD.done",timeout=200000); ev=lambda s: pg.evaluate("s=>__T.ev(s)",s); await ev("window.requestAnimationFrame=()=>0; 1"); await ev(INI); await ev(U)
    async def j(q):
      try: return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
      except Exception as e: return ['FALLA',str(e)[:200]]+[None]*9
    # naves y cuerda
    r=await j("const o=[]; player.pos.set(20,groundAt(20,60,50),60); paso(3); o.push(abCanBe(),zJala()); player.pos.set(STAD.x,STAD.h+.1,STAD.z); fbMatchStart({team:0}); paso(5); o.push(abCanBe(),zJala()); fbMatchEnd(); player.pos.set(BBS.x,BBS.h+.1,BBS.z-40); paso(5); bbPracStart('field'); paso(3); o.push(abCanBe(),zJala()); bbPracEnd(true); player.pos.set(20,groundAt(20,60,50),60); paso(3); player.fish={ph:'cast',t:0,T:99}; o.push(abCanBe()); player.fish=null; return o;")
    ok(r[0] is True and r[1]>2 and r[2] is False and r[3]<.3 and r[4] is False and r[5]<.3 and r[6] is False,'caminando te pueden atrapar y jalar; en un partido, en el béisbol o pescando, no',r)
    r=await j("const d=[...Object.values(MINIS)].map(q=>q.def||q).find(q=>q&&q.id==='canasta'), d2=d||[...Object.values(MINIS)].map(q=>q.def||q).find(q=>q&&!q.multi&&q.id!=='hockey'); startMini(d2); paso(3); const x=zJala(); stopMini(); paso(3); return [d2.id,x];"); ok(r[1]==0,'en los juegos de la Feria tampoco te jalan',r)
    # hockey
    Q="const d=[...Object.values(MINIS)].map(q=>q.def||q).find(q=>q&&q.id==='hockey'), ix=MINIS.indexOf(d); d._side=%d; startMini(d); const A=zAmigo(); A.mg=[ix<0?MINIS.findIndex(q=>(q.def||q)===d):ix,0]; A.hk=%s; paso(3); const t=mgEl('mgScore').textContent; mp.remotes.delete('ana1'); paso(3); const r=[t,mgEl('mgResTitle').textContent,mgEl('mgResCoinRow').hidden,mgEl('mgResCoins').textContent]; stopMini(); return r;"
    a=await j(Q%(0,"[1,0,1]")); b=await j(Q%(1,"[0,0,-1,0,0,0,0,0,0,2,Date.now()/1000,5]")); c=await j(Q%(1,"[0,0,-1,0,0,0,0,1,2,2,Date.now()/1000,5]")); d=await j(Q%(1,"[0,0,-1,0,0,0,0,0,0,2,Date.now()/1000-70,5]"))
    ok(a[1]=='Tu rival se fue' and a[2] and b[1]=='Tu rival se fue' and b[2],'hockey: si se va 0 a 0 al empezar, no hay monedas (en los dos lados de la mesa)',[a,b]); ok(c[3]=='+6' and not c[2] and d[3]=='+3' and not d[2],'pero si ya hubo goles o pasó un minuto, sí',[c,d])
    # globos
    r=await j("player.pos.set(STAD.x,STAD.h+.1,STAD.z); fbMatchStart({team:0}); paso(6); const o=[zGlobo(STAD.x,STAD.h+6,STAD.z)]; paso(10); o.push(ui('tJump').textContent.trim(),!!zVe('tJump'),!!zVe('tDive'),!!zVe('tGest'),!!zVe('fbC'),zEncima()); const y0=BL[player.balloon.i].y; touchHold.up=true; paso(60); touchHold.up=false; o.push(BL[player.balloon.i].y-y0>3); blExit(true); paso(4); o.push(!!zVe('tJump'),!!zVe('fbC')); fbMatchEnd(); return o;")
    ok(r==[True,'Subir',True,True,False,True,[],True,False,True],'fútbol en globo en el teléfono: salen Subir y Bajar sin encimarse, y Subir sube',r)
    r=await j("player.pos.set(BBS.x,BBS.h+.1,BBS.z-40); paso(6); bbPracStart('field'); paso(4); const o=[zGlobo(player.pos.x,BBS.h+6,player.pos.z)]; paso(20); o.push(BBG.mode,!!zVe('tJump'),!!zVe('tDive')); BBG.holder='me'; bbLabels(true); o.push(!!zVe('bbT'),zEncima()); blExit(true); bbPracEnd(true); player.pos.set(20,groundAt(20,60,50),60); paso(6); o.push(ui('tJump').textContent.trim(),!!zVe('tGest')); return o;")
    ok(r==[True,'field',True,True,True,[],'Saltar',True],'en la práctica de béisbol también, y al bajarte todo vuelve a como estaba',r)
    r=await j("player.pos.set(BBS.x,BBS.h+.1,BBS.z-40); paso(6); zGlobo(player.pos.x,BBS.h+3,player.pos.z); ui('bbOv').hidden=true; bbmStart({diff:0,inn:1,team:0,role:'CF'}); paso(6); const o=[BBM.on,!!player.balloon]; o.push(zGlobo(player.pos.x,BBS.h+3,player.pos.z),BBM.on); bbmEnd(true); paso(3); return o;"); ok(r==[True,False,False,True],'en un partido de béisbol te bajas del globo y no te puedes subir; el partido sigue',r)
    ok(not er,'sin errores (un jugador)',er[:3]); await ctx.close()
    # pared invisible, con un amigo de verdad
    N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def k(i,q):
      try: return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
      except Exception as e: return ['FALLA',str(e)[:200]]+[None]*9
    async def red():
      P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
      for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def da(n,c=4):
      for _ in range(max(1,n//c)):
        for i in range(2): await ev(i,"for(let i=0;i<%d;i++){ paso(1); try{ arGuard(); if(typeof campoMuro!=='undefined') campoMuro(); }catch(e){} } 1"%c)
        await red()
    async def camina(x,z,yaw,n,pre=''): await ev(1,"%s player.pos.set(%s,groundAt(%s,%s,40),%s); player.vel.set(0,0,0); player.vy=0; yaw=%s; 1"%(pre,x,x,z,z,yaw)); await da(8); await ev(1,"keys.KeyW=true; 1"); await da(n); await ev(1,"keys.KeyW=false; 1"); return await k(1,"return [+(player.pos.x-STAD.x).toFixed(1),+(player.pos.z-STAD.z).toFixed(1),+(player.pos.x-BBS.x).toFixed(1),+(player.pos.z-BBS.z).toFixed(1),campoEn?campoEn(player.pos.x,player.pos.y,player.pos.z):''];")
    await da(8); r=await camina('STAD.x','STAD.z+STAD.TS*(STAD.OZ+4)','STAD.TS>0?0:Math.PI',260); ok(abs(r[1])<25,'sin partido, entras a la cancha caminando por el túnel',r)
    await ev(1,"player.pos.set(20,groundAt(20,60,50),60); 1"); await ev(0,"player.pos.set(FB.plate[0],STAD.h+.1,FB.plate[1]); paso(4); fbPlay(0,1); 1"); await da(40)
    r=await camina('STAD.x','STAD.z+STAD.TS*(STAD.OZ+4)','STAD.TS>0?0:Math.PI',260); m=await k(1,"return [!!fbFindNetMatch(), !!(fbActs=(typeof fbActions==='function'?fbActions():null)), hook.mode];".replace('fbActs=','')); r2=await k(1,"return [ui('libOv').hidden];"); ok(28<abs(r[1])<33 and r[4]=='' and r2[0],'con partido, llegas a la placa pero no pasas a la cancha, y empujar la pared no te saca',[r,m])
    r=await k(1,"const o=zz=>0; player.pos.set(STAD.x-75,STAD.h+12,STAD.z); player.grounded=false; const g=BL.find(b=>!b.pilot&&!b.remote); g.x=STAD.x-62; g.y=STAD.h+14; g.z=STAD.z; blEnter(g); paso(1); campoMuro(); g.vx=0; for(let i=0;i<200;i++){ g.x+=.15; paso(1); campoMuro(); } const x=g.x-STAD.x; blExit(true); return [+x.toFixed(1),!!fbFindNetMatch()];"); ok(r[0]<-54,'en globo tampoco',r)
    await ev(1,"player.pos.set(FB.plate[0],STAD.h+.1,FB.plate[1]); player.vel.set(0,0,0); paso(2); fbJoin(fbFindNetMatch(),1); 1"); await da(60); r=await k(1,"return [!!FB.M, FB.me&&FB.me.team, campoEn(player.pos.x,player.pos.y,player.pos.z)];"); ok(r[0] and r[1]==1,'si te unes en la placa, sí entras y juegas',r)
    await ev(1,"player.pos.set(STAD.x,STAD.h+.1,STAD.z+5); player.vel.set(0,0,0); 1"); await da(8); await ev(1,"yaw=0; keys.KeyW=true; 1"); await da(40); await ev(1,"keys.KeyW=false; 1"); r=await k(1,"return [+(player.pos.z-STAD.z).toFixed(1),!!FB.M];"); ok(r[1] and r[0]<2,'y te mueves normal por la cancha',r)
    await ev(1,"fbMatchEnd(); 1"); await ev(1,"player.pos.set(STAD.x+5,STAD.h+.1,STAD.z); 1"); await da(20); r=await k(1,"const p=player.pos.clone(); return [LIBG.kind, !ui('libOv').hidden, +(p.x-STAD.x).toFixed(1)];"); ok(r[0]=='fb' and r[1],'si ya estabas adentro, te pregunta si te unes (como siempre) y no te atora',r)
    await ev(1,"keys.KeyW=true; yaw=Math.PI/2; 1"); await da(20); r=await k(1,"keys.KeyW=false; return [+(player.pos.x-STAD.x).toFixed(1)];"); ok(abs(r[0]-5)>1,'y puedes caminar hacia afuera',r)
    await ev(0,"fbMatchEnd(); player.pos.set(BBM.plate[0],BBS.h+.2,BBM.plate[1]); paso(4); 1"); await ev(1,"libHide(); player.pos.set(20,groundAt(20,60,50),60); 1"); await da(12); await ev(0,"bbmStart({diff:0,inn:1,team:0,role:'CF',net:true}); 1"); await da(40)
    m=await k(0,"return [BBM.on,BBM.net,BBN.lead];"); r=await k(1,"const o=[!!bbnFind()], W=(x,z)=>{ player.pos.set(x,groundAt(x,z,30),z); player.vel.set(0,0,0); paso(1); campoMuro(); }; let a=null; for(let d=60;d<140&&!a;d+=.5){ if(!bbfZone(BBS.x,BBS.z-d)&&bbfZone(BBS.x,BBS.z-d+1)) a=d; } const z0=BBS.z-a-2; player.pos.set(BBS.x,BBS.h+30,z0); player.grounded=false; player.vy=0; paso(1); campoMuro(); for(let i=0;i<200;i++){ player.pos.z+=.15; player.pos.y=BBS.h+30; player.vy=0; paso(1); campoMuro(); } o.push(a,+(player.pos.z-BBS.z+a).toFixed(1)); return o;")
    ok(r[0] is True and r[2]<=.6,'el campo de béisbol también tiene su pared durante un partido con amigos (ni volando bajito)',[m,r])
    ok(not J[0][3] and not J[1][3],'sin errores (dos jugadores)',[J[0][3][:2],J[1][3][:2]]); await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
