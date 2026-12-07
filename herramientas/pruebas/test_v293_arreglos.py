# v293: arreglos de la revisión del 5 de diciembre (lo que se puede probar con un solo jugador).
# 1. El código de progreso ahora lleva motos de agua, récords de «Tú solo» y de ¡Al número!, conchas, fútbol, béisbol, surf,
#    tutoriales y, de tu ropa, el perfil, la foto, los stickers y el cohete de colores. Un teléfono vacío recibe todo;
#    al juntar dos teléfonos se queda lo mejor de cada uno; un código viejo (sin esas cosas) sigue funcionando.
# 2. Los gorros de hongo: el brillante tiene su propio tipo y ya no tapa a los de siempre (rojo, morado, gomita).
# 3. Al viajar con el mapa o un portal sale el destello al irte y también al llegar.
# 4. Inglés: «Palanca» es «Stick» en la ayuda de controles y «Lever» en los mecanismos; la caja para pegar el código
#    de progreso traduce su letrero (y en español vuelve a quedar en español).
# Uso: python3 test_v293_arreglos.py   (JUEGO=/ruta/otro.html para probar otra copia)
import asyncio, json, os
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    ctx=await b.new_context(viewport={"width":844,"height":390}, has_touch=True, is_mobile=True, locale='es-MX'); pg=await ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("if(!sessionStorage.getItem('t293')){ sessionStorage.setItem('t293','1'); localStorage.clear(); } localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false, autoRes:false})); localStorage.setItem('mundoPelucheIdioma','es');")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route)
    ev=lambda s: asyncio.wait_for(pg.evaluate("s=>__T.ev(s)", s), 900)
    bad=[0]
    def ok(c,t):
      if not c: bad[0]+=1
      print(('BIEN ' if c else 'MAL  ')+t, flush=True)
    await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    await ev("startGame()"); await pg.wait_for_timeout(1500)
    await ev("""window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; const n=Math.round(sec/.05); for(let i=0;i<n;i++){ clock.elapsedTime=(t+=.05); if(fn) fn(i); update(.05,t); scene.updateMatrixWorld(); } }; 1""")

    # 1. código de progreso: teléfono lleno → teléfono vacío
    FULL="""({Motos:JSON.stringify({o:[0,2],e:2}), SoloRec:JSON.stringify({carrera1:41.5, lab2:63.2, num:9}), NumRec:'17',
      Conchas:JSON.stringify({g:['5:a'], s:{caracol:3, estrella:1}}), Fut:JSON.stringify({s:{vel:71,tiro:64}, c:{g:5,w:3,gol:9}}),
      Beis:JSON.stringify({s:{pod:80}, c:{g:4,h:7}}), Surf:JSON.stringify({o:[1,3],e:3,m:2,d:null}), Tutorial:JSON.stringify({pesca:1, cohete:1}),
      Ropa:JSON.stringify({own:['hn_hongo_roja'], eq:{hat:'hn_hongo_roja'}, placa:{m:2,l:'R',f:1}, foto:'f1', stp:[['s1',.2,.3]], rk:'rojo', stk:{s1:2, s2:1}})})"""
    r=json.loads(await ev("""(async()=>{ const F=%s; const keep=k=>localStorage.getItem('mundoPeluche'+k);
      for(const k of SAVE_KEYS) localStorage.removeItem('mundoPeluche'+k); for(const k in F) localStorage.setItem('mundoPeluche'+k,F[k]);
      const code=await encodeSave(saveSnapshot());
      for(const k of SAVE_KEYS) localStorage.removeItem('mundoPeluche'+k);   // teléfono nuevo, vacío
      const inc=await decodeSave(code); applySave(mergeSaves(saveSnapshot(), inc));
      const J=k=>JSON.parse(keep(k)||'null'), R=J('Ropa')||{};
      return JSON.stringify({code:code.slice(0,4), motos:J('Motos'), solo:J('SoloRec'), num:keep('NumRec'), conchas:J('Conchas'), fut:J('Fut'), beis:J('Beis'), surf:J('Surf'), tut:J('Tutorial'),
        placa:R.placa, foto:R.foto, stp:R.stp, rk:R.rk, stk:R.stk}); })()"""%FULL))
    ok(r['code']=='MP1-' and r['motos']=={'o':[0,2],'e':2} and r['solo']=={'carrera1':41.5,'lab2':63.2,'num':9} and r['num']=='17'
       and r['conchas']['s']=={'caracol':3,'estrella':1} and r['fut']=={'s':{'vel':71,'tiro':64},'c':{'g':5,'w':3,'gol':9}} and r['beis']['s']=={'pod':80}
       and r['surf']['o']==[1,3] and r['surf']['e']==3 and r['tut']=={'pesca':1,'cohete':1},
       '1 código de progreso a un teléfono vacío: llegan motos de agua, récords de Tú solo y de ¡Al número!, conchas, fútbol, béisbol, surf y tutoriales')
    ok(r.get('placa')=={'m':2,'l':'R','f':1} and r.get('foto')=='f1' and r.get('stp')==[['s1',.2,.3]] and r.get('rk')=='rojo' and r.get('stk')=={'s1':2,'s2':1},
       '1 y de tu ropa: el perfil (marco, letra, franja), la foto, los stickers pegados y comprados, y el cohete de colores %s'%{k:r.get(k) for k in ('placa','foto','rk','stk')})

    # 1b. juntar dos teléfonos: se queda lo mejor de cada uno (en carrera y laberinto, el tiempo más corto)
    r=json.loads(await ev("""(()=>{ const A={SoloRec:JSON.stringify({carrera1:41.5, lab2:70, num:9}), NumRec:'17', Fut:JSON.stringify({s:{vel:71,tiro:50},c:{g:5}}), Motos:JSON.stringify({o:[0],e:0}), Conchas:JSON.stringify({g:['9:x'], s:{caracol:3}})};
      const B={SoloRec:JSON.stringify({carrera1:39.9, lab2:80, num:12}), NumRec:'11', Fut:JSON.stringify({s:{vel:60,tiro:66},c:{g:8}}), Motos:JSON.stringify({o:[3],e:3}), Conchas:JSON.stringify({g:['1:y'], s:{caracol:1, perla:2}})};
      const o=mergeSaves(A,B), J=k=>JSON.parse(o[k]); return JSON.stringify({solo:J('SoloRec'), num:o.NumRec, fut:J('Fut'), motos:J('Motos'), conchas:J('Conchas')}); })()"""))
    ok(r['solo']=={'carrera1':39.9,'lab2':70,'num':12} and r['num']=='17' and r['fut']['s']=={'vel':71,'tiro':66} and r['fut']['c']=={'g':8}
       and sorted(r['motos']['o'])==[0,3] and r['motos']['e']==0 and r['conchas']['s']=={'caracol':3,'perla':2} and r['conchas']['g']==['9:x'],
       '1 al juntar dos teléfonos: el mejor récord (tiempo más corto en carrera y laberinto), lo mayor de cada estadística, todas las motos y conchas %s'%r['solo'])

    # 1c. un código viejo (sin esas cosas) sigue funcionando y no borra nada de este teléfono
    r=json.loads(await ev("""(async()=>{ const old={v:1, e:124, Monedas:'250'}; const raw=new TextEncoder().encode(JSON.stringify(old));
      const code=await encodeSave(old); const inc=await decodeSave(code); applySave(mergeSaves(saveSnapshot(), inc));
      return JSON.stringify([+localStorage.getItem('mundoPelucheMonedas')>=250, JSON.parse(localStorage.getItem('mundoPelucheMotos')).o, localStorage.getItem('mundoPelucheNumRec')]); })()"""))
    ok(r[0] and r[1]==[0,2] and r[2]=='17', '1 un código viejo (sin las cosas nuevas) se carga bien y no borra las motos ni los récords que ya tenías %s'%r)
    await ev("for(const k of SAVE_KEYS) localStorage.removeItem('mundoPeluche'+k); 1")

    # 2. gorros de hongo: el brillante con su propio tipo; los de siempre sin puntitos que brillan
    r=json.loads(await ev("""JSON.stringify((()=>{ const glow=()=>{ let n=0; plush.traverse(o=>{ if(o.isMesh && o.material && o.material.emissiveIntensity>=.85 && o.material.emissive && o.material.emissive.getHex()) n++; }); return n; };
      const kinds=['hn_hongo_roja','hn_hongo_morada','god_gomita','gh_hongo'].map(id=>SHOP_BY[id].k), o={kinds};
      wardrobe.eq={}; applyOutfit(plush,wardrobe.eq); const base=glow(); o.glow={}; for(const id of ['hn_hongo_roja','hn_hongo_morada','god_gomita','gh_hongo']){ wardrobe.eq={hat:id}; applyOutfit(plush,wardrobe.eq); o.glow[id]=glow()-base; }
      wardrobe.eq={}; applyOutfit(plush,wardrobe.eq); return o; })())"""))
    g=r['glow']
    ok(r['kinds']==['mushroom','mushroom','mushroom','mushglow'] and g['gh_hongo']>=8 and g['hn_hongo_roja']==0 and g['hn_hongo_morada']==0 and g['god_gomita']==0,
       '2 el gorro de hongo brillante tiene su propio tipo; los de hongo rojo, morado y gomita vuelven a ser los de siempre (puntitos que brillan: %s)'%g)

    # 3. destello al irte y al llegar
    r=json.loads(await ev("""JSON.stringify((()=>{ const L=[]; const sb=splashBurst; splashBurst=(x,y,z,a)=>{ L.push([+x.toFixed(1),+z.toFixed(1)]); }; const tp=TELEPORTS.find(t=>t.id==='inicio'), far=TELEPORTS.find(t=>t.id!=='inicio' && !(t.lock&&t.lock()) && Math.hypot(t.x-player.pos.x,t.z-player.pos.z)>30);
      const p0=[player.pos.x,player.pos.z]; teleportTo(far); splashBurst=sb; const n=L.length, near=L.length===2 && Math.hypot(L[1][0]-player.pos.x,L[1][1]-player.pos.z)<1, from=Math.hypot(L[0][0]-p0[0],L[0][1]-p0[1])<1; teleportTo(tp); __run(.5); return [n, near, from, far.id]; })())"""))
    ok(r[0]==2 and r[1] and r[2], '3 al viajar (a %s) sale el destello donde estabas y también donde llegas (%s destellos)'%(r[3],r[0]))

    # 4. inglés
    r=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const k=document.querySelector('kbd[data-en]'), t=document.getElementById('saveIn'), c=document.getElementById('saveCode');
      const o={stick:k&&k.textContent, lever:txl('Palanca'), ph:t.getAttribute('placeholder'), al:t.getAttribute('aria-label'), al2:c.getAttribute('aria-label')};
      t.value='MP1-abc'; I18N.set('es'); o.es=[k&&k.textContent, t.getAttribute('placeholder'), c.getAttribute('aria-label'), t.value]; t.value=''; return o; })())"""))
    ok(r['stick']=='Stick' and r['lever']=='Lever', '4 inglés: en la ayuda de controles «Palanca» dice «Stick» y en los mecanismos «Lever» (%s / %s)'%(r['stick'],r['lever']))
    ok(r['ph']=='Paste your code here (it starts with MP1-)' and r['al']=='Paste progress code' and r['al2']=='Your progress code',
       '4 inglés: la caja del código de progreso traduce su letrero «%s»'%r['ph'])
    ok(r['es']==['Palanca','Pega aquí tu código (empieza con MP1-)','Tu código de progreso','MP1-abc'], '4 al volver a español regresa todo, y lo que escribiste en la caja no se toca %s'%r['es'])

    ok(not errs, 'sin errores en la página %s'%errs[:3])
    print('-- %s mal'%bad[0])
    await b.close()
asyncio.run(m())
