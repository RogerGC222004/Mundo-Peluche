# v306 (ronda de letreros y texturas nuevas de Roger): letreros de madera de IA (cima, muelle, playa, lago, isla flotante, terrenos), tela de fieltro encima de
# tableros, flechas del valle, letreros de la estación, Gavin y pizarrones «¿Cómo se juega?»; placas de estadios con balón de IA; baldosas de Plataformas flotantes;
# delfines de la orilla; plumas en pingüinos (v313: las gaviotas nuevas son de fieltro, como los animalitos); naranja y fresa de la Canasta de frutas; bloques de foami, «Sigue los colores» y la mina. En Alta con «Peluche mejorado».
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

    await ev("""(()=>{ for(const T of TELEPORTS){ try{ teleportTo(T); __run(.3); }catch(e){} } for(const A of AR_SPOTS){ try{ player.pos.set(A.plate[0],groundAt(A.plate[0],A.plate[1],99),A.plate[1]); __run(.15); }catch(e){} }
      try{ stnGo(); }catch(e){} try{ if(!WI.done){ WI.job=WI.job||wiBuildGen(); while(!WI.job.next().done){} WI.done=true; } }catch(e){} teleportTo(TELEPORTS[0]); __run(.3);
      scene.traverse(o=>{ const m=o.material; if(m && m.map && m.map.__paint && !m.map.__done) m.map.__paint(); }); return 1; })()""")
    await pg.wait_for_timeout(9000)
    K="const key=m=>{ const t=m&&m.map; const r=t&&t.userData&&t.userData.texIA&&TEX_IA_REG[t.userData.texIA-1]; return r?r.key:''; }, ia=t=>{ const r=t&&t.userData.texIA&&TEX_IA_REG[t.userData.texIA-1]; return !!(r && r.ai && r.cur===r.ai && t.image===r.ai); };"
    # 1. letreros de madera (cima, muelle, playa, lago, isla flotante, terrenos) y placas de los estadios con su imagen de IA
    a=json.loads(await ev("JSON.stringify((()=>{ const n=k=>TEX_IA_REG.filter(x=>x.key===k), all=k=>n(k).every(x=>!!x.ai && x.cur===x.ai); return {mad:n('is_letrero_madera').length, madOk:all('is_letrero_madera'), fut:n('is_futbol').length, futOk:all('is_futbol'), bei:n('is_beisbol').length, beiOk:all('is_beisbol'), lot:LOTS.filter(L=>L.tex&&L.tex.userData.texIA).length, lots:LOTS.length, fis:!!(FIS.tex&&FIS.tex.userData.texIA)}; })())"))
    ok(a['mad']>=20 and a['madOk'] and a['lot']==a['lots'] and a['fis'], 'letreros de madera de IA: cima, muelle, playa, lago, isla flotante y todos los terrenos %s'%a)
    ok(a['fut']>=2 and a['bei']>=2 and a['futOk'] and a['beiOk'], 'placas de los estadios con el balón y la pelota de IA en medio %s'%a)
    # 2. tableros y carteles de papel/tela con la tela de fieltro encima (récords, misiones, flechas del valle, estación, Gavin) y los pizarrones «¿Cómo se juega?»
    a=json.loads(await ev("JSON.stringify((()=>{ "+K+" const vb=VDEC.board&&VDEC.board.tex; let how=0, howD=0; const px=c=>{ const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data; let s=0; for(let i=0;i<d.length;i+=97) s+=d[i]; return s; };"
      "  scene.traverse(o=>{ const m=o.material; if(m && m.map && m.map.__rp && m.map.__done){ how++; if(how===1){ const t=m.map, on=px(t.image); texIASet(false); const off=px(t.image); texIASet(true); howD=Math.abs(on-off); } } });"
      "  try{ valleBoardDraw(); }catch(e){} return {vb:ia(vb), qb:ia(QB.tex), felt:!!FELT_OV, how, howD, nf:TEX_IA_REG.filter(r=>r.key==='felt' && r.classic && r.classic.width!==r.classic.height && r.ai && r.cur===r.ai).length}; })())"))
    ok(a['vb'] and a['qb'] and a['felt'] and a['nf']>=40, 'tablero de récords y de misiones con tela de fieltro de IA (siguen así al redibujarse) y carteles de tela de fieltro %s'%a)
    ok(a['how']>=10 and a['howD']>0, 'pizarrones «¿Cómo se juega?» con tela de fieltro encima, y sin ella con el estilo de siempre %s'%a)
    # 3. Plataformas flotantes, delfines y ballenas de la orilla, gaviotas, pingüinos, naranja y fresa de la Canasta de frutas
    a=json.loads(await ev("JSON.stringify((()=>{ "+K+" const pg=WI2.peng[0]&&WI2.peng[0].G.children[0], F=FR.meshes; const on={plat:key(PLAT.meshes[0].material), dol:key(SEAL.I.dol.material), uv:!!SEAL.I.dol.geometry.attributes.uv, gull:key(GULLS.I.b.material), guv:!!GULLS.I.b.geometry.attributes.uv, peng:pg?key(pg.material):'-', nar:key(F[1].material[0]), fre:key(F[4].material[0]), hoja:key(F[4].material[1]), gr:F[1].geometry.groups.length};"
      "  texIASet(false); const off={plat:!!PLAT.meshes[0].material.map, dol:!!SEAL.I.dol.material.map, gull:!!GULLS.I.b.material.map, peng:pg?pg.material===DES_FVC:false, nar:!!F[1].material[0].map}; texIASet(true); return {on, off, back:pg?key(pg.material):'-'}; })())"))
    o,f=a['on'],a['off']
    ok(o['plat']=='felt' and f['plat'], 'Plataformas flotantes: baldosas con tela de fieltro de IA (y sin el estilo, con su cojincito dibujado: v319) %s'%a)
    ok(o['dol']=='mar_piel' and o['uv'] and not f['dol'], 'delfines, ballenas y tortugas de la orilla con piel lisa de IA %s'%a)
    ok(o['gull']=='felt' and o['peng']=='is_plumas' and f['peng'] and a['back']=='is_plumas', 'gaviotas de fieltro (las nuevas de v313 son de la misma tela que los animalitos) y pingüinos con plumas de IA; sin el estilo, los pingüinos vuelven a su fieltro %s'%a)
    ok(o['nar']=='is_naranja' and o['fre']=='is_fresa' and o['hoja']=='' and o['gr']==2 and not f['nar'], 'Canasta de frutas: naranja y fresa con su cáscara de IA solo en la fruta (hojitas y rabito como antes) %s'%a)
    # 4. última ronda: bloques de foami (valle, ¡Al número!, aeropuerto), baldosas y tablas de «Sigue los colores», madera de la mina y letreros oscuros de la mina
    a=json.loads(await ev("JSON.stringify((()=>{ "+K+" const vb=Object.values(_vbm), on={vbm:vb.length>0 && vb.every(m=>key(m)==='felt'), col:COL.ims.every(im=>key(im.material)==='felt'), tabla:key(COL.plank.material), mina:key(cvWoodM), osc:TEX_IA_REG.filter(r=>r.key==='is_letrero_madera' && r.classic && r.classic.width===512 && r.classic.height===200 && r.ai && r.cur===r.ai).length};"
      "  texIASet(false); const off=vb.some(m=>m.map) || !!cvWoodM.map || !!COL.plank.material.map; texIASet(true); return {on, off}; })())"))
    o=a['on']
    ok(o['vbm'] and o['col'] and o['tabla']=='plank' and o['mina']=='plank' and o['osc']>=3 and not a['off'], 'bloques de foami y baldosas con fieltro, tablas y vigas de la mina con madera de IA, letreros oscuros de la mina de madera; sin el estilo, como antes %s'%a)
    # 5. baldes de pesca con el metal galvanizado de IA (3 vueltas alrededor)
    a=json.loads(await ev("JSON.stringify((()=>{ "+K+" const ms=[]; PIER.buckets[0].o.traverse(o=>{ if(o.isMesh && o.material.metalness>.3) ms.push(o.material); }); const on=ms.map(key), rep=ms[0]&&ms[0].map?ms[0].map.repeat.x:0; texIASet(false); const off=ms.some(m=>m.map); texIASet(true); return {on, rep, off}; })())"))
    ok(a['on'] and all(k=='is_metal_balde' for k in a['on']) and a['rep']==3 and not a['off'], 'baldes de pesca con metal galvanizado de IA (y como antes sin el estilo) %s'%a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())

