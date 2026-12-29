# v283 (béisbol parte 3): béisbol con amigos en línea. Ana empieza el partido en la sala (lleva la cuenta), Beto se une por la placa
# (escoge equipo y posición; los lugares de otros no se pueden), antes de cada turno lanzador contra bateador sale «Listo» con
# «Esperando al bateador/lanzador…», el lanzamiento de Ana llega a Beto y su batazo llega a Ana, Beto en el campo agarra y tira,
# «Adelantar» no se puede si alguien juega, si Beto se va su lugar vuelve a la CPU, y si Ana se va Beto toma el partido.
# (v286: la alineación ahora se arma sola con las estadísticas; aquí se usa la de siempre, BBM_ORDER, para que los turnos caigan igual)
import asyncio, re, sys, json, os
exec(open('test_book_mp.py').read().split('async def m():')[0])
page_html=page_html.replace("function wiMapDraw(g){","window.__G=s=>eval(s); function wiMapDraw(g){",1)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--js-flags=--expose-gc"]); ctx=await b.new_context(viewport={"width":640,"height":300}, locale="es-MX"); await ctx.add_init_script("window.__NOR=true; localStorage.setItem('mundoPelucheEnLinea','{\"on\":true}');")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=page_html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    A,ea=await open_game(ctx,"Ana"); await A.evaluate("document.getElementById('mpCreate').click()"); await A.wait_for_timeout(1500)
    code=re.search(r'Código (\w{6})', await A.text_content('#roomDiag')).group(1)
    async def entra(n):
      X,ex=await open_game(ctx,n); await X.wait_for_selector('#mpCode',state='visible',timeout=120000); await X.fill('#mpCode',code,timeout=120000); await X.evaluate("document.getElementById('mpJoin').click()"); await X.wait_for_timeout(1500); return X,ex
    B,eb=await entra('Beto')
    G=lambda P,s: P.evaluate("s=>{ try{ const v=__G(s); if(window.gc && (window.__gc=(window.__gc||0)+1)%8===0) gc(); return JSON.stringify(v===undefined?null:v); }catch(e){ return JSON.stringify('ERR '+e); } }", s)
    J=lambda x: json.loads(x)
    STEP="(()=>{ state='play'; let t=clock.elapsedTime; for(let i=0;i<%d;i++){ t+=.05; clock.elapsedTime=t; update(.05,t); updateRemotes(.05,t); } sendPresence(true); return 1; })()"
    async def corre(seg, pags=None, hasta=None):
      pags=pags or [A,B]
      for i in range(int(seg/0.35)):
        for P in pags: await G(P,STEP%3)
        await A.wait_for_timeout(110)
        if hasta and J(await G(hasta[0],hasta[1])): return True
      return False
    for P,dx in [(A,0),(B,1.2)]: await G(P,"(()=>{ state='play'; const [x,z]=BBM.plate; player.pos.set(x+%s,BBS.h+.1,z); player.vel.set(0,0,0); sendPresence(true); return 1; })()"%dx)
    await corre(1.2)
    # 1) Ana empieza en la sala (es la que lleva la cuenta)
    a0=J(await G(A,"(()=>{ const a=bbActions(); return a&&a[0].label; })()"))
    await G(A,"(()=>{ bbmOvOpen(); BBM.pick={t:0,d:1,n:3,r:'LI'}; bbmOvRender(); const t=ui('bbTitle').textContent; ui('bbGo').click(); BBM.teams.forEach(T=>T.order=BBM_ORDER.slice()); state='play'; return t; })()")
    await corre(1.5)
    r=J(await G(A,"({net:BBM.net, lead:BBN.lead, on:BBM.on, bytes:mp.presBytes, ents:BBG.ents.length})"))
    ok(a0=='⚾ Empezar partido' and r['net'] and r['lead'] and r['on'] and r['bytes']<3400, 'en la sala, la placa dice «Empezar partido» y Ana lleva la cuenta del partido (presencia %s bytes)'%r['bytes'], [a0,r])
    vio=await corre(9, hasta=(B,"!!bbnFind()"))
    if not vio: print('   (Beto aún no ve el partido de Ana)', await G(B,"(()=>{ const o=[]; for(const r of mp.remotes.values()) o.push({u:uidOf(r), bbm:!!r.bbm, age:Math.round(performance.now()-(r.bbmT||0)), ph:r.bbm&&r.bbm.ph, bbp:!!r.bbp}); return o; })()"), await G(A,"({on:BBM.on, lead:BBN.lead, bytes:mp.presBytes, sent:!!(bbnPresence().bbm)})"))
    # 2) Beto se une: en la ventana no puede escoger el lugar de Ana; escoge campocorto de los azules (el 1º al bat)
    rb=J(await G(B,"""(()=>{ const a=bbActions(); const lab=a&&a[0].label; a[0].run(); BBM.pick.t=0; bbmOvRender(); const li=ui('bbOP').querySelector('[data-v="LI"]'); const o={lab, title:ui('bbTitle').textContent, innHidden:ui('bbON').hidden, liDis:li.disabled, liTxt:li.querySelector('small').textContent};
      BBM.pick.t=1; BBM.pick.r='CC'; bbmOvRender(); ui('bbGo').click(); state='play'; return o; })()"""))
    await corre(3, hasta=(B,"BBM.on"))
    await corre(1)
    r1=J(await G(B,"({on:BBM.on, net:BBM.net, lead:BBN.lead, me:BBM.me, inn:BBM.inn, ents:BBG.ents.length})"))
    r2=J(await G(A,"({hum:bbmHumans().map(p=>[p.t,p.role,p.me?'yo':'otro']), ccEnt:!!bbmPl(1,'CC').ent})"))
    ok(rb['lab']=='⚾ Unirme al partido' and rb['innHidden'] and rb['liDis'] and rb['liTxt']=='Ana' and r1['on'] and r1['net'] and not r1['lead'] and r1['me']=={'team':1,'role':'CC'} and len(r2['hum'])==2 and not r2['ccEnt'],
       'Beto se une por la placa: el lugar de Ana sale ocupado («Ana»), escoge campocorto de los azules y toma el lugar del de la CPU', [rb,r1,r2])
    # 3) «Listo» antes del turno lanzador (Ana) contra bateador (Beto)
    await corre(6, hasta=(A,"!!BBM.rd"))
    await corre(.8)
    s1=J(await G(A,"({rd:BBM.rd, ov:!ui('bbRd').hidden, ph:BBM.ph})")); s2=J(await G(B,"({rd:BBM.rd, ov:!ui('bbRd').hidden, txt:ui('bbRdBar').querySelectorAll('.dz-pic').length, hid:document.body.classList.contains('fish-open')})"))
    await G(A,"(()=>{ ui('bbRdGo').click(); return 1; })()"); await corre(1)
    s3=J(await G(A,"({w:ui('bbRdW').textContent, ph:BBM.ph, go:ui('bbRdGo').hidden, hid:document.body.classList.contains('fish-open')})")); s4=J(await G(B,"({rd:BBM.rd, ov:!ui('bbRd').hidden})"))
    await G(B,"(()=>{ ui('bbRdGo').click(); return 1; })()"); await corre(1.5)
    s5=J(await G(A,"({rd:BBM.rd, ph:BBM.ph, ov:!ui('bbRd').hidden})")); s6=J(await G(B,"({ov:!ui('bbRd').hidden, job:bbmMyJob()})"))
    ok(s1['ov'] and s1['ph']=='pa' and s2['ov'] and s2['txt']==2 and s2['hid'] and s3['w']=='Esperando al bateador…' and s3['ph']=='pa' and s3['go'] and s3['hid'] and s4['rd']['p'] and not s4['rd']['b'] and s4['ov'] and s5['rd'] is None and s5['ph']=='pitch' and not s5['ov'] and not s6['ov'] and s6['job']=='bat',
       'antes del turno: pantalla de descanso con la barra del duelo y «Listo» en medio (sin los botones del juego); Ana toca «Listo» y ve «Esperando al bateador…»; cuando Beto también, empieza', [s1,s2,s3,s4,s5,s6])
    # 4) Ana lanza (medidor) y Beto ve llegar el lanzamiento; Beto batea a tiempo y su batazo llega a Ana
    await G(A,"(()=>{ BBM.pitWait=0; BBG.aim={x:0,y:.8}; bbBtn('L',true); return 1; })()")
    await G(A,"(()=>{ for(let i=0;i<60;i++){ if(Math.abs(bbMeterAt(BBG.t-BBG.charge.t0)-.55)<.03) break; const t=clock.elapsedTime+.02; clock.elapsedTime=t; update(.02,t); } bbBtn('L',false); return 1; })()")
    await corre(2.5, hasta=(B,"!!(BBG.pitch && BBG.pitch.loc)"))
    v1=J(await G(B,"(()=>{ const p=BBG.pitch; const o={loc:!!(p&&p.loc), ring:BBG.zoneRing.position.distanceTo(bbW(p?p.tx:0,p?p.ty:0,0))<.02, tx:p&&p.tx, ty:p&&p.ty}; if(p){ p.t0=BBG.t+BB_CONTACT*BB_SW-p.T; BBG.cur={x:p.tx,y:p.ty+.18}; bbSwing(); o.hit=!!BBG.hitAt; } return o; })()"))
    ln0=J(await G(A,"BBM.ln"))
    await corre(2.5, hasta=(A,"BBM.ln>%d"%ln0))
    v2=J(await G(A,"({ln:BBM.ln, st:BBG.st, ph:BBM.ph, run:BBM.runners.some(r=>r.pl.u && !r.pl.me)})"))
    await corre(1); v3=J(await G(B,"({ln:BBN.ln, job:bbmMyJob(), st:BBG.st})"))
    ok(v1['loc'] and v1['ring'] and abs(v1['tx'])<.05 and abs(v1['ty']-.8)<.05 and v1['hit'] and v2['ln']==ln0+1 and v2['ph'] in ('play','after','pa') and v3['ln']==v2['ln'],
       'el lanzamiento de Ana (a donde apuntó) le llega a Beto con su circulito; Beto le pega a tiempo y su batazo sale en el juego de Ana y de Beto', [v1,v2,v3])
    await corre(14, hasta=(A,"BBM.ph==='pa' || BBM.ph==='pitch'"))
    await corre(1.2)
    k1=J(await G(A,"bbmPl(1,'CC').st")); k2=J(await G(B,"bbmPl(1,'CC').st"))
    ok(k1['ab']+k1['bb']>=1 and k1==k2, 'el turno de Beto queda en las estadísticas, igual en los dos teléfonos', [k1,k2])
    # 5) Beto en el campo: tercer out y abajo de la 1ª (los azules al campo). Una rola hacia Beto: la agarra y tira a 1ª
    await G(A,"(()=>{ BBM.fast=false; BBM.runners.forEach(r=>{ if(r.ent) bbmDropEnt(r.pl); }); BBM.runners=[]; BBM.outs=3; BBM.ph='after'; BBM.ph_t=0; BBM.endHalf=true; return 1; })()")
    await corre(4, hasta=(A,"!BBM.top && BBM.ph==='pitch'"))
    await G(B,"(()=>{ const xz=BBM_DEF.CC; player.pos.set(BBS.x+xz[0],BBS.h+.1,BBS.z+xz[1]); return 1; })()"); await corre(1)
    f0=J(await G(A,"({top:BBM.top, ph:BBM.ph, job:bbmJobOf(1,'CC'), fast:(()=>{ const L={M:'',T:'',L:'',R:'',B:''}; bbmLabels(L); return L.M; })()})"))
    await G(A,"(()=>{ BBM.pitWait=99; BBG.st='none'; BBG.P.copy(bbW(0,.8,0)); BBG.ball.visible=true; BBM.bat=bbmBatter(); bbLaunch(-.25,-.05,22); bbmInPlay(); return 1; })()")
    await corre(1.2, hasta=(B,"BBG.landRing.visible"))
    g1=J(await G(B,"({ring:BBG.landRing.visible, st:BBG.st})"))
    for i in range(14):
      await G(B,"(()=>{ const L=[BBG.landRing.position.x,BBG.landRing.position.z], P=BBG.P, tx=BBG.landRing.visible?L[0]:P.x, tz=BBG.landRing.visible?L[1]:P.z, dx=tx-player.pos.x, dz=tz-player.pos.z, d=Math.hypot(dx,dz); if(d>.2){ player.pos.x+=dx/d*Math.min(d,1.1); player.pos.z+=dz/d*Math.min(d,1.1); } return 1; })()")
      await corre(.35)
      if J(await G(B,"BBG.holder==='me'")): break
    g2=J(await G(B,"({holder:BBG.holder==='me', btn:['M','T','L','R','B'].map(k=>ui('bb'+k).hidden?'':ui('bb'+k).textContent).join('|')})"))
    o0=J(await G(A,"BBM.outs"))
    await G(B,"(()=>{ bbBtn('R',true); bbBtn('R',false); return 1; })()")
    await corre(3, hasta=(A,"BBM.outs>%d"%o0))
    g3=J(await G(A,"({outs:BBM.outs, res:BBG.res})")); await corre(.7); g4=J(await G(B,"BBM.outs"))
    ok(f0['top']==False and f0['job']=='field' and f0['fast']=='' and g1['ring'] and g2['holder'] and g2['btn']=='|2ª|3ª|1ª|Home' and g3['outs']==o0+1 and g4==g3['outs'],
       'Beto en el campo: «Adelantar» no sale (alguien juega); la rola: Beto ve el círculo, la agarra (lo decide Ana) y su tiro a 1ª es out en los dos', [f0,g1,g2,g3,g4])
    # 6) Beto se va: su lugar vuelve a la CPU; luego vuelve a entrar a media partida
    await G(B,"(()=>{ bbmEnd(); sendPresence(true); return 1; })()"); await corre(4.5, hasta=(A,"!bbmPl(1,'CC').human && !!bbmPl(1,'CC').ent"))
    l1=J(await G(A,"({hum:bbmHumans().length, cc:bbmPl(1,'CC').human, ent:!!bbmPl(1,'CC').ent})"))
    ok(l1['hum']==1 and not l1['cc'] and l1['ent'], 'Beto se va: su lugar vuelve a la CPU', l1)
    await G(B,"(()=>{ state='play'; const [x,z]=BBM.plate; player.pos.set(x+1.2,BBS.h+.1,z); const m=bbnFind(); bbnJoin(m,1,'LR1'); return !!m; })()")
    await corre(4, hasta=(B,"BBM.on"))
    j1=J(await G(B,"({on:BBM.on, me:BBM.me, inn:BBM.inn})"))
    ok(j1['on'] and j1['me']=={'team':1,'role':'LR1'}, 'Beto vuelve a entrar a media partida (relevista, lanza la 2ª)', j1)
    # 6b) abajo de la 2ª lanza Beto (desde su teléfono): apunta, medidor, y Ana lanza a donde Beto apuntó
    await G(A,"(()=>{ BBM.fast=false; BBM.runners.forEach(r=>{ if(r.ent) bbmDropEnt(r.pl); }); BBM.runners=[]; BBM.inn=2; BBM.top=false; bbmHalfStart(); return 1; })()")
    await corre(5, hasta=(B,"bbmMyJob()==='pitch' && BBM.ph==='pitch'"))
    await corre(1.5)
    p0=J(await G(B,"({job:bbmMyJob(), pit:BBM.pit, btn:['M','T','L','R','B'].map(k=>ui('bb'+k).hidden?'':ui('bb'+k).textContent).join('|')})"))
    pn0=J(await G(A,"BBM.pn"))
    await G(B,"(()=>{ BBG.aim={x:.2,y:.7}; bbBtn('R',true); for(let i=0;i<60;i++){ if(Math.abs(bbMeterAt(BBG.t-BBG.charge.t0)-.55)<.03) break; const t=clock.elapsedTime+.02; clock.elapsedTime=t; update(.02,t); } bbBtn('R',false); return 1; })()")
    await corre(3, hasta=(A,"BBM.pn>%d"%pn0))
    p1=J(await G(A,"(()=>{ const p=BBG.pitch; return {pn:BBM.pn, type:p&&p.type, tx:p&&+p.tx.toFixed(2), ty:p&&+p.ty.toFixed(2), np:bbmPl(1,'LR1').st.np, fast:(()=>{ const L={M:'',T:'',L:'',R:'',B:''}; bbmLabels(L); return L.M; })()}; })()"))
    ok(p0['job']=='pitch' and p0['pit']=='LR1' and p0['btn']=='|Curva|Rápida|Lenta|' and p1['pn']==pn0+1 and p1['type']=='l' and p1['tx']==.2 and p1['ty']==.7 and p1['np']==1 and p1['fast']=='',
       'en la 2ª lanza Beto desde su teléfono: el lanzamiento (Lenta, a donde apuntó) sale en el juego de Ana', [p0,p1])
    # 7) Ana se va: Beto toma el partido y sigue
    await G(A,"(()=>{ bbmEnd(true); sendPresence(true); return 1; })()")
    await corre(4.5, [A,B], hasta=(B,"BBN.lead"))
    e1=J(await G(B,"({on:BBM.on, lead:BBN.lead, ents:BBG.ents.length, ph:BBM.ph, pn:BBM.pn, li:bbmPl(0,'LI').human})"))
    await corre(8,[B]); e2=J(await G(B,"({pn:BBM.pn, ph:BBM.ph, inn:BBM.inn, top:BBM.top, outs:BBM.outs, err:window.__bbmE||null})"))
    ok(e1['on'] and e1['lead'] and e1['ents']>=9 and not e1['li'] and (e2['pn']>e1['pn'] or e2['inn']>1 or e2['ph']!=e1['ph']) and not e2['err'], 'Ana se va: Beto toma el partido (el lugar de Ana vuelve a la CPU) y el juego sigue', [e1,e2])
    en=J(await G(B,"(()=>{ I18N.set('en'); const t=[I18N.t('Esperando al bateador…'),I18N.t('⚾ Unirme al partido'),I18N.t('Listo')]; I18N.set('es'); return t; })()"))
    ok(en==['Waiting for the batter…','⚾ Join the game','Ready'], 'en inglés', en)
    ea2=J(await G(A,"window.__bbmE||null")); eb2=J(await G(B,"window.__bbmE||null"))
    print('errores', ea[:3], eb[:3], ea2, eb2); ok(not ea and not eb and not ea2 and not eb2, 'sin errores')
    print('RESUMEN %d bien de %d'%(sum(R),len(R))); await b.close()
asyncio.run(m())
