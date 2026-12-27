# v318 (modelos nuevos de Mundo Peluche, ronda 7): el Laberinto: cuánto dibuja, que los caminos sean EXACTAMENTE los de siempre, túneles despejados, costales con ojitos y torres de la entrada.
import asyncio, os, json, hashlib
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]; pg=await b.new_page(viewport={"width":760,"height":350}, locale='es-MX', has_touch=True, is_mobile=True); pg.on("pageerror",lambda e:errs.append(str(e))); pg.on('console',lambda c:errs.append(c.text) if c.type=='warning' and 'poco a poco' in c.text else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min', qDef:1, hints:false, weather:false, shadows:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(2500)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""window.requestAnimationFrame=f=>{ if(f!==frame) setTimeout(f,5); return 1; }; window.__n=async n=>{ for(let i=0;i<n;i++){ const t=clock.elapsedTime+=.033; update(.033,t); await new Promise(r=>setTimeout(r,1)); } }; window.__va=(u,v,y)=>{ player.pg&&stopPlay(); player.pos.set(cdjX(u,v),CDJ.y+(y||0),cdjZ(u,v)); player.vel.set(0,0,0); player.vy=0; }; window.__L=()=>[cdjU(player.pos.x,player.pos.z),cdjV(player.pos.x,player.pos.z),player.pos.y-CDJ.y]; window.__go=async(n,a,f)=>{ for(let i=0;i<n;i++){ stick.y=-1; yaw=a+CDJ.ry; await __n(1); if(f&&f()) break; } stick.y=0; }; ['F','E','Z','T','T','P','A','L','B','C','X','Y'].forEach(i=>cdjPide(i,true)); 1""")
    J=lambda s: ev("(async()=>{ "+s+" })()")
    await ev("window.__D=()=>{ renderer.info.reset(); const R=()=>renderer.render(scene,camera); cdjSoloRender(R); return [renderer.info.render.calls,Math.round(renderer.info.render.triangles/1000)]; }; window.__ca=async(u,v,a,b,c,d,e,f)=>{ __va(u,v,0); await __n(12); camera.position.set(cdjX(a,b),CDJ.y+c,cdjZ(a,b)); camera.lookAt(cdjX(d,e),CDJ.y+f,cdjZ(d,e)); camera.updateMatrixWorld(); cdjTick(.001,clock.elapsedTime); }; 1")
    r=json.loads(await J("const o=[]; for(const c of [[74,18,72.5,16,7,110,22,6],[82,-12,73,-22,9,105,15,5],[98,20,98,22,2.6,98,30,1.8],[142,56,146,59,6,128,40,9]]){ await __ca(...c); o.push(__D()); } return JSON.stringify(o);")); ok(all(a<=44 and b<=200 for a,b in r) and r[2][0]<=26,'en Mínima el Laberinto dibuja poco',r)
    r=json.loads(await J("return JSON.stringify(CDJ.S.filter(o=>{ const u=o.r?o.u:(o.u0+o.u1)/2, v=o.r?o.v:(o.v0+o.v1)/2; return !o.r && u>70 && v>-27 && v<63; }).map(o=>JSON.stringify(o)));")); ok(len(r)==150 and hashlib.md5('\n'.join(sorted(r)).encode()).hexdigest()=='24071ac27196dd5a95b4fdd17876a0a0','los caminos, pisos y redes son exactamente los de siempre',len(r))
    r=json.loads(await J("const V=new THREE.Vector3(), mal=[]; let n=0; for(const m of CDJ.M.L){ if(!m.isMesh || m.isInstancedMesh || m.material.transparent) continue; const P=m.geometry.attributes.position; for(let i=0;i<P.count;i++){ V.fromBufferAttribute(P,i).applyMatrix4(m.matrixWorld); const u=cdjU(V.x,V.z)-88, v=cdjV(V.x,V.z)+10, y=V.y-CDJ.y; if(u<0 || v<0 || u>48 || v>56 || (v<4 && u>35.5) || y<.1 || y>2.6) continue; n++; const a=Math.abs(u%4-2), b=Math.abs(v%4-2); if(a<1.35 && b<1.35) mal.push([+(u+88).toFixed(1),+y.toFixed(2),+(v-10).toFixed(1)]); } } return JSON.stringify([n,mal.length,mal.slice(0,4)]);")); ok(r[0]>500 and r[1]==0,'los túneles están despejados',r)
    r=json.loads(await J("await __ca(98,20,98,22,2.6,98,30,1.8); const c=LAB.co.instanceMatrix===LAB.ce.instanceMatrix && LAB.ce.count===LAB.CO.length, m0=LAB.co.instanceMatrix.array[13]; await __n(12); return JSON.stringify([c,Math.abs(m0-LAB.co.instanceMatrix.array[13])+Math.abs(LAB.CO[0].a)>0]);")); ok(r==[True,True],'los ojitos de los costales se mueven con su costal',r)
    r=json.loads(await J("const ch=(U,V,y=.05)=>{ const p=new THREE.Vector3(cdjX(U,V),CDJ.y+y,cdjZ(U,V)), a=p.x,b=p.z; cdjCollide(p,false); return Math.hypot(p.x-a,p.z-b)>.02; }; const o={torres:ch(86.3,12.85)&&ch(86.3,23.15),arco:ch(72,11.9)&&ch(72,24.1)}; const p=[]; for(let u=73;u<91;u+=.3) if(ch(u,18)) p.push(+u.toFixed(1)); return JSON.stringify([o,p]);")); ok(all(r[0].values()) and not r[1],'torres y arco no se atraviesan y la entrada está libre',r)
    ok(not errs and not await ev("window.__cjE||''"),'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
