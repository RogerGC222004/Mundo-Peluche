# v316 (reportes de Roger, 23 dic): los planetas no se nievan en el mapa de la isla; de lejos su halo no se ve como estática; el contorno al apuntar sigue su forma;
# el letrero del espacio y su ✕ caben completos; la ayuda del mapa no se mete bajo los botones
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
JS=r"""(async()=>{ const r={}, paso=n=>{ for(let i=0;i<n;i++) update(.033,clock.elapsedTime+=.033); }; settings.fps=1; enterSpace('fly',{noFade:1}); const F={}; for(let n=1;n<=5;n++) for(let i=-n;i<=n;i++) for(let j=-n;j<=n;j++) for(let k=-n;k<=n;k++){ const q=planetAt(i,j,k); if(q&&!F[q.shape]) F[q.shape]=q; if(q&&q.t.atm&&!F.atm) F.atm=q; }
 const mats=[planetMat(MOON),planetMat(NEON),homeMat()]; r.nieve=mats.every(m=>m.defines&&'NO_WX' in m.defines);
 const ve=(P,D)=>{ const d=new THREE.Vector3(.4,.35,.8).normalize(); SP.q.setFromUnitVectors(_y1,d.clone().negate()); setCam('first'); ATM.k=0; ATM.ph=''; for(let i=0;i<25;i++){ SP.pos.copy(P.c).addScaledVector(d,P.R*D); SP.speed=9000; paso(1); } };
 const forma=()=>{ const d=(ui('spAim')||document.body).querySelector('path:last-child'); if(!d) return -1; const L=d.getAttribute('d').slice(1,-1).split('L').map(q=>Math.hypot(...q.split(' ').map(Number))); return +(Math.max(...L)/Math.min(...L)).toFixed(2); };
 r.forma={}; for(const s of ['esfera','cubo','huevo','diamante','cacahuate']) if(F[s]){ ve(F[s],5); r.forma[s]=[SPJ.tgt===F[s],forma()]; }
 ui('fps').hidden=false; ui('fps').innerHTML='59 FPS · lógica 4 · dibujo 2 ms<br>16 dib · 111k · peor 146 ms (lógica) hace 28 s'; SPH.lk=''; paso(3); const e=ui('spHud').getBoundingClientRect(), x=ui('spExit').getBoundingClientRect(), t=ui('spTxt'); r.letrero=[x.right<=e.right+.5&&x.width>=28, t.scrollWidth<=t.clientWidth+1, t.textContent];
 // estática: pixeles sueltos del halo encima del planeta, a 12 radios. Se compara con la misma vista con la cámara «cerca» lejos (sin peleas)
 renderer.setPixelRatio(1); renderer.setSize(300,300,false); const px=new Uint8Array(300*300*4), gl=renderer.getContext(), foto=(P,D,n)=>{ const d=new THREE.Vector3(.4,.3,.8).normalize(); camera.position.copy(P.c).addScaledVector(d,P.R*D); camera.up.set(0,1,0); camera.lookAt(P.c); camera.fov=2*Math.asin(1.5/D)*57.3; camera.aspect=1; camera.near=n; camera.far=4e6; camera.updateProjectionMatrix(); for(const o of spaceScene.children) o.visible=o===P.mesh||o===P.atmMesh||o.isLight; renderer.render(spaceScene,camera); gl.readPixels(0,0,300,300,gl.RGBA,gl.UNSIGNED_BYTE,px); return px.slice(); };
 const P=F.atm; planetMesh(P); r.est=[]; for(const D of [12,40]){ const a=foto(P,D,D>20?8:4), b=foto(P,D,P.R*D*.05); let n=0; for(let i=0;i<a.length;i+=4) if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])>60) n++; r.est.push(n); } resize(); exitSpace(true); paso(3);
 openMapBtn(); glbOpen(NEON); flashNote('Viajaste a Pesca de peluches'); frame(); await new Promise(q=>setTimeout(q,300)); ui('mapTop').style.paddingLeft='40px'; await new Promise(q=>setTimeout(q,400)); const a=ui('mapTip').getBoundingClientRect(), b=ui('mapTop').getBoundingClientRect(), c=ui('toast').getBoundingClientRect(); r.mapa=[Math.round(a.right),Math.round(b.left),Math.round(a.bottom),Math.round(c.top)]; return JSON.stringify(r); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":820,"height":360}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1")
    r=json.loads(await ev(JS))
    ok(r['nieve'],'los planetas y las lunas no se cubren de nieve'); ok(max(r['est'])<300,'de lejos el halo no sale como estática',r['est'])
    f=r['forma']; ok(len(f)>=4 and all(v[0] for v in f.values()) and f['esfera'][1]<1.25 and max(v[1] for k,v in f.items() if k!='esfera')>1.3,'el contorno sigue la forma del planeta',f)
    ok(r['letrero'][0] and r['letrero'][1],'el letrero del espacio y su ✕ caben completos',r['letrero']); a=r['mapa']; ok(a[0]<=a[1] and a[2]<=a[3],'la ayuda del mapa no se mete bajo los botones ni el aviso encima',a); ok(not errs,'sin errores',errs[:3])
    print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
