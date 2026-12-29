# v322 (reporte de Roger): en el espacio, los planetas y la estación no llega el clima de la isla (aviso, lluvia, nieve, truenos, viento) y la isla descansa; al volver todo sigue
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''): RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
FN=['updateCars','updateAircraft','cucoUpdate','shipUpdate','wiTick','pierUpdate','fiUpdate','blUpdate','farmUpdate','caveUpdate','desUpdate','updatePortals','arenaUpdate','seaTick']
AYU=r"""(ns=>{ window.requestAnimationFrame=f=>{ if(f!==frame) setTimeout(f,5); return 1; }; settings.wxMsg=true; settings.weather=true; settings.fpsCap='free'; window.__c={}; window.__n=[]; window.__or={}; window.__cl='storm'; weatherOfSlot=()=>__cl;
 for(const n of ns){ const o=eval(n); __or[n]=function(...a){ __c[n]=(__c[n]||0)+1; return o.apply(this,a); }; eval(n+'=__or["'+n+'"]'); }
 const fn=flashNote; flashNote=(...a)=>{ __n.push(String(a[0])); return fn(...a); }; const w=audio.weather, t=audio.thunder; audio.weather=(r,v)=>{ __c.r=r; __c.v=v; return w(r,v); }; audio.thunder=p=>{ __c.tr=(__c.tr||0)+1; return t(p); };
 window.__q=async n=>{ window.__c={}; __n.length=0; let mx=0, llu=0, nie=0; for(let i=0;i<n;i++){ let a=0; for(const k of ns) a+=__c[k]||0; const T=clock.elapsedTime+=.033; update(.033,T); updateSky(.033); let b=0; for(const k of ns) b+=__c[k]||0; mx=Math.max(mx,b-a); if(rainFx.mesh.visible) llu++; if(snowFx.mesh.visible) nie++; if(i%10===0) await new Promise(r=>setTimeout(r,2)); } return JSON.stringify({c:__c,n:__n.filter(x=>Object.values(WEATHER_MSG).includes(x)),mx,llu,nie,w:weatherNow.id}); }; return 1; })"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":480,"height":230},locale='es-MX',has_touch=True,is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheEcon124','1');localStorage.setItem('mundoPelucheOpciones',JSON.stringify({quality:'low',qDef:1,hints:false,weather:true}));")
    async def ro(r):
      u=r.request.url
      if u.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL,content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*",ro); await pg.goto("https://test.local/",timeout=120000); await pg.wait_for_function("window.__T",timeout=180000); await pg.wait_for_timeout(1500)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)",s); Q=lambda n: ev("__q(%d)"%n)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev(AYU+"(%s)"%json.dumps(FN))
    a=json.loads(await Q(700)); ok(a['llu']==700 and a['c']['r']>.5 and a['c'].get('tr',0)>0,'en la isla la tormenta sigue igual',[a['llu'],a['c']['r'],a['c'].get('tr')])
    ok(all(a['c'].get(f)==700 for f in FN),'en la isla todo corre en cada cuadro',{f:a['c'].get(f) for f in FN if a['c'].get(f)!=700})
    await ev("(()=>{ let P=null; for(let i=-3;i<=3&&!P;i++) for(let j=-3;j<=3&&!P;j++) for(let k=-3;k<=3&&!P;k++){ const q=planetAt(i,j,k); if(q&&!q.home&&q.type==='bosque') P=q; } enterSpace('walk',{P,d:new THREE.Vector3(.31,.82,.47).normalize(),noFade:true}); return 1; })()"); await Q(310)
    s=json.loads(await Q(800)); ok(s['w']=='storm' and s['llu']==0 and s['nie']==0 and s['c']['r']==0 and s['c']['v']==0 and not s['c'].get('tr'),'en un planeta no se oye ni se calcula la tormenta de la isla',[s['w'],s['llu'],s['nie'],s['c']['r'],s['c']['v'],s['c'].get('tr')])
    ok(all(s['c'].get(f)==100 for f in FN) and s['mx']<=4,'en un planeta la isla descansa: 1 de cada 8 cuadros, y no todo junto',[s['mx'],{f:s['c'].get(f) for f in FN if s['c'].get(f)!=100}])
    await ev("__cl='rain'; 1"); r=json.loads(await Q(30)); await ev("__cl='storm'; 1"); r2=json.loads(await Q(30)); ok(not r['n'] and not r2['n'],'en el espacio no sale el aviso del clima',[r['n'],r2['n']])
    await ev("window.__rm=mp.room; mp.room='PRUEBA'; 1"); r=json.loads(await Q(80)); await ev("mp.room=__rm; 1"); ok(all(r['c'].get(f)==80 for f in ('updateCars','cucoUpdate','shipUpdate','arenaUpdate','desUpdate')),'en una sala, lo que se comparte sigue completo',{f:r['c'].get(f) for f in FN})
    await ev("exitSpace(true); 1"); await Q(5); v=json.loads(await Q(60)); ok(v['llu']==60 and v['c']['r']>.5 and all(v['c'].get(f)==60 for f in FN),'al volver a la isla, el clima y todo lo demás siguen',[v['llu'],v['c']['r']])
    await ev("__cl='rain'; 1"); r=json.loads(await Q(10)); ok(len(r['n'])==1,'en la isla el aviso sí sale',r['n'])
    e=json.loads(await ev("(()=>{ const y=player.pos.y; player.pos.y=STN_Y+1; const a=climaLejos(); player.pos.y=y; return JSON.stringify([a,climaLejos()]); })()")); ok(e==[True,False],'en la estación espacial tampoco llega',e)
    ok(not errs,'sin errores',errs[:3]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
