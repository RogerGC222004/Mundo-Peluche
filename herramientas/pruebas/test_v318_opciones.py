# v318: las Opciones en 6 pestañas: no falta ninguna, todo cabe en varios tamaños (español e inglés), «Listo» a la vista, restablecer pregunta, y la pantalla completa solo en la web.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read(); F=os.environ.get('FOTOS')
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>*,*::before,*::after{box-sizing:border-box}html,body{margin:0}[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
TODAS="optLang optCons optConsRe optWeather optWxMsg optMyName optFull optAutoFull resetOptions optVStyle optPxSize optPxFilter optCrTrazo optBrillo optColor optBloom optRayos optOrilla optNit optLejos optPasto optAnim optAgua optMat optTex optBorde optReab optMov optBusca optAntes optFov optShadows optBob optQuality optUltra optDraw optAutoRes optFpsCap optSimple optFps optMute optMaster optMusic optSfx optLayout optSens optStartCam optRun optInvert optOnline papPriv papNames papTime papRest papLimit papAds papPrivacy optFeedback optRate optCoords".split()
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]
    async def abre(w,h,loc='es-MX',app=False,opts={}):
      ctx=await b.new_context(viewport={"width":w,"height":h}, locale=loc, has_touch=w<1000, is_mobile=w<1000); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
      await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s)); %s"%(json.dumps({"quality":"min","qDef":1,"shadows":False,**opts}),"window.__MP_APP={v:'1'};" if app else ""))
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(2000)
      ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev("window.requestAnimationFrame=f=>1; document.getElementById('loader').style.display='none'; 1"); return ctx,pg,ev
    # qué cabe: por pestaña, lo que se sale a los lados, textos cortados, controles chicos o encimados
    CABE="""(()=>{ openOptions(); settings.vstyle='pixel'; syncOptionsUI(); ui('optCrRow').hidden=false; ['Imagen','Rendimiento'].forEach(k=>{ if(ui('mas'+k+'P').hidden) ui('mas'+k).click(); }); const mal=[], C=ui('opCuerpo'), card=document.querySelector('#options .opts').getBoundingClientRect(), L=ui('closeOptions').getBoundingClientRect(); if(card.left<0||card.top<0||card.right>innerWidth+.5||card.bottom>innerHeight+.5) mal.push('la tarjeta'); let alto=[];
      const tapa=e=>{ const r=e.getBoundingClientRect(), q=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2); return q&&(q===e||e.contains(q)||q.contains(e)); };
      document.querySelectorAll('#options .op-t').forEach(t=>{ t.click(); const k=t.dataset.op, sp=t.querySelector('span'); if(sp.scrollWidth>t.clientWidth||sp.getBoundingClientRect().height>34) mal.push(k+' pestaña'); if(t.getBoundingClientRect().height<34||!tapa(t)) mal.push(k+' pestaña chica'); if(!tapa(ui('closeOptions'))) mal.push(k+' Listo tapado'); if(C.scrollWidth>C.clientWidth+1) mal.push(k+' se sale'); alto.push([k,C.scrollHeight,C.clientHeight]);
        document.querySelectorAll('#opP-'+k+' .opt').forEach(o=>{ if(o.hidden) return; o.scrollIntoView({block:'center'}); const R=o.getBoundingClientRect(), l=o.querySelector('label'), id=(o.querySelector('[id]')||{}).id; if(l.getBoundingClientRect().width<112) mal.push(id+' texto apretado '+(l.getBoundingClientRect().width|0));
          o.querySelectorAll('button,input').forEach(e=>{ const r=e.getBoundingClientRect(); if(r.right>R.right+1||r.left<R.left-1) mal.push(id+' control fuera'); if(e.scrollWidth>e.clientWidth+1&&e.tagName==='BUTTON'&&!e.classList.contains('switch')) mal.push(id+' cortado '+e.textContent); if(r.height<29) mal.push(id+' chico '+(r.height|0)); if(!e.disabled&&!tapa(e)) mal.push(id+' tapado'); }); const a=l.getBoundingClientRect(), c=[...o.children].find(q=>q!==l&&!q.hidden).getBoundingClientRect(); if(!(c.left>=a.right-1||c.top>=a.bottom-1)) mal.push(id+' encimado'); }); });
      return JSON.stringify([mal,alto]); })()"""
    C,pg,ev=await abre(780,360)
    r=json.loads(await ev("(()=>{ openOptions(); const T=[...document.querySelectorAll('#options .op-t')]; return JSON.stringify([T.map(t=>t.textContent),ui('optTitle').textContent,[...document.querySelectorAll('.op-p')].map(p=>p.hidden)]); })()"))
    ok(r==[['General','Imagen','Rendimiento','Sonido','Controles','Papás y ayuda'],'General',[False]+[True]*5],'abre en General, con 6 pestañas',r)
    r=await ev("%s.filter(id=>document.querySelectorAll('#opCuerpo #'+id).length!==1)"%json.dumps(TODAS)); n=await ev("document.querySelectorAll('#opCuerpo .opt').length"); ok(not r and n==len(TODAS)==60,f'están las {n} opciones, cada una en un solo lugar',r)
    r=await ev("[...document.querySelectorAll('#opCuerpo .opt')].filter(o=>!o.hidden && !(o.querySelector('small:not(.vs-note)')||{}).textContent && !['optLang','papTime'].some(i=>o.querySelector('#'+i))).map(o=>o.textContent.slice(0,30))"); ok(not r,'todas traen su explicación',r)
    r=await ev("(()=>{ document.querySelector('[data-op=sonido]').click(); const a=ui('optTitle').textContent; ui('closeOptions').click(); const c=ui('options').hidden; openOptions(); return [a,c,ui('optTitle').textContent,ui('opP-sonido').hidden,ui('opP-general').hidden]; })()"); ok(r==['Sonido',True,'Sonido',False,True],'al volver a abrir, sigue en la última pestaña',r)
    r=await ev("(()=>{ const q=id=>!ui(id).closest('.opt').hidden; const o=[]; for(const v of ['peluche','pixel','crayon']){ settings.vstyle=v; syncOptionsUI(); o.push([q('optPxSize'),q('optPxFilter'),q('optCrTrazo')]); } settings.vstyle='peluche'; syncOptionsUI(); return o; })()"); ok(r==[[False]*3,[True,True,False],[False,False,True]],'los ajustes de pixel art y crayones salen solo con su estilo',r)
    # que cada control siga cambiando lo suyo
    r=json.loads(await ev("""(()=>{ const o={}, S={optMute:'muted',optInvert:'invert',optRun:'alwaysRun',optBob:'bob',optFps:'fps',optWeather:'weather',optWxMsg:'wxMsg',optMyName:'myName',optAutoFull:'autoFull',optAutoRes:'autoRes'}; for(const id in S){ const a=!!settings[S[id]]; ui(id).click(); const b=!!settings[S[id]]; ui(id).click(); if(a===b||!!settings[S[id]]!==a) o[id]=1; }
      const R={optDraw:['draw',120],optFov:['fov',80],optSens:['sens',2],optMusic:['music',35]}; for(const id in R){ const e=ui(id); e.value=R[id][1]; e.dispatchEvent(new Event('input')); if(settings[R[id][0]]!==R[id][1]) o[id]=settings[R[id][0]]; } return JSON.stringify(o); })()""")); ok(r=={},'los interruptores y las barras cambian lo mismo que antes',r)
    # restablecer
    r=json.loads(await ev("""(()=>{ settings.layout={tJump:{x:1}}; saveSettings(); const id=I18N.lang; ui('resetOptions').click(); const O=document.getElementById('onlineOv'), v=!O.hidden, z=+getComputedStyle(O).zIndex>(+getComputedStyle(ui('options')).zIndex||0); O.querySelector('.re-no').click(); const a=[settings.draw,O.hidden]; ui('resetOptions').click(); O.querySelector('.re-si').click(); return JSON.stringify([v,z,a,settings.draw,settings.fov,settings.layout,O.hidden,I18N.lang===id]); })()""")); ok(r==[True,True,[120,True],190,65,{'tJump':{'x':1}},True,True],'restablecer pregunta antes, y no borra los botones acomodados',r)
    await C.close()
    # tamaños (solo acostado: el juego es horizontal)
    for w,h,n in ((780,360,'teléfono acostado'),(640,300,'teléfono chico acostado, con barra del navegador'),(1280,800,'tableta o computadora')):
      for loc in ('es-MX','en-US'):
        C,pg,ev=await abre(w,h,loc); r=json.loads(await ev(CABE)); ok(not r[0],f'{n} ({w}×{h}, {loc[:2]}): todo cabe y se puede tocar',r[0][:8] or r[1])
        if F:
          for k in ('general','imagen','rendimiento','papas'):
            if (w==780 and loc=='es-MX') or k=='general': await ev(f"settings.vstyle='peluche'; syncOptionsUI(); opTab('{k}'); 1"); await pg.screenshot(path=f"{F}_{w}_{loc[:2]}_{k}.png")
        if loc=='en-US' and w==780:
          await ev("settings.vstyle='pixel'; syncOptionsUI(); 1"); r=json.loads(await ev("JSON.stringify([...document.querySelectorAll('#options .opt,#options .op-t,#options h3')].map(e=>e.textContent.replace(/\\s+/g,' ').trim()).filter(t=>/[áéíóúñ¿¡]|\\b(el|la|los|las|de|que|para|con|Si|Solo|Tu|Un)\\b/.test(t)&&!/Español/.test(t)))")); ok(not r,'en inglés no queda nada en español',r[:6])
        await C.close()
    # la app
    C,pg,ev=await abre(780,360,app=True); r=await ev("(openOptions(),['optFull','optAutoFull','optCoords','optLang'].map(id=>ui(id).closest('.opt').hidden))"); ok(r==[True,True,True,False],'en la app no salen las de pantalla completa ni las coordenadas',r); await C.close()
    ok(not errs,'sin errores en la página',errs[:3]); print(sum(RES),'/',len(RES)); await b.close()
asyncio.run(m())
