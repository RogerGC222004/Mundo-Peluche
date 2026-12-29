# v317 (ronda 2): entrada suave a los planetas. El suelo lo calcula un ayudante en otro hilo (idéntico al de siempre; si falla, se hace aquí), se empieza a preparar
# al acercarte, la pantallita dice a dónde llegas y no se quita hasta que todo está listo, el cohete espera arriba y los adornos lejanos ya no se dibujan.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
AYUDA=r"""(()=>{ window.requestAnimationFrame=f=>{ if(f!==frame) setTimeout(f,5); return 1; }; const t33=()=>{ const t=clock.elapsedTime+=.033; LIB.q=8; update(.033,t); updateSpaceRemotes(.033,t); };
  window.__cu=async(n,h)=>{ for(let i=0;i<n;i++){ if(h&&h(i)) return i; t33(); renderer.render(SP.on?spaceScene:scene,camera); await new Promise(r=>setTimeout(r,3)); } return -1; };
  window.__va=(P,k)=>{ surfPrep(P); const d=new THREE.Vector3(.3,.8,.5).normalize(); SP.pos.copy(P.c).addScaledVector(d,P.R+P.atmH*1.1+k); SP.q.setFromUnitVectors(_y1,d.clone().negate()); SP.speed=0; }; window.__pl=t=>{ for(let i=-3;i<=3;i++) for(let j=-3;j<=3;j++) for(let k=-3;k<=3;k++){ const q=planetAt(i,j,k); if(q&&!q.home&&q.type===t) return q; } }; return 1; })()"""
