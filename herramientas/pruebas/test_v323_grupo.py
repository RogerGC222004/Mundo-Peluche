# v323, ronda 3 del cohete (ideas de Roger): tres juegos de verdad conectados entre sí. Cada cohete con su grupo, verse adentro, tomar la palanca, baja otro cohete del cielo,
# y si el dueño se va, el cohete se queda con los que siguen adentro.
import asyncio, json, os
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
from playwright.async_api import async_playwright
H=r"""GXT.foto=1; mp.room={presence:async p=>{ window.QSAL9=JSON.stringify(p); }, leave:async()=>{}}; mp.connected=true; mp.code='X'; profile.name='%s'; window.BOTS=()=>((SP.on?spaceActions():rocketActions())||[]).filter(a=>a).map(a=>a.label); window.TOCAB=t=>{ const a=((SP.on?spaceActions():rocketActions())||[]).find(a=>a&&a.label.includes(t)); if(!a) return false; a.run(); return true; };
window.MANDA9=()=>{ mp.lastPayload=''; sendPresence(true); return window.QSAL9; }; window.OYE9=L=>{ onPeers({peers:L}); return mp.remotes.size; };
window.EST9=()=>{ const G=triGente(), R=CBN.C?CBN.R.g.position:null; return {on:SP.on, mode:SP.mode, crew:SP.crew, seat:SP.seat, rk:player.rk?player.rk.ph:'', pad:RK.i, cab:CBN.on, a:triAsiento(), v:CBN.v, mio:CBN.C?+!!CBN.C.mio:-1, toma:CBN.C?+!!CBN.C.toma:-1, n:G.length, b:BOTS(), vel:Math.round(SP.speed||0), pr:TRI.presta, pads:TRI.pads.map(p=>p.st), pos:R?[Math.round(R.x),Math.round(R.y),Math.round(R.z)]:null, pie:!player.rk&&!SP.on, mr:myRocket.g.visible}; };
window.PADA9=k=>{ const P=RKS[k], q=[0,RK_LADDER_Z+.9], c=Math.cos(P.yaw), s=Math.sin(P.yaw); player.pos.set(P.x+q[0]*c+q[1]*s,P.h,P.z-q[0]*s+q[1]*c); player.vel.set(0,0,0); }; mp.remotes.clear(); 1"""
# (tres juegos abiertos a la vez pesan mucho: aquí no se dibuja nada, solo se revisa lo que pasa)
SIN="for(const k of ['texImage2D','texSubImage2D','texStorage2D','texImage3D','texSubImage3D','texStorage3D','generateMipmap','bufferData','bufferSubData','drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','renderbufferStorage','renderbufferStorageMultisample','blitFramebuffer']) WebGL2RenderingContext.prototype[k]=function(){}; WebGL2RenderingContext.prototype.checkFramebufferStatus=()=>36053; WebGL2RenderingContext.prototype.getError=()=>0; localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min',qDef:1,hints:false,weather:false,autoRes:false}));"
async def abre3(b):
  c=await b.new_context(viewport={"width":320,"height":160},locale='es-MX'); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e: er.append(str(e)[:300])); pg.on('console',lambda m: er.append(m.text[:300]) if m.type=='warning' and re.match(r'(cabina|amigas|poco a poco)',m.text) else None); await pg.add_init_script(SIN)
  async def ruta(r):
    if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
    elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*", ruta); await pg.goto("https://test.local/",timeout=240000); await pg.wait_for_function("window.__T&&window.__LD&&__LD.done",timeout=200000); ev=lambda s: pg.evaluate("s=>__T.ev(s)",s); await ev("window.requestAnimationFrame=()=>0; 1"); await ev(INI); return c,pg,ev,er
