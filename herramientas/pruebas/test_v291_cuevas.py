# v291 (ronda F): cuevas en los planetas. De 0 a 4 por planeta (iguales para todos): entradas en laderas y huecos en el suelo
# (chicos, medianos con rampa en espiral y enormes con escalones), que siempre se bajan y se suben a pie. Adentro: estilo de su bioma,
# cristales, hongos que brillan, bichitos y un cofre diario (monedas; a veces estrella fugaz, geoda o el gorro de hongo brillante).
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
      window.__solo=()=>{ let n=0; pcvSoloRender(()=>{ renderer.info.reset(); renderer.render(spaceScene,camera); n=renderer.info.render.calls; }); return n; };
      window.__all=()=>{ const L=[]; for(let i=-4;i<=4;i++) for(let j=-4;j<=4;j++) for(let k=-4;k<=4;k++){ const P=planetAt(i,j,k); if(P) L.push(P); } return L; };
      window.__cave=(ty,f)=>{ for(const P of __all()){ if(P.R<6000||P.R>60000) continue; surfPrep(P); if(f && !f(P)) continue; const c=pcvList(P).find(c=>c.ty===ty); if(c){ pcvPrep(c,makeSurf(P)); c.S=null; if(!c.off) return {P,c}; } } return null; };
      window.__at=(P,d)=>{ if(SP.on) exitSpace(true); ATM.k=0; ATM.ph=''; enterSpace('walk',{P,d}); __run(.5); return SURF.S; };
      window.__rim=(c,k)=>{ const a=c.A*k; return c.m.clone().multiplyScalar(Math.cos(a)).addScaledVector(c.e1,Math.sin(a)).normalize(); }; return 1; })()""")
    # 1. cuántas y de qué tipo; iguales para todos; los enormes solo en planetas grandes
    a=json.loads(await ev("""JSON.stringify((()=>{ const L=__all().filter(P=>!P.home), cnt=[0,0,0,0], per=[0,0,0,0,0]; let bigBad=0, same=true;
      for(const P of L){ surfPrep(P); const c=pcvList(P); per[Math.min(4,c.length)]++; c.forEach(x=>{ cnt[x.ty]++; if(x.ty===2 && P.R<8000) bigBad++; }); }
      for(const P of L.slice(0,40)){ const A=pcvList(P).map(c=>c.key+c.ty+c.m.toArray().map(v=>v.toFixed(5))).join(); delete P.cvL; const B=pcvList(P).map(c=>c.key+c.ty+c.m.toArray().map(v=>v.toFixed(5))).join(); if(A!==B) same=false; }
      return {n:L.length, cnt, per, bigBad, same, max:Math.max(...L.map(P=>pcvList(P).length))}; })())"""))
    ok(all(c>20 for c in a['cnt']) and all(x>20 for x in a['per']) and a['max']<=4 and a['bigBad']==0 and a['same'], 'cuevas: de 0 a 4 por planeta, de los 4 tipos (ladera, chico, mediano, enorme), iguales para todos', a)
    # 2. los huecos se bajan y se suben a pie (sin paredes de 90°)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; const q=new THREE.Vector3();
      const slope=(P,c,pts)=>{ const S=makeSurf(P); let mx=0; for(let i=1;i<pts.length;i++){ const h0=surfSR(S,pts[i-1]), h1=surfSR(S,pts[i]), dd=pts[i-1].angleTo(pts[i])*P.R; if(dd>1e-3) mx=Math.max(mx,Math.abs(h1-h0)/dd); } return mx; };
      const radial=(P,c,ang)=>{ const pts=[]; const e=c.e1.clone().applyAxisAngle(c.m,ang); for(let r=0;r<=1.05;r+=.5/c.Rm) pts.push(c.m.clone().multiplyScalar(Math.cos(r*c.A)).addScaledVector(e,Math.sin(r*c.A)).normalize()); return pts; };
      { const {P,c}=__cave(0); o.chico=Math.max(...[0,1,2,3].map(k=>slope(P,c,radial(P,c,k*1.57)))).toFixed(2); }
      { const {P,c}=__cave(2); o.enorme=Math.max(...[0,1,2,3].map(k=>slope(P,c,radial(P,c,k*1.57)))).toFixed(2); o.Rm=Math.round(c.Rm); }
      { const {P,c}=__cave(1), pts=[]; // la rampa en espiral: de la orilla al fondo siguiendo el centro de la rampa
        const N=c.N; for(let u=0;u<=N;u+=1/(c.Rm*3)){ const ph=u%1, k=Math.floor(u), s=k+ph+.3, r=1-s*.8/N; if(r<.2) break; const th=ph*Math.PI*2; const e=c.e1.clone().multiplyScalar(Math.cos(th)).addScaledVector(c.e2,Math.sin(th)); pts.push(c.m.clone().multiplyScalar(Math.cos(r*c.A)).addScaledVector(e,Math.sin(r*c.A)).normalize()); }
        o.rampa=slope(P,c,pts).toFixed(2); o.pared=Math.max(...[0,1,2].map(k=>slope(P,c,radial(P,c,.4+k*2)))).toFixed(2); const S=makeSurf(P); o.hondo=Math.round(surfSR(S,pts[0])-surfSR(S,pts[pts.length-1])); o.D=Math.round(c.D); }
      return o; })())"""))
    ok(float(a['chico'])<1.6 and float(a['enorme'])<1.6 and float(a['rampa'])<.8 and float(a['pared'])<4 and a['hondo']>a['D']*.6, 'los huecos se bajan y se suben caminando: el chico y el enorme con orillas suaves, el mediano con rampa en espiral; ninguna pared recta', a)
    # 3. caminando: del borde del hueco chico a la boca (entras) y de la boca a la orilla (sales caminando)
    a=json.loads(await ev("""JSON.stringify((()=>{ const {P,c}=__cave(0,P=>{ const c=pcvList(P).find(c=>c.ty===0); if(!c) return false; const S=makeSurf(P), q=__rim(c,1.5); return dryNear(S,q).angleTo(q)*P.R<8; }); const S=__at(P,__rim(c,1.5));   /* (v316: una con la orilla seca y pareja, para llegar caminando) */ __run(.6); pcvPrep(c,S); const to=c.l.clone().add(S.c).sub(SP.pos); to.addScaledVector(SP.up,-to.dot(SP.up)).normalize(); SP.camFwd.copy(to); SP.face.copy(to);
      const mira=()=>{ const t=c.l.clone().add(S.c).sub(SP.pos); t.addScaledVector(SP.up,-t.dot(SP.up)); if(t.length()>.3) SP.camFwd.copy(t.normalize()); }; stick.y=-1; let n=0; __run(15,()=>{ n++; mira(); return !!PCV.tr || !!PCV.in; });   /* (va corrigiendo el rumbo, como un jugador) */ stick.y=0; const o={entra:n}; __run(1); o.dentro=!!PCV.in; o.hud=document.getElementById('spTxt').textContent; o.calls=__solo(); o.full=__draw();
      const acts=spaceActions(); o.b=acts[1]&&acts[1].label; o.ib=acts[1]&&pactIcon(acts[1]); acts[1].run(); __run(1.2); o.afuera=!PCV.in; o.sun=spSun.intensity; o.dist=Math.round(SP.pos.distanceTo(c.l.clone().add(S.c)));
      // de la boca hacia afuera, caminando
      SP.pos.copy(S.c).addScaledVector(c.m,surfR(S,c.m)); PCV.cool=99; SP.camFwd.copy(c.e1); SP.face.copy(c.e1); const h0=SP.pos.distanceTo(S.c); stick.y=-1; let m=0; __run(15,()=>{ m++; return SP.pos.distanceTo(c.l.clone().add(S.c))>c.Rm*1.05; }); stick.y=0; o.sale=m; o.sube=Math.round(SP.pos.distanceTo(S.c)-h0); PCV.cool=0; return o; })())"""))
    ok(a['entra']<200 and a['dentro'] and '🕳' in a['hud'] and a['b']=='Salir de la cueva' and a['ib']=='arriba' and a['afuera'] and abs(a['sun']-1.15)<.01 and a['sale']<300 and a['sube']>2,
       'hueco chico: bajas caminando a la boca y entras; adentro «Salir de la cueva» (flecha arriba) te deja en la orilla; y del fondo sales caminando', a)
    # 4. adentro: estilo del bioma, cristales, hongos, bichitos, la luz de la salida; no te sales por las paredes; dibuja poquito
    a=json.loads(await ev("""JSON.stringify((()=>{ const out={}; for(const t of ['hielo','lava','gomita','luciernagas']){ const r=__cave(0,P=>P.type===t)||__cave(1,P=>P.type===t)||__cave(3,P=>P.type===t)||__cave(2,P=>P.type===t); if(!r){ out[t]='sin'; continue; }
        const {P,c}=r; const S=__at(P,__rim(c,3)); pcvPrep(c,S); pcvEnter(c); __run(1.2); const g=PCV.ig; let cry=0, glow=0, crit=c.cr.length; g.traverse(q=>{ if(q.isInstancedMesh && q.geometry===PCV_G.oct) cry=q.count; if(q.isInstancedMesh && q.geometry===sphereG) glow=q.count; });
        stick.y=-1; __run(8); stick.y=0; const l=g.worldToLocal(SP.pos.clone()), r2=Math.hypot(l.x,l.z), lim=c.rw(Math.atan2(l.z,l.x));
        out[t]={cry, glow, crit, col:'#'+pcvPal(P).cry[0].clone().convertLinearToSRGB().getHexString(), adentro:r2<lim, piso:Math.abs(l.y-c.fh(l.x,l.z))<.3, calls:__solo()}; pcvExit(); __run(1); }
      return out; })())"""))
    vals=[v for v in a.values() if isinstance(v,dict)]
    ok(len(vals)>=3 and all(v['cry']>=18 and v['glow']>=8 and v['adentro'] and v['piso'] and v['calls']<90 for v in vals) and len(set(v['col'] for v in vals))==len(vals),
       'adentro: cada cueva con los colores de su bioma, cristales, hongos que brillan y bichitos; caminas sobre su piso sin salirte; dibuja poquito', a)
    # 5. el cofre del día: monedas siempre, y a veces estrella, geoda o el gorro; solo una vez al día por cueva
    a=json.loads(await ev("""JSON.stringify((()=>{ const {P,c}=__cave(1); const S=__at(P,__rim(c,3)); pcvPrep(c,S); pcvEnter(c); __run(1.2); const w=c.chest.getWorldPosition(new THREE.Vector3()); SP.pos.copy(w).addScaledVector(SP.up,0); __run(.3);
      const acts=spaceActions(), o={lab:acts[0]&&acts[0].label, ic:acts[0]&&pactIcon(acts[0])}; const c0=coins; o.hud0=document.getElementById('spTxt').textContent; acts[0].run(); __run(.5); o.hud1=(renderSpaceHud(true),document.getElementById('spTxt').textContent); o.coins=coins-c0; o.lid=+c.lid.rotation.x.toFixed(2); o.again=spaceActions()[0].label;
      const N=6000; let st=0, ge=0, go=0, mn=1e9, mx=0; for(let i=0;i<N;i++){ const r=pcvRoll(); st+=r.star; ge+=r.geoda; go+=r.gorro; mn=Math.min(mn,r.coins); mx=Math.max(mx,r.coins); } o.p=[+(st/N).toFixed(3),+(ge/N).toFixed(3),+(go/N).toFixed(3)]; o.mn=mn; o.mx=mx;
      const sv=pcvSave(); sv.o=['x1','x2','x3','x4','x5']; o.lim=spaceActions()[0].label; const c1=coins; pcvOpenChest(); o.lim2=coins-c1; sv.o=[];
      pcvExit(); __run(1); return o; })())"""))
    ok(a['lab']=='Abrir cofre' and a['ic']=='caja' and 20<=a['coins']<=60+100+30 and a['again']=='Cofre vacío (vuelve mañana)' and a['lid']<-1 and a['hud0'].endswith('📦 0/5') and a['hud1'].endswith('📦 1/5') and a['lim']=='Ya abriste tus 5 cofres de hoy (vuelve mañana)' and a['lim2']==0 and a['mn']==20 and a['mx']==60 and abs(a['p'][0]-.25)<.03 and abs(a['p'][1]-.125)<.025 and abs(a['p'][2]-.05)<.015,
       'cofre del día (5 al día en total): 20 a 60 monedas; 1 de cada 4 estrella fugaz, 1 de cada 8 geoda, 1 de cada 20 el gorro; una vez al día por cueva', a)
    # 6. el gorro de hongo brillante (solo se gana) y la geoda (100 monedas, Topo y Michi)
    a=json.loads(await ev("""JSON.stringify((()=>{ const it=SHOP_BY.gh_hongo; wardrobe.own=wardrobe.own.filter(x=>!PCV_HATS.includes(x)); const o={k:it&&it.k, oculto:PCV_HATS.every(k=>SHOP_BY[k] && !diShopVis(SHOP_BY[k])), hk:PCV_HATS.slice(1).map(k=>SHOP_BY[k].hk)}; o.gana=pcvGiveHat(); o.tuyo=PCV_HATS.every(k=>wardrobe.own.includes(k)); o.puesto=wardrobe.eq.hat==='gh_hongo'; o.visible=diShopVis(it); o.otra=pcvGiveHat();
      o.avatares=[['av_chibi','chat','rg2_hongobr'],['av_amigu','ahat','arg_hongobr'],['av_cubo','khat','krg_hongobr']].map(([b,s2,id])=>{ const eq={...wardrobe.eq, body:b, [s2]:id}; try{ applyOutfit(plush,eq); return true; }catch(e){ return e.message; } }); applyOutfit(plush,wardrobe.eq);
      o.geoda=[ITEMS.geoda.sell, itStack('geoda'), /svg/.test(ITEMS.geoda.icon), itModel('geoda').children.length>0, stnSell.toString().includes("'geoda'"), renderMineOv.toString().includes("'geoda'"), IT_SELL_WHO.geoda===IT_SELL_WHO.polvo]; return o; })())"""))
    ok(a['k']=='mushglow' and a['oculto'] and a['hk']==['hongobr']*3 and a['gana'] and a['tuyo'] and a['puesto'] and a['visible'] and a['otra']==False and a['avatares']==[True]*3 and a['geoda'][0]==100 and all(a['geoda'][1:]), 'gorro de hongo brillante para los 4 avatares (escondido en la tienda hasta ganarlo; al ganarlo se te pone) y geoda (100 monedas, con el Topo y el Michi)', a)
    # 7. desde el espacio: los huecos enormes se ven como manchas oscuras; ladera: su entrada de roca
    a=json.loads(await ev("""JSON.stringify((()=>{ const {P,c}=__cave(2); surfPrep(P); const col=new THREE.Color(), col2=new THREE.Color(), d=c.m, e=__rim(c,1.6); groundColor(P,d,surfBase(P,d),-1e9,0,0,col,1,true); groundColor(P,e,surfBase(P,e),-1e9,0,0,col2,1,true);
      const L=x=>x.r+x.g+x.b; const r={oscuro:+(L(col)/L(col2)).toFixed(2)}; const h=__cave(3); const S=__at(h.P,h.c.m.clone().multiplyScalar(1).addScaledVector(h.c.f,20/h.P.R).normalize()); __run(1); r.ladera=!!pcvList(S)[h.c.n].vis; r.hint=PCV.hint?Math.round(PCV.hint.dist):-1; EV.hud=''; __toff=0; r.hud=evHudTxt(SURF.S); return r; })())"""))
    ok(a['oscuro']<.6 and a['ladera'] and 0<=a['hint']<60, 'los huecos enormes se ven oscuros desde el espacio; la entrada de ladera se ve y la barra te señala la cueva cercana', a)
    # 9. (v292) en la cueva la aurora no da monedas (no la ves); el planeta dorado cambia a medianoche de cada quien
    a=json.loads(await ev("""JSON.stringify((()=>{ const r=__cave(0,P=>P.type==='hielo')||__cave(1,P=>P.type==='hielo')||__cave(3,P=>P.type==='hielo'); const {P,c}=r; const RN=Date.now; let off=60-evWin(P,EV_AUR,53).x; Date.now=()=>RN()+off*1000;
      const S=__at(P,__rim(c,3)); pcvPrep(c,S); pcvEnter(c); __run(1.2); const sv=evLoad(); sv.au={d:'',k:[]}; const c0=coins; __run(7,()=>{ SP.vel.set(0,0,0); }); const o={cueva:!!PCV.in, aurora:!!(EV.aw&&EV.aw.on), monedas:coins-c0}; pcvExit(); __run(1); Date.now=RN;
      const d=new Date(); o.dia=evDay()===Math.floor((d.getTime()-d.getTimezoneOffset()*60000)/864e5); return o; })())"""))
    ok(a['cueva'] and a['aurora'] and a['monedas']==0 and a['dia'], 'adentro de la cueva la aurora no da monedas; el planeta dorado cambia a medianoche', a)
    # 10. (v292) aterrizar encima de la boca no te mete a la cueva (solo caminando); el cofre es sólido; gemelos con nombre distinto; pixel art en el espacio
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; const r=__cave(0); const S=__at(r.P,r.c.m.clone()); __run(2); o.alAterrizar=!!(PCV.in||PCV.tr); const ac=spaceActions(); o.boton=ac[0]&&ac[0].label;
      pcvPrep(r.c,S); pcvEnter(r.c); __run(1.3); const c=PCV.in, w=c.chest.getWorldPosition(new THREE.Vector3()); const to=w.clone().sub(SP.pos); to.addScaledVector(SP.up,-to.dot(SP.up)).normalize(); SP.camFwd.copy(to); SP.face.copy(to); stick.y=-1; let mn=1e9; __run(3,()=>{ mn=Math.min(mn,SP.pos.distanceTo(w)); return mn<1.2 && SP.pos.distanceTo(w)>mn+.01; }); stick.y=0; __run(.3); o.cofreDist=+mn.toFixed(2); o.abre=(spaceActions()[0]||{}).label;
      settings.vstyle='pixel'; applySettings(); spaceCamera(1); spDepth(); let n=0; pcvSoloRender(()=>{ renderer.info.reset(); if(vsOn()) vsRender(spaceScene,camera); n=renderer.info.render.calls; }); o.pixelCueva=n; pcvExit(); __run(1); spaceCamera(1); spDepth(); renderer.info.reset(); if(vsOn()) vsRender(spaceScene,camera); o.pixelPlaneta=renderer.info.render.calls; settings.vstyle='peluche'; applySettings();
      const L=__all(), by={}; for(const P of L) by[P.name]=(by[P.name]||0)+1; o.repetidos=Object.values(by).filter(v=>v>1).length; o.planetas=L.length; return o; })())"""))
    ok(not a['alAterrizar'] and a['boton']=='Entrar a la cueva' and a['cofreDist']>=.95 and a.get('abre') in ('Abrir cofre','Cofre vacío (vuelve mañana)') and a['pixelCueva']>15 and a['pixelPlaneta']>15 and a['repetidos']<=5,
       'aterrizar encima de la boca no te mete (sale el botón); el cofre es sólido; el pixel art se ve en el espacio; los planetas gemelos tienen nombre distinto', a)
    # 8. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=['Cofres del espacio abiertos: 3/5','Entrar a la cueva','Salir de la cueva','Abrir cofre','Cofre vacío (vuelve mañana)','¡Cofre abierto!','Geoda','Gorro de hongo brillante','🕳 Cueva','Cueva en'].map(t=>txl(t)); I18N.set('es'); return r; })())"""))
    ok(a==['Space chests opened: 3/5','Enter the cave','Leave the cave','Open chest','Empty chest (come back tomorrow)','Chest opened!','Geode','Glowing mushroom hat','🕳 Cave','Cave on'], 'en inglés', a)
    e=[x for x in errs if 'WebGL' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    await b.close()
asyncio.run(m())
