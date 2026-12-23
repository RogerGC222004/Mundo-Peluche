# fotos de las mascotas (en su propia escena, de tres cuartos): python3 mascotas.py juego.html salida.jpg [ids separados por coma] (env MV=1: caminando)
import asyncio, sys, base64, os
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(sys.argv[1]).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
IDS=(sys.argv[3] if len(sys.argv)>3 else 'pt_conejo,pt_gato,pt_cerdito,pt_oveja,pt_pato,pt_pinguino,pt_rana,pt_buho').split(',')
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":300,"height":300}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: print('C',m.text[:300]) if m.type in('warning','error') and 'GPU stall' not in m.text else None)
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
    for id in IDS:
      r=await ev("""(()=>{ const P=buildPet(PET_BY['%s']); const S=new THREE.Scene(); S.background=new THREE.Color('#dfe8ef'); S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,1.0)); const d=new THREE.DirectionalLight(0xffffff,.9); d.position.set(3,6,5); S.add(d); S.add(P.root);
        if(P.nw && %s){ const pet={ph:2.2, side:1}; petNuevoAnim(pet,P,1.3,.016,1,.15,false); }
        P.root.updateMatrixWorld(true); for(const e of GOOGLY.list){ let q=e.g; while(q.parent) q=q.parent; if(q===P.root){ e.w.visible=e.p.visible=true; if(e.d) e.d.visible=true; } }
        const B=new THREE.Box3().setFromObject(P.root), C=B.getCenter(new THREE.Vector3()), R=B.getSize(new THREE.Vector3()).length()*.62; const cam=new THREE.PerspectiveCamera(30,1,.01,50); cam.position.set(C.x+R*1.6,C.y+R*1.0,C.z+R*2.6); cam.lookAt(C);
        renderer.setRenderTarget(null); renderer.setSize(300,300,false); renderer.render(S,cam); return [(P.nw?'nueva':'vieja')+' alto '+(B.max.y-B.min.y).toFixed(2), renderer.domElement.toDataURL('image/jpeg',.9)]; })()""" % (id, 'true' if os.environ.get('MV') else 'false'))
      print(id, r[0]); ims.append(r[1])
    print('errs',errs[:3]); await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1) for u in ims]
    cv2.imwrite(sys.argv[2],np.concatenate(I,1))
asyncio.run(m())