async def m():
  async with async_playwright() as p:
    N=['Ana','Beto','Caro']; J=[]; B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); print('abierto',n,flush=True)
    U=[await j[2]("myUid") for j in J]; vivo=[True]*3
    async def red():
      P=[json.loads(await j[2]("MANDA9()")) if vivo[i] else None for i,j in enumerate(J)]
      for i,j in enumerate(J):
        if vivo[i]: await j[2]("OYE9(%s)"%json.dumps([{'peer':N[k],'presence':P[k]} for k in range(3) if k!=i and P[k]]))
    async def da(n,k=4):   # pasan n cuadros en los tres, platicando cada k
      for _ in range(max(1,n//k)):
        for i,j in enumerate(J):
          if vivo[i]: await j[2]("paso(%d); 1"%k)
        await red()
    async def e(i): return json.loads(await J[i][2]("JSON.stringify(EST9())"))
    async def T(i,t): return await J[i][2]("TOCAB('%s')"%t)
    ev=lambda i,x: J[i][2](x)
    await da(8)
    ok(all([(await ev(i,"mp.remotes.size"))==2 for i in range(3)]),'los tres se ven en la sala')
    # 1. Ana y Beto al cohete 0, Caro al 2
    for i,k in ((0,0),(1,0),(2,2)): await ev(i,"PADA9(%d); paso(3); 1"%k)
    r=[await T(0,'Subir'),await T(2,'Subir')]; await da(20); r.append(await T(1,'Subir')); await da(260); E=[await e(i) for i in range(3)]
    ok(all(r) and [x['rk'] for x in E]==['seat']*3 and [x['pad'] for x in E]==[0,0,2] and [x['n'] for x in E]==[1,1,0],'cada quien se sube al cohete que quiere: Ana y Beto juntos, Caro sola en otro',[(x['rk'],x['pad'],x['n'],x['a'],x['b']) for x in E])
    ok(E[0]['a']==0 and E[1]['a']>0 and E[2]['a']==0 and '¡Despegar! (2 a bordo)' in E[0]['b'] and 'Piloto: Ana' in E[1]['b'],'el primero que llega maneja; el segundo se sienta en el sofá')
    VE="""JSON.stringify([...mp.remotes.values()].map(r=>[r.name,!!r.enCab,r.obj.parent===cabScene&&r.obj.visible,+r.obj.position.x.toFixed(2),+r.obj.position.y.toFixed(2),+r.obj.position.z.toFixed(2)]))"""
    a=json.loads(await ev(1,VE)); b=json.loads(await ev(2,VE)); c=json.loads(await ev(0,VE))
    ok([x[2] for x in a]==[True,False] and [x[2] for x in b]==[False,False] and abs(a[0][5]-1.3)<.3 and c[0][2] and abs(c[0][3])>2.5,'adentro se ven los que van juntos, cada uno en su asiento, y no los de otro cohete',[a,b,c])
    # 2. Ana camina y brinca; Beto la ve
    await ev(0,"cabLevanta(); CBN.p.set(-1,0,-1.5); CBN.yaw=0; keys.KeyW=true; 1"); await da(16); await ev(0,"keys.KeyW=false; 1"); await da(16); x=json.loads(await ev(0,"JSON.stringify([CBN.p.x,CBN.p.z])")); a=json.loads(await ev(1,VE))[0]; E=[await e(i) for i in range(2)]
    ok(abs(a[3]-x[0])<.15 and abs(a[5]-x[1])<.15,'ves caminar a tu amigo donde de verdad está',[x,a]); ok('Sentarse a manejar' in E[1]['b'],'si el que maneja se levanta, el otro ya puede tomar la palanca',E[1]['b'])
    # 3. los dos quieren la palanca al mismo tiempo: gana el primero
    await ev(1,"cabSienta(0); 1"); await ev(0,"cabSienta(0); TRI.tA+=5; 1"); await da(16); E=[await e(i) for i in range(2)]
    ok(E[1]['a']==0 and E[0]['a']!=0 and '¡Despegar! (2 a bordo)' in E[1]['b'] and 'Piloto: Beto' in E[0]['b'],'si dos quieren la palanca, se queda el primero',[(x['a'],x['b']) for x in E])
    # luces y bocina compartidas
    await ev(1,"window.QB9=0; 1"); await ev(0,"cabLuz(2); TRI.luzT=triAhora()+1; 1"); await da(8); l=await ev(1,"CBN.luz"); h0=await ev(1,"[...mp.remotes.values()][0].triH"); await ev(0,"cabBocina(); 1"); await da(8); h1=await ev(1,"[...mp.remotes.values()][0].triH"); ok(l==2 and h1==h0+1,'la luz y la bocina son de todos los que van adentro',[l,h0,h1])
    # 4. despega Beto con Ana; Caro ve que se va y que baja otro
    await T(1,'Despegar'); await da(12); E=[await e(i) for i in range(3)]; v=json.loads(await ev(2,"JSON.stringify([ISR[0].g.visible,[...remoteRockets.values()].filter(R=>R.g.visible).length,TRI.pads[0].st])"))
    ok([x['rk'] for x in E]==['launch','launch','seat'] and E[0]['cab'],'despegan juntos; el otro cohete se queda',[x['rk'] for x in E]); ok(v==[False,1,1],'desde afuera se ve despegar un solo cohete y su plataforma queda vacía',v)
    await da(232); E=[await e(i) for i in range(3)]; ok(E[0]['on'] and E[1]['on'] and E[1]['mode']=='fly' and E[0]['mode']=='ride' and E[0]['crew']==U[1] and E[0]['cab'] and not E[2]['on'],'en el espacio: Beto maneja y Ana va adentro',[(x['mode'],x['cab'],x['n']) for x in E])
    await da(60); v=json.loads(await ev(2,"JSON.stringify([TRI.pads[0].st,ISR[0].g.visible,+(ISR[0].g.position.y-RKS[0].h).toFixed(1)])")); await da(180); w=json.loads(await ev(2,"JSON.stringify([TRI.pads.map(p=>p.st),ISR.map(R=>R.g.visible),ISR.map((R,k)=>+(R.g.position.y-RKS[k].h).toFixed(2)),ISR.map(R=>R.g.scale.x)])"))
    ok(v[0]==2 and v[1] and v[2]>5 and w==[[0,0,0],[True]*3,[0,0,0],[1,1,1]],'al ratito baja otro cohete del cielo y quedan tres para los de la isla',[v,w])
    # 5. en pleno vuelo: Beto se levanta y Ana toma la palanca
    await ev(1,"keys.KeyW=true; 1"); await da(40); await ev(1,"keys.KeyW=false; 1"); await da(8); q=await e(0); await T(1,'Levantarse'); await da(80); E=[await e(i) for i in range(2)]
    ok(E[1]['vel']==0 and E[0]['toma']==1 and 'Sentarse a manejar' in E[0]['b'],'si el que maneja se levanta, el cohete se queda flotando y sale el botón para los demás',[(x['vel'],x['toma'],x['b']) for x in E])
    p0=E[0]['pos']; await T(0,'Sentarse a manejar'); await da(1,1); E0=[await e(i) for i in range(2)]; await da(24); E=[await e(i) for i in range(2)]
    ok(E[0]['mode']=='fly' and E[0]['a']==0 and E[1]['mode']=='ride' and E[1]['crew']==U[0] and E[1]['cab'] and E[1]['a']==-1 and all(x['cab'] for x in E0),'Ana toma la palanca y Beto pasa a ser pasajero, sin salirse de la cabina',[(x['mode'],x['a'],x['cab']) for x in E]); d=max(abs(a-b) for a,b in zip(p0,E0[0]['pos'])); d2=max(abs(a-b) for a,b in zip(E[1]['pos'],E[0]['pos'])); ok(d<4 and d2<8,'el cohete sigue en el mismo lugar para los dos',[d,d2])
    await ev(0,"keys.KeyW=true; 1"); await da(40); await ev(0,"keys.KeyW=false; 1"); await da(20); E=[await e(i) for i in range(2)]; d=max(abs(a-b) for a,b in zip(E[1]['pos'],E[0]['pos'])); ok(E[0]['vel']>30 and d<60,'ahora vuela con Ana y Beto va con ella',[E[0]['vel'],d])
    # 6. bajan juntos a la isla
    await ev(0,"SP.pos.copy(HOME.c).addScaledVector(homeDir(RK.x,RK.z,new THREE.Vector3()),HOME.R+HOME.atmH-20); 1"); await da(60); E=[await e(i) for i in range(3)]
    ok([x['rk'] for x in E[:2]]==['land','land'] and E[0]['pad']==E[1]['pad']!=2 and all(x['cab'] for x in E[:2]),'al entrar a las nubes de la isla bajan juntos, adentro del cohete, a una plataforma libre',[(x['rk'],x['pad'],x['cab']) for x in E]); v=json.loads(await ev(2,"JSON.stringify([TRI.pads.map(p=>p.st),ISR[%d].g.visible,[...remoteRockets.values()].filter(R=>R.g.visible).length])"%E[0]['pad'])); ok(v[0][E[0]['pad']]==3 and not v[1] and v[2]==1,'el que estaba parado se guarda para no encimarse',v)
    await da(170); E=[await e(i) for i in range(3)]; w=await ev(2,"ISR.every((R,k)=>R.g.visible&&R.g.scale.x===1&&Math.abs(R.g.position.y-RKS[k].h)<.01)"); ok(E[0]['pie'] and E[1]['pie'] and w,'llegan, se bajan y quedan los tres cohetes',[(x['pie'],x['rk']) for x in E])
    # 7. los tres juntos al cohete de Caro y el dueño se va de la sala volando
    for i in (0,1): await ev(i,"PADA9(2); paso(3); 1")
    r=[await T(0,'Subir')]; await da(24); r.append(await T(1,'Subir')); await da(240); E=[await e(i) for i in range(3)]; ok(all(r) and [x['n'] for x in E]==[2,2,2] and len(set(x['a'] for x in E))==3,'caben juntos y nadie se sienta encima de otro',[(x['a'],x['n']) for x in E])
    await T(2,'Despegar'); await da(250); E=[await e(i) for i in range(3)]; ok(E[2]['mode']=='fly' and E[0]['crew']==E[1]['crew']==U[2],'despegan los tres',[(x['mode'],x['crew']) for x in E])
    vivo[2]=False; 
    for i in (0,1): await ev(i,"window.QRG9=[...mp.remotes.entries()].find(([k,r])=>r.name==='Caro')[0]; removeRemote(QRG9); 1")
    await da(24); E=[await e(i) for i in range(2)]; ma=[x['mode'] for x in E]; g=ma.index('fly') if 'fly' in ma else 0; ok(sorted(ma)==['fly','ride'] and E[1-g]['crew']==U[g] and E[g]['a']==0 and all(x['cab'] for x in E),'si el que maneja se va de la sala, uno (el mismo para todos) se queda manejando y el otro sigue con él',[(x['mode'],x['a'],x['cab']) for x in E])
    # 8. el que maneja se va con el mapa: el cohete se queda con el otro
    o=1-g; await ev(g,"exitSpace(true); 1"); await da(16); E=[await e(i) for i in range(2)]; ok(not E[g]['on'] and E[o]['mode']=='fly' and E[o]['a']==0 and E[o]['cab'],'si se va con el mapa, el cohete se queda con los de adentro',[(x['on'],x['mode'],x['cab']) for x in E])
    # 9. en un planeta: subirse al cohete del amigo, él se levanta y maneja el otro
    await ev(o,"window.QP9=tipos('galleta',8)[1]; pon(QP9,D0,{noRocket:1}); poco(2500); (()=>{ const S=SURF.S, d=SP.pos.clone().sub(S.c).normalize(); parkRocket(S,rkSeco(S,d,SP.camFwd,14)); myRocket.g.visible=true; paso(20); rkJunto(S,SP.rocketAt.d,8.2); paso(3); })(); 1"); await red()
    await ev(g,"window.QP9=tipos('galleta',8)[1]; pon(QP9,D0,{noRocket:1}); poco(2500); 1"); await red(); await ev(g,"(()=>{ const r=[...mp.remotes.values()][0], s=r.sp; rkJunto(SURF.S,new THREE.Vector3(s[12],s[13],s[14]).normalize(),8.2); paso(3); })(); 1"); await red()
    r=[await T(o,'Subir al cohete'),await T(g,'Subir con')]; await da(120); E=[await e(i) for i in range(2)]; ok(all(r) and E[o]['mio']==1 and E[g]['mio']==0 and E[g]['n']==E[o]['n']==1,'en un planeta te subes al cohete de tu amigo y se ven adentro',[(x['a'],x['n'],x['b']) for x in E])
    await T(o,'Levantarse'); await da(8); r=await T(g,'Sentarse a manejar'); await da(20); E=[await e(i) for i in range(2)]; ok(r and E[g]['seat']=={'own':True} and E[o]['seat']=={'pilot':U[g]} and '¡Despegar! (2 a bordo)' in E[g]['b'],'ahí también se puede cambiar quién maneja',[(x['seat'],x['b']) for x in E])
    await T(g,'Despegar'); await da(40); E1=[await e(i) for i in range(2)]; await da(120); E=[await e(i) for i in range(2)]; ok(all(x['cab'] for x in E1) and E1[o]['mode']=='ride' and E[g]['mode']=='fly' and E[o]['mode']=='ride','y despegan juntos, sin salirse de la cabina',[[(x['mode'],x['cab']) for x in q] for q in (E1,E)])
    er=[j[3] for j in J]; ok(not any(er),'sin errores',[x[:3] for x in er])
    await B.close()
  print('RESUMEN %d de %d'%(sum(RES),len(RES)))
asyncio.run(m())
