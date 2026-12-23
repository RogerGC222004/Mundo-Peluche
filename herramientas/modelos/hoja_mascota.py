# Hoja de 6 vistas rectas (sin perspectiva) con fondo verde de una mascota de hoy: python3 hoja_mascota.py juego.html salida.png pt_perro
import asyncio, sys, base64
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(sys.argv[1]).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
ID=sys.argv[3]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":400,"height":400}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("window.requestAnimationFrame=()=>0; 1"); await pg.wait_for_timeout(500)
    ims=[]
    for az,el in [(0,0),(3.14159,0),(-1.5708,0),(1.5708,0),(0,1.5708),(0,-1.5708)]:
      u=await ev("""(()=>{ const P=window.__PP||(window.__PP=buildPet(PET_BY['%s'])); const S=new THREE.Scene(); S.background=new THREE.Color('#00ff00'); S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,1.0)); const d=new THREE.DirectionalLight(0xffffff,.8); d.position.set(2,5,6); S.add(d); S.add(P.root);
        P.root.updateMatrixWorld(true); for(const e of GOOGLY.list){ let q=e.g; while(q.parent) q=q.parent; if(q===P.root){ e.w.visible=e.p.visible=true; if(e.d) e.d.visible=true; } }
        const B=new THREE.Box3().setFromObject(P.root), C=B.getCenter(new THREE.Vector3()), Z=B.getSize(new THREE.Vector3()), R=Math.max(Z.x,Z.y,Z.z)*.6, az=%f, el=%f;
        const cam=new THREE.OrthographicCamera(-R,R,R,-R,.01,50), dir=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)); cam.position.copy(C).addScaledVector(dir,10); if(Math.abs(el)>1) cam.up.set(0,0,1); cam.lookAt(C);
        renderer.setRenderTarget(null); renderer.setSize(400,400,false); renderer.render(S,cam); S.remove(P.root); return renderer.domElement.toDataURL('image/png'); })()""" % (ID,az,el))
      ims.append(u)
    print('errs',errs[:3]); await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1) for u in ims]
    cv2.imwrite(sys.argv[2],np.concatenate([np.concatenate(I[:3],1),np.concatenate(I[3:],1)],0))
asyncio.run(m())
