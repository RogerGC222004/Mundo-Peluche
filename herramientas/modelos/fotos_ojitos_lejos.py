# Fotos de los ojitos por el camino real del juego (v314): te paras a D metros del ojo (1ª persona), corre update() y se dibuja con el render del juego varias veces; luego se acerca la vista sin moverte.
# uso: python3 fotos_ojitos_lejos.py juego.html salida.jpg   (env BLANCO=crit|des, DISTS="3,8,15,30", Q=low)
import asyncio, json, sys, os, base64
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(sys.argv[1]).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
BL=os.environ.get('BLANCO','crit'); DS=[float(x) for x in os.environ.get('DISTS','3,8,15,30').split(',')]; Q=os.environ.get('Q','low')
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":640,"height":360}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: print('C',m.text[:200]) if m.type in('warning','error') and 'GPU stall' not in m.text else None)
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'%s', qDef:1, hints:false, weather:false}));" % Q)
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("""(()=>{ window.__run=(sec)=>{ let t=clock.elapsedTime; const n=Math.round(sec/.05); for(let i=0;i<n;i++){ clock.elapsedTime=(t+=.05); update(.05,t); } }; startGame(); return 1; })()""")
    await pg.wait_for_timeout(2500); await ev("window.requestAnimationFrame=()=>0; camMode='first'; 1"); await pg.wait_for_timeout(300)
    # el ojo a mirar: O (dónde está) y F (hacia dónde ve)
    eye={'crit':"""(()=>{ const c=window.__C; const P=new THREE.Vector3(); c.g.getWorldPosition(P); let bi=-1, bd=1e9; const M=new THREE.Matrix4(), V=new THREE.Vector3(); for(let i=0;i<eyeWhites.count;i++){ eyeWhites.getMatrixAt(i,M); V.setFromMatrixPosition(M); const d=V.distanceTo(P); if(d<bd){ bd=d; bi=i; } }
            eyeWhites.getMatrixAt(bi,M); return {O:V.setFromMatrixPosition(M).toArray(), F:new THREE.Vector3().setFromMatrixColumn(M,2).normalize().toArray()}; })()""",
         'des':"""(()=>{ const e=window.__E; e.g.updateWorldMatrix(true,false); const O=new THREE.Vector3().setFromMatrixPosition(e.g.matrixWorld), F=new THREE.Vector3().setFromMatrixColumn(e.g.matrixWorld,2).normalize(); return {O:O.toArray(), F:F.toArray()}; })()"""}[BL]
    pick={'crit':"""(()=>{ const c0=critters.find(q=>q.def && /oso|gomita|bear/i.test(q.def.name||''))||critters[0]; window.__C=c0; player.pos.set(c0.pos.x+3,groundAt(c0.pos.x+3,c0.pos.z,999),c0.pos.z); return c0.kind; })()""",
          'des':"""(()=>{ { let best=null; for(let a=-.05;a<.8;a+=.05){ const m=coastMidR(a), n=coastRN(a); for(const f of [.3,.5,.7]){ const r=m+(n-m)*f, x=Math.cos(a)*r, z=Math.sin(a)*r; if(desW(x,z)>.9){ best=[x,z]; break; } } if(best) break; } player.pos.set(best[0],groundAt(best[0],best[1],999),best[1]); __run(4); }
            const D=['fenec','liebre','tortuga','lagartija'].map(k=>DESA.list.find(a=>a.kind===k)).find(a=>a)||DESA.list.find(a=>a.kind!=='halcon'); D.v=0; D.st=99; const G=D.g; const P=new THREE.Vector3(); G.getWorldPosition(P); let be=null, bd=1e9; for(const e of GOOGLY.list){ const W=new THREE.Vector3(); e.g.getWorldPosition(W); const d=W.distanceTo(P); if(d<bd){ bd=d; be=e; } } window.__E=be; window.__DES=D; player.pos.set(P.x+3,groundAt(P.x+3,P.z,999),P.z); return (D.kind||D.k||'?')+' '+bd.toFixed(2); })()"""}[BL]
    print('blanco', await ev(pick)); await ev("__run(1.0); 1")
    ims=[]
    for d in DS:
      for k in range(2):   # se para, deja que el mundo se acomode, y vuelve a apuntar
        o=await ev(eye); O=o['O']; F=o['F']; h=(F[0]**2+F[2]**2)**.5 or 1
        await ev("""(()=>{ const x=%f, z=%f; player.pos.set(x,groundAt(x,z,999),z); player.vel&&player.vel.set(0,0,0); __run(.5); return 1; })()""" % (O[0]+F[0]/h*d, O[2]+F[2]/h*d))
      o=await ev(eye); O=o['O']
      u=await ev("""(()=>{ const O=new THREE.Vector3(%f,%f,%f); const D=camera.position.distanceTo(O); plush.visible=false; camera.lookAt(O); camera.fov=2*Math.atan(.35/D)*180/Math.PI; camera.updateProjectionMatrix(); camera.updateMatrixWorld(true);
         renderer.setRenderTarget(null); for(let k=0;k<4;k++) renderer.render(scene,camera); const u=renderer.domElement.toDataURL('image/jpeg',.9); camera.fov=65; camera.updateProjectionMatrix(); plush.visible=true; return [D.toFixed(1),u]; })()""" % tuple(O))
      ims.append(('%s m' % u[0], base64.b64decode(u[1].split(',')[1])))
    print('errs',errs[:3]); await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(s,np.uint8),1) for _,s in ims]
    for im,(n,_) in zip(I,ims): cv2.putText(im,n,(8,28),cv2.FONT_HERSHEY_SIMPLEX,.8,(0,0,0),2,cv2.LINE_AA)
    I=[cv2.resize(im,(400,225)) for im in I]
    cv2.imwrite(sys.argv[2],np.concatenate(I,1))
asyncio.run(m())
