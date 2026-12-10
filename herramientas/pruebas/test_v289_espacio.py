# v289: mapa del espacio. En el mapa, «🌌 Planetas» cambia de la isla al espacio: solo los planetas que exploraste, con su dibujito;
# abajo una barrita (la isla y tus planetas) que centra el que tocas; al tocar el planeta viajas ahí. «📖 Fichas» abre el libro y
# «Volver al mapa» regresa al espacio; «🏝️ Isla» (o tocar la isla) regresa al mapa de la isla. También: «En tu cofre ✓» en la tienda
# y el inventario lleno al comprar un objeto especial.
import asyncio, os, json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes   # (las letras del juego, para medir los botones como en el teléfono)
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if await fuentes(r): return
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
    # 1. sin planetas: de la isla al espacio y de regreso
    a=json.loads(await ev("""(()=>{ const o={}; openMapBtn(); o.isla=[VIEW.space, ui('mapBook').textContent.trim(), ui('spmBar').hidden, ui('spmFichas').hidden];
      ui('mapBook').click(); o.esp=[VIEW.space, mapWrap.classList.contains('space'), ui('mapIsle').textContent.trim(), ui('spmBar').children.length, ui('spmBar').textContent, ui('mapTip').textContent, !ui('spmFichas').hidden, ui('mapTitle').textContent, getComputedStyle(ui('mapMore')).display];
      ui('mapIsle').click(); o.back=[VIEW.space, mapWrap.classList.contains('space'), ui('mapTitle').textContent, ui('spmBar').hidden]; closeMap(); return JSON.stringify(o); })()"""))
    ok(a['isla']==[False,'🌌 Espacio',True,True] and a['esp'][:4]==[True,True,'🏝️ Isla',2] and 'Isla Peluche' in a['esp'][4] and 'aterriza en planetas' in a['esp'][5] and a['esp'][6] and a['esp'][7]=='Sistema Galeia' and a['esp'][8]=='none' and a['back']==[False,False,'Mapa de la isla',True],
       'el mapa abre en la isla; «🌌 Espacio» (v298, antes «Planetas») muestra el espacio (v302: el Sistema Galeia; sin planetas: Galeia, la isla y «aterriza en planetas para descubrirlos»); «🏝️ Isla» regresa', a)
    # 2. con planetas explorados (y uno que solo exploró un amigo, que no sale)
    r=json.loads(await ev("""(()=>{ const got=[], types=new Set(); for(let i=-4;i<=4 && got.length<6;i++) for(let k=-4;k<=4 && got.length<6;k++){ const P=planetAt(i,1,k); if(P && !types.has(P.type)){ types.add(P.type); got.push(P); } }
      let other=null; for(let i=5;i<9 && !other;i++){ const P=planetAt(i,1,0); if(P) other=P; }
      visitedPl['luna']=[0,1,0]; for(const P of got) visitedPl[P.key]=[0,1,0];
      mp.remotes.set('amigo',{name:'Ana', color:0, pos:new THREE.Vector3(), fl:[{w:other.key, dx:0, dy:1, dz:0, c:'#e5534b'}], pv:[{w:other.key, dx:0, dy:1, dz:0, m:0}]});
      openMapBtn(); ui('mapBook').click(); const o={}; o.keys=['luna',...got.map(P=>P.key)]; o.other=other.key;
      o.chips=[...ui('spmBar').querySelectorAll('.spm-chip')].map(b=>b.dataset.k); o.rad=[...SPM.rad.keys()]; const A=spmArea();
      o.inside=o.keys.every(k=>{ const P=planetByKey(k), [x,y]=spmToS(P.c.x,P.c.z); return x>=A.x0-2 && x<=A.x1+2 && y>=A.y0-2 && y<=A.y1+2; });
      const [ox,oy]=spmToS(other.c.x,other.c.z); o.otherHit=spmHit(ox,oy,true)===other;
      o.book=bookPlanets().some(e=>e.P===other);
      o.thumbs=o.keys.map(k=>{ const c=spmThumb(planetByKey(k)), d=c.getContext('2d').getImageData(64,64,1,1).data; return d[3]>0; });
      o.types=got.map(P=>P.type); o.R=got.map(P=>Math.round(P.R)); SPM.s=1; o.big=got.map(P=>Math.round(spmIcon(P)));
      spmFit(); drawMap(true); return JSON.stringify(o); })()"""))
    ok(r['chips']==['galeia','home','estacion']+r['keys'] and r['other'] not in r['chips'] and r['other'] not in r['rad'] and not r['otherHit'] and r['book'] and all(r['thumbs']) and r['inside'],
       'solo salen tus %d planetas explorados (en orden, con su dibujito) y caben en la pantalla; el que solo exploró tu amiga no sale (aunque sí en el libro)'%(len(r['keys'])), r)
    ok(len(set(r['types']))==len(r['types']) and len(set(r['big']))>1, 'cada tipo de planeta con su dibujito y, al acercar, el tamaño de cada planeta cuenta', [r['types'],r['R'],r['big']])
    k=r['keys'][2]
    c=json.loads(await ev("""(()=>{ const o={}; const b=[...ui('spmBar').querySelectorAll('.spm-chip')].find(b=>b.dataset.k==='%s'); b.click(); o.tw=!!SPM.tw && SPM.tw.x1===planetByKey('%s').c.x; spmCenter('%s',true); drawMap(true);
      const P=planetByKey('%s'), [x,y]=spmToS(P.c.x,P.c.z), [mx,my]=spmMid(); o.center=Math.hypot(x-mx,y-my)<1; o.sel=SPM.sel; o.on=[...ui('spmBar').querySelectorAll('.on')].map(b=>b.dataset.k);
      return JSON.stringify(o); })()"""%(k,k,k,k)))
    ok(c['tw'] and c['center'] and c['sel']==k and c['on']==[k], 'tocar un planeta en el menú «🪐 Lugares» se acerca a él (deslizándose) y lo marca', c)
    # v302 (idea de Roger): tocar el planeta ya no te lleva directo: el mapa se acerca solo, lo ves en 3D y «✨ Teletransportarse» te lleva
    await ev("""(()=>{ const P=planetByKey('%s'), [x,y]=spmToS(P.c.x,P.c.z); spmTap(x,y,true); if(SPM.tw) SPM.tw.t0-=5000; drawMap(true); return 1; })()"""%k); await pg.wait_for_timeout(150)
    t=json.loads(await ev("""(()=>{ const o={}; const P=planetByKey('%s'); o.glb=[VIEW.moonMap, glbP()===P, !ui('glbGo').hidden]; ui('glbGo').click(); o.sp=[SP.on, SP.mode, SP.planet && (SP.planet.parent||SP.planet).key, VIEW.map, mapWrap.hidden]; o.note=ui('toast').textContent;
      openMapBtn(); o.open=[VIEW.space, mapWrap.classList.contains('space'), VIEW.moonMap, glbP()===P]; ui('mapBook').click(); const [x2,y2]=spmToS(P.c.x,P.c.z); spmTap(x2,y2,true); if(SPM.tw) SPM.tw.t0-=5000; drawMap(true); return JSON.stringify(o); })()"""%k))
    await pg.wait_for_timeout(150)
    t['again']=json.loads(await ev("JSON.stringify([VIEW.moonMap, ui('glbGo').hidden])"))
    ok(t['glb']==[True,True,True] and t['sp'][:3]==[True,'walk',k] and t['sp'][3]==False and t['sp'][4] and k and 'Viajaste a' in t['note'], 'tocar el planeta en el mapa: se acerca, lo ves en 3D y «✨ Teletransportarse» te lleva (el mapa se cierra)', t)
    ok(t['open']==[True,True,True,True] and t['again']==[True,True], 'en un planeta el mapa abre ese planeta en 3D (v298); con «🌌 Espacio», tocar el planeta donde estás lo muestra en 3D sin «Teletransportarse»', t)
    await ev("ui('mapBook').click(); 1")
    f=json.loads(await ev("""(()=>{ const o={}; ui('spmFichas').click(); o.book=[VIEW.book, !bookEl().hidden, mapWrap.hidden]; ui('bookClose').click(); o.back=[VIEW.map, VIEW.space, mapWrap.classList.contains('space'), bookEl().hidden];
      const [hx,hy]=spmToS(0,0); spmCenter('home',true); drawMap(true); const [x,y]=spmToS(0,0); spmTap(x,y,true); o.home=[VIEW.space, ui('mapTitle').textContent]; closeMap(); o.closed=[VIEW.map, VIEW.space]; return JSON.stringify(o); })()"""))
    ok(f['book']==[True,True,True] and f['back']==[True,True,True,True] and f['home']==[False,'Mapa de la isla'] and f['closed']==[False,False], '«📖 Fichas» abre el libro y «Volver al mapa» regresa al espacio; tocar la isla muestra el mapa de la isla', f)
    g=json.loads(await ev("""(()=>{ const o={}; exitSpace(true); const L=spmList(); player.car={}; spmTravel(L[1]); o.car=[ui('toast').textContent, SP.on]; player.car=null;
      FREE.on=true; freeMapUI(); openMapBtn(); o.free=[getComputedStyle(ui('mapBook')).display, VIEW.space]; closeMap(); FREE.on=false; freeMapUI(); return JSON.stringify(o); })()"""))
    ok('Bájate primero' in g['car'][0] and not g['car'][1] and g['free']==['none',False], 'en coche: «Bájate primero»; en el Modo libre no sale «🌌 Planetas»', g)
    # rendimiento: dibujar el mapa del espacio con 80 planetas
    pf=json.loads(await ev("""(()=>{ let n=0; for(let i=-6;i<=6 && n<80;i++) for(let j=-2;j<=2 && n<80;j++) for(let k=-6;k<=6 && n<80;k++){ const P=planetAt(i,j,k); if(P && !visitedPl[P.key]){ visitedPl[P.key]=[0,1,0]; n++; } }
      openMapBtn(); let t0=performance.now(); ui('mapBook').click(); const open=performance.now()-t0; for(let i=0;i<3;i++) drawMap(true); t0=performance.now(); for(let i=0;i<10;i++) drawMap(true); const d=(performance.now()-t0)/10;
      const chips=ui('spmBar').querySelectorAll('.spm-chip').length; closeMap(); return JSON.stringify({n:Object.keys(visitedPl).length, open:Math.round(open), draw:+d.toFixed(1), chips}); })()"""))
    ok(pf['chips']==pf['n']+3 and pf['draw']<60, 'con %d planetas: abrir el espacio la primera vez %d ms (hace los dibujitos), luego cada dibujo del mapa %.1f ms'%(pf['n'],pf['open'],pf['draw']), pf)
    await ev("I18N.set('en'); openMapBtn(); ui('mapBook').click(); 1"); await pg.wait_for_timeout(300)
    e=json.loads(await ev("""(()=>{ const o=[ui('mapIsle').textContent.trim(), ui('spmFichas').textContent.trim(), ui('mapTip').textContent, [...ui('spmBar').querySelectorAll('.spm-chip')].slice(1,3).map(b=>b.textContent.trim())]; closeMap(); I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(e[0]=='🏝️ Island' and e[1]=='📖 Info' and 'Tap Galeia' in e[2] and e[3]==['Plush Island','Station'], 'en inglés', e)
    # «En tu cofre ✓» y el inventario lleno
    s=json.loads(await ev("""(()=>{ const o={}; coins=5000; show('menu'); openShop(); shopCat='especiales'; renderShop(); const it=id=>SHOP.find(i=>i.id===id);
      shopPick(it('es_globo')); ui('shopBuyBtn').click(); const k='es:globo', i=INV.findIndex(S=>S&&S.k===k); INV[i]=null; invChanged(); CF.L.push({id:'prueba', s:[{k,n:1}]});
      o.chest=shopCardState(it('es_globo')).st; shopPick(it('es_globo')); o.note=ui('toast').textContent; CF.L.pop(); o.lost=shopCardState(it('es_globo')).st;
      for(let j=0;j<INV_N;j++) INV[j]={k:'mi:carbon',n:99}; invChanged(); const c0=coins; shopPick(it('es_paraguas')); ui('shopBuyBtn').click(); o.full=[coins===c0, wardrobe.own.includes('es_paraguas'), ui('toast').textContent];
      INV[3]=null; invChanged(); ui('shopBuyBtn').click(); o.room=[coins===c0-200, INV[3] && INV[3].k]; closeShop(); return JSON.stringify(o); })()"""))
    ok(s['chest']=='En tu cofre ✓' and 'cofre' in s['note'] and s['lost'].startswith('Tuyo'), 'un objeto especial guardado en un cofre: la tienda dice «En tu cofre ✓»', s)
    ok(s['full'][0] and not s['full'][1] and 'haz espacio' in s['full'][2] and s['room']==[True,'es:paraguas'], 'con el inventario lleno no lo compras ni te cobra («haz espacio primero»); al hacer espacio, sí', s)
    # v289: los botones de arriba del mapa no se enciman (con las letras del juego, en los dos idiomas); los botones dorados muy pegados se juntan
    ov=[]
    for lg in ['es','en']:
      for sp in [False,True]:
        ov.append(json.loads(await ev("""(async()=>{ I18N.set('%s'); if(state!=='play') startGame(); if(mapWrap.hidden) openMapBtn(); spmSet(%s); await new Promise(r=>setTimeout(r,300)); drawMap(true); const B=[...document.querySelectorAll('#mapTop button')].filter(e=>!e.hidden).map(e=>e.getBoundingClientRect()).filter(r=>r.width>0); let o=0; for(let i=0;i<B.length;i++) for(let j=i+1;j<B.length;j++){ const a=B[i], c=B[j]; if(a.left<c.right-1 && c.left<a.right-1) o++; } return JSON.stringify([o, B.every(r=>r.right<=innerWidth+1 && r.left>=-1), B.length]); })()"""%(lg,'true' if sp else 'false'))))
    await ev("I18N.set('es'); spmSet(false); mapView.z=1; drawMap(true); 1")
    cl=json.loads(await ev("(()=>{ const c=mapClusters[0]; if(!c) return JSON.stringify(null); const z0=mapView.z, n=c.L.length; mapGesture=null; const p=placeAt(c.x,c.y,true); const r=[n, !!(p&&p.cl)]; if(p&&p.cl){ const [mx,my]=fromScreen(c.x,c.y); mapView.z=Math.min(MAP_ZMAX,mapView.z*2.6); mapView.cx=mx; mapView.cy=my; clampView(); drawMap(true); r.push(mapView.z>z0); } closeMap(); return JSON.stringify(r); })()"))
    ok(all(o[0]==0 and o[1] and o[2]>=2 for o in ov) and cl and cl[0]>1 and cl[1] and cl[2], 'en el mapa los botones de arriba no se enciman (español e inglés, isla y espacio); los botones dorados muy pegados se juntan en uno con número y al tocarlo se acerca', [ov,cl])
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
