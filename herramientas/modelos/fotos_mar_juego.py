# Fotos de los animales del mar en el juego de verdad (copias nuevas de lo que el juego puso): TOMAS=json python3 fotos_mar_juego.py juego.html salida.jpg
import asyncio, os, json, base64, sys
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(sys.argv[1]).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
OUT=sys.argv[2]
SHOTS=json.loads(os.environ['TOMAS'])
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":844,"height":390}); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m: print(m.type, m.text[:1500]) if m.text.startswith("INFO") or m.type in ('warning','error') and 'GPU stall' not in m.text else None)
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'%s', qDef:1, hints:false, weather:false}));" % os.environ.get('Q','low'))
    async def route(r):
      if r.request.url.rstrip('/')=="https://test.local": await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(4000)
    ims=[]
    for n,code in SHOTS:
      u=await ev("""(()=>{ %s
        window.__WT=WATER.t; setUnderwaterView(true); camera.position.copy(CAM); camera.lookAt(TGT); camera.updateMatrixWorld(true); uwPlantsUpdate(WATER.t); uwAnimalsUpdate();
        const S2=new THREE.Scene(); S2.background=new THREE.Color('#2f7fae'); S2.fog=new THREE.Fog(0x2f7fae,1,80); S2.add(new THREE.HemisphereLight(0xffffff,0x406080,1.0)); const dl=new THREE.DirectionalLight(0xffffff,.9); dl.position.set(3,8,4); S2.add(dl);
        const mv=[]; const cp=m=>{ const f=new THREE.InstancedMesh(m.geometry,m.material,m.count); const mm=new THREE.Matrix4(), cc=new THREE.Color(); for(let i=0;i<m.count;i++){ m.getMatrixAt(i,mm); f.setMatrixAt(i,mm); if(m.instanceColor){ m.getColorAt(i,cc); f.setColorAt(i,cc); } } f.frustumCulled=false; f.renderOrder=m.renderOrder; S2.add(f); mv.push([f,null]); }; UWA.sp.forEach(S=>{ [S.m,S.mf,S.lure].forEach(m=>{ if(m && m.visible && m.count) cp(m); }); }); [UWA.eyeW,UWA.eyeP,UWA.eyeD,UWA.eyeWf,UWA.eyePf].forEach(m=>{ if(m && m.visible && m.count) cp(m); });
        const C2=new THREE.PerspectiveCamera(50,1.6,.1,600); C2.position.copy(CAM); C2.lookAt(TGT); C2.updateMatrixWorld(true); 
        const sz=renderer.getSize(new THREE.Vector2()), pr=renderer.getPixelRatio(); renderer.setPixelRatio(1); renderer.setSize(640,400,false); renderer.setRenderTarget(null); renderer.render(S2,C2);
        const u=renderer.domElement.toDataURL('image/jpeg',.85);  if(window.__OV){ __OV[0].material=__OV[1]; window.__OV=null; } renderer.setSize(sz.x,sz.y,false); renderer.setPixelRatio(pr);
        console.log('INFO '+mv.map(([m])=>m.count).join(',')+' cam '+CAM.toArray().map(v=>v.toFixed(1))+' tgt '+TGT.toArray().map(v=>v.toFixed(1))+' W '+(()=>{ const W=UWA.sp.find(S=>S.k==='whale'); const mm=new THREE.Matrix4(); W.m.getMatrixAt(0,mm); return new THREE.Vector3().setFromMatrixPosition(mm).toArray().map(v=>v.toFixed(1))+' n'+W.m.count+' vis'+W.m.visible+' lay'+W.m.layers.mask+' dr'+JSON.stringify(W.m.geometry.drawRange)+' mv'+W.m.material.visible+' idx'+(W.m.geometry.index&&W.m.geometry.index.count)+' same'+(W.m.geometry===UWA.G.whale)+' ob'+(!!W.m.onBeforeRender && W.m.onBeforeRender.toString().slice(0,80))+' fc'+W.m.frustumCulled+' mw'+W.m.matrixWorld.elements.map(v=>v.toFixed(1)).join(','); })()+' eye '+(()=>{ const mm=new THREE.Matrix4(); UWA.eyeW.getMatrixAt(0,mm); return new THREE.Vector3().setFromMatrixPosition(mm).toArray().map(v=>v.toFixed(1)); })()); return u; })()""" % code)
      ims.append((n,base64.b64decode(u.split(',')[1])))
    print('errs',errs[:3]); await b.close()
    import cv2,numpy as np
    I=[cv2.imdecode(np.frombuffer(s,np.uint8),1) for _,s in ims]
    for im,(n,_) in zip(I,ims): cv2.putText(im,n,(10,28),cv2.FONT_HERSHEY_SIMPLEX,.8,(255,255,255),2,cv2.LINE_AA)
    while len(I)%2: I.append(np.full_like(I[0],255))
    cv2.imwrite(OUT,np.concatenate([np.concatenate(I[i:i+2],1) for i in range(0,len(I),2)],0))
asyncio.run(m())
