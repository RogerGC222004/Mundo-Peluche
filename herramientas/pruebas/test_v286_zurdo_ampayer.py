# v286 (ronda A): diestro o zurdo (batear del lado de tercera o de primera, lanzar con la otra mano, hacia dónde sale el batazo y lo que ven tus amigos),
# el ampáyer (strike, sin él si lo quitas), el catcher que devuelve la pelota y los que se van a la banca (ponchado triste, el que anotó festeja).
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); window.__autoListo=1; localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__btns=()=>['M','T','L','R','B'].map(k=>ui('bb'+k).hidden?'':ui('bb'+k).textContent).join('|'); return 1; })()""")
    yawOf="(o=>{ const e=new THREE.Euler().setFromQuaternion(o.quaternion,'YXZ'); return [+e.y.toFixed(2),+e.x.toFixed(2)]; })"
    await ev("window.__yaw="+yawOf+"; 1")
    # 1) diestro (de fábrica): bateas del lado de tercera; zurdo: del lado de primera; el batazo jalado sale hacia tu lado
    a=json.loads(await ev("""(()=>{ const S=BBS, out={}; settings.bbZurdo=false; player.pos.set(S.x+1,S.h+.3,S.z-2); __run(.3); bbPracStart('bat'); __run(.5); out.dx=+(player.pos.x-S.x).toFixed(2); out.f=+player.facing.toFixed(2);
      const hit=()=>{ BBG.pitch={type:'r',R:[-.15,1.6,-S.MOUND+.9],tx:0,ty:.8,t0:BBG.t-1,T:1,side:0,arc:.22,done:false,swung:true}; bbContact({err:-.06,el:'mid'}); return +BBG.V.x.toFixed(1); };
      out.vD=hit(); BBG.st='none'; BBG.next=99; settings.bbZurdo=true; __run(.2); out.dxZ=+(player.pos.x-S.x).toFixed(2); out.vZ=hit(); BBG.st='none'; BBG.pitch=null; bbPracEnd(); settings.bbZurdo=false; return JSON.stringify(out); })()"""))
    ok(a['dx']<-.8 and abs(a['f']-1.57)<.05 and a['dxZ']>.8 and a['vD']<0 and a['vZ']>0, 'diestro batea del lado de tercera y jala hacia la izquierda; zurdo del lado de primera y jala hacia la derecha', a)
    # 2) zurdo lanzando: la pelota sale de tu lado izquierdo y te ven de perfil al revés
    c=json.loads(await ev("""(()=>{ const S=BBS, out={}; settings.bbZurdo=true; player.pos.set(S.x,S.h+.3,S.z-S.MOUND+1); __run(.3); bbPracStart('pitch'); __run(1); __run(4,()=>BBG.st==='none' && BBG.next<=0 && !BBG.myThrow);
      bbBtn('L',true); __run(.4); out.yaw=__yaw(plush)[0]; BBG.charge.t0=BBG.t-.605; bbBtn('L',false); __run(1,()=>!!BBG.pitch && BBG.st==='pitch'); out.rx=BBG.pitch && BBG.pitch.R[0];
      BBG.mode='free'; BBG.charge={type:'r',t0:BBG.t}; out.ps=bbfMyPose(); BBG.charge=null; BBG.mode='pitch'; bbPracEnd(); settings.bbZurdo=false; return JSON.stringify(out); })()"""))
    ok(abs(c['yaw']-1.57)<.35 and c['rx']==.25 and c['ps'][0]==4 and c['ps'][2]==-1, 'zurdo lanzando: de perfil al revés, la pelota sale de su lado y sus amigos lo ven zurdo', c)
    # 3) el ampáyer: en la práctica, marca strike; si lo quitas, no sale
    u=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x+1,S.h+.3,S.z-2); __run(.3); bbPracStart('bat'); __run(.5); const U=bbEnt('U'); out.u=!!U && U.obj.visible; out.z=U && +(U.pos.z-S.z).toFixed(1);
      bbCountAdd('s'); out.g=BBU.g; settings.bbUmp=false; __run(.2); out.off=!U.obj.visible; settings.bbUmp=true; __run(.2); out.on=U.obj.visible; BBG.count={b:0,s:0}; bbPracEnd(); return JSON.stringify(out); })()"""))
    ok(u['u'] and u['z']>2 and u['g']=='strike' and u['off'] and u['on'], 'el ampáyer detrás del catcher marca strike; se puede quitar en Opciones', u)
    # 4) el catcher se para y devuelve la pelota al lanzador cuando no le pegan
    r=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x,S.h+.3,S.z-S.MOUND+1); __run(.3); bbPracStart('pitch'); __run(1); const C=bbEnt('C'); __run(4,()=>BBG.st==='none' && BBG.next<=0 && !BBG.myThrow);
      BBG.aim={x:.7,y:1.5}; bbBtn('L',true); BBG.charge.t0=BBG.t-.605; bbBtn('L',false); const Bt=bbEnt('Bt'); __run(3,()=>bbRetAge()>=0); out.ret=bbRetAge()>=0; out.crouchY=+(C.obj.position.y-C.pos.y).toFixed(2);
      __run(.45); out.standY=+(C.obj.position.y-C.pos.y).toFixed(2); __run(.45); out.ball=!!BBRB.m && BBRB.m.visible; out.bz=BBRB.m && +(BBRB.m.position.z-S.z).toFixed(1); __run(.6); out.end=!BBRB.m.visible; bbPracEnd(); return JSON.stringify(out); })()"""))
    ok(r['ret'] and r['standY']>-.1 and r['ball'] and r['bz']<0 and r['end'], 'cuando no le pegan, el catcher se para y le devuelve la pelota al lanzador', r)
    # 5) partido: el ponchado se va a la banca con la cabeza agachada; el que anota festeja; si te ponchan a ti, también
    p=json.loads(await ev("""(()=>{ const S=BBS, out={}; player.pos.set(S.x,S.h+.3,S.z+9); __run(.3); bbmStart({team:0, d:1, N:3, role:'CC'}); __run(30,()=>{ state='play'; return BBM.ph==='pitch' && !!BBM.bat && !!BBM.bat.ent; });
      const B=BBM.bat, e=B.ent; out.side=+(e.pos.x-S.x).toFixed(2); out.bs=bbmBs(B); out.ump=!!bbEnt('U');
      bbmCount('s'); bbmCount('s'); bbmCount('s'); out.leave=e.leave && e.leave.how; out.still=BBG.ents.includes(e); out.notPl=B.ent!==e; __run(7,()=>{ state='play'; return !BBG.ents.includes(e); }); out.gone=!BBG.ents.includes(e);
      // un corredor de la CPU que anota
      const C=bbmPl(bbmBatT(),'2B'), e2=bbmEntOf(C,'run',0,-3,0); bbmDropEnt(C,'run'); out.run=e2.leave && e2.leave.how; __run(.25); out.jump=+(e2.obj.position.y-e2.pos.y).toFixed(2);
      bbmEnd(true); state='play'; return JSON.stringify(out); })()"""))
    ok(p['ump'] and abs(abs(p['side'])-.95)<.05 and ((p['side']>0)==(p['bs']>0)) and p['leave']=='k' and p['still'] and p['notPl'] and p['gone'] and p['run']=='run' and p['jump']>.1,
       'partido: el bateador de la CPU batea de su lado; si lo ponchan se va triste a la banca; el que anota brinca y festeja', p)
    # 6) opciones y ventana del partido; en inglés
    o=json.loads(await ev("""(()=>{ const out={z:!ui('optBbZ'), u:!ui('optBbU'), oh:!!ui('bbOH'), ou:!!ui('bbOU')}; state='play'; bbmOvOpen(); out.open=!ui('bbOv').hidden;
      const h=v=>ui('bbOH').querySelector('[data-v="'+v+'"]'), u=v=>ui('bbOU').querySelector('[data-v="'+v+'"]');
      h(1).click(); out.on=settings.bbZurdo===true; h(0).click(); out.off=settings.bbZurdo===false;
      u(0).click(); out.uoff=settings.bbUmp===false && u(0).getAttribute('aria-pressed')==='true'; u(1).click(); out.uon=settings.bbUmp===true && u(1).getAttribute('aria-pressed')==='true';
      I18N.set('en'); out.en=[I18N.t('Zurdo'),I18N.t('Con ampáyer'),I18N.t('Sin ampáyer')]; I18N.set('es'); bbmOvClose(false); state='play'; return JSON.stringify(out); })()"""))
    ok(o['z'] and o['u'] and o['oh'] and o['ou'] and o['open'] and o['on'] and o['off'] and o['uoff'] and o['uon'] and o['en']==['Left-handed','With umpire','No umpire'], 'mano y ampáyer se escogen en la ventana del partido (ya no en Ajustes); en inglés', o)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
