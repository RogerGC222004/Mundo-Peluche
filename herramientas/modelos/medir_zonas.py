# Mide cuántos dibujos y triángulos se mandan en cada zona y cuántos son de los animalitos del mar: python3 medir_zonas.py juego.html calidad salida.json (v313)
import asyncio, json, sys
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
HTML,Q,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(HTML).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
OPTS={"quality":Q,"qDef":1,"hints":False,"weather":False}
STEP="""window.requestAnimationFrame=()=>0; window.__S=(k)=>{ let t=clock.elapsedTime; for(let i=0;i<k;i++){ clock.elapsedTime=(t+=.05); update(.05,t); updateSky(.05); } scene.updateMatrixWorld(); };
  window.__D=()=>{ renderer.info.reset(); renderer.render(scene,camera); return [renderer.info.render.calls, renderer.info.render.triangles]; };
  window.__ANI=()=>{ const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse)); const vis=o=>{ while(o){ if(!o.visible) return false; o=o.parent; } return true; };
    let t=0, n=0; const by={}; scene.traverse(o=>{ if(!o.isMesh||!vis(o)) return; const g=o.geometry; if(!g||!g.attributes.color||!g.attributes.position) return; const tr=(g.index?g.index.count:g.attributes.position.count)/3; if(tr<700) return;
      if(o.isInstancedMesh){ if(!o.count) return; t+=tr*o.count; n+=o.count; by['i'+tr]=(by['i'+tr]||0)+o.count; return; }
      if(o.frustumCulled){ if(!g.boundingSphere) g.computeBoundingSphere(); const s=g.boundingSphere.clone().applyMatrix4(o.matrixWorld); if(!fr.intersectsSphere(s)) return; }
      t+=tr; n++; by[tr]=(by[tr]||0)+1; }); return [Math.round(t), n, by]; };
  window.__UWT=()=>{ let t=0; const tri=g=>g.index?g.index.count/3:g.attributes.position.count/3; for(const S of UWA.sp){ if(S.m.visible) t+=S.m.count*tri(S.m.geometry); if(S.mf&&S.mf.visible) t+=S.mf.count*tri(S.mf.geometry); if(S.lure&&S.lure.visible) t+=S.lure.count*tri(S.lure.geometry); }
    let e=0; for(const im of [UWA.eyeW,UWA.eyeP,UWA.eyeD,UWA.eyeWf,UWA.eyePf]) if(im&&im.visible) e+=im.count*tri(im.geometry); const n={}; for(const S of UWA.sp){ const c=S.m.count+(S.mf?S.mf.count:0); if(c) n[S.k]=c+(S.mf?'('+S.mf.count+' lejos)':''); } return [Math.round(t),Math.round(e),n]; }; 1"""
LAND=[('castillo','player.pos.set(START.x,START.top+.05,START.z); player.facing=Math.PI; yaw=0;'),
 ('parque','{ const x=PG.x+6, z=PG.z+10; player.pos.set(x,groundAt(x,z,99)+.05,z); } player.facing=Math.PI; yaw=0;'),
 ('bosque','{ const x=FOR.fire.x+10, z=FOR.fire.z+10; player.pos.set(x,groundAt(x,z,99)+.05,z); }'),
 ('desierto','{ const x=DES.oasis.x+35, z=DES.oasis.z; player.pos.set(x,groundAt(x,z,99)+.05,z); }'),
 ('isla selva','{ const x=JI.x+20, z=JI.z+20; player.pos.set(x,Math.max(SEA_Y,groundAt(x,z,99))+.05,z); }'),
 ('playa','{ const a=-.75, r=coastMidR(a)-6, x=Math.cos(a)*r, z=Math.sin(a)*r; player.pos.set(x,Math.max(SEA_Y,groundAt(x,z,99))+.05,z); player.facing=a+Math.PI/2; yaw=-a-Math.PI/2; }'),
 ('isla invierno','{ const x=WI.x+20, z=WI.z+20; player.pos.set(x,Math.max(SEA_Y,groundAt(x,z,99))+.05,z); }')]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    ctx=await b.new_context(viewport={"width":780,"height":360}, has_touch=True, device_scale_factor=2); pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s)); localStorage.setItem('mundoPelucheEcon124','1');"%json.dumps(OPTS))
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: asyncio.wait_for(pg.evaluate("s=>__T.ev(s)", s), 600); await ev(STEP); await ev("startGame(); 1")
    R={}
    for name,code in LAND:
      r=await ev("(async()=>{ const W=ms=>new Promise(r=>setTimeout(r,ms)); %s for(let k=0;k<200 && ((Math.hypot(player.pos.x-JI.x,player.pos.z-JI.z)<2000 && !JI.done) || (Math.hypot(player.pos.x-WI.x,player.pos.z-WI.z)<2000 && !WI.done));k++){ __S(4); await W(50); } for(let k=0;k<14;k++){ __S(8); renderer.render(scene,camera); await W(300); } %s __S(4); return [...__D(), ...__ANI()]; })()"%(code,code))
      R[name]=r; print(name,r,flush=True)
    UW=[('arrecife',"(()=>{ const c=UW_ZONE_LIST.find(z=>z.id==='arrecife').c; return [c[0],c[1],4]; })()"),('algas',"(()=>{ const c=UW_ZONE_LIST.find(z=>z.id==='algas').c; return [c[0],c[1],5]; })()"),
        ('barco',"[WRECK.x+15,WRECK.z+15,6]"),('fosa',"(()=>{ const c=UW_ZONE_LIST.find(z=>z.id==='fosa').c; return [c[0],c[1],10]; })()"),
        ('mar abierto',"(()=>{ const S_=UWA.sp.find(S=>S.k==='sardine'), e=S_?S_.list[0]:UWA.sp.find(S=>S.k==='fish').list[0]; return [e.x+8,e.z+8,null,e.y0]; })()")]
    for name,pos in UW:
      r=await ev("""(()=>{ const P=%s, x=P[0], z=P[1], y=P[3]!==undefined?P[3]:terrainH(x,z)+P[2]; setUnderwaterView(true); camera.position.set(x,y,z); camera.lookAt(x-12,y-1,z-12); camera.updateMatrixWorld(true);
        uwAnimalsUpdate(); const a=__D(), u=__UWT(); return [a[0],a[1],u[0],u[1],u[2],__ANI()]; })()"""%pos)
      R['agua: '+name]=r; print(name,r,flush=True)
    R['errs']=errs[:3]; json.dump(R,open(OUT,'w'),ensure_ascii=False); await b.close()
asyncio.run(m())