ENTRA=r"""(async(tipo,espera)=>{ const o={}; const P=__pl(tipo); __va(P,1500); await __cu(espera); o.pre=!!PRE.S; o.antes=QT.draw.length; let i=0; await __cu(900,()=>{ if(!ATM.ph) SP.speed=Math.max(SP.speed,300); return ATM.ph==='hold'; }); const p0=SP.pos.clone(); let txt=''; await __cu(900,()=>{ if(ATE.on) txt=ATE.el.textContent; return ATM.ph==='clear'; }); o.nombre=P.name; o.txt=txt; o.t=+ATM.t.toFixed(2); o.quieto=+SP.pos.distanceTo(p0).toFixed(1); o.listo=qtReady(); o.huecos=QT.holes; o.cri=!(SURF.S.crCola&&SURF.S.crCola.length)&&SURF.S.critters.length; const pr=new Set(renderer.info.programs); let h=0; await __cu(60,()=>{ h=Math.max(h,QT.holes); return false; }); o.h2=h; o.nuevos=renderer.info.programs.filter(q=>!pr.has(q)).length; o.fin=ATM.ph===''&&SURF.on; o.obr=OBR.ok; o.ate=ATE.on;
  exitSpace(true); await __cu(3); o.sale=!SURF.on&&!QT.S&&!PRE.S; enterSpace('fly'); await __cu(3); return JSON.stringify(o); })"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]
    async def abre(antes=''):
      pg=await b.new_page(viewport={"width":760,"height":360}, locale='es-MX', has_touch=True, is_mobile=True); pg.on("pageerror",lambda e:errs.append(str(e))); pg.on('console',lambda c:errs.append(c.text) if c.type=='warning' and any(x in c.text for x in('poco a poco','por partes','preparar','mapa de colores')) else None)
      await pg.add_init_script(antes+"localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min', ultra:true, qDef:1, hints:false, weather:false, shadows:false}));")
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
      ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev(AYUDA); return pg,ev
    pg,ev=await abre(); await ev("(async()=>{ enterSpace('fly'); await __cu(20); return 1; })()"); await pg.wait_for_timeout(500)
    # 1. el ayudante hace el mismo suelo
    a=json.loads(await ev(r"""(async()=>{ const o={ok:OBR.ok, mal:0, n:0}, pide=(t,S,a)=>new Promise(r=>obrPide(t,S,a,r)); for(const t of ['desierto','pastel','oceano','queso','lava','nubes']){ const P=__pl(t); if(!P) continue; const S=makeSurf(P); surfPrep(P); for(const [L,hoja] of [[0,false],[5,true]]){ const N=1<<L, x={f:2,a0:-1+2*3/N*(L?1:0),a1:-1+2*(L?4:1)/N,b0:-1,b1:-1+2/N,hoja}; x.c=faceDir(2,(x.a0+x.a1)/2,(x.b0+x.b1)/2,new THREE.Vector3()); x.sp=S.R*1.57/N/32; const A=deUna(nodeSuelo(S,x,32,null,false)), B=await pide('nodo',S,{Q:32,nd:{...x,c:obrPla(x.c)}}); o.n++; if(B.mal){ o.mal=B.mal; break; } for(const k of ['pos','nrm','col','idx','H']) for(let i=0;i<A[k].length;i++) if(Math.abs(A[k][i]-B[k][i])>1e-6*Math.max(1,Math.abs(A[k][i]))){ o.mal++; break; } } } return JSON.stringify(o); })()"""))
    ok(a['ok'] and a['n']>=8 and a['mal']==0,'el ayudante calcula el suelo en otro hilo y sale idéntico',a)
    for t,e in (('desierto',160),('playa',60),('oceano',40)):
      r=await ev("(async()=>{ if(!__pl('%s')) return null; return await %s('%s',%d); })()"%(t,ENTRA,t,e))
      if r is None: continue
      r=json.loads(r); ok(r['pre'] and r['listo'] and r['huecos']==0 and r['cri'] and r['h2']<=3 and r['fin'] and r['nuevos']<=1 and r['quieto']<30 and r['nombre'] in r['txt'] and not r['ate'] and r['sale'],f'{t}: se prepara al acercarte; la pantallita dice a dónde llegas y se quita con todo listo; el cohete espera',r)
    # 2. si te arrepientes, lo preparado se suelta
    q=json.loads(await ev("(async()=>{ const P=__pl('bosque'); __va(P,1500); await __cu(60); const o={pre:!!PRE.S,n:QT.live.size}; __va(P,P.R*5+9e4); await __cu(5); o.fuera=!PRE.S&&!QT.S; const c=spaceScene.children.length; o.c=c; return JSON.stringify(o); })()"))
    ok(q['pre'] and q['n']>5 and q['fuera'],'si te alejas sin entrar, lo preparado se suelta',q)
    # 3. los adornos lejanos no se dibujan
    d=json.loads(await ev("(async()=>{ exitSpace(true); enterSpace('walk',{P:__pl('bosque'),d:new THREE.Vector3(.31,.82,.47).normalize(),noFade:true}); await __cu(120); let v=0,t=0,mal=0; const dr=QT_DECO.min; for(const n of QT.shown) for(let i=n.nd;i<n.m.length;i++){ const c=n.m[i].userData.cel; if(!c) continue; t++; if(n.m[i].visible){ v++; if(camera.position.distanceTo(c.c)-c.r>dr+9) mal++; } else if(camera.position.distanceTo(c.c)-c.r<Math.min(dr,c.b[0][1]<AD_TG?c.b[0][1]*ADN.U.uF.value:dr)-9 && n.dist<dr-9) mal++; } return JSON.stringify({celdas:t,ven:v,mal,ads:[...QT.shown].reduce((a,n)=>a+(n.ads?n.ads.length:0),0)}); })()"))
    ok(d['celdas']>8 and 0<d['ven']<d['celdas'] and d['mal']==0,'los adornos van en celdas: solo se dibujan las cercanas',d)
    # 4. el dibujo detallado (mapa de colores) se prepara y de verdad se pone; el contorno al apuntar no hace piquitos
    e=json.loads(await ev("""(async()=>{ exitSpace(true); enterSpace('fly'); await __cu(10); let P=null; for(let r=1;r<6&&!P;r++) P=nearbyPlanets(SP.pos,r).find(q=>!q.home&&!q.ast&&q!==NEON&&q!==MOON&&q.R>25000); surfPrep(P); const d=new THREE.Vector3(.2,.9,.4).normalize(); let n=0; const t0=performance.now(); while(performance.now()-t0<60000){ SP.pos.copy(P.c).addScaledVector(d,P.R*2.4); SP.q.setFromUnitVectors(new THREE.Vector3(0,1,0),d.clone().negate()); SP.speed=0; await __cu(1); n++; if(P.cm&&P.mesh&&P.mesh.material===P.cmMat) break; }
      const o={cm:!!P.cm,puesto:!!P.mesh&&P.mesh.material===P.cmMat}; planetMesh(P); P.mesh.updateMatrixWorld(true); camera.position.copy(P.c).addScaledVector(d,P.R*4); camera.up.set(0,1,0); camera.lookAt(P.c); camera.updateMatrixWorld(); spAimSil(P,210,100,60,420,200); const R=Array.from(_spaR); o.pico=0; for(let q=0;q<72;q++){ const m=Math.min(R[(q+71)%72],R[(q+1)%72]); o.pico=Math.max(o.pico,+((m-R[q])/m).toFixed(3)); } return JSON.stringify(o); })()"""))
    ok(e['cm'] and e['puesto'] and e['pico']<.08,'el dibujo detallado del planeta se pone al terminar de prepararse, y el contorno sale parejo',e)
    await pg.close(); pg,ev=await abre("window.Worker=undefined; "); await ev("(async()=>{ enterSpace('fly'); await __cu(20); return 1; })()")
    r=json.loads(await ev("(async()=>await %s('desierto',60))()"%ENTRA)); ok(r['obr'] is False and r['listo'] and r['huecos']==0 and r['fin'],'sin ayudante (navegador que no lo permite) también llega completo',r)
    ok(not errs,'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
