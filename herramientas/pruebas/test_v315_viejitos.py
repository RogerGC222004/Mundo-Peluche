# v315: teléfonos viejitos. El juego tiene que abrir y dibujar todo también con un navegador de 2020 y sin WebGL 2.
#  A) el código usa solo lo que entienden los navegadores de 2020 (ES2020): una sola palabra más nueva (como ??=) y el juego no abre
#  B) sin WebGL 2 las figuras con huesos (mascotas, animalitos, peces, criaturas) se dibujan, y se ven igual que en un teléfono normal
#  C) ninguna figura tiene más huesos de los que caben en la tabla (64)
#  D) sin la función replaceChildren (2020) las ventanas de final de minijuego siguen funcionando
import asyncio, os, json, io, base64, subprocess, tempfile
from playwright.async_api import async_playwright
JUEGO=os.environ.get('JUEGO','/home/claude/mundo-peluche.html'); REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(JUEGO).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
SINT=r"""const fs=require('fs'), acorn=require('internal/deps/acorn/acorn/dist/acorn'); const h=fs.readFileSync(process.argv[2],'utf8'); let n=0, mal=[]; const re=/<script(?![^>]*src=)([^>]*)>([\s\S]*?)<\/script>/g; let m;
while((m=re.exec(h))){ n++; if(/json|template/.test(m[1])) continue; try{ acorn.parse(m[2],{ecmaVersion:2020, sourceType:/module/.test(m[1])?'module':'script', allowHashBang:true}); }catch(e){ mal.push('línea '+(h.slice(0,m.index).split('\n').length+e.loc.line-1)+': '+e.message); } } console.log(JSON.stringify([n,mal]));"""
FOTO=r"""(()=>{ const sc=new THREE.Scene(); sc.background=new THREE.Color('#7fa7c4'); const L=new THREE.DirectionalLight('#fff',1.1); L.position.set(3,6,5); sc.add(L,new THREE.HemisphereLight('#fff','#889',.8)); const cam=new THREE.PerspectiveCamera(30,640/300,.1,200); let n=0;
  for(const p of PETS){ const P=buildPet(p); P.root.position.set((n%8)*1.7-6,-Math.floor(n/8)*1.9+2.6,0); P.root.rotation.y=.5; sc.add(P.root); let h=0; P.root.traverse(o=>{ if(o.isSkinnedMesh) for(const b of o.skeleton.bones){ b.rotation.x+=.18*Math.sin(h++); b.rotation.z+=.15*Math.cos(h); } }); n++; }
  cam.position.set(0,.8,15.5); cam.lookAt(0,.8,0); sc.updateMatrixWorld(true); renderer.setRenderTarget(null); renderer.render(sc,cam); return JSON.stringify([renderer.capabilities.isWebGL2, renderer.domElement.toDataURL('image/png'), n]); })()"""
async def abre(p,gl1):
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":640,"height":300}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; W=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:W.append(m.text[:300]) if ('Shader Error' in m.text or 'INVALID_' in m.text) else None)
  if gl1: await pg.add_init_script("const gc0=HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext=function(t,...a){ return t==='webgl2'?null:gc0.call(this,t,...a); }; delete Element.prototype.replaceChildren;")
  await pg.add_init_script("localStorage.clear(); let sd=7; Math.random=()=>{ sd=(sd*16807)%2147483647; return sd/2147483647; }; localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
  async def route(r):
    if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
    elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800); ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
  await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1"); return b,ev,errs,W
