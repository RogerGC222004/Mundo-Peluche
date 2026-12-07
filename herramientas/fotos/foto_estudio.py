# Fotos de estudio de personajes y animales: clona cada modelo en una escena aparte con fondo claro
import asyncio, os, json, base64, sys
from playwright.async_api import async_playwright
os.chdir('/home/claude/trabajo')
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open('/home/claude/mundo-peluche.html').read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
LIST=json.load(open(sys.argv[1]))
OUT=sys.argv[2] if len(sys.argv)>2 else 'fotos_pj'
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":844,"height":390}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'medium', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); update(.05,t); } };
      window.__go=n=>{ const T=TELEPORTS.find(t=>(t.n||t.name)===n); teleportTo(T); for(let k=0;k<12;k++) __run(.5); return 1; };
      window.__studio=(obj,o)=>{ o=o||{}; const S=new THREE.Scene(); S.background=new THREE.Color(o.bg||'#f4ecdc');
        S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,.95)); const d=new THREE.DirectionalLight(0xffffff,.85); d.position.set(3,6,5); S.add(d);
        const c=o.raw?obj:obj.clone(true); c.position.set(0,0,0); c.rotation.set(0,o.ry||0,0); if(o.sc) c.scale.setScalar(o.sc);
        c.traverse(q=>{ if(q.isSprite) q.visible=false; if(o.showAll) q.visible=true; q.frustumCulled=false; }); c.visible=true; S.add(c); c.updateMatrixWorld(true);
        const B=new THREE.Box3().setFromObject(c), C=B.getCenter(new THREE.Vector3()), Z=B.getSize(new THREE.Vector3()); const R=Math.max(Z.x,Z.y,Z.z)*.62||1;
        const cam=new THREE.PerspectiveCamera(30,1,.01,500), az=o.az!=null?o.az:.55, el=o.el!=null?o.el:.22, dist=R/Math.tan(15*Math.PI/180)*1.05;
        cam.position.set(C.x+Math.sin(az)*Math.cos(el)*dist, C.y+Math.sin(el)*dist, C.z+Math.cos(az)*Math.cos(el)*dist); cam.lookAt(C);
        const sz=renderer.getSize(new THREE.Vector2()), pr=renderer.getPixelRatio(); renderer.setPixelRatio(1); renderer.setSize(360,360,false); renderer.render(S,cam);
        const u=renderer.domElement.toDataURL('image/jpeg',.9); renderer.setSize(sz.x,sz.y,false); renderer.setPixelRatio(pr); if(!o.raw) S.remove(c); return u; };
      window.__uw=(k,o)=>{ const sp=UWA.sp.find(s=>s.k===k); const mat=sp?sp.m.material.clone():new THREE.MeshStandardMaterial({vertexColors:true}); const c0=sp&&sp.list[0]&&sp.list[0].col; if(c0){ mat.color=new THREE.Color(c0.isColor?c0:c0); } const m=new THREE.Mesh(sp?sp.m.geometry:UWA.G[k], mat); return __studio(m,Object.assign({raw:true},o)); };
      return 1; })()""")
    for it in LIST:
      n=it['n']
      try:
        if it.get('go'): await ev(f"__go({json.dumps(it['go'])})")
        u=await ev("(()=>{ const O="+it['js']+"; return "+("__uw" if it.get('uw') else "__studio")+"(O,"+json.dumps(it.get('o',{}))+"); })()") if not it.get('uw') else await ev(f"__uw({json.dumps(it['js'])},{json.dumps(it.get('o',{}))})")
        open(f"{OUT}/{n}.jpg",'wb').write(base64.b64decode(u.split(',')[1])); print('ok',n)
      except Exception as e: print('FALLO',n,str(e)[:300])
    print('errs',errs[:3]); await b.close()
asyncio.run(m())
