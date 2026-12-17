# Cuco en el juego en varias poses (cuello, comer, caminar, nadar) con cámara de 3/4: python3 poses_cuco.py salida.png
import asyncio, os, json, base64, sys
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('HTML','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
OUT=sys.argv[1]
import json as _j
POSES=_j.loads(os.environ['VISTAS']) if os.environ.get('VISTAS') else None
_P0=[('reposo',"",(-.75,.32,30,0)),
 ('mira',"P.neckP.rotation.y=.63; P.headP.rotation.y=.42; P.headP.rotation.x=-.4;",(-.5,.25,30,0)),
 ('come',"P.neckP.rotation.x=.42; P.headP.rotation.x=.25; P.headP.position.z=P.headZ0+.7;",(-1.1,.2,28,0)),
 ('camina',"P.legs.forEach((L,k)=>{ const sw=Math.sin(L.ph+1.2); L.p.rotation.x=sw*.38; L.p.position.y=L.y0+Math.max(0,Math.cos(L.ph+1.2))*.25; }); P.tail.rotation.y=.15;",(-1.57,.12,30,0)),
 ('nada',"P.legs.forEach(L=>{ const ph=L.ph+.8; L.p.rotation.x=-(.9+Math.sin(ph)*.6)*L.sz*.55; L.p.rotation.z=L.sx*.75; }); P.neckP.rotation.x=-.12;",(-.6,.35,30,0)),
 ('cara',"P.headP.rotation.x=-.1;",(-.35,.12,12,1))]
if POSES is None: POSES=_P0
SH=[]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":844,"height":390}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'%s', qDef:1, hints:false, weather:false}));" % os.environ.get('Q','low'))
    async def route(r):
      if r.request.url.rstrip('/')=="https://test.local": await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      elif "texturas-ia-" in r.request.url and r.request.url.endswith(".json"):
        n=r.request.url.split('/')[-1]; R='/home/claude/mundo-peluche'; f=os.path.join(R,'fuente',n) if os.path.exists(os.path.join(R,'fuente',n)) else os.path.join(R,n)
        await r.fulfill(path=f, content_type="application/json")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    if os.environ.get('IA'): await ev("texIASet(true); 1"); await pg.wait_for_timeout(6000)
    for n,code,(az,el,dist,close) in POSES:
      u=await ev("""(()=>{ const T=makeTurtle(), obj=T.g, P=T.parts; %s
        const S=new THREE.Scene(); S.background=new THREE.Color('#bfe3f5'); S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,.95)); const d=new THREE.DirectionalLight(0xffffff,.85); d.position.set(3,6,5); S.add(d);
        const gr=new THREE.Mesh(new THREE.CircleGeometry(30,32),new THREE.MeshStandardMaterial({color:0x9fd07a})); gr.rotation.x=-Math.PI/2; S.add(gr);
        S.add(obj); obj.updateMatrixWorld(true); obj.traverse(q=>q.frustumCulled=false);
        const C=new THREE.Vector3(...%s), az=%f, el=%f, dist=%f; const cam=new THREE.PerspectiveCamera(38,1,.1,400);
        cam.position.set(C.x+Math.sin(az)*Math.cos(el)*dist, C.y+Math.sin(el)*dist, C.z+Math.cos(az)*Math.cos(el)*dist); cam.lookAt(C);
        const sz=renderer.getSize(new THREE.Vector2()), pr=renderer.getPixelRatio(); renderer.setPixelRatio(1); renderer.setSize(480,480,false); renderer.render(S,cam);
        const u=renderer.domElement.toDataURL('image/png'); renderer.setSize(sz.x,sz.y,false); renderer.setPixelRatio(pr); return u; })()""" % (code, json.dumps(close if isinstance(close,list) else ([0,4.8,10.5] if close else [0,3.2,1.5])), az,el,dist))
      SH.append(base64.b64decode(u.split(',')[1]))
    print('errs',errs[:3]); await b.close()
    import cv2,numpy as np
    ims=[cv2.imdecode(np.frombuffer(s,np.uint8),1) for s in SH]
    for im,(n,_,_) in zip(ims,POSES): cv2.putText(im,n,(10,28),cv2.FONT_HERSHEY_SIMPLEX,.8,(40,40,40),2,cv2.LINE_AA)
    while len(ims)%3: ims.append(np.full_like(ims[0],255))
    cv2.imwrite(OUT,np.concatenate([np.concatenate(ims[i:i+3],1) for i in range(0,len(ims),3)],0))
asyncio.run(m())
