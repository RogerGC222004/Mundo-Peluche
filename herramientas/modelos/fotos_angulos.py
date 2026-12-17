# fotos del conejito (con ojitos) desde varios ángulos: python3 fotos.py salida_prefijo
import asyncio, os, json, base64, sys
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open('/home/claude/mundo-peluche.html').read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
PRE=sys.argv[1]; KIND=sys.argv[2] if len(sys.argv)>2 else 'conejo'
VIEWS=[('1_frente',0,.08),('2_tres_cuartos',.7,.14),('3_lado',-1.5708,.06),('4_atras',3.1416,.1),('5_otro_lado',1.5708,.06),('6_arriba',3.1416,1.5607),('7_tres_cuartos_atras',2.4,.25)]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":844,"height":390}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'medium', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.rstrip('/')=="https://test.local": await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); window.__BG=%s; 1" % json.dumps(os.environ.get('BG','#ffffff'))); await pg.wait_for_timeout(1500)
    for n,az,el in VIEWS:
      u=await ev("""(()=>{ const c=critters.find(c=>c.kind===%s && (c.g.scale.x>.9)); const obj=c.g.clone(true); obj.scale.setScalar(1); obj.rotation.set(0,0,0); obj.visible=true;
        const [ex,ey,ez,er]=c.def.eyes, W=new THREE.MeshStandardMaterial({color:'#ffffff',roughness:.2}), K=new THREE.MeshStandardMaterial({color:'#111111',roughness:.3});
        for(const sd of [1,-1]){ const w=new THREE.Mesh(sphereG,W); w.position.set(ex*sd,ey,ez); w.scale.set(er,er,er*.3); obj.children[0].add(w); const k=new THREE.Mesh(sphereG,K); k.position.set(ex*sd,ey-er*.25,ez+er*.3); k.scale.set(er*.6,er*.6,er*.08); obj.children[0].add(k); }
        const S=new THREE.Scene(); S.background=new THREE.Color(window.__BG||'#ffffff'); S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,.95)); const d=new THREE.DirectionalLight(0xffffff,.85); d.position.set(3,6,5); S.add(d);
        obj.traverse(q=>{ if(q.isSprite) q.visible=false; q.frustumCulled=false; }); S.add(obj); obj.updateMatrixWorld(true);
        const B=new THREE.Box3().setFromObject(obj), C=B.getCenter(new THREE.Vector3()), Z=B.getSize(new THREE.Vector3()), R=Math.max(Z.x,Z.y,Z.z)*.62;
        const cam=new THREE.PerspectiveCamera(22,1,.01,500), az=%f, el=%f, dist=R/Math.tan(11*Math.PI/180)*1.05;
        cam.position.set(C.x+Math.sin(az)*Math.cos(el)*dist, C.y+Math.sin(el)*dist, C.z+Math.cos(az)*Math.cos(el)*dist); cam.lookAt(C);
        const sz=renderer.getSize(new THREE.Vector2()), pr=renderer.getPixelRatio(); renderer.setPixelRatio(1); renderer.setSize(480,480,false); renderer.render(S,cam);
        const u=renderer.domElement.toDataURL('image/png'); renderer.setSize(sz.x,sz.y,false); renderer.setPixelRatio(pr); return u; })()""" % (json.dumps(KIND),az,el))
      open(f"{PRE}{n}.png",'wb').write(base64.b64decode(u.split(',')[1]))
    print('errs',errs[:3]); await b.close()
asyncio.run(m())
