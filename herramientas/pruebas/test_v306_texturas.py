# v306 (texturas de Roger, ronda 7): calle del estacionamiento, pista arcoíris, brillo de la lava, piso y helipuerto del hangar; en el mar corales, algas,
# esponjas, conchas, escamas de los peces, piel de delfines/ballenas/mantarrayas y piel de Cuco en las tortugas; el coral cerebro a 512. En Alta con «Peluche mejorado».
import asyncio, os, json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RAIZ=os.environ.get('RAIZ_REPO','/home/claude/mundo-peluche')
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on("console",lambda m: errs.append(m.text) if m.type=='error' or (m.type=='warning' and ('Shader' in m.text or 'WebGLProgram' in m.text)) else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'high', qDef:1, hints:false, weather:false, vstyle:'mejor'}));")
    async def route(r):
      if await fuentes(r): return
      if "texturas-ia-" in r.request.url and r.request.url.endswith(".json"): await r.fulfill(path=(lambda n: os.path.join(RAIZ,'fuente',n) if os.path.exists(os.path.join(RAIZ,'fuente',n)) else os.path.join(RAIZ,n))(r.request.url.split('/')[-1]), content_type="application/json")
      elif r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; }; return 1; })()""")
    await pg.wait_for_timeout(15000)
    ai=lambda ks: ev("JSON.stringify(Object.fromEntries(%s.map(k=>[k, TEX_IA_REG.filter(x=>x.key===k).length && TEX_IA_REG.filter(x=>x.key===k).every(x=>!!x.ai && x.cur===x.ai)])))"%json.dumps(ks))
    # 1. las de la isla y las del mar ya tienen su imagen de IA puesta
    a=json.loads(await ai(['is_calle','is_pista_arcoiris','mar_coral','mar_alga','mar_concha','mar_esponja','mar_escamas','mar_piel','brain']))
    ok(all(a.values()), 'calle, pista arcoíris, corales, algas, conchas, esponjas, escamas, piel lisa y coral cerebro con su imagen de IA', a)
    # 2. el mar: los materiales llevan la imagen y las figuras sus coordenadas; el coral cerebro a 512; con el estilo de siempre se quitan
    a=json.loads(await ev("""JSON.stringify((()=>{ const key=m=>m&&m.map&&m.map.userData&&m.map.userData.texIA&&TEX_IA_REG[m.map.userData.texIA-1]?TEX_IA_REG[m.map.userData.texIA-1].key:''; const seen=new Map();
      for(const C of UWP.cells) for(const m of C.ms){ const k=key(m.material); if(k && !seen.has(k)) seen.set(k,!!m.geometry.attributes.uv); }
      const an={}; for(const S of UWA.sp){ an[S.k]=[key(S.m.material), !!S.m.geometry.attributes.uv]; } const gf=UWA.sp.find(x=>x.k==='fish').m.geometry, gl=UWA.sp.find(x=>x.k==='lantern').m.geometry; an.propia=gf!==gl && gl.attributes.position.count!==gf.attributes.position.count;
      const br=TEX_IA_REG.find(x=>x.key==='brain'), bw=br&&br.ai?br.ai.width:0;
      texIASet(false); let off=0; for(const C of UWP.cells) for(const m of C.ms) if(m.material.map && key(m.material).startsWith('mar_')) off++; for(const S of UWA.sp) if(key(S.m.material).startsWith('mar_')||key(S.m.material)==='tortu_piel') off++; texIASet(true);
      return {plantas:Object.fromEntries(seen), an, bw, off}; })())"""))
    p=a['plantas']; n=a['an']
    ok(all(p.get(k) for k in ['mar_coral','mar_alga','mar_concha','mar_esponja']), 'fondo del mar: corales, algas, conchas y esponjas llevan su imagen y sus coordenadas %s'%p)
    ok(n['angler'][0]=='mar_piel' and n['angler'][1] and n['propia'], 'pez de la lucecita (angler) con piel de IA y el pez linterna con su propia figura (ya no la del pececito con rayas) %s'%{k:n[k] for k in ['angler','lantern','propia']})
    ok(n['fish'][0]=='mar_escamas' and n['clown'][0]=='mar_escamas' and n['dolphin'][0]=='mar_piel' and n['whale'][0]=='mar_piel' and n['turtle'][0]=='tortu_piel' and all(n[k][1] for k in ['fish','dolphin','turtle']), 'animales: escamas en los peces, piel lisa en delfines y ballenas, piel de Cuco en las tortugas %s'%n)
    ok(a['bw']==512 and a['off']==0, 'coral cerebro a 512 (antes 256) y con el estilo de siempre las piezas del mar quedan como antes (sin imagen) %s %s'%(a['bw'],a['off']))
    # 3. la pista: cada vuelta mide lo que el ancho de la pista (piezas cuadradas); con el estilo de siempre, como antes
    a=json.loads(await ev("""JSON.stringify((()=>{ const r=TEX_IA_REG.find(x=>x.key==='is_pista_arcoiris'); const t=r.t, on=t.repeat.x; texIASet(false); const off=t.repeat.x; texIASet(true); return {on:+on.toFixed(2), off:+off.toFixed(2), w:RUNWAY.w, l:RUNWAY.u1-RUNWAY.u0}; })())"""))
    ok(abs(a['on']-a['l']/a['w'])<.05 and abs(a['off']-a['l']/16)<.05, 'pista arcoíris: la imagen se repite según el ancho (piezas cuadradas) y como antes con el estilo de siempre %s'%a)
    # 4. el hangar (estación) y la lava (planeta)
    await ev("(()=>{ stnGo(); try{ hgBuild(); }catch(e){} return 1; })()")
    await pg.wait_for_timeout(8000)
    a=json.loads(await ai(['sp_hangar_piso','is_cohete_base']))
    ok(all(a.values()), 'hangar: piso de placas de IA y el helipuerto con la base del cohete', a)
    await ev("""(()=>{ let L=null; for(let i=-4;i<=4&&!L;i++) for(let j=-2;j<=2&&!L;j++) for(let k=-4;k<=4&&!L;k++){ const P=planetAt(i,j,k); if(P && P.type==='lava') L=P; } surfPrep(L); enterSpace('walk',{P:L, d:new THREE.Vector3(.3,.9,.2).normalize()}); return 1; })()""")
    await pg.wait_for_timeout(8000)
    a=json.loads(await ai(['sp_lava_brillo']))
    ok(all(a.values()), 'planetas de lava: las grietas que brillan son de IA', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
