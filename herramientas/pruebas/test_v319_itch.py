# v319: la versión para itch.io, dentro de un cuadro (iframe) de otro sitio, como la muestra itch.io: abre, se juega con teclado y ratón, y también si el navegador no deja guardar.
import asyncio, os, subprocess, tempfile, shutil
from playwright.async_api import async_playwright
D=os.environ.get('ITCH') or os.path.join(tempfile.mkdtemp(),'itch')
if not os.environ.get('ITCH'): subprocess.run(['node','../itch.js',D],check=True,env={**os.environ,'MP_THREE':os.path.abspath('threerepo/build/three.min.js')})
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
A='autoplay; fullscreen *; gamepad'
async def m():
  L=[os.path.join(a,f) for a,_,b in os.walk(D) for f in b]; T=sum(map(os.path.getsize,L)); h=open(D+'/index.html').read()
  ok(len(L)<1000 and T<500e6 and max(map(os.path.getsize,L))<200e6,'cabe en los límites de itch.io (1,000 archivos, 500 MB, 200 MB cada uno)',[len(L),round(T/1e6,1)]); ok(not any(x in h for x in ('serviceWorker.register','rel="manifest"','src="/','href="/')),'sin instalación ni rutas que empiecen con /')
  async with async_playwright() as p:
    for nom,sb in (('normal',''),('sin poder guardar','sandbox="allow-scripts allow-pointer-lock allow-popups"')):
      b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--js-flags=--expose-gc"]); pg=await b.new_page(viewport={'width':1200,'height':760},locale='en-US'); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pide=[]
      async def route(r):
        u=r.request.url
        if u.startswith('https://pagina.test'): await r.fulfill(body=f'<body style="margin:0;height:1500px"><iframe id=j {sb} allow="{A}" allowfullscreen width=1100 height=620 src="https://juego.test/html/123/index.html"></iframe>',content_type='text/html')
        elif u.startswith('https://juego.test/html/123/'):
          f=D+'/'+u.split('/123/')[1].split('?')[0]; pide.append(f)
          if not os.path.isfile(f): await r.fulfill(status=404,body=''); return
          t=open(f,'rb').read()
          if f.endswith('index.html'): t=t.replace(b'function frame(){',b'window.__T={ev:s=>eval(s)};\nfunction frame(){',1)
          await r.fulfill(body=t,content_type='text/html; charset=utf-8' if f.endswith('html') else 'application/javascript' if f.endswith('.js') else 'application/json')
        else: await r.abort()
      await pg.route('https://**/*',route); await pg.goto('https://pagina.test/',timeout=120000); f=None
      for _ in range(200):
        f=next((q for q in pg.frames if 'juego.test' in q.url),None)
        if f and await f.evaluate('!!window.__T'): break
        await pg.wait_for_timeout(500)
      ev=lambda s: f.evaluate('async s=>{ const r=await __T.ev(s); if(window.gc) gc(); return r; }',s); await pg.wait_for_timeout(3000); ok(await ev("state")=='menu','abre en el cuadro ('+nom+')')
      ok(await ev("ui('installBtn').hidden && ui('copyLocBtn').hidden && !settings.coords"),'sin instalar ni herramientas de prueba')
      await f.click('#playBtn'); await pg.wait_for_timeout(500); await f.click('#soloBtn'); await pg.wait_for_timeout(2500); ok(await ev("state==='play' && !!document.pointerLockElement"),'atrapa el ratón dentro del cuadro')
      z=await ev("player.pos.z"); await pg.keyboard.down('KeyW'); 
      for _ in range(12):   # (sin tarjeta gráfica cada cuadro tarda: se espera a que avance)
        await pg.wait_for_timeout(2500)
        if abs(await ev("player.pos.z")-z)>.35: break
      await pg.keyboard.up('KeyW'); a=await ev("player.pos.z"); await pg.keyboard.press('Space'); await pg.keyboard.press('ArrowDown'); ok(abs(a-z)>.3 and await pg.evaluate('scrollY')==0,'se camina con el teclado y la página no se desliza',[z,a])
      await pg.keyboard.press('KeyM'); await pg.wait_for_timeout(1500); ok(await ev("!mapWrap.hidden && !document.pointerLockElement"),'M abre el mapa'); await pg.keyboard.press('KeyM')
      if not sb: ok(await ev("(async()=>{ const r=await fetch('texturas-ia-isla-sd.json'); return r.ok && Object.keys(await r.json()).length>0; })()"),'encuentra sus texturas')
      if not sb: await pg.screenshot(path='/tmp/itch.png')
      ok(not errs,'sin errores',errs[:3]); await b.close()
  print(sum(RES),'/',len(RES))
asyncio.run(m())
