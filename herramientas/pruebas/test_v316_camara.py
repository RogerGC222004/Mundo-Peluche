# v316: la cámara de 3ª persona en el espacio. Despegas de la isla con una ola grande prendida y vas a un planeta que queda más abajo que la isla
# (antes la cámara se iba a 100 km de tu cohete); al cambiar de 1ª a 3ª persona sale de una vez detrás del cohete; al aterrizar no lo pierde de vista.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
JS=r"""(async()=>{ const T0=Date.now(), r={}; let sim=0; Date.now=()=>T0+sim*1000; const F=new THREE.Vector3(), Q=new THREE.Vector3(), V=new THREE.Vector3(), step=dt=>{ sim+=dt; const t=(clock.elapsedTime+=dt); update(dt,t); };
 const mal=()=>{ camera.updateMatrixWorld(); camera.getWorldDirection(F); const w=SP.mode==='walk'&&!SP.anim; Q.copy(w?SP.pos:myRocket.g.position).sub(camera.position); const d=Q.length(), a=Q.normalize().angleTo(F)*57.3; if(!(d<470)||!(a<50)) return 1; if(!w&&!SP.anim){ V.set(0,1,0).applyQuaternion(SP.q); if(F.dot(V)<.3||d>150) return 1; } return SURF.on&&altOf(SURF.S,camera.position)<-1?1:0; };
 { const b=rkLocal(0,0,RK_LADDER_Z+1.5); player.pos.set(b.x,RK.h,b.z); } let k=0; while(!TS.on&&k++<9000){ sim+=.3; step(.05); if(k%50===0) await new Promise(q=>setTimeout(q,0)); } r.ola=TS.on;
 let P=null; for(let n=1;n<=6&&!P;n++) for(let i=-n;i<=n&&!P;i++) for(let j=-n;j<0&&!P;j++) for(let l=-n;l<=n&&!P;l++){ const q=planetAt(i,j,l); if(q&&!q.ast&&q.c.y<-20000) P=q; } surfPrep(P);
 setCam('third'); enterSpace('fly'); for(let i=0;i<310;i++) step(1/120); r.apagada=!TS.on; const viaje=(P,t1,t2)=>{ const dir=new THREE.Vector3(.3,.6,.5).normalize(); SP.pos.copy(P.c).addScaledVector(dir,P.R+P.atmH+500); SP.q.setFromUnitVectors(_y1,dir.clone().negate()); SP.speed=300; setCam('first'); let b=0, land=0, n=0; for(let i=0;i<900;i++){ if(i===t1||i===t1+t2*2) setCam('third'); if(i===t1+t2) setCam('first'); touchHold.up=!SURF.on||SP.nearD>60; step(1/30); if(camMode==='third'||SP.anim){ n++; b+=mal(); } if(!land&&SURF.on&&SP.nearD<120&&ATM.ph===''){ const a=(spaceActions()||[]).find(a=>a&&a.label==='Aterrizar'); if(a){ a.run(); land=1; } } } touchHold.up=false; return [b,n,land,SP.mode]; };
 r.abajo=viaje(P,60,40); surfPrep(MOON); r.v=[]; for(const [a,b] of [[15,30],[60,75],[100,20],[140,45]]){ exitSpace(true); setCam('third'); enterSpace('fly'); step(1/30); r.v.push(viaje(MOON,a,b)); } exitSpace(true); for(let i=0;i<30;i++) step(1/30); r.isla=Math.round(camera.position.distanceTo(player.pos)); return JSON.stringify(r); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1")
    r=json.loads(await ev(JS))
    ok(r['ola'],'sale una ola grande cerca del cohete'); ok(r['apagada'],'al despegar, la ola se apaga')
    ok(r['abajo'][0]==0 and r['abajo'][2]==1,'planeta más abajo que la isla: la cámara de 3ª nunca pierde el cohete ni a tu avatar',r['abajo'])
    ok(all(v[0]==0 and v[2]==1 for v in r['v']),'cambiando de cámara en cualquier momento de la llegada, tampoco',r['v'])
    ok(r['isla']<15,'de vuelta en la isla la cámara está contigo',r['isla']); ok(not errs,'sin errores',errs[:3])
    print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
