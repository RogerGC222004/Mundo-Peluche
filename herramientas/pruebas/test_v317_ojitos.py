# v317 (lo vio Roger): los ojitos saltones se dibujan dentro de la estación (Perrito galáctico y tu mascota) y del estadio, y el Perrito mueve la colita y olfatea sin errores
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read(); JU=open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read()
HTML='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+JU.replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''): RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
PRE=r"""window.requestAnimationFrame=()=>0; startGame(); window.__run=s=>{ for(let k=0;k<s*30;k++){ const t=clock.elapsedTime+=1/30; update(1/30,t); petsUpdate(1/30,t); } };
 window.__ojos=fn=>{ const R=renderer, o0=R.renderBufferDirect; let n=0; R.renderBufferDirect=function(c,s,g,m,o){ if(o===GOOGLY.I.w) n+=o.count; return o0.apply(this,arguments); }; try{ fn(()=>R.render(scene,camera)); } finally { R.renderBufferDirect=o0; } return n; }; 1"""
EST=r"""(()=>{ const o={}; wardrobe.own.push('pt_conejo'); stnGo(); __run(1); const I=DOG.inst, B=I.P.nw.sk.b, mira=()=>{ camera.position.set(I.x+Math.sin(I.f)*1.4,I.y+.6,I.z+Math.cos(I.f)*1.4); camera.lookAt(I.x,I.y+.45,I.z); camera.updateMatrixWorld(true); }; DOG.path=[]; DOG.pet=0; DOG.wait=6; __run(1.5); mira(); o.solo=STN.solo; o.ojos=__ojos(stnSoloRender);
 let c=[9,-9]; for(let i=0;i<20;i++){ __run(1/30); c=[Math.min(c[0],B.cabeza.rotation.x),Math.max(c[1],B.cabeza.rotation.x)]; } o.olfatea=c; stnDogPet(); let q=0; for(let i=0;i<30;i++){ __run(1/30); q=Math.max(q,Math.abs(B.cola.rotation.y)); } o.cola=q; DOG.pet=0; DOG.path=[]; DOG.wait=6; __run(1); player.pos.set(STN.X+STN.RR+.5,STN_Y,STN.Z); __run(.1); o.pared=Math.hypot(player.pos.x-STN.X,player.pos.z-STN.Z)<=STN.RR; return JSON.stringify(o); })()"""
STA=r"""(()=>{ player.pos.set(STAD.x,groundAt(STAD.x,STAD.z,99),STAD.z); __run(.5); const I=makePetInst('pt_conejo','x'); I.P.root.position.set(STAD.x,player.pos.y,STAD.z); scene.updateMatrixWorld(true); camera.position.set(STAD.x,player.pos.y+.8,STAD.z+2.5); camera.lookAt(STAD.x,player.pos.y+.4,STAD.z); camera.updateMatrixWorld(true); const a=STAD.solo; STAD.solo=true; SOLO.warm=true; SOLO.src=null; let k=0; const n=__ojos(f=>stadSoloRender(()=>{ k=scene.children.length; f(); })); const r={n,k,todo:scene.children.length}; STAD.solo=a; petDispose(I); return JSON.stringify(r); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":500,"height":240},locale='es-MX',has_touch=True,is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda c:errs.append(c.text[:200]) if c.type=='warning' and any(w in c.text for w in('estacion','ojitos','TypeError')) else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=HTML.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev(PRE)
    r=json.loads(await ev(EST)); ok(r['solo'] and r['ojos']>=2,'en la estación se dibujan los ojitos del Perrito galáctico',r['ojos']); ok(.25<r['olfatea'][0] and r['olfatea'][1]<.45,'quieto, olfatea el piso',r['olfatea']); ok(r['cola']>.6,'al acariciarlo mueve la colita',round(r['cola'],2)); ok(r['pared'],'con el Perrito quieto, las paredes siguen deteniéndote')
    s=json.loads(await ev(STA)); ok(s['n']>=2 and s['k']<s['todo'],'en el estadio también se dibujan',s); ok(not errs,'sin errores',errs[:3]); print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
