# v318: ajustes gráficos uno por uno. Sin tocar nada, cada nivel queda como siempre; cada ajuste cambia lo suyo; escoger un nivel acomoda todo; y la pantalla de Opciones.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read(); F=os.environ.get('FOTOS')
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>*,*::before,*::after{box-sizing:border-box}html,body{margin:0}[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]
    async def abre(opts,loc='es-MX'):
      ctx=await b.new_context(viewport={"width":780,"height":360}, locale=loc, device_scale_factor=2, has_touch=True, is_mobile=True); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
      pg.on("console",lambda m:errs.append(m.text[:300]) if m.type=='error' and ('THREE' in m.text or 'Shader' in m.text or 'GL_' in m.text) else None)
      await pg.add_init_script("if(!localStorage.getItem('mundoPelucheOpciones')) localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({"quality":"low","qDef":1,"weather":False,"cons":"nunca","wxMsg":False,**opts}))
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(2000)
      ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
      await ev("window.requestAnimationFrame=f=>{ if(f!==frame) setTimeout(f,3); return 1; }; document.getElementById('loader').style.display='none'; settings.fpsCap='free'; window.__F=async n=>{ for(let i=0;i<n;i++){ capLast=0; frame(); await new Promise(r=>setTimeout(r,2)); } }; 1")
      return ctx,pg,ev
    J=lambda x: json.loads(x)
    C,pg,ev=await abre({}); await ev("startGame(); 1"); await ev("__F(5)")
    # 1. los niveles, sin tocar nada
    r=J(await ev("""(()=>{ const o={}; for(const q of ['min','low','mid','high','max']){ settings.gx={}; settings.quality=q; applySettings(); o[q]=[renderer.getPixelRatio(),FX.on,canvas.style.filter,FX.mComp.uniforms.sat.value,FX.mComp.uniforms.vig.value,FX.mComp.uniforms.con.value,FX.mComp.defines.FX_B,FX.mComp.defines.FX_R,ui('optQPer').hidden]; } settings.quality='low'; applySettings(); return JSON.stringify(o); })()"""))
    ok([r[q][0] for q in ('min','low','mid','high','max')]==[.5,.75,1.25,1.5,2] and [r[q][1] for q in r]==[False]*4+[True] and all(r[q][2]=='' and r[q][8] for q in r) and r['max'][3:8]==[1.12,.18,.1,1,1],'sin tocar nada, los 5 niveles quedan como siempre (los efectos, solo en Máxima)',r)
    # 2. la nitidez
    r=J(await ev("""(()=>{ const o=[]; for(const [q,n] of [['low',.5],['low',1.4],['low',2],['min',.5],['max',2],['high',2]]){ settings.quality=q; settings.gx=n===1?{}:{nit:n}; applySettings(); o.push(+renderer.getPixelRatio().toFixed(3)); } settings.quality='low'; settings.gx={}; const k0=nitClave(); settings.gx={nit:1.4}; const k1=nitClave(); resScale=.5; settings.autoRes=true; applySettings(); o.push(+renderer.getPixelRatio().toFixed(3),k0!==k1); resScale=1; settings.gx={}; applySettings(); return JSON.stringify(o); })()"""))
    ok(r==[.375,1.05,1.5,.3,2,2,.525,True],'Nitidez multiplica la de su nivel, nunca pasa de tu pantalla, y la automática baja desde ahí',r)
    # 3. cada efecto por su lado
    r=J(await ev("""(async()=>{ const o={}, P=async g=>{ settings.gx=g; applySettings(); await __F(3); let n=0; const q=fxPass; fxPass=(m,t)=>{ n++; return q(m,t); }; await __F(1); fxPass=q; return [FX.on,n,canvas.style.filter,!!GXF.v,FX.mComp.defines.FX_B,FX.mComp.defines.FX_R]; };
      o.nada=await P({}); o.suave=await P({bloom:'suave'}); o.fuerte=await P({bloom:'fuerte'}); o.rayos=await P({rayos:'si'}); o.color=await P({color:'viv'}); o.orilla=await P({orilla:'si'}); o.todo=await P({bloom:'suave',rayos:'si',color:'viv',orilla:'si'}); o.k=[FX.mComp.uniforms.sat.value,FX.mComp.uniforms.vig.value]; settings.gx={}; applySettings(); return JSON.stringify(o); })()"""))
    ok(r['nada'][:4]==[False,0,'',False] and r['suave'][0] and r['suave'][1]==16 and r['fuerte'][1]==16 and r['suave'][4:]==[1,0],'Resplandor solo (Suave y Fuerte)',[r['nada'],r['suave'],r['fuerte']])
    ok(r['rayos'][0] and 4<=r['rayos'][1]<=5 and r['rayos'][4:]==[0,1],'Rayos de sol solos: mucho menos trabajo que con resplandor',r['rayos'])
    ok(r['color'][:2]==[False,0] and 'saturate' in r['color'][2] and r['orilla'][:2]==[False,0] and r['orilla'][3],'Colores y Orillas, si van solos, no usan la tarjeta de video de más',[r['color'],r['orilla']])
    ok(r['todo'][0] and r['todo'][2]=='' and not r['todo'][3] and r['k']==[1.12,.18],'todos juntos: no se ponen dos veces',[r['todo'],r['k']])
    # 4. otros estilos, ultra y tiendas
    r=J(await ev("""(async()=>{ const o=[]; settings.gx={color:'viv',orilla:'si',bloom:'suave'}; for(const v of ['pixel','cari','neon','crayon','mejor','peluche']){ settings.vstyle=v; applySettings(); await __F(2); o.push([v,canvas.style.filter,!!GXF.v,ui('optBloom').querySelector('button').disabled]); } settings.gx={orilla:'si'}; applySettings(); await __F(2); const a=!!GXF.v; settings.gx={}; applySettings(); await __F(1); o.push(a,!!GXF.v); return JSON.stringify(o); })()"""))
    ok(all(x[1]=='' and not x[2] and x[3] for x in r[:4]) and not r[4][3] and not r[5][3] and r[6:]==[True,False],'en los otros estilos no se meten, y salen apagados en Opciones',r)
    r=J(await ev("""(()=>{ const o=[]; for(const v of [50,100,150]){ settings.brillo=v; gxLienzo(); o.push(canvas.style.filter); } settings.brillo=100; gxLienzo(); return JSON.stringify(o); })()""")); ok('brightness(0.5' in r[0] and r[1]=='' and 'brightness(1.5' in r[2],'Brillo: oscurece, no cuesta nada en 100 %, y aclara',r)
    # 5. escoger un nivel acomoda todo
    r=J(await ev("""(()=>{ openOptions(); document.querySelector('[data-op=imagen]').click(); const M=ui('masImagen'), P=ui('masImagenP'), a=P.hidden; M.click(); const b=P.hidden, o=[a,b,M.getAttribute('aria-expanded')]; ui('optBloom').querySelector('[data-v=fuerte]').click(); ui('optOrilla').click(); o.push(JSON.parse(localStorage.getItem('mundoPelucheOpciones')).gx, ui('optQPer').hidden, ui('optOrilla').getAttribute('aria-checked')); ui('optOrilla').click(); o.push({...settings.gx}); ui('optQuality').querySelector('[data-v=mid]').click(); o.push({...settings.gx},ui('optQPer').hidden,settings.quality,ui('optBloom').querySelector('[aria-pressed=true]').dataset.v); ui('optQuality').querySelector('[data-v=low]').click(); return JSON.stringify(o); })()"""))
    ok(r==[True,False,'true',{'bloom':'fuerte','orilla':'si'},False,'true',{'bloom':'fuerte'},{},True,'mid','no'],'cambiar uno dice «Personalizada», se guarda, y al escoger un nivel todo se acomoda',r)
    r=J(await ev("""(async()=>{ const e=ui('optNit'); e.value=1.4; e.dispatchEvent(new Event('input')); await new Promise(r=>setTimeout(r,250)); const o=[settings.gx.nit,ui('optNitOut').textContent,ui('optNitPx').textContent]; const b=ui('optBrillo'); b.value=130; b.dispatchEvent(new Event('input')); b.dispatchEvent(new Event('change')); o.push(JSON.parse(localStorage.getItem('mundoPelucheOpciones')).brillo,ui('optBrilloOut').textContent); settings.brillo=100; settings.gx={}; set('quality','low'); return JSON.stringify(o); })()""")); ok(r[0]==1.4 and r[1]=='×1.4' and '819 × 378' in r[2] and r[3:]==[130,'130%'],'las barras de Nitidez y Brillo guardan y dicen cuántos puntos dibuja',r)
    CABE="""(()=>{ const mal=[], C=ui('opCuerpo'); for(const [k,M] of [['imagen','masImagen'],['rendimiento','masRendimiento']]){ document.querySelector('[data-op='+k+']').click(); if(ui(M+'P').hidden) ui(M).click(); if(C.scrollWidth>C.clientWidth+1) mal.push(k+' se sale'); document.querySelectorAll('#opP-'+k+' .opt').forEach(o=>{ if(o.hidden||!o.offsetParent) return; o.scrollIntoView({block:'center'}); const R=o.getBoundingClientRect(), id=o.querySelector('[id]').id; if(!(o.querySelector('small')||{}).textContent) mal.push(id+' sin explicación'); if(o.querySelector('label').getBoundingClientRect().width<110) mal.push(id+' apretado'); o.querySelectorAll('button,input').forEach(e=>{ const r=e.getBoundingClientRect(); if(r.right>R.right+1||r.left<R.left-1) mal.push(id+' fuera'); if(e.tagName==='BUTTON'&&!e.classList.contains('switch')&&e.scrollWidth>e.clientWidth+1) mal.push(id+' cortado '+e.textContent); if(r.height<29) mal.push(id+' chico'); }); }); } return JSON.stringify(mal); })()"""
    r=J(await ev(CABE)); ok(not r,'todo cabe y tiene su explicación',r[:6])
    if F:
      for k,M,i in (('imagen','masImagen',0),('rendimiento','masRendimiento',1)):
        await ev(f"document.querySelector('[data-op={k}]').click(); if(ui('{M}P').hidden) ui('{M}').click(); ui('{M}').scrollIntoView({{block:'start'}}); 1"); await pg.wait_for_timeout(700); await pg.screenshot(path=f"{F}_{i}.png"); await ev("ui('opCuerpo').scrollTop=0; 1"); await pg.screenshot(path=f"{F}_{i}b.png")
    await C.close()
    # 6. se guarda, inglés y ultra ligero
    C,pg,ev=await abre({"gx":{"nit":1.4,"bloom":"raro","color":"viv"}},'en-US'); r=J(await ev("JSON.stringify([gv('nit'),gv('bloom'),gv('color'),canvas.style.filter])")); ok(r[0]==1.4 and r[1]=='no' and r[2]=='viv' and 'saturate' in r[3],'al volver a abrir se acuerda, y lo que no entiende lo ignora',r)
    await ev("openOptions(); 1"); await pg.wait_for_timeout(1500)
    r=J(await ev("JSON.stringify([...document.querySelectorAll('#opP-imagen .opt,#opP-rendimiento .opt,#options .op-mas,#options .op-nota')].map(e=>e.textContent.replace(/\\s+/g,' ').trim()).filter(t=>/[áéíóúñ¿¡]|\\b(el|la|los|las|de|que|para|con|Si|Solo|Tu|Un)\\b/.test(t)))")); ok(not r,'en inglés no queda nada en español',r[:6]); r=J(await ev(CABE)); ok(not r,'en inglés también cabe',r[:6]); await C.close()
    C,pg,ev=await abre({"ultra":True,"quality":"min","gx":{"bloom":"fuerte","nit":1.5,"orilla":"si"}}); r=J(await ev("(openOptions(),JSON.stringify([gv('nit'),gv('bloom'),gv('orilla'),FX.on,!!GXF.q,ui('optOrilla').disabled,ui('masImagenO').textContent,ui('optQPer').hidden]))")); ok(r==[1.5,'no','no',False,False,True,'En el modo ultra ligero no se usan.',True],'en ultra ligero solo cuenta la nitidez',r); await C.close()
    ok(not errs,'sin errores en la página',errs[:3]); print(sum(RES),'/',len(RES)); await b.close()
asyncio.run(m())
