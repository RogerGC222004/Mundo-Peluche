# Hoja de 6 vistas rectas (sin perspectiva) con fondo verde, como la que se le pide a la IA: python3 fotos_6_vistas.py salida.png [especie]
# HTML=otro_juego.html para fotografiar otra copia; FIX=alto del animal (y FIXR=medio marco, si es largo) usa un marco fijo para medir con encima6.py
import asyncio, os, json, base64, sys
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('HTML','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
PRE=sys.argv[1]; KIND=sys.argv[2] if len(sys.argv)>2 else 'conejo'
VIEWS=[('frente',0,0),('atras',3.14159,0),('perfil_der',-1.5708,0),('perfil_izq',1.5708,0),('arriba',0,1.5708),('abajo',0,-1.5708)]
SHOTS=[]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":844,"height":390}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'%s', qDef:1, hints:false, weather:false}));" % os.environ.get('Q','low'))
    async def route(r):
      if r.request.url.rstrip('/')=="https://test.local": await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("window.__BG=%s; window.__OJ=%s; window.__FIX=%s; window.__FIXR=%s; 1" % (json.dumps(os.environ.get('BG','#ffffff')), 'true' if os.environ.get('OREJA') else 'false', os.environ.get('FIX','0'), os.environ.get('FIXR','0'))); await pg.wait_for_timeout(1500)
    for n,az,el in VIEWS:
      u=await ev("""(()=>{ const c=critters.find(c=>c.kind===%s && (c.g.scale.x>.9)); const obj=c.g.clone(true); obj.scale.setScalar(1); obj.rotation.set(0,0,0); obj.position.set(0,0,0); obj.children[0].position.set(0,0,0); obj.children[0].rotation.set(0,0,0); obj.children[0].scale.set(1,1,1); obj.visible=true;
        const [ex,ey,ez,er]=c.def.eyes, W=new THREE.MeshStandardMaterial({color:'#ffffff',roughness:.2}), K=new THREE.MeshBasicMaterial({color:'#151515'});
        for(const sd of [1,-1]){ const w=new THREE.Mesh(sphereG,W); w.position.set(ex*sd,ey,ez); w.scale.set(er,er,er*.3); obj.children[0].add(w); const k=new THREE.Mesh(sphereG,K); k.position.set(ex*sd,ey-er*.25,ez+er*.3); k.scale.set(er*.6,er*.6,er*.08); obj.children[0].add(k); }
        const S=new THREE.Scene(); S.background=new THREE.Color('#00ff00'); S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,.95)); const d=new THREE.DirectionalLight(0xffffff,.85); d.position.set(3,6,5); S.add(d);
        obj.traverse(q=>{ if(q.isSprite) q.visible=false; q.frustumCulled=false; }); S.add(obj); obj.updateMatrixWorld(true);
        const B=new THREE.Box3().setFromObject(obj), C=B.getCenter(new THREE.Vector3()), Z=B.getSize(new THREE.Vector3()); let R=Math.max(Z.x,Z.y,Z.z)*.62; if(window.__OJ){ C.set(0,.9,.18); R=.36; }
        let R2=Math.max(Z.x,Z.y,Z.z)*.56; if(window.__FIX){ R2=window.__FIXR||window.__FIX*.62; C.set(0,window.__FIX/2,0); } const cam=new THREE.OrthographicCamera(-R2,R2,R2,-R2,.01,50), az=%f, el=%f, dist=10;
        const dir=new THREE.Vector3(Math.sin(az)*Math.cos(el), Math.sin(el), Math.cos(az)*Math.cos(el));
        cam.position.copy(C).addScaledVector(dir,dist); if(Math.abs(el)>1) cam.up.set(0,0,1); cam.lookAt(C);
        const L2=new THREE.DirectionalLight(0xffffff,.45); L2.position.copy(cam.position); S.add(L2);
        const sz=renderer.getSize(new THREE.Vector2()), pr=renderer.getPixelRatio(); renderer.setPixelRatio(1); renderer.setSize(480,480,false); renderer.render(S,cam);
        const u=renderer.domElement.toDataURL('image/png'); renderer.setSize(sz.x,sz.y,false); renderer.setPixelRatio(pr); return u; })()""" % (json.dumps(KIND),az,el))
      SHOTS.append(base64.b64decode(u.split(',')[1]))
    print('errs',errs[:3]); await b.close()
    import cv2,numpy as np
    ims=[cv2.imdecode(np.frombuffer(s,np.uint8),1) for s in SHOTS]
    cv2.imwrite(PRE,np.concatenate([np.concatenate(ims[:3],1),np.concatenate(ims[3:],1)],0))
asyncio.run(m())
