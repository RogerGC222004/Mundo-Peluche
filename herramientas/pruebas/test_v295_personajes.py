# v295: personajes más bonitos. Ronda 1: Tortu (panza con placas, orilla del caparazón, colita, garritas, campanita; parpadea solo con los ojitos del peluchito),
# Ronda 2: Tucán (frutas, Isla Selva), Cubito de gomita (dulces, Isla Dulce), colita continua y parpadeo del Michi, Perrito que ladra.
# Topo (ojitos que parpadean, overol, bigotes, lámpara que se prende de noche, mesita con piedras y carretilla; muchas menos piezas) y Fresita (detrás de su mostrador, semillitas en filas, canasta).
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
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
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__SH=s=>{ const t=Date.now()/1000, x=t%1800; SHW.off=-(x-s)*1000; }; __SH(1200); return 1; })()""")
    r=json.loads(await ev("""(()=>{ const o={}; const T=PIER.tortu, tu=T.o.userData; const hood=[]; T.o.traverse(m=>{ if(m.isMesh && m.material && m.material.color && m.material.color.getHex()===0xfbf6ee) hood.push(m.scale.y); });
      const [x,z]=pW(0,PIER.HZ); player.pos.set(x,PIER.Y,z); __run(.5); T.blinkT=-1; __run(.05); o.tb=tu.eyes.map(e=>+e.scale.y.toFixed(3)); const hood2=[]; T.o.traverse(m=>{ if(m.isMesh && m.material && m.material.color && m.material.color.getHex()===0xfbf6ee) hood2.push(m.scale.y); }); o.hood=JSON.stringify(hood)===JSON.stringify(hood2) && hood.length===2; __run(.4); o.to=tu.eyes.map(e=>+e.scale.y.toFixed(3));
      T.sold=1; __run(.1); o.tw=T.wave>clock.elapsedTime;
      const U=MS.topo.userData; let n=0; MS.topo.traverse(m=>{ if(m.isMesh) n++; }); o.topoPiezas=n; player.pos.set(MS.topoX+3,MS.topoY,MS.topoZ+3); const dk=sky.dayK; sky.dayK=0; __run(.1); o.lamp=[U.glow.visible, U.lens.emissiveIntensity>1.5]; sky.dayK=1; __run(.1); o.day=!U.glow.visible; sky.dayK=dk; U.blinkT=-1; __run(.05); o.topoBlink=U.eyes.scale.y<.2;
      const v=FARM.vendor; const sp=FARM.vx!==undefined; v.updateMatrixWorld(true); const fp=v.getWorldPosition(new THREE.Vector3()); o.behind=+Math.hypot(fp.x-FARM.vx,fp.z-FARM.vz).toFixed(2); let nf=0; v.traverse(m=>{ if(m.isMesh) nf++; }); o.frePiezas=nf;
      player.pos.set(fp.x+3,fp.y,fp.z+3); __run(.3); v.userData.blinkT=-1; __run(.05); o.freBlink=v.userData.eyes.scale.y<.2; return JSON.stringify(o); })()"""))
    ok(r['tb'][0]<.02 and r['to'][0]==.085 and r['hood'], 'Tortu parpadea solo con los ojitos del peluchito (los del gorro de tortuga se quedan abiertos)', r)
    ok(r['tw'], 'Tortu saluda cuando le vendes (con la campanita)', r)
    ok(r['topoPiezas']<=7 and r['lamp']==[True,True] and r['day'] and r['topoBlink'], 'el Topo: en pocas piezas, parpadea y la lámpara de su casco se prende de noche', r)
    ok(.8<r['behind']<1.1 and r['frePiezas']<=4 and r['freBlink'], 'Fresita atiende detrás de su mostrador, en pocas piezas, y parpadea', r)
    q=json.loads(await ev("""(()=>{ const o={}; player.pos.set(JI.x,terrainH(JI.x,JI.z)+1,JI.z); for(let k=0;k<6;k++) __run(.5); const V=JI2.tucan; o.tucan=!!V;
      if(V){ const fx=Math.sin(V.ry)*3, fz=Math.cos(V.ry)*3; player.pos.set(V.x+fx,terrainH(V.x+fx,V.z+fz),V.z+fz); camera.position.set(V.x+fx,V.y0+1,V.z+fz); V.waveCD=0; V.near=false; __run(.3); o.tw=V.wave>0; invAdd('fr:mango',2); const c0=coins; jiSell(); __run(.1); o.ts=[V.sold>0, coins-c0===8]; V.blinkT=-1; __run(.05); o.tb=V.eyes.scale.y<.2; }
      player.pos.set(DI.x,terrainH(DI.x,DI.z)+1,DI.z); for(let k=0;k<6;k++) __run(.5); const D=DI2.gomita; o.gomita=!!D;
      if(D){ const fx=Math.sin(D.ry)*3, fz=Math.cos(D.ry)*3; player.pos.set(D.x+fx,terrainH(D.x+fx,D.z+fz),D.z+fz); camera.position.set(D.x+fx,D.y0+1,D.z+fz); invAdd('du:paleta',1); o.ginv=invCount('du:paleta'); diSell(); o.gs0=D.sold; let mx=0; for(let k=0;k<8;k++){ __run(.03); mx=Math.max(mx,Math.abs(D.head.scale.y-1)); } o.gmx=+mx.toFixed(3); o.gs=D.sold>0 && mx>.02; D.blinkT=-1; __run(.05); o.gb=D.eyes.scale.y<.2; }
      stnGo(); __run(.5); const N=STN.npc.userData; o.cola=(()=>{ let n=0; STN.npc.traverse(m=>{ if(m.isSkinnedMesh && !m.material.isMeshBasicMaterial){ const k=m.skeleton.bones.indexOf(N.tail), si=m.geometry.attributes.skinIndex, sw=m.geometry.attributes.skinWeight; for(let i=0;i<si.count;i++){ const a=[si.getX(i),si.getY(i),si.getZ(i),si.getW(i)], w=[sw.getX(i),sw.getY(i),sw.getZ(i),sw.getW(i)]; for(let j=0;j<4;j++) if(a[j]===k && w[j]>.5) n++; } } }); return N.tail.isBone && n>150; })(); N.blinkT=-1; __run(.05); o.mb=N.eyes.every(e=>e.scale.y<.2);
      const I=DOG.inst; player.pos.set(I.x+1,STN_Y,I.z); stnDogPet(); o.dog=DOG.pet>0; o.cuco=CU.blinkT!==undefined; return JSON.stringify(o); })()"""))
    ok(q['tucan'] and q['tw'] and q['ts']==[True,True] and q['tb'], 'el Tucán atiende las frutas de la Isla Selva: te saluda, se alegra cuando le vendes y parpadea', q)
    ok(q['gomita'] and q['gs'] and q['gb'], 'el Cubito de gomita atiende los dulces de la Isla Dulce: tiembla cuando le vendes y parpadea', q)
    ok(q['cola'] and q['mb'] and q['dog'] and q['cuco'], 'el Michi galáctico tiene colita continua y parpadea; el Perrito galáctico ladra al acariciarlo; Cuco parpadea', q)
    ok(not errs, 'sin errores en la página', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
