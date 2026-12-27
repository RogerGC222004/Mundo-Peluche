# v318: «Consejos en pantalla»: las primeras veces (3), siempre o nunca; volver a verlos; el clima aparte; lo importante sale siempre.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]
    async def abre(opts,loc='es-MX',ctx=None):
      if not ctx: ctx=await b.new_context(viewport={"width":900,"height":420}, locale=loc, has_touch=True, is_mobile=True)
      pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
      if opts is not None: await pg.add_init_script("if(!localStorage.getItem('mundoPelucheOpciones')) localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps(opts))
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(1500)
      ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
      if loc=='en-US': await ev("openOptions(); 1"); await pg.wait_for_function("[...document.querySelectorAll('#optCons button')].every(b=>/^(First|Always|Never)/.test(b.textContent))", timeout=20000)   # (se traduce poco a poco)
      await ev("window.requestAnimationFrame=f=>1; window.__f=(m,o)=>{ const t=ui('toast'); t.hidden=true; t.textContent=''; if(!o) CONS.t=-1e9; flashNote(m); return !t.hidden && t.dataset.msg===m; }; 1")
      return ctx,pg,ev
    C,pg,ev=await abre({"quality":"min","qDef":1,"weather":False,"shadows":False}); N="Mueve el joystick para columpiarte"
    r=await ev("[settings.cons,settings.wxMsg]"); ok(r==['pocas',True],'de fábrica: las primeras veces, y con avisos del clima',r)
    r=await ev(f"[1,2,3,4,5].map(()=>__f('{N}'))"); ok(r==[True,True,True,False,False],'cada consejo sale 3 veces y ya no',r)
    r=await ev("[__f('Mueve el joystick para mecerte'),__f('Mueve el joystick para mecerte',1),__f('Mueve el joystick para mecerte',1),CONS.n.mecer]"); ok(r==[True,True,True,1],'si se repite mientras sigue en pantalla, cuenta una sola vez',r)
    r=await ev("['Aquí no puedes lanzar globos','+2 boletos','¡Un remolino! Toca «Tirarse» para salir','Beto entró a la sala','Está guardado en tu cofre','¡Ya está en tu inventario! Tócalo en tu barra para usarlo'].map(m=>[1,2,3,4,5].every(()=>__f(m)))"); ok(all(r),'lo importante sale siempre',r)
    # cada clave de la lista atrapa un aviso de verdad, y ninguno de los que no son consejos
    r=json.loads(await ev("JSON.stringify(CONS_L)")); src=html; falta=[k for k,L in r for x in L if ("'"+x) not in src.replace(json.dumps(r,ensure_ascii=False,separators=(',',':')),'')]; ok(not falta and len({k for k,_ in r})==len(r)>=40,f'los {len(r)} consejos de la lista existen en el juego',falta)
    await ev("set('cons','siempre'); 1"); r=await ev(f"[1,2,3,4,5].map(()=>__f('{N}'))"); ok(all(r),'«Siempre»: sale cada vez',r)
    await ev("set('cons','nunca'); 1"); r=await ev(f"[__f('{N}'),__f('¡Ya puedes despegar! Mueve el joystick hacia arriba'),__f('+2 boletos')]"); ok(r==[False,False,True],'«Nunca»: no sale ninguno, pero lo importante sí',r)
    # la pantalla de ajustes
    r=json.loads(await ev("(()=>{ openOptions(); const S=ui('optCons'), b=S.querySelector('[aria-pressed=\"true\"]').textContent; S.querySelector('[data-v=\"pocas\"]').click(); const a=S.querySelector('[aria-pressed=\"true\"]').textContent; const w0=ui('optWxMsg').getAttribute('aria-checked'); ui('optWxMsg').click(); const w1=ui('optWxMsg').getAttribute('aria-checked'); S.scrollIntoView({block:'center'}); const R=S.getBoundingClientRect(), B=[...S.children].map(q=>[q.scrollWidth<=q.clientWidth+1,q.getBoundingClientRect().height>=30]); return JSON.stringify([b,a,w0,w1,settings.cons,settings.wxMsg,R.left>=0&&R.right<=innerWidth,B]); })()"))
    ok(r[:6]==['Nunca','Las primeras veces','true','false','pocas',False] and r[6] and all(x and y for x,y in r[7]),'los botones de los ajustes funcionan y caben',r)
    if os.environ.get('FOTO'): (await ev("document.getElementById('loader').style.display='none'; 1"), await pg.screenshot(path=os.environ['FOTO']))
    r=await ev("(()=>{ const v=()=>{ state='play'; sky.shownWeather='clear'; const t=ui('toast'); t.hidden=true; let n=0; const f=flashNote; flashNote=m=>{ if(m===WEATHER_MSG.rain) n++; }; const w=weatherOfSlot; weatherOfSlot=()=>'rain'; try{ for(let i=0;i<5;i++) updateSky(.05); }catch(e){ n='E '+e.message; } weatherOfSlot=w; flashNote=f; return n; }; const a=v(); settings.wxMsg=true; const b=v(); state='menu'; return [a,b]; })()"); ok(r[0]==0 and r[1]==1,'los avisos del clima tienen su propio interruptor',r)
    r=await ev(f"(()=>{{ swimHintShown=true; ui('optConsRe').click(); const a=ui('toast').textContent, s=localStorage.getItem('mundoPelucheConsejos'); return [a,s,swimHintShown,[1,2,3,4].map(()=>__f('{N}'))]; }})()"); ok(r[0].startswith('Listo') and r[1] is None and r[2] is False and r[3]==[True,True,True,False],'«Volver a verlos» empieza de cero',r)
    # se guarda
    C,pg2,ev2=await abre(None,ctx=C); r=await ev2(f"[settings.cons,CONS.n.columpio,__f('{N}')]"); ok(r==['pocas',3,False],'al cerrar y abrir el juego se acuerda',r)
    # quien ya tenía apagadas las ayudas
    C3,pg3,ev3=await abre({"quality":"min","qDef":1,"hints":False,"shadows":False},'en-US'); r=await ev3(f"[settings.cons,settings.wxMsg,__f('{N}'),'hints' in settings]"); ok(r==['nunca',False,False,False],'quien las tenía apagadas empieza con las dos cosas apagadas',r)
    await ev3("openOptions(); 1"); await pg3.wait_for_timeout(600); r=await ev3("[...ui('optCons').children].map(b=>b.textContent).concat(ui('optConsRe').textContent,document.querySelector('label[for=optWxMsg]').firstChild.textContent)"); ok(r==['First times','Always','Never','Show again','Weather notices'],'en inglés',r)
    ok(not errs,'sin errores en la página',errs[:3]); print(sum(RES),'/',len(RES)); await b.close()
asyncio.run(m())