async def m():
  with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False) as f: f.write(SINT)
  r=subprocess.run(['node','--expose-internals',f.name,JUEGO],capture_output=True,text=True); os.unlink(f.name); n,mal=json.loads(r.stdout or '[0,["no corrió"]]'); ok(n>=4 and not mal,'A1 todo el código lo entiende un navegador de 2020 (ES2020)',mal or f'{n} bloques')
  async with async_playwright() as p:
    b,ev,errs,W=await abre(p,False); F2=json.loads(await ev(FOTO)); await b.close()
    b,ev,errs,W=await abre(p,True); F1=json.loads(await ev(FOTO)); ok(F2[0] and not F1[0],'B1 una página con WebGL 2 y otra sin él')
    from PIL import Image, ImageChops, ImageStat
    A,B=[Image.open(io.BytesIO(base64.b64decode(f[1].split(',')[1]))).convert('RGB') for f in (F1,F2)]; fondo=B.getpixel((2,2)); d=ImageStat.Stat(ImageChops.difference(A,B)).mean; q=Image.new('RGB',A.size,fondo); hay=ImageStat.Stat(ImageChops.difference(A,q)).mean; ok(max(d)<.4 and max(hay)>1.5,'B2 las mascotas (%d) se ven iguales en los dos'%F1[2],[round(max(d),3),round(max(hay),2)])
    r=json.loads(await ev(r"""(()=>{ const o={}; window.__mh=0; const K0=THREE.Skeleton.prototype.update; THREE.Skeleton.prototype.update=function(){ window.__mh=Math.max(window.__mh,this.bones.length); return K0.call(this); }; let T=100;
      const run=n=>{ for(let i=0;i<n;i++){ T+=.05; update(.05,T); petsUpdate(.05,T); } }; const tipo=ty=>{ for(let i=-6;i<7;i++) for(let j=-6;j<7;j++) for(let k=-6;k<7;k++){ const P=planetAt(i,j,k); if(P && P.type===ty && P.R<30000) return P; } return null; };
      for(const f of FISH) if(f.id%6===0){ const m=fishMesh(f.id,.9); m.position.copy(camera.position).add(new THREE.Vector3(0,0,-5)); scene.add(m); } run(3); renderer.render(scene,camera); scene.traverse(q=>{ if(q.isSkinnedMesh) window.__mh=Math.max(window.__mh,q.skeleton.bones.length); });
      let sp=0; for(const ty of ['oceano','pastel','pantano','queso','NEON','MOON']){ const P=ty==='NEON'?NEON:ty==='MOON'?MOON:tipo(ty); if(SP.on) exitSpace(true); ATM.k=0; ATM.ph=''; enterSpace('walk',{P,d:new THREE.Vector3(.3,.5,.8).normalize()}); for(let i=0;i<5;i++){ qtSync(camera.position,9000); run(4); } renderer.render(spaceScene,camera); spaceScene.traverse(q=>{ if(q.isSkinnedMesh) window.__mh=Math.max(window.__mh,q.skeleton.bones.length); });
        if(ty!=='NEON' && ty!=='MOON') for(const s of speciesOf(P)){ const F=crArma(s); sp++; if(F && F.skeleton) window.__mh=Math.max(window.__mh,F.skeleton.bones.length); if(F && F.ske) window.__mh=Math.max(window.__mh,F.ske.length||0); } }
      o.huesos=window.__mh; o.especies=sp; exitSpace(true); run(3); renderer.render(scene,camera); return JSON.stringify(o); })()"""))
    ok(not W,'B3 sin WebGL 2 no falla ningún dibujo: isla, mascotas, peces, planetas con lago y las dos lunas',list(dict.fromkeys(W))[:3]); ok(4<=r['huesos']<=64,'C1 ninguna figura pasa de 64 huesos',r)
    x=json.loads(await ev("(()=>{ const d=document.createElement('div'); d.innerHTML='<b>1</b><i>2</i>'; d.replaceChildren('hola',document.createElement('u')); return JSON.stringify([d.innerHTML, String(Element.prototype.replaceChildren).includes('native')]); })()")); ok(x==['hola<u></u>',False],'D1 las ventanas de final de minijuego se limpian aunque el navegador no tenga replaceChildren',x)
    ok(not errs,'Z sin errores',errs[:3]); await b.close()
  print(f'RESUMEN {sum(RES)} bien, {len(RES)-sum(RES)} mal')
asyncio.run(m())
