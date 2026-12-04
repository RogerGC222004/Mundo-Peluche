# v288: el arco y la linterna a la medida de cada peluche: en la mano del Frijolito, el Chibi y el Amigurumi (antes, con el Chibi, quedaban
# lejos de su mano porque se usaban las medidas del Frijolito); de cubitos con el Cubito, que los agarra con el puño.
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
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; player.pos.set(30,terrainH(30,30),30); wardrobe.own.push('es_arco','es_linterna'); INV[1]={k:'bow',n:1}; invChanged(); return 1; })()""")
    # la mano: el final del antebrazo (o el centro del puño del Cubito), en el mundo
    hand="""const HW=(o,arm)=>{ arm.updateMatrixWorld(true); return arm.userData.joint.localToWorld(new THREE.Vector3(0,handGripY(o,arm),0)); };"""
    a=json.loads(await ev("""(()=>{ %s const o={}; for(const [k,bd] of [['f',null],['c','av_chibi'],['a','av_amigu'],['k','av_cubo']]){ if(bd) wardrobe.eq.body=bd; else delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq);
        if(!bowHeld()) useSlot(1); hook.mode=0; __run(.4); plush.updateMatrixWorld(true); const rg=plush.userData.bowRig, arm=plush.userData.arms.find(q=>q.userData.side===BOW_SIDE), grip=rg.bow.localToWorld(new THREE.Vector3(0,0,.42));
        const box=rg.bow.children[0].geometry.type, C=plush.userData.cb, fist=k==='k'?C.hands.map(h=>+h.scale.y.toFixed(2)):null;
        o[k]={av:rg.av, d:+grip.distanceTo(HW(plush,arm)).toFixed(2), box, fist, k:rg.k}; useSlot(1); __run(.2); if(k==='k') o[k].open=C.hands.map(h=>h.scale.y); }
      delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); return JSON.stringify(o); })()"""%hand))
    ok(all(a[k]['d']<.16 for k in 'fcak') and [a[k]['av'] for k in 'fcak']==['f','c','a','k'], 'el arco queda en la mano de los 4 peluches (antes, con el Chibi, se quedaba lejos)', a)
    ok(a['k']['box']=='BufferGeometry' and a['f']['box']=='TorusGeometry' and a['k']['fist']==[.58,.58] and a['k']['open']==[1,1] and a['c']['k']<1, 'con el Cubito el arco es de cubitos y lo agarra con el puño (al guardarlo abre la mano); el del Chibi es más chiquito', a)
    l=json.loads(await ev("""(()=>{ %s const o={}; hotbar[2]='lamp'; INV[2]={k:'lamp',n:1};
      for(const [k,bd] of [['f',null],['c','av_chibi'],['a','av_amigu'],['k','av_cubo']]){ if(bd) wardrobe.eq.body=bd; else delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); if(!(holding && selectedSlot===2)) useSlot(2); __run(.3); plush.updateMatrixWorld(true);
        const M=plush.userData.mg, L=M.lamp, g=L.localToWorld(new THREE.Vector3(0,-.06,0)), C=plush.userData.cb; o[k]={d:+g.distanceTo(HW(plush,M.armL)).toFixed(2), vis:L.visible, box:L.children[0].geometry.type, fist:k==='k'?C.hands.map(h=>+h.scale.y.toFixed(2)):null}; }
      useSlot(2); __run(.2); o.open=plush.userData.cb.hands.map(h=>h.scale.y); delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); return JSON.stringify(o); })()"""%hand))
    ok(all(l[k]['vis'] and l[k]['d']<.12 for k in 'fcak') and l['k']['box']=='BoxGeometry' and l['f']['box']!='BoxGeometry' and .58 in l['k']['fist'] and l['open']==[1,1], 'la linterna queda en la mano de los 4; la del Cubito es de cubitos y la agarra con el puño', l)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
