# v306 (rendimiento en el Doogee): Alta 1.5 y Máxima 2.25 de nitidez, resolución automática sin pantalla negra, al meterte al mar no se prepara casi nada nuevo
# (formas de dibujar e imágenes listas desde antes), y los árboles gigantes y los pinos con corteza y hojas de IA. En calidad Alta con «Peluche mejorado».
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
    await ev("""(()=>{ window.__W=null; for(let r=20;r<400&&!__W;r+=10) for(let a=0;a<6.28;a+=.3){ const x=1540+Math.cos(a)*r, z=-1956+Math.sin(a)*r; if(groundAt(x,z,99)<SEA_Y-4){ __W=[x,z]; break; } } return 1; })()""")
    # 1. nitidez por calidad
    a=json.loads(await ev("JSON.stringify([QPR.min,QPR.low,QPR.mid,QPR.high,QPR.max, settings.quality, settings.vstyle])"))
    ok(a[:5]==[.5,.75,1.25,1.5,2.25] and a[5]=='high' and a[6]=='mejor', 'nitidez: Mínima, Baja y Media igual; Alta 1.5 (antes 2) y Máxima 2.25 (antes 3)', a)
    # 2. resolución automática: el cambio se guarda y se aplica justo antes de dibujar (antes se cambiaba después de dibujar: pantalla negra un instante)
    a=json.loads(await ev("""JSON.stringify((()=>{ settings.autoRes=true; resScale=1; nitListo(); NIT.no=false; NIT.fase=0; NIT.t=0; resLast=0; resWin=[]; for(let i=0;i<45;i++) autoResolution(.045); const w0=renderer.domElement.width, pend=resPend, sc=+resScale.toFixed(2);
      let atDraw=null; const R=renderer.render; renderer.render=function(...x){ if(atDraw===null) atDraw=renderer.domElement.width; return R.apply(this,x); }; try{ frame(); }finally{ renderer.render=R; }
      const o={w0, pend, sc, atDraw, after:resPend}; settings.autoRes=false; resScale=1; applySettings(); resize(); return o; })())"""))
    ok(a['pend'] and a['sc']==.75 and a['atDraw'] is not None and a['atDraw']<a['w0'] and not a['after'], 'resolución automática: prueba con menos nitidez (75 %%, v317) y el tamaño cambia antes de dibujar el cuadro, no después %s'%a)
    # 3. esperar a que lleguen las imágenes de IA y sus relieves (se preparan y se suben poco a poco)
    await pg.wait_for_timeout(45000)
    a=json.loads(await ev("""JSON.stringify({on:TEX_IA_ON, nm:TEX_IA_NM_ON, prec:TEX_IA_PREC.size, up:TEX_UPQ.size, nmSet:TEX_IA_NM_SET.size})"""))
    ok(a['on'] and a['nm'] and a['nmSet']>20 and a['prec']<20, 'llegaron las imágenes y los relieves; lo que cambió ya se fue preparando %s'%a)
    # 4. meterse al mar: casi nada nuevo que preparar ni subir de golpe
    a=json.loads(await ev("""JSON.stringify((()=>{ for(let i=0;i<3;i++){ clock.elapsedTime+=.05; update(.05,clock.elapsedTime); renderer.render(scene,camera); }
      const P0=renderer.info.programs.length, T0=renderer.info.memory.textures; player.pos.set(__W[0],SEA_Y-.4,__W[1]); for(let i=0;i<3;i++){ clock.elapsedTime+=.05; update(.05,clock.elapsedTime); renderer.render(scene,camera); }
      player.pos.set(__W[0],SEA_Y-5,__W[1]); for(let i=0;i<3;i++){ clock.elapsedTime+=.05; update(.05,clock.elapsedTime); renderer.render(scene,camera); }
      return {prog:renderer.info.programs.length-P0, tex:renderer.info.memory.textures-T0}; })())"""))
    ok(a['prog']<=1 and a['tex']<=10, 'al meterte al mar casi no hay formas de dibujar nuevas ni imágenes por subir (antes ~2-3 y ~20 de golpe) %s'%a)
    # 5. árboles gigantes y pinos con corteza y hojas de IA (la textura se repite según el tamaño de la pieza)
    a=json.loads(await ev("""JSON.stringify((()=>{ let nb=0, nl=0, um=0, pb=0, pl=0, puv=true; const key=m=>m&&m.map&&m.map.userData.texIA?TEX_IA_REG[m.map.userData.texIA-1].key:'';
      scene.traverse(o=>{ if(!o.isMesh) return; if(o.material===FOR_BARK_M){ nb++; const u=o.geometry.attributes.uv.array; for(let i=0;i<u.length;i+=7) um=Math.max(um,u[i]); } if(o.material===FOR_LEAF_M) nl++;
        if(o.isInstancedMesh && o.material && o.material.vertexColors && (o.geometry.attributes.position.count<400)){ const k=key(o.material); if(k==='bark') pb++; if(k==='leaf'){ pl++; if(!o.geometry.attributes.uv) puv=false; } } });
      return {nb, nl, um:+um.toFixed(1), kb:key(FOR_BARK_M), kl:key(FOR_LEAF_M), pb, pl, puv}; })())"""))
    ok(a['nb']>5 and a['um']>=2 and a['kb']=='bark' and a['kl']=='leaf', 'bosque: la corteza de IA se repite según el tamaño (no estirada); los gigantes y los troncos van en ARV (v316) %s'%a)
    a=json.loads(await ev("""JSON.stringify((()=>{ const key=m=>m&&m.map&&m.map.userData.texIA?TEX_IA_REG[m.map.userData.texIA-1].key:'', sh={uniforms:{},vertexShader:'',fragmentShader:''}; ARV.mat.onBeforeCompile(sh); const M=v=>v&&v.userData.texIA?TEX_IA_REG[v.userData.texIA-1].key:''; let n=0, uv=true; for(const r of ICULL.L) if(r.arv){ n++; const g=r.m.geometry; if(!g.attributes.uv||!g.attributes.aX) uv=false; } return {n, uv, hoja:M(sh.uniforms.uTA.value), corteza:M(sh.uniforms.uTB.value)}; })())"""))
    ok(a['n']>20 and a['uv'] and a['hoja']=='leaf' and a['corteza']=='bark', 'árboles, pinos y arbustos (v316): corteza y hojas de IA %s'%a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
