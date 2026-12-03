# v286: animaciones del béisbol (ronda 1): el lanzador de perfil (diestro y zurdo) con la pierna, el paso y la inclinada;
# los fildeadores listos antes del lanzamiento y estirando el guante (brincan si va alta); correr inclinado y barrerse en jugada cerrada;
# y lo que mandas a tus amigos ([4] lanzando, [5] barriéndote).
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
    # 1) la pose del lanzador (diestro y zurdo)
    a=json.loads(await ev("""(()=>{ const S=BBS, o=plush, out={}; const leg=sd=>legsOf(o).find(l=>l.userData.side===sd);
      for(const m of [1,-1]){ const r={}; for(const s of [0,.5,1,1.4]){ o.position.set(S.x,S.h,S.z-S.MOUND); o.quaternion.identity(); poseLimbs(o,1,1,0,false,0,false,null,0,0); bbPitchPose(o,0,s,m);
          r[s]={yaw:__yaw(o)[0], lean:__yaw(o)[1], front:+leg(m).rotation.x.toFixed(2), fw:+(o.position.z-(S.z-S.MOUND)).toFixed(2)}; } out[m]=r; }
      return JSON.stringify(out); })()"""))
    R,Z=a['1'],a['-1']
    ok(abs(R['0']['yaw']+1.57)<.05 and abs(Z['0']['yaw']-1.57)<.05 and R['0.5']['front']<-1.5 and Z['0.5']['front']<-1.5 and abs(R['1']['yaw'])<.1 and R['1']['fw']>.3 and R['1.4']['lean']>.3 and abs(Z['1']['yaw'])<.1,
       'el lanzador: de perfil (diestro con el hombro izquierdo al home, zurdo al revés), sube la pierna de adelante, da el paso y termina inclinado', a)
    # 2) el lanzador de la CPU en la práctica de bateo: de perfil antes de lanzar y la inclinada después; si es zurdo, la pelota sale de su lado
    bq=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x+1,S.h+.3,S.z-2); __run(.3); bbPracStart('bat'); __run(.5); const P=bbEnt('P'); P.lefty=false; const out={};
      __run(8,()=>P.k>=0 && BBG.t-P.k>.3); out.wind=__yaw(P.obj)[0]; __run(2,()=>P.k<0); out.rel=P.pRel!==undefined; __run(.3); out.follow=__yaw(P.obj)[1];
      __run(8,()=>BBG.st==='none' && BBG.next<=0); P.lefty=true; __run(3,()=>!!BBG.pitch && BBG.st==='pitch' && BBG.pitch.t0>=BBG.t-.1); out.rx=BBG.pitch&&BBG.pitch.R[0]; bbPracEnd(); return JSON.stringify(out); })()"""))
    ok(abs(bq['wind']+1.57)<.35 and bq['rel'] and bq['follow']>.2 and bq['rx']==.15, 'el lanzador de la CPU: de perfil al prepararse, inclinado después de soltar; el zurdo la suelta de su lado', bq)
    # 3) tú lanzando en la práctica: al dejar presionado sube la pierna; al soltar, la inclinada después de que sale la pelota
    c=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x,S.h+.3,S.z-S.MOUND+1); __run(.3); bbPracStart('pitch'); __run(1); __run(4,()=>BBG.st==='none' && BBG.next<=0 && !BBG.myThrow);
      const leg=legsOf(plush).find(l=>l.userData.side===1), out={}; bbBtn('L',true); __run(.5); out.lift=+leg.rotation.x.toFixed(2); out.yaw=__yaw(plush)[0];
      bbBtn('L',false); __run(.9); out.pitch=BBG.st==='pitch' || BBG.st==='fly' || BBG.res!==''; out.lean=__yaw(plush)[1]; out.ps=bbfMyPose===undefined?null:null; bbPracEnd(); return JSON.stringify(out); })()"""))
    ok(c['lift']<-1.5 and abs(c['yaw']+1.57)<.35 and c['pitch'] and c['lean']>.15, 'tú lanzando: al dejar presionado sube la pierna (de perfil) y al soltar sale la pelota y te inclinas', c)
    # 4) partido: los fildeadores listos antes del lanzamiento; estiran el guante y brincan si la pelota va alta; corren inclinados; se barren en jugada cerrada
    d=json.loads(await ev("""(()=>{ const S=BBS; player.pos.set(S.x,S.h+.3,S.z+9); __run(.3); bbmStart({team:1, d:1, N:3, role:'CC'}); __run(30,()=>{ state='play'; return BBM.ph==='pitch'; }); __run(1.2,()=>{ state='play'; });
      const out={}; const F=bbmPl(bbmFldT(),'2B').ent; out.rd=+(F.rd||0).toFixed(2); out.knee=+legsOf(F.obj)[0].userData.joint.rotation.x.toFixed(2);
      // una elevada hacia el 2B
      BBM.ph='play'; BBG.ball.visible=true; BBG.st='fly'; BBG.holder=null; BBG.landed=false; F.missT=BBG.t+9; F.tgt=null;
      BBG.P.set(F.pos.x+.4,F.pos.y+2.7,F.pos.z+2.2); BBG.V.set(0,-1,-14); for(let i=0;i<3;i++){ BBG.P.set(F.pos.x+.4,F.pos.y+2.7,F.pos.z+2.2); bbEntsPose(.05); }
      out.rw=+(F.rw||0).toFixed(2); out.jump=+(F.obj.position.y-F.pos.y).toFixed(2);
      // un corredor de la CPU llegando a 2ª con tiro a 2ª
      const C=bbmPl(bbmBatT(),'1B'); const e=bbmEntOf(C,'run',20,-20,0); const r={pl:C, ent:e, base:1, from:1, to:2, dest:2, u:.94, moving:true, forced:false}; BBM.runners.push(r);
      e.mv=6.5; e.facing=-2.3; BBG.st='throw'; BBM.thr={to:2, t:BBG.t, T:1}; bbEntsPose(.05); out.sl=e.sl!==undefined; BBG.t+=.3; bbEntsPose(.05); out.tilt=__yaw(e.obj)[1];
      e.pose='field'; e.sl=undefined; BBG.st='none'; bbEntsPose(.05); out.run=__yaw(e.obj)[1];
      BBM.runners.splice(BBM.runners.indexOf(r),1); bbmEnd(true); state='play'; return JSON.stringify(out); })()"""))
    ok(d['rd']>.8 and d['knee']>.5, 'en el partido, antes del lanzamiento los fildeadores están listos (agachaditos)', d)
    ok(d['rw']>.6 and d['jump']>.15, 'si la pelota llega alta, el fildeador estira el guante y brinca', d)
    ok(d['sl'] and d['tilt']<-.3 and abs(d['run']-.2)<.05, 'el corredor se barre si tiran a su base, y corre inclinado', d)
    # 5) lo que ven tus amigos
    e=json.loads(await ev("""(()=>{ const out={}; BBG.mode='free'; BBG.charge={type:'r',t0:BBG.t-.2}; out.f=bbfMyPose(); BBG.charge=null; BBG.mode=null;
      const o=plush, r={facing:0, obj:o, rotY:0, bbp:{ps:[4,50]}}; o.quaternion.identity(); bbnRemPose(r,1); out.rem=__yaw(o)[0]; r.bbp={ps:[5,4]}; o.quaternion.identity(); bbnRemPose(r,1); out.sl=__yaw(o)[1]; return JSON.stringify(out); })()"""))
    ok(e['f'][0]==4 and 20<=e['f'][1]<=30 and abs(e['rem']+1.57)<.1 and e['sl']<-.5, 'tus amigos te ven lanzar de perfil ([4]) y barrerte ([5])', e)
    # 6) batear: carga con el pie de adelante, gira la cadera hasta quedar de frente y suelta el bate al correr
    g=json.loads(await ev("""(()=>{ const S=BBS, o=plush, out={}; if(!BBG.myBat) BBG.myBat=bbMakeBat(); const legF=legsOf(o).find(l=>l.userData.side===-1);
      const pose=()=>{ BBG._blT=-1; o.position.set(S.x+.95,S.h,S.z+.1); o.quaternion.identity(); poseLimbs(o,1,1,0,false,0,false,null,0,0); };
      BBG.st='none'; BBG.pitch=null; BBG.charge=null; BBG.myThrow=null; pose(); bbBatterPose(o,BBG.myBat,-1,1,-Math.PI/2); out.y0=__yaw(o)[0]; out.k0=+legF.userData.joint.rotation.x.toFixed(2);
      BBG.myThrow={t:BBG.t}; pose(); bbBatterPose(o,BBG.myBat,-1,1,-Math.PI/2); out.kLoad=+legF.userData.joint.rotation.x.toFixed(2); BBG.myThrow=null;
      pose(); bbBatterPose(o,BBG.myBat,BB_SW+.1,1,-Math.PI/2); out.y1=__yaw(o)[0];
      BBG.myBat.visible=true; bbDropBat(BBG.myBat); out.drop=!!BBD.m && BBD.m.visible; BBG.mode=BBG.mode||'bat'; BBG.t+=.6; bbDropTick(); out.dy=+(BBD.m.position.y-S.h).toFixed(2); BBD.m.visible=false; BBG.myBat.visible=false;
      return JSON.stringify(out); })()"""))
    ok(g['kLoad']>g['k0']+.3 and abs(g['y1']-g['y0'])>.9 and g['drop'] and g['dy']<.3, 'batear: carga levantando el pie de adelante, la cadera gira hasta quedar de frente y el bate cae al suelo al correr', g)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
