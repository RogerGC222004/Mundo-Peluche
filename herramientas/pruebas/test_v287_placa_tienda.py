# v287: la tienda de la placa (Personalizar → Placa): marcos, tipos de letra, color de la franja y stickers; se compran y se ponen; los demás los ven;
# «📸 Tomar foto»: escoges el ángulo de tu foto (girar, subir/bajar, acercar) y los demás ven tu foto con ese ángulo.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":960,"height":440}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
    W=lambda ms: pg.wait_for_timeout(ms)
    a=json.loads(await ev("""(()=>{ const o={}, L=SHOP.filter(it=>it.cat==='placa'); o.n=L.length; o.kinds=['fr','ft','st','sk'].map(k=>L.filter(it=>it.pl.k===k).length); o.free=L.filter(it=>it.free).map(it=>it.id);
      o.p=[SHOP_BY['pl_fr_rojo'].price, SHOP_BY['pl_fr_arcoiris'].price, SHOP_BY['pl_sk_estrella'].price, SHOP_BY['pl_ft_brillos'].price]; o.cat=!!SHOP_CATS.find(c=>c.id==='placa');
      o.th=L.every(it=>/^data:image/.test(plThumb(it.pl.k,it.pl.v))); o.pres=plPres(); o.prize=[!!SHOP_BY['pl_fr_fiesta'].hide, !!SHOP_BY['pl_sk_botondorado'].hide]; return JSON.stringify(o); })()"""))
    ok(a['cat'] and a['n']==73 and a['kinds']==[25,12,15,21] and len(a['free'])==4 and a['p']==[100,600,50,500] and a['th'] and a.get('pres') is None and a['prize']==[True,True],
       'Personalizar tiene la sección «Placa»: 25 marcos, 12 letras, 15 franjas y 21 stickers (precios de 50 a 600; los de siempre gratis; v310: el Marco de fiesta y el sticker de Botón dorado no se venden, se ganan en el Modo fiesta)', a)
    await ev("profile.name='Roger'; coins=5000; openShop(); shopCat='placa'; renderShop(); 1"); await W(600)
    b2=json.loads(await ev("""(()=>{ const o={}; o.row=!ui('shopPlRow').hidden; o.img=/^data:image/.test(ui('shopPlImg').src);
      shopPick(SHOP_BY['pl_fr_dorado']); o.tryOnly=!wardrobe.placa.fr && plStyle(shopTry).fr==='dorado'; ui('shopBuyBtn').click(); o.fr=wardrobe.placa.fr; o.coins=coins;
      shopPick(SHOP_BY['pl_sk_corazon']); ui('shopBuyBtn').click(); shopPick(SHOP_BY['pl_sk_corazon']); ui('shopBuyBtn').click(); o.stk=wardrobe.stk.corazon; o.card=shopCards.find(c=>c.it.id==='pl_sk_corazon').st.textContent; o.ninguno=!shopCards.some(c=>c.it.id==='pl_sk_ninguno'); shopPick(SHOP_BY['pl_st_negra']); ui('shopBuyBtn').click(); shopPick(SHOP_BY['pl_st_crema']); o.st=wardrobe.placa.st;
      o.saved=JSON.parse(localStorage.getItem('mundoPelucheRopa')).placa; o.own=wardrobe.own.filter(x=>/^pl_/.test(x)); o.pres=plPres(); o.on=shopCards.find(c=>c.it.id==='pl_fr_dorado').b.className.includes(' on'); return JSON.stringify(o); })()"""))
    ok(b2['row'] and b2['img'] and b2['tryOnly'] and b2['fr']=='dorado' and b2['coins']==5000-300 and len(b2['own'])==2 and b2['st']=='crema' and b2['saved']['fr']=='dorado' and b2['stk']==2 and 'Tienes 2' in b2['card'] and b2['ninguno'] and b2['on'],
       'te pruebas un marco (vista previa arriba), lo compras y queda puesto; se guarda; puedes regresar a lo gratis; los stickers se compran por pieza («Tienes 2»)', b2)
    ok(b2['pres']==[8,0,0,0], 'tus amigos lo ven: tu placa viaja como 4 numeritos en tu presencia', b2)
    await ev("ui('shopPlStk').click(); 1"); await W(300)
    e=json.loads(await ev("""(()=>{ const o={}; o.open=!ui('plStk').hidden; o.btns=ui('plStkL').querySelectorAll('button').length; const b=ui('plStkL').querySelector('[data-i=corazon]'); b.click(); b.click(); o.third=ui('plStkL').querySelector('[data-i=corazon]').disabled;
      const C=ui('plStkC'), r=C.getBoundingClientRect(), q=PLS.L[1], k=r.width/C.width, px=r.left+(PLS.x0+q.u)*k, py=r.top+q.v*k, pe=(t,x,y)=>C.dispatchEvent(new PointerEvent(t,{clientX:x,clientY:y,pointerId:1,bubbles:true}));
      pe('pointerdown',px,py); pe('pointermove',px+60*k,py+10*k); pe('pointerup',px+60*k,py+10*k); o.moved=Math.round(PLS.L[1].u-q.u+60);
      ui('plStkSz').value='30'; ui('plStkSz').dispatchEvent(new Event('input')); ui('plStkRo').value='45'; ui('plStkRo').dispatchEvent(new Event('input')); o.sz=PLS.L[1].s; o.ro=+PLS.L[1].r.toFixed(2);
      ui('plStkOk').click(); o.saved=JSON.parse(localStorage.getItem('mundoPelucheRopa')).stp; o.ps=plPresS(); o.closed=ui('plStk').hidden; return JSON.stringify(o); })()"""))
    ok(e['open'] and e['btns']==1 and e['third'] and len(e['saved'])==2 and e['saved'][1]['s']==30 and abs(e['saved'][1]['r']-.79)<.01 and e['closed'] and len(e['ps'])==10,
       '«✏️ Acomodar stickers»: pegas los que compraste (no más de los que tienes), los arrastras, cambias tamaño y giro, y se guardan', e)
    f=json.loads(await ev("""(()=>{ const o={}; const r=makeRemote(3,'Leo'); r.uid='y1'; plParse(r,{pq:[0,0,0,0], ps:[2,80,10,20,50, 7,10,60,12,0]}); o.stp=r.plS && r.plS.stp; o.many=(()=>{ const r2=makeRemote(3,'Lu'); plParse(r2,{ps:Array(60).fill(2)}); return r2.plS||null; })(); scene.remove(r.obj); return JSON.stringify(o); })()"""))
    ok(f['stp'] and len(f['stp'])==2 and f['stp'][0]['i']=='corazon' and f['stp'][0]['r']==.5 and f['many'] is None, 'tus amigos ven tus stickers donde los pusiste (y no aceptamos más de 10)', f)
    await ev("ui('shopPlFoto').click(); 1"); await W(400)
    c=json.loads(await ev("""(()=>{ const o={}; o.open=!ui('plFoto').hidden; o.img0=ui('plFotoImg').src.length; const V=ui('plFotoV'), r=V.getBoundingClientRect(), ev=(t,x,y)=>V.dispatchEvent(new PointerEvent(t,{clientX:x,clientY:y,pointerId:1,bubbles:true}));
      ev('pointerdown',r.x+50,r.y+50); ev('pointermove',r.x+130,r.y+80); ev('pointerup',r.x+130,r.y+80); ui('plFotoZ').value='65'; ui('plFotoZ').dispatchEvent(new Event('input'));
      o.ang=PLF.ang; window.__u0=PLATE.me.url; return JSON.stringify(o); })()"""))
    await W(500)
    c.update(json.loads(await ev("""(()=>{ const o={}; o.img1=ui('plFotoImg').src.length; ui('plFotoOk').click(); o.closed=ui('plFoto').hidden; o.foto=wardrobe.foto; o.newUrl=PLATE.me.url!==__u0;
      o.saved=JSON.parse(localStorage.getItem('mundoPelucheRopa')).foto; return JSON.stringify(o); })()""")))
    ok(c['open'] and c['img0']>100 and c['ang']['y']>1.3 and abs(c['ang']['z']-.35)<.01 and c['closed'] and c['foto'] and c['newUrl'] and c['saved'] and abs(c['saved']['z']-.35)<.01,
       '«📸 Tomar foto»: arrastras para girar, la barrita acerca y «Usar esta foto» la guarda para tu placa', c)
    d=json.loads(await ev("""(()=>{ const o={}; closeShop&&closeShop(); state='play'; const r=makeRemote(2,'Ana'); r.uid='x1'; r.pos.copy(player.pos); r.pos.x+=2; r.target.copy(r.pos); mp.remotes.set('x1',r);
      plParse(r,{pq:[11,5,6,7], pf:[-120,30,40]}); o.st=r.plS; o.pf=r.pf; o.me=[Math.round(wardrobe.foto.y*100),Math.round(wardrobe.foto.p*100),Math.round(wardrobe.foto.z*100)];
      let shot=null; const P0=plushPhoto; plushPhoto=(obj,ang)=>{ if(obj===r.obj) shot=ang; return P0(obj,ang); }; __run(1); plushPhoto=P0; o.shot=shot; mp.remotes.delete('x1'); scene.remove(r.obj); return JSON.stringify(o); })()"""))
    ok(d['st']=={'fr':'arcoiris','ft':'brillos','st':'negra','sk':'corona'} and d['pf']['y']==-1.2 and d['shot'] and d['shot']['z']==.4, 'la placa de tus amigos sale con su marco, su letra, su franja, su sticker y su foto con el ángulo que escogieron', d)
    e=json.loads(await ev("""(()=>{ const o={}; wardrobe.placa={fr:'arcoiris',ft:'brillos',st:'negra'}; const R0=mp.room; let pay=null; mp.room={presence:p=>{ pay=p; return Promise.resolve(); }}; mp.lastPayload=''; sendPresence(true); mp.room=R0;
      o.pq=pay&&pay.pq; const r=makeRemote(4,'Eva'); plParse(r,JSON.parse(JSON.stringify(pay))); o.st=r.plS&&r.plS.fr; scene.remove(r.obj); return JSON.stringify(o); })()"""))
    ok(e['pq'] and len(e['pq'])==4 and e['st']=='arcoiris', 'v288: tu placa sí viaja en la presencia (antes el muelle la tapaba) y tus amigos la leen', e)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
