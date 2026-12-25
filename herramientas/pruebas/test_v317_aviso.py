# v317 (idea de Roger): al descubrir una criatura, el aviso lleva dos botones: «¿El doble?» y «Ver ficha» (abre el libro en esa criatura; el aviso sigue ahí
# al regresar). Sin anuncios solo queda «Ver ficha». Y (ronda 3) el Modo fiesta se arma mientras escoges, y el espacio al acercarte al cohete.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]; pg=await b.new_page(viewport={"width":760,"height":350}, locale='es-MX', has_touch=True, is_mobile=True); pg.on("pageerror",lambda e:errs.append(str(e))); pg.on('console',lambda c:errs.append(c.text) if c.type=='warning' and 'poco a poco' in c.text else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min', qDef:1, hints:false, weather:false, shadows:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(2500)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev("ADS.setTest(true); startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("{ let P=null; for(let i=-2;i<=2&&!P;i++) for(let j=-2;j<=2&&!P;j++) for(let k=-2;k<=2&&!P;k++){ const q=planetAt(i,j,k); if(q&&!q.home&&speciesOf(q).length>3) P=q; } window.__P=P; enterSpace('walk',{P,d:new THREE.Vector3(.31,.82,.47).normalize(),noFade:true}); } 1"); await pg.wait_for_timeout(7000)
    await ev("TOAST_AD.slice().forEach(adToastDrop); ui('toast').hidden=true; window.__c=coins; markSeen(SURF.S,speciesOf(__P)[2]); 1"); await pg.wait_for_timeout(2500)
    G="(()=>{ const e=document.querySelector('.con-ficha'); if(!e) return 'null'; const B=[...e.querySelectorAll('.ta-ad')].map(x=>x.getBoundingClientRect()), r=e.getBoundingClientRect(); return JSON.stringify({t:e.querySelector('.ta-t').textContent, b:[...e.querySelectorAll('.ta-ad')].map(x=>x.textContent), sep:B[1]?Math.round(Math.max(B[1].left-B[0].right,B[1].top-B[0].bottom)):0, lado:B[1]?Math.abs(B[0].top-B[1].top)<4:0, dentro:B.every(q=>q.right<=r.right+1&&q.left>=r.left-1), ve:getComputedStyle(e).visibility}); })()"
    a=json.loads(await ev(G)); await pg.screenshot(path='/tmp/av1.png')
    ok(a and 'Especie nueva' in a['t'] and len(a['b'])==2 and 'doble' in a['b'][0] and a['b'][1]=='Ver ficha' and a['lado'] and a['sep']>=9 and a['dentro'],'el aviso de criatura nueva lleva los dos botones, uno al lado del otro y separados',a)
    await ev("document.querySelector('.ta-fi').click(); 1"); await pg.wait_for_timeout(1500); await pg.screenshot(path='/tmp/av2.png')
    f=json.loads(await ev("(()=>{ const c=document.querySelector('.book-sp .nueva'), D=ui('bookDetail').getBoundingClientRect(), r=c&&c.getBoundingClientRect(); return JSON.stringify({abre:bookIsOpen(),tit:ui('bookTitle').textContent,P:__P.name,sp:c&&c.querySelector('b').textContent,q:speciesOf(__P)[2].name,ve:r&&r.top>=D.top-2&&r.bottom<=D.bottom+40,cerrar:ui('bookClose').textContent.trim(),aviso:getComputedStyle(document.querySelector('.con-ficha')).visibility}); })()"))
    ok(f['abre'] and f['tit']==f['P'] and f['sp']==f['q'] and f['ve'] and f['cerrar']=='Cerrar' and f['aviso']=='hidden','«Ver ficha» abre el libro en esa criatura, marcada',f)
    await ev("ui('bookClose').click(); 1"); await pg.wait_for_timeout(600); g=json.loads(await ev(G)); h=json.loads(await ev("JSON.stringify([bookIsOpen(),VIEW.map])")); ok(g and g['ve']=='visible' and h==[False,False],'al cerrar regresas al juego y el aviso sigue ahí con «¿El doble?»',[g and g['b'],h])
    await ev("TOAST_AD.slice().forEach(adToastDrop); ADS.setTest(false); ADS.left=()=>0; markSeen(SURF.S,speciesOf(__P)[1]); 1"); await pg.wait_for_timeout(1500); c=json.loads(await ev(G)); ok(c and c['b']==['Ver ficha'],'si ya no quedan anuncios, solo «Ver ficha»',c)
    await ev("VIEW.book=true; applyHeld(); 1"); await pg.wait_for_timeout(300); n=json.loads(await ev("JSON.stringify([BOOK.view,ui('bookClose').textContent.trim()])")); await ev("closeBook(false); 1"); ok(n[0]=='list' and n[1].endswith('Volver al mapa'),'abierto desde el mapa, el libro sigue igual que siempre',n)
    # ronda 3
    await ev("exitSpace(true); player.pos.set(RK.x+14,RK.h,RK.z+14); ADL.t=1; 1"); await pg.wait_for_function("(()=>{ return __T.ev(\"POCO.k.has('espacio') && !POCO.q.length && !PLQ.J.length && !!HOME.mesh\"); })()",timeout=90000); ok(True,'al acercarte al cohete, el espacio se va preparando')
    await ev("player.pos.set(START.x,START.top,START.z); PF.bo=0; pfOpenStart(); 1"); await pg.wait_for_function("__T.ev('PF.built')",timeout=60000); q=json.loads(await ev("(()=>{ const o={v:PF.g.visible}; PF.bo=1; ui('pfStart').__render(); ui('pfSolo').click(); o.on=PF.on; o.g=PF.g.visible; o.b=!!PF.gb[1]&&PF.gb[1].visible; o.a=PF.gb[0]&&PF.gb[0].visible; return JSON.stringify(o); })()")); await pg.wait_for_timeout(2500)
    ok(q['v'] is False and q['on'] and q['g'] and q['b'] and not q['a'],'el Modo fiesta se arma mientras escoges (y si cambias de tablero, sale el que escogiste)',q)
    ok(not errs,'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
