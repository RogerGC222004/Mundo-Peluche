# v318 (optimización, 26 dic): ronda 5. La carga por partes (la barra avanza, se puede tocar mientras tanto) y menos memoria: letreros que se pintan cuando hacen falta y figuras iguales compartidas
import os,json
AQ=os.path.dirname(os.path.abspath(__file__)); _s=open(os.path.join(AQ,'test_v318_ligero.py')).read(); exec(_s[:_s.index("async def m():")])
SEM="<script>{ let s=12345; Math.random=()=>{ s=(s*1664525+1013904223)>>>0; return s/4294967296; }; } window.__EV=[]; window.__EN=[]; %s</script>"
HUELLA=r"""(()=>{ let h=0; const m=v=>{ h=(Math.imul(h,31)+Math.round((v||0)*100))|0; }; for(const o of obstacles){ m(o.x); m(o.z); m(o.r); m(o.top); } let q=0, t=0; scene.traverse(o=>{ if(o.isMesh && o.geometry.userData.quieta){ q++; t+=o.geometry.index.count; } }); return [obstacles.length,h,TELEPORTS.length,critters.length,q,t,TEX_IA_REG.length]; })()"""
async def carga(p,partes,op):
  h='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+SEM%('window.__porPartes=true;' if partes else '')+open(JUEGO).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1).replace("\ntry{ geoComparte(scene); }","\nwindow.__H="+HUELLA+";\ntry{ geoComparte(scene); }",1).replace("    step(txt,frac){","    step(txt,frac){ __EV.push([performance.now(),frac,txt]);",1)
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":330,"height":150},locale='es-MX',has_touch=True,is_mobile=True); errs=[]
  pg.on("pageerror",lambda e:errs.append(str(e)[:300])); pg.on("console",lambda m:errs.append(m.text[:200]) if m.type=='warning' and 'Error' in m.text else None)
  await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({'qDef':1,'weather':False,'cons':'nunca',**op}))
  async def r(r):
    u=r.request.url
    if u.startswith("https://test.local"): await r.fulfill(body=h.encode(),content_type="text/html; charset=utf-8")
    elif "three" in u: await r.fulfill(body=REAL,content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*",r); await pg.goto("https://test.local/",timeout=120000); n=0; vis=0
  while not await pg.evaluate("!!(window.__LD&&(__LD.done||__LD.failed))"):
    if partes and await pg.evaluate("!!(window.__LD&&__LD.arma)"):
      n+=1; await pg.evaluate("dispatchEvent(new Event('resize')); document.dispatchEvent(new Event('visibilitychange')); dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',code:'Escape'}));"); await pg.touchscreen.tap(160,70)
    await pg.wait_for_timeout(120)
  await pg.wait_for_timeout(1500); ev=lambda s: pg.evaluate("s=>__T.ev(s)",s); return b,pg,ev,errs,n
async def m():
  async with async_playwright() as p:
    b,pg,ev,errs,_=await carga(p,False,{'quality':'low'}); A=await ev('__H'); await b.close()
    b,pg,ev,errs,n=await carga(p,True,{'quality':'low'}); B=await ev('__H'); E=await pg.evaluate("__EV"); r=await pg.evaluate("[__LD.done,__LD.failed,__LD.pausas,__LD.arma,/native code/.test(Function.prototype.toString.call(setTimeout))||setTimeout.name,/native code/.test(Function.prototype.toString.call(requestAnimationFrame))]")
    ok(r[0] and not r[1] and r[2]>=8 and not r[3] and r[5],'carga por partes: termina, con descansos, y los relojes quedan como siempre',r); ok(n>=3 and not errs,'tocar, girar la pantalla o usar el teclado mientras carga no rompe nada',(n,errs[:3]))
    fr=[e[1] for e in E]; tx=[e[2] for e in E if e[2]]; ok(all(b>=a for a,b in zip(fr,fr[1:])) and len([x for x in fr if x<.66])>=8 and len(tx)>=10,'la barra avanza siempre hacia adelante, con su texto',(len(fr),tx)); ok(A==B,'el mundo queda idéntico al armado de corrido',(A,B))
    ok(await ev("ui('loader')===null || document.getElementById('loader').classList.contains('out')") and await ev("camera.aspect.toFixed(2)===(innerWidth/innerHeight).toFixed(2)"),'al terminar se quita la pantalla de carga y la cámara tiene la forma de la pantalla')
    await ev(PRE); J=lambda s: ev("(()=>{ %s })()"%s)
    # letreros
    r=await J("""const L=[]; scene.traverse(o=>{ const t=o.material&&o.material.map; if(ltrDe(t)) L.push([o,t]); }); const E=new Set(L.map(x=>x[1].source.luego)); const S=[...E].filter(e=>!e.c&&!e.sub&&e.ia[0]==='felt'&&e.w===512); const e=S[0], n0=LTR.n; const c=e.T[0].image, d=c.getContext('2d').getImageData(0,0,e.w,e.h).data; let k=0; for(let i=0;i<d.length;i+=4) if(d[i]+d[i+1]+d[i+2]<420) k++; const w=[c.width,c.height,LTR.n-n0]; const otra=e.T[0].clone(); const s=[otra.source!==e.T[0].source, otra.source.luego===e, otra.image===c]; const v=e.T.map(t=>t.version); lienzoNuevo(e); return [E.size,S.length,w,k,s,e.c===null,e.T.every((t,i)=>t.version===v[i]+1),imgTxt(otra),imgDe(otra)===e]""")
    ok(r[0]>=60 and r[1]>=20 and r[2]==[512,r[2][1],1] and r[3]>300 and r[4]==[True,True,True] and r[5] and r[6] and r[7] and r[8],'los letreros nacen sin pintar, se pintan al pedirlos y sus copias comparten el dibujo',r)
    r=await J("""__va('ar_plat'); const t0=performance.now(); let k=0; while(performance.now()-t0<9000 && !(LTR.M && k>60)){ __F(1); k++; } const E=LTR.M.filter(e=>Math.hypot(e.P[0]-camera.position.x,e.P[2]-camera.position.z)<60); const sub=LTR.M.filter(e=>e.T.some(t=>renderer.properties.get(t).__version===t.version)).length; const t1=performance.now(); while(performance.now()-t1<4500) __F(1); const viv=[...LTR.act].filter(e=>e.sub).length; return [LTR.M.length,E.length,sub,viv,LTR.act.size]""")
    ok(r[0]>=60 and r[2]>=1 and r[3]<=2,'los que se acercan se preparan, y lo ya subido a la tarjeta se suelta',r)
    r=await J("""const e=LTR.M.find(e=>e.ia[0]==='felt'&&e.T[0].source.luego===e), f=()=>{ const d=new Uint32Array(e.T[0].image.getContext('2d').getImageData(0,0,e.w,e.h).data.buffer); let h=0; for(let i=0;i<d.length;i++) h=Math.imul(h^d[i],16777619); return h; }; const L=LTR.M.filter(e=>e.w===512&&e.ia[0]==='felt').slice(0,12); const H=()=>L.map(e=>{ const d=new Uint32Array(e.T[0].image.getContext('2d').getImageData(0,0,e.w,e.h).data.buffer); let h=0; for(let i=0;i<d.length;i++) h=Math.imul(h^d[i],16777619); return h; }); const a=H(); I18N.set('en'); const c=H(); I18N.set('es'); const d=H(); return [L.length,a.filter((x,i)=>x!==c[i]).length,a.every((x,i)=>x===d[i])]"""); ok(r[1]>=6 and r[2],'al cambiar de idioma se repintan, y al regresar quedan igual',r)
    r=await J("""const L=LOTS[0], t=L.tex, h=()=>{ const d=t.image.getContext('2d').getImageData(0,0,512,200).data; return [d[(100*512+30)*4],d[(100*512+30)*4+1],d[(100*512+30)*4+2]].join(); }; const a=h(); lotLabel(L,'Prueba'); const c=h(); lotLabel(L,''); return [a,c,h()]"""); ok(r[0]!=r[1] and r[0]==r[2],'el letrero de un terreno cambia cuando tiene dueño y regresa cuando no',r)
    # carteles de instrucciones
    r=await J("""const o={}; const mide=()=>{ let g=0; scene.traverse(q=>{ const t=q.material&&q.material.map; if(t&&t.__paint&&t.image.width>64) g++; }); return g; }; const esp=ms=>{ const t=performance.now(); while(performance.now()-t<ms) __F(1); }; __va('ar_plat'); esp(2600); o.cerca=mide(); __va('desierto'); esp(1400); o.lejos=mide(); __va('ar_plat'); esp(2600); o.otra=mide(); return o"""); ok(r['cerca']>=1 and r['lejos']==0 and r['otra']>=1,'los carteles de «¿Cómo se juega?» se pintan al acercarte y se sueltan al alejarte',r)
    # figuras iguales
    r=await J("""window.__comp=()=>{ const M=new Map(); scene.traverse(o=>{ const g=o.geometry; if(!g||!g.userData.quieta) return; for(const a of [...Object.values(g.attributes),g.index]){ if(!a) continue; const e=M.get(a)||[0,0]; e[0]++; if(!e[1]){ let h=0; const r=a.array; for(let i=0;i<r.length;i+=3) h=(Math.imul(h,31)+Math.round(r[i]*1000))|0; e[1]=h; } M.set(a,e); } }); return M; }; window.__c0=__comp(); let v=0; for(const [a,e] of __c0) if(e[0]>1) v++; return [GCO.n,+(GCO.b/1e6).toFixed(1),v]"""); ok(r[0]>300 and r[1]>5,'las figuras quietas iguales comparten sus puntos',r)
    r=await J("""for(const id of ['feria','muelle','bosque','meseta','valle','mundo','mina','aero','barrio1','invierno']){ __va(id); __F(12); } const c=__comp(); let mal=0,n=0; for(const [a,e] of __c0) if(c.has(a)){ n++; if(c.get(a)[1]!==e[1]) mal++; } return [n,mal]"""); ok(r[0]>500 and r[1]==0,'y nadie las modifica después de pasear por la isla',r)
    ok(not errs,'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
