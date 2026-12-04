# v291 (ronda D): relieve variado en cada planeta (colinas, cordilleras con cimas, mesetas con barrancos, cañones con río y cráteres,
# mezclados con llanuras; cuánto de cada uno sale de su semilla) y 4 formas nuevas: corazón, diamante, dado y nube.
import asyncio, os, json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes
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
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; };
      window.__all=()=>{ const L=[]; for(let i=-4;i<=4;i++) for(let j=-4;j<=4;j++) for(let k=-4;k<=4;k++){ const P=planetAt(i,j,k); if(P) L.push(P); } return L; }; return 1; })()""")
    # 1. formas nuevas
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=__all(), cnt={}; L.forEach(P=>cnt[P.shape]=(cnt[P.shape]||0)+1); const q=new THREE.Vector3(), R=rngOf(3), bad=[];
      for(const sh of SHAPES_NEW){ const P=L.find(P=>P.shape===sh); for(let i=0;i<3000;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); const k=shapeBase(P,q); if(!(k>.3 && k<2.2)) { bad.push([sh,k]); break; } } }
      const D=L.find(P=>P.shape==='dado'), pip=shapeBase(D,new THREE.Vector3(1,0,0)), near=shapeBase(D,new THREE.Vector3(1,.3,.05).normalize())*Math.hypot(1,.3,.05)/1;
      const H=L.find(P=>P.shape==='corazon'), B=shapeBasis(H), top=shapeBase(H,B.up), bot=shapeBase(H,B.up.clone().negate()), side=shapeBase(H,B.e1), flatK=shapeBase(H,B.e2);
      return {cnt:SHAPES_NEW.map(s=>cnt[s]||0), bad, pip:+pip.toFixed(3), heart:[top,bot,side,flatK].map(v=>+v.toFixed(2)), names:SHAPES_NEW.map(s=>SHAPE_N[s])}; })())"""))
    ok(all(c>=8 for c in a['cnt']) and not a['bad'] and a['pip']<.8 and a['heart'][2]>a['heart'][1]>a['heart'][0] and a['heart'][1]<1 and a['heart'][3]<a['heart'][2] and a['names']==['de corazón','de diamante','de dado','de nube'],
       'formas nuevas: corazón (con su muesca y redondito abajo), diamante, dado (con hoyitos) y nube; salen seguido y sin formas rotas', a)
    # 2. relieve: cada planeta con su mezcla; algunos casi planos; montañas de verdad en los montañosos
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=__all().filter(P=>P.R>5000); let flat=0, multi=0; const q=new THREE.Vector3(), R=rngOf(7); let tall=0, ntall=0; const kinds={hi:0,mo:0,me:0,ca:0};
      for(const P of L){ surfPrep(P); const o=P.rf; if(o.flat) flat++; if(REL_K.filter(k=>o[k]>.4).length>=2) multi++; for(const k of REL_K) if(o[k]>.6) kinds[k]++;
        if(!o.flat && o.mo>.8){ ntall++; let mx=-1e9, mn=1e9; for(let i=0;i<1500;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); const h=reliefAt(P,q); mx=Math.max(mx,h); mn=Math.min(mn,h); } if(mx-mn>o.Hs*1.5) tall++; } }
      return {n:L.length, flat, multi, ntall, tall, kinds, home:HOME.rf===null||!surfPrep(HOME).rf, names:[...new Set(L.map(reliefName))]}; })())"""))
    ok(a['flat']>=a['n']*.05 and a['flat']<=a['n']*.3 and a['multi']>=a['n']*.55 and a['tall']==a['ntall'] and all(v>5 for v in a['kinds'].values()) and a['home'] and len(a['names'])>=5,
       'relieve: casi todos los planetas mezclan varios (colinas, cordilleras, mesetas, cañones), algunos casi planos; la isla no cambia', a)
    # 3. lo de lejos cuadra con lo de cerca; no hay lagos colgados en lo empinado; hay ríos en los cañones
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=__all().filter(P=>P.R>8000 && P.R<50000); const q=new THREE.Vector3(), q2=new THREE.Vector3(), R=rngOf(9); let diff=0, steepWet=0, steep=0, rivers=0;
      for(const P of L.slice(0,25)){ surfPrep(P); const S=makeSurf(P); for(let i=0;i<300;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); const far=surfR(P,q), near=surfSR(S,q); diff=Math.max(diff,Math.abs(far-near)-(P.A+P.M)*1.6);
        q2.copy(q).add(new THREE.Vector3(R()-.5,R()-.5,R()-.5).multiplyScalar(40/P.R)).normalize(); const l1=liquidR(S,q), l2=liquidR(S,q2); if(l1>near+.5 && l2>surfSR(S,q2)+.5){ steep++; if(Math.abs(l2-l1)/(q.angleTo(q2)*P.R)>.25) steepWet++; } } }
      for(const P of L){ const o=P.rf; if(!o.riv || !(o.ca>.5)) continue; for(let i=0;i<20000;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); surfBase(P,q); if(SB_RV>.9){ const S=makeSurf(P); if(liquidR(S,q)>surfSR(S,q)-6){ rivers++; } break; } } }
      return {diff:Math.round(diff), steep, steepWet, rivers}; })())"""))
    ok(a['diff']<=1 and a['steep']>20 and a['steepWet']<=a['steep']*.4 and a['rivers']>=3, 'lo que ves desde el espacio es lo que hay al bajar; el agua de los lagos no se ladea con las montañas (igual que antes); hay ríos en los cañones', a)
    # 4. aterrizar en un planeta montañoso: el cohete busca un lugar plano; caminando no se suben los barrancos
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__all().find(P=>P.R>12000 && P.R<40000 && (surfPrep(P),!P.rf.flat && P.rf.mo>.8 && P.rf.me>.4)); const q=new THREE.Vector3(), q2=new THREE.Vector3(), R=rngOf(5); let best=null, bg=0;
      for(let i=0;i<8000;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); q2.copy(q).add(new THREE.Vector3(R()-.5,R()-.5,R()-.5).multiplyScalar(30/P.R)).normalize(); const g=Math.abs(surfBase(P,q2)-surfBase(P,q))/(q.angleTo(q2)*P.R); if(g>bg && liquidR(P,q)<surfBase(P,q)){ bg=g; best=q.clone(); } }
      enterSpace('walk',{P, d:best}); __run(.5); const S=SURF.S, d=SP.pos.clone().sub(S.c).normalize(); const o={grad:+bg.toFixed(2), flat:flatAt(S,d), dry:surfSR(S,d)>liquidR(S,d), moved:Math.round(d.angleTo(best)*P.R)};
      // caminar hacia arriba del barranco: se detiene
      const up=d.clone(); let hi=null, hd=-1e9; for(let k=0;k<16;k++){ const t=new THREE.Vector3(1,0,0).addScaledVector(up,-up.x).normalize().applyAxisAngle(up,k/16*Math.PI*2); const w=up.clone().addScaledVector(t,25/P.R).normalize(); const h=surfSR(S,w)-surfSR(S,up); if(h>hd){ hd=h; hi=t; } }
      SP.camFwd.copy(hi); const h0=SP.pos.distanceTo(S.c); stick.y=-1; __run(6); stick.y=0; o.climb=Math.round(SP.pos.distanceTo(S.c)-h0); o.slope=Math.round(hd); o.calls=__draw(); exitSpace(true); __run(.3); return o; })())"""))
    ok(a['flat'] and a['dry'] and a['calls']<200, 'en un planeta montañoso llegas a un lugar seco y plano (el cohete no queda chueco)', a)
    # 5. rendimiento: el suelo sigue siendo rápido de calcular
    a=json.loads(await ev("""JSON.stringify((()=>{ const P=__all().find(P=>P.R>15000 && (surfPrep(P),!P.rf.flat)); const S=makeSurf(P), d=new THREE.Vector3(); let n=0; const t0=performance.now(); for(let i=0;i<60000;i++){ d.set(Math.sin(i),Math.cos(i*1.3),Math.sin(i*.7)).normalize(); n+=surfSR(S,d); } return {us:+((performance.now()-t0)/60).toFixed(2)}; })())"""))
    ok(a['us']<4, 'el suelo con relieve se calcula rápido (microsegundos por punto)', a)
    # 6. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=['de corazón','de diamante','de dado','de nube','montañoso','con mesetas y barrancos','con cañones','casi plano'].map(t=>txl(t)); I18N.set('es'); return r; })())"""))
    ok(a==['heart-shaped','diamond-shaped','dice-shaped','cloud-shaped','mountainous','with mesas and cliffs','with canyons','almost flat'], 'en inglés', a)
    # 7. los líquidos: como las sustancias del Modo libre (olitas, transparencia y qué tan pesados son)
    a=json.loads(await ev("""JSON.stringify((()=>{ const kinds={}; for(const t of PT_LIST){ const y=STY[t]; if(y && y.lq) kinds[t]=y.lq; } const dn=k=>+Math.max(.12,.95/LIQ_K[k].dn).toFixed(2);
      const P=__all().find(P=>P.type==='bosque'&&P.R>8000), m=liquidMat(makeSurf(surfPrep(P))); return {kinds, agua:dn('agua'), miel:dn('espeso'), lodo:dn('lodo'), merc:dn('mercurio'), spd:[LIQ_K.agua.spd,LIQ_K.espeso.spd,LIQ_K.lodo.spd], shader:!!m.onBeforeCompile, heart:[HEART_R[64],HEART_R[16]].map(v=>+v.toFixed(2))}; })())"""))
    ok(a['kinds']['bosque']=='agua' and a['kinds']['pan']=='espeso' and a['kinds']['hongos']=='slime' and a['kinds']['pantano']=='lodo' and a['kinds']['metal']=='mercurio' and a['kinds']['lava']=='lava' and len(a['kinds'])==22
       and a['agua']>a['miel']>a['lodo']>a['merc'] and a['spd'][0]>a['spd'][1] and a['shader'] and a['heart'][0]<1.0,
       'líquidos: cada planeta con el suyo (agua, leche, espeso, slime, lodo, lava, mercurio) con olitas; más pesado = flotas más arriba, más espeso = más lento; el corazón redondito abajo', a)
    e=[x for x in errs if 'WebGL' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
