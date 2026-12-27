# v295: árboles de frutas (Isla Selva) y de dulces (Isla Dulce): las frutas brillan; «Sacudir el árbol» lo mece y las frutas caen al piso;
# se juntan caminando sobre ellas (si no, se van); el árbol vacío muestra un relojito; el tiempo se guarda. El Tucán y el cubito te dan la pista.
import asyncio, re, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, cons:'siempre', wxMsg:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__SH=s=>{ const t=Date.now()/1000, x=t%1800; SHW.off=-(x-s)*1000; }; __SH(1200); return 1; })()""")
    r=json.loads(await ev("""(()=>{ const o={}; player.pos.set(JI.x,terrainH(JI.x,JI.z)+1,JI.z); for(let k=0;k<6;k++) __run(.5);
      o.ji=JI_FRUITS.every(F=>F.root && F.glow); const F=JI_FRUITS.find(f=>f.k==='mango'); F.until=0; const [px,pz]=[F.x+1.5,F.z+1.5]; player.pos.set(px,terrainH(px,pz),pz); __run(.3);
      const a0=(jiActions()||[]).map(a=>a&&a.label); o.btn=a0; o.icon=pactIcon({label:'Sacudir el árbol'}); o.glowOn=F.glow.visible && F.g.visible;
      const m0=invCount('fr:mango'); tfShake(F); __run(.2); o.sway=Math.abs(F.sway.rotation.x)+Math.abs(F.sway.rotation.z)>.001; o.n=TF.items.length; o.hid=!F.g.visible && !F.glow.visible;
      const a1=tfAction(F)[0]; o.wait=[a1.label, !!a1.disabled]; __run(2.5); o.rest=TF.items.every(I=>I.rest && I.m.position.y>=terrainH(I.m.position.x,I.m.position.z)); o.dist=TF.items.map(I=>+Math.hypot(I.m.position.x-F.x,I.m.position.z-F.z).toFixed(1));
      o.lbl=TF.lbl && TF.lbl.s.visible && /^\\d:\\d\\d$/.test(TF.lbl.txt);
      const I0=TF.items[0]; player.pos.set(I0.m.position.x,I0.m.position.y,I0.m.position.z); __run(.1); o.got=[invCount('fr:mango')-m0, TF.items.length];
      TF.items[0].age=TF.LIFE+1; __run(.05); o.gone=TF.items.length;
      o.saved=JSON.parse(localStorage.getItem('mundoPelucheArboles')||'{}')[F.id]===F.until; TF.save=null; o.reload=tfSaveGet()[F.id]===F.until;
      player.pos.set(F.x+40,terrainH(F.x+40,F.z),F.z); __run(.1); o.lblFar=!TF.lbl.s.visible;
      const V=JI2.tucan; for(const k of ['coco','mango','platano']) invTake('fr:'+k,invCount('fr:'+k)); V.near=false; V.waveCD=0; const fx=V.x+Math.sin(V.ry)*3, fz=V.z+Math.cos(V.ry)*3; player.pos.set(fx,terrainH(fx,fz),fz); __run(.2); o.hint=ui('toast').textContent;
      return JSON.stringify(o); })()"""))
    ok(r['ji'] and r['glowOn'] and 'Sacudir el árbol' in str(r['btn']) and r['icon']=='sacudir', 'Isla Selva: los 11 árboles brillan; junto a uno sale «Sacudir el árbol» con su ícono nuevo', r)
    ok(r['sway'] and r['n']==5 and r['hid'] and r['wait'][1] and re.match(r'^Vuelven en (5:00|4:5\d)$',r['wait'][0]), 'al sacudirlo se mece, caen 5 mangos, el árbol queda vacío y el botón dice cuánto falta («Vuelven en 5:00»)', r)
    ok(r['rest'] and all(.4<d<4 for d in r['dist']) and r['lbl'], 'las frutas caen al piso alrededor del árbol (no lo atraviesan) y sale el relojito junto al tronco', r)
    ok(r['got'][0]>=1 and sum(r['got'])==5 and r['gone']==r['got'][1]-1 and r['saved'] and r['reload'] and r['lblFar'], 'se juntan caminando sobre ellas; si no, se van; el tiempo se guarda (aunque cierres el juego); de lejos no hay relojito', r)
    ok('Sacude los árboles de fruta' in r['hint'], 'el Tucán te da la pista al acercarte sin frutas', r)
    d=json.loads(await ev("""(()=>{ const o={}; for(const I of TF.items.slice()){ I.age=TF.LIFE+1; } __run(.05); player.pos.set(DI.x,terrainH(DI.x,DI.z)+1,DI.z); for(let k=0;k<6;k++) __run(.5);
      o.di=DI_CTREES.every(T=>T.root && T.glow); const T=DI_CTREES.find(t=>t.k==='algodon'); T.until=0; tfShake(T); __run(3); o.n=TF.items.length; o.far=TF.items.every(I=>Math.hypot(I.m.position.x-T.x,I.m.position.z-T.z)>1.5);
      const k=INV.length; for(let i=0;i<INV.length;i++) if(!INV[i]) INV[i]={k:'du:chicle',n:ITEMS['du:chicle'].max||99}; invChanged(); const c0=invCount('du:algodon'); const I0=TF.items[0]; player.pos.set(I0.m.position.x,I0.m.position.y,I0.m.position.z); __run(.1);
      o.full=[invCount('du:algodon')-c0, TF.items.length, ui('toast').textContent]; I18N.set('en'); o.en=[txl('Sacudir el árbol'), txl('Vuelven en 3:05')]; I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(d['di'] and d['n']==3 and d['far'], 'Isla Dulce: los 10 árboles de dulces brillan; del algodón caen 3 y quedan fuera del arbusto', d)
    ok(d['full'][0]==0 and d['full'][1]==3 and 'inventario está lleno' in d['full'][2], 'con el inventario lleno no se junta (se queda en el piso y te avisa)', d)
    ok(d['en']==['Shake the tree','Back in 3:05'], 'en inglés', d)
    ok(not errs, 'sin errores en la página', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
