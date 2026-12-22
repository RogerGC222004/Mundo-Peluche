# v315 (revisión completa): lo que las otras pruebas no miraban.
#  A) los ojitos saltones no se pierden aunque la mascota o el animalito pase mucho rato escondido (viajando, en coche o en el espacio)
#  B) las fotos: primero las que se ven, esperan si la ventana está cerrada, y no sueltan la figura de una criatura que anda viva
#  C) los peces iguales comparten figura y ojitos: pescar y pescar no guarda nada de más; al cerrar el libro se sueltan sus cuadritos
#  D) el tamaño de las pieles con huesitos (en reposo) sí cubre a la mascota mientras se mueve
#  E) el cohete que llamas se estaciona del lado seco  ·  F) las fichas de las criaturas, bien escritas en español y completas en inglés
#  G) en el espacio, lo de la isla que solo es dibujo descansa, y al regresar todo sigue
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":780,"height":360}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000)
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=120000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1200)
    await ev(r"""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(n,d=.033)=>{ for(let i=0;i<n;i++){ const t=(clock.elapsedTime+=d); update(d,t); petsUpdate(d,t); } };
      window.__tipo=(ty,f)=>{ for(let i=-6;i<7;i++) for(let j=-6;j<7;j++) for(let k=-6;k<7;k++){ const P=planetAt(i,j,k); if(P && P.type===ty && P.R<30000 && (!f || f(P))) return P; } return null; }; return 1; })()""")
    # ---- A) los ojitos ----
    a=json.loads(await ev(r"""(()=>{ const o={}; pets.own.push('pt_conejo'); pets.eq='pt_conejo'; __run(8); const R=myPet.inst.P.root, mio=()=>GOOGLY.list.filter(e=>{ let q=e.g; while(q&&q!==R) q=q.parent; return q===R; }); renderer.render(scene,camera); const E=mio(); o.antes=[E.length,GOOGLY.I.w.count,GOOGLY.list.length];
      for(let i=0;i<4600;i++){ R.visible=false; googlyTick(.033); } R.visible=true; __run(3); renderer.render(scene,camera); o.despues=[mio().length,GOOGLY.I.w.count,GOOGLY.list.length];
      // uno que ya no está en la escena sí se quita de la lista, pero se queda con sus ojitos puestos
      const g=new THREE.Group(), n0=GOOGLY.list.length; scene.add(g); googlyEyes(g,.1,.2,.3,.1,{fit:false}); const e=GOOGLY.list[GOOGLY.list.length-1]; g.position.copy(camera.position); renderer.render(scene,camera); const junto=e.w.visible; scene.remove(g); for(let i=0;i<4600;i++) googlyTick(.033); o.fuera=[junto,GOOGLY.list.length===n0,e.w.visible&&e.p.visible]; return JSON.stringify(o); })()"""))
    ok(a['antes'][0]==2 and a['despues'][0]==2 and a['despues'][1]>=2 and a['despues'][2]==a['antes'][2], 'A1 tu mascota (y los animalitos de la isla) conservan sus ojitos después de pasar varios minutos escondidos', a)
    ok(a['fuera'][1] and a['fuera'][2], 'A2 lo que ya no está en el juego se quita de la lista, con sus ojitos puestos', a['fuera'])
    # ---- B) las fotos ----
    c=json.loads(await ev(r"""(async()=>{ const o={}, T=ms=>new Promise(r=>setTimeout(r,ms)), box=document.createElement('div'); box.style.cssText='position:fixed;left:0;top:0;width:300px;height:200px;overflow:auto;z-index:99999'; document.body.appendChild(box); const orden=[], pon=(n,k)=>{ const cv=document.createElement('canvas'); cv.width=30; cv.height=20; cv.style.cssText='display:block;height:60px'; box.appendChild(cv); phIcon2(cv,'prueba'+k,()=>{ orden.push(k); const t=performance.now(); while(performance.now()-t<16); return ''; }); };
      for(let i=0;i<30;i++) pon(i,i); box.scrollTop=1200; for(let i=0;i<8;i++) await T(60); o.primeras=orden.slice(0,3); const n1=orden.length; box.style.display='none'; await T(300); const n2=orden.length; await T(900); o.pausa=orden.length-n2<=1; box.style.display=''; for(let i=0;i<60 && PHQ.length;i++) await T(80); o.todas=orden.length; o.quedan=PHQ.length; box.remove();
      // una criatura viva: su foto no suelta su figura; una que nadie usa, sí
      const P=__tipo('pastel'), L=speciesOf(P), sp=L[0]; const cv=document.createElement('canvas'); cv.width=cv.height=64; document.body.appendChild(cv); cv.style.cssText='position:fixed;left:0;top:0;z-index:99999'; crDibuja(cv,sp,true); enterSpace('walk',{P,d:new THREE.Vector3(.3,.5,.8).normalize()}); __run(60); o.viva=CRP.fig.has(sp.key); const F=CRP.fig.get(sp.key); let suelta=0; if(F) F.g.addEventListener('dispose',()=>suelta++); for(let i=0;i<60 && PHQ.length;i++) await T(60); o.sigue=CRP.fig.get(sp.key)===F && suelta===0 && !!F;
      const Q=__tipo('galleta'), s2=speciesOf(Q)[0], c2=document.createElement('canvas'); c2.width=c2.height=64; c2.style.cssText='position:fixed;left:70px;top:0;z-index:99999'; document.body.appendChild(c2); crDibuja(c2,s2,true); for(let i=0;i<80 && PHQ.length;i++) await T(60); await T(200); const d=c2.getContext('2d').getImageData(0,0,64,64).data; let n=0; for(let i=3;i<d.length;i+=4) if(d[i]>99) n++; o.foto=n; o.nadie=!CRP.fig.has(s2.key); cv.remove(); c2.remove(); return JSON.stringify(o); })()"""))
    ok(min(c['primeras'])>=17 and c['todas']==30 and c['quedan']==0, 'B1 las fotos que tienes a la vista salen primero (y al final salen todas)', c)
    ok(c['pausa'], 'B2 con la ventana cerrada las fotos esperan (no trabajan mientras juegas)', c['pausa'])
    ok(c['viva'] and c['sigue'] and c['nadie'] and c['foto']>200, 'B3 tomarle foto a una criatura que anda viva no suelta su figura; la que nadie usa sí se suelta', c)
    # ---- C) los peces ----
    d=json.loads(await ev(r"""(()=>{ const o={}; exitSpace(true); __run(5); const m=[fishMesh(40,.9),fishMesh(40,.9),fishMesh(40,.3)]; o.igual=m[0].children.every((q,i)=>q.geometry===m[1].children[i].geometry); o.piezas=m.map(q=>q.children.length); const sc=new THREE.Scene(), cam=new THREE.PerspectiveCamera(50,2,.1,50); cam.position.z=4; for(const F of [3,40,85]){ sc.add(fishMesh(F,.9)); } renderer.render(sc,cam); const g0=renderer.info.memory.geometries; for(let k=0;k<40;k++){ sc.clear(); for(const F of [3,40,85]) sc.add(fishMesh(F,k%2?.9:.3)); renderer.render(sc,cam); } o.crece=renderer.info.memory.geometries-g0;
      openFishOv('dex'); fishTab='dex'; renderFishOv(); o.abierto=ui('fishBody').querySelectorAll('canvas').length; closeFishOv(); o.cerrado=ui('fishBody').querySelectorAll('canvas').length; return JSON.stringify(o); })()"""))
    ok(d['igual'] and d['crece']==0 and d['piezas'][2]<=d['piezas'][0], 'C1 los peces iguales comparten figura y ojitos: por más que pesques no se guarda nada de más', d)
    ok(d['abierto']>=110 and d['cerrado']==0, 'C2 al cerrar el libro de peces se sueltan sus cuadritos', d)
    # ---- D) tamaño de las pieles ----
    e=json.loads(await ev(r"""(()=>{ const L=[]; const v=new THREE.Vector3(); for(const p of PETS){ const P=buildPet(p); if(!P.nw) continue; const pet={P, ph:0, side:1}; let peor=0; for(let k=0;k<14;k++){ pet.ph+=.7; petNuevoAnim(pet,P,k*.37,.05,k%2,k%3?0:.3,k%5===0); P.root.updateMatrixWorld(true); P.root.traverse(m=>{ if(!m.isSkinnedMesh) return; if(!m.boundingSphere) m.computeBoundingSphere(); m.skeleton.update(); const n=m.geometry.attributes.position.count, S=m.boundingSphere; for(let i=0;i<n;i+=Math.max(1,n>>7)){ m.getVertexPosition(i,v); peor=Math.max(peor,v.distanceTo(S.center)/S.radius); } }); } L.push([p.id,+peor.toFixed(2)]); } return JSON.stringify(L); })()"""))
    ok(len(e)>=22 and max(x[1] for x in e)<=1.0, 'D el tamaño que usa la cámara cubre a la mascota completa mientras camina, brinca o nada (así no desaparece en la orilla)', sorted(e,key=lambda x:-x[1])[:4])
    # ---- E) el cohete ----
    f=json.loads(await ev(r"""(()=>{ const out=[]; for(const ty of ['oceano','pantano','lava','pastel']){ const P=__tipo(ty,p=>p.shape!=='cacahuate' && p.shape!=='estrella'), S0=makeSurf(P), R=rngOf(77), q=new THREE.Vector3(); let n=0; enterSpace('walk',{P,d:new THREE.Vector3(.3,.5,.8).normalize()}); __run(6); const S=SURF.S; let seco=0, hay=0;
        for(let i=0;i<6000 && n<14;i++){ q.set(R()-.5,R()-.5,R()-.5).normalize(); const e=liquidR(S,q)-surfSR(S,q); if(e<.3 || e>4) continue; n++; const fw=new THREE.Vector3(1,0,0).addScaledVector(q,-q.x).normalize(), d=rkSeco(S,q,fw,7); if(surfSR(S,d)>liquidR(S,d)) seco++; else { let alg=false; const t=new THREE.Vector3().crossVectors(q,fw); for(let k=0;k<24;k++){ const a=k*.262, z=q.clone().addScaledVector(fw,Math.cos(a)*12/S.R).addScaledVector(t,Math.sin(a)*12/S.R).normalize(); if(surfSR(S,z)>liquidR(S,z)+.6) alg=true; } if(alg) hay++; } } out.push([ty,n,seco,hay]); }
      // y de verdad, con el botón «Llamar»
      const o={}; SP.rocketAt=null; const A=spaceActions0(); o.boton=A[1]&&A[1].label; A[1].run(); o.cerca=SP.pos.distanceTo(myRocket.g.position); exitSpace(true); __run(4); return JSON.stringify([out,o]); })()"""))
    ok(all(x[2]+x[3]>=0 and x[3]<=max(2,x[1]*.2) and x[2]>0 for x in f[0]) and 'Llamar' in (f[1]['boton'] or '') and f[1]['cerca']<30, 'E el cohete que llamas junto a un lago se estaciona del lado seco', f)
    # ---- F) las fichas ----
    g=json.loads(await ev(r"""(()=>{ const o={}; o.es=[spFicha({shape:'frijol',size:.7,mat:'galleta'}),spFicha({shape:'bola',size:1,mat:'metal'}),spFicha({shape:'dino',size:.4,mat:'peludo'}),spFicha({shape:'bolitas',size:2,mat:'brillante'})]; I18N.set('en'); const mal=[]; for(const k in SP_SHAPE_N) for(const z of [.4,.8,1.4,3]) for(const m in SP_MAT_N){ const e=spFicha({shape:k,size:z,mat:m}), t=I18N.t(e); if(t===e || /undefined|[áéíóúñ]|\b(de|que|con)\b/.test(t)) mal.push([e,t]); } for(const k in STY){ const e='¡Al lago de '+STY[k].liqN+'!', t=I18N.t(e); if(t===e || !/^Into the lake of [a-z ]+!$/.test(t)) mal.push([e,t]); } o.mal=mal.slice(0,6); o.en=[I18N.t(o.es[0]),I18N.t(o.es[2]),I18N.t('¡Al lago de malteada!')]; I18N.set('es'); return JSON.stringify(o); })()"""))
    ok(g['es']==['frijolito pequeño de galleta','bolita mediana metálica','dinosaurito diminuto peludito','criatura de dos bolitas gigante que brilla'], 'F1 las fichas de las criaturas, bien escritas', g['es'])
    ok(not g['mal'] and g['en']==['Small cookie bean','Tiny furry dinosaur','Into the lake of milkshake!'], 'F2 y completas en inglés (también los avisos de los lagos)', [g['en'],g['mal']])
    # ---- G) la isla descansa ----
    h=json.loads(await ev(r"""(()=>{ const o={}, n={}; for(const k of ['updateWater','updateCritters','updateFish','izeroTick','googlyTick']){ const f=eval(k); n[k]=0; window.__f=function(...a){ n[k]++; return f.apply(this,a); }; eval(k+'=window.__f'); }
      __run(20); o.isla=Object.values(n).every(v=>v>=20); enterSpace('walk',{P:MOON,d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(310); for(const k in n) n[k]=0; __run(200); o.esp=Object.values(n); o.camina=isFinite(SP.pos.x) && SP.on; exitSpace(true); for(const k in n) n[k]=0; __run(20); o.vuelve=Object.values(n).every(v=>v>=20); o.agua=Math.abs(WATER.t-waterClock())<1; return JSON.stringify(o); })()"""))
    ok(h['isla'] and h['esp']==[0,0,0,0,0] and h['vuelve'] and h['agua'], 'G en el espacio, el mar, los peces y los bichitos de la isla descansan; al regresar todo sigue', h)
    ok(not errs, 'sin errores', errs[:3]); print('RESUMEN', sum(RES), 'de', len(RES)); await b.close()
asyncio.run(m())
