# v317 (ronda 1 de optimización, idea de Roger): a three.js solo se le da lo que puede verse, sin que cambie ni un punto de la imagen; nada se queda congelado ni invisible;
# la nitidez automática solo baja si de verdad ayuda; y el letrero de FPS dice en qué se va el tiempo.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read(); JU=open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read()
HTML='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+JU.replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''): RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
PRE=r"""window.requestAnimationFrame=()=>0; startGame(); settings.autoRes=false; window.__F=n=>{ for(let i=0;i<n;i++){ capLast=0; frame(); } };
window.__ve=(x,z,h)=>{ player.pos.set(x,groundAt(x,z,h||99),z); player.vel.set(0,0,0); player.vy=0; player.swim=false; __F(20); };
window.__act=()=>{ renderer.render(scene,camera); return new Set(VIVO.act); };
/* la misma imagen dibujada con la lista cortita y recorriendo TODO (otra cámara igualita: así se dibuja como antes de la v317) */
window.__igual=()=>{ const g=renderer.getContext(), W=g.drawingBufferWidth, H=g.drawingBufferHeight, px=()=>{ const a=new Uint8Array(W*H*4); g.readPixels(0,0,W,H,g.RGBA,g.UNSIGNED_BYTE,a); return a; };
  renderer.render(scene,camera); renderer.render(scene,camera); const n=VIVO.act.length, a=px(); const c=camera.clone(); vvLista(camera,scene.children,false,false); { const W2=AREA.sw; for(let i=0;i<W2.length;i+=2) W2[i].children=W2[i+1]; } UMW.skip=true; ICV.full=true; renderer.render(scene,c); UMW.skip=false; ICV.full=false; const b=px(); areaCullEnd();
  let dif=0; for(let i=0;i<a.length;i++) if(Math.abs(a[i]-b[i])>3) dif++; return [n,dif]; }; 1"""
LUG=['inicio','pista','feria','parque','muelle','bosque','ar_perlas','barrio1','desierto','selva','dulce','meseta']
COSAS=r"""(()=>{ const o={}, S=TELEPORTS.find(q=>q.id==='pista'); __ve(S.x,S.z); __F(10); const cp=camera.position, fw=new THREE.Vector3(); camera.getWorldDirection(fw); const frente=d=>new THREE.Vector3().copy(cp).addScaledVector(fw,d);
  // 1) cada cosa está en una sola lista
  { const T=[...VIVO.O,...VIVO.I,...LEJOS.L,...AREA.list.map(q=>q[0])]; o.listas=[T.length,new Set(T).size,scene.children.length,VIVO.rehechas]; }
  // 2) una pieza lejana y quieta que de pronto está frente a ti
  { const c=LEJOS.hid.find(m=>m.isMesh&&!m.children.length&&(m.layers.mask&1)&&m.geometry.boundingSphere&&m.geometry.boundingSphere.radius<3), p0=c.position.clone(); c.position.copy(frente(6)).sub(c.geometry.boundingSphere.center); let n=0; while(n<12 && !__act().has(c)) n++; o.lejana=n; o.lugar=Math.abs(c.matrixWorld.elements[12]-c.position.x)<1e-3; c.position.copy(p0); }
  // 3) algo guardado y escondido lejos (un efecto): al usarlo sale en ese mismo cuadro
  { const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial()); m.position.set(0,-500,0); m.visible=false; m.userData.noBatch=true; scene.add(m); for(let i=0;i<60 && !(m._lj&&m._lj.l);i++) __F(1); LEJOS.tp=-1e9; __F(12); o.guardado=[!!(m._lj&&m._lj.l),LEJOS.pk.includes(m)]; m.visible=true; m.position.copy(frente(5)); o.alUsarlo=__act().has(m); scene.remove(m); o.quitado=!__act().has(m)&&!scene.children.includes(m)&&m.parent===null; }
  // 4) una pieza ya juntada con otras que se mueve: su grupo se deshace y ella se dibuja
  { let b=null; for(const q of BATCH.batches) if(!q.local && q.src.some(s=>s.parent===scene && s._lj && s._lj.l && !s.layers.mask)){ b=q; break; } const s=b.src.find(s=>s.parent===scene && s._lj && s._lj.l && !s.layers.mask); LEJOS.tp=-1e9; __F(8); const dorm=!__act().has(s); const p0=s.position.clone(); s.position.copy(frente(6)); let ms=0; const t0=performance.now(); while(performance.now()-t0<30000 && BATCH.batches.has(b)) __F(1); __F(1); o.juntada=[dorm,!BATCH.batches.has(b),(s.layers.mask&1)===1,__act().has(s)]; s.position.copy(p0); }
  // 5) un grupo lejano que se mueve frente a ti, y uno en el origen al que le ponen cosas junto a ti (las conchitas de la playa)
  { const it=AREA.list.find(q=>q[8]&&q[0].visible&&!q[0].userData._areaDyn&&q[0].children.length>2&&q[1]&&q[1].radius<20), z=it[0], c0=it[1].center.clone(), p0=z.position.clone(); z.position.add(frente(14).sub(c0)); let n=0; while(n<14 && !__act().has(z)) n++; o.zona=n; z.position.copy(p0); }
  { const g=new THREE.Group(); g.userData.noBatch=true; scene.add(g); const k=x=>{ const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial()); m.position.copy(x); return m; }; g.add(k(new THREE.Vector3(3000,0,3000))); for(let i=0;i<60;i++) __act(); const lejos=!__act().has(g); const m=k(frente(6)); g.add(m); let n=0; while(n<12 && !__act().has(g)) n++; o.conchitas=[lejos,n]; scene.remove(g); }
  // 6) en un grupo grande con piezas juntadas: si el grupo se mueve, todas se ponen al día
  { const it=AREA.list.find(q=>q[12]&&q[12].L.length&&q[12].L.length<q[0].children.length-8); if(it){ const g=it[0]; o.castillo=[g.children.length,it[12].L.length]; } }
  // 7) mientras se dibuja se puede agregar algo a la escena
  { const ob=scene.onBeforeRender, m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshBasicMaterial()); m.position.copy(frente(5)); m.frustumCulled=false; let una=true; scene.onBeforeRender=function(){ ob.apply(this,arguments); if(una){ una=false; scene.add(m); } }; renderer.render(scene,camera); scene.onBeforeRender=ob; const l=renderer.renderLists.get(scene,0).opaque.some(q=>q.object===m); o.alDibujar=[l,scene.children.includes(m),VIVO.B===scene.children]; scene.remove(m); }
  // 8) brincar a otro lugar a media vuelta de las lejanas: el suelo y lo de cerca salen desde el primer cuadro
  { const A=TELEPORTS.find(q=>q.id==='pista'), B=TELEPORTS.find(q=>q.id==='desierto'), suelo=()=>renderer.renderLists.get(scene,0).opaque.filter(q=>q.object.material===GROUND_MAT).length; o.brinco=[]; for(const T of [B,A,B]){ lejosPass(camera.position,LEJOS.R); player.pos.set(T.x,groundAt(T.x,T.z,99),T.z); player.vel.set(0,0,0); for(let i=0;i<14;i++) update(1/30,clock.elapsedTime+=1/30); camera.updateMatrixWorld(); renderer.render(scene,camera); const a=suelo(), alto=TERRAIN_LOD.filter(L=>L.c.distanceTo(camera.position)-L.r<-5&&L.m.geometry!==L.hi).length; renderer.render(scene,camera); renderer.render(scene,camera); o.brinco.push([a,suelo(),alto]); } }
  o.fin=[vvTotal()===scene.children.length,VIVO.rehechas,VIVO.err||0]; return JSON.stringify(o); })()"""
MAR=r"""(()=>{ const o={}; let P=null; for(const c of UWP.cells){ if(c.ymin<SEA_Y-10 && c.ms.length>4){ P=c; break; } } o.pedazos=UWP.cells.length; o.sueltas=scene.children.filter(c=>c.isInstancedMesh&&'small' in c.userData).length; const cuenta=()=>{ let n=0, m=0; for(const c of UWP.cells){ if(c.on!==c.g.visible) m++; if(c.on) n++; } return [n,m,UWP.g.visible]; };
  { const S=TELEPORTS.find(q=>q.id==='pista'); __ve(S.x,S.z); o.tierra=cuenta(); } player.pos.set(P.x,P.ymin+3,P.z); player.swim=true; player.vel.set(0,0,0); __F(30); const cam=camera.position, R=(underwaterView?scene.fog.far:110)+92; let falta=0; camera.updateMatrixWorld(); const fr=new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse)); uwPlantsUpdate(1); for(const c of UWP.cells){ const d2=(c.x-cam.x)**2+(c.z-cam.z)**2, on=d2<R*R&&(underwaterView||c.ymax>SEA_Y-14)&&fr.intersectsSphere(c.sp); if(on!==c.on) falta++; } o.mar=[...cuenta(),falta,__act().has(UWP.g)]; const S=TELEPORTS.find(q=>q.id==='pista'); __ve(S.x,S.z); o.vuelta=cuenta(); return JSON.stringify(o); })()"""
NITI=r"""(()=>{ const P=performance, n0=P.now(), o={}; let T=n0; settings.autoRes=true; settings.fpsCap='free'; const sim=(coste,seg)=>{ const H=[]; const fin=T+seg*1000; while(T<fin){ const r=coste(resScale); T+=r*1000; autoResolution(r); H.push(resScale); } return [+Math.min(...H).toFixed(2),+resScale.toFixed(2),+(H.filter(v=>v<.99).length/H.length).toFixed(2)]; };
  const cero=()=>{ localStorage.removeItem('mundoPelucheNitidez'); NIT.clave=''; resScale=1; resWin=[]; resLast=0; resGood=0; };
  P.now=()=>T; try{ cero(); o.procesador=sim(()=>.06,120); o.guardado=[NIT.no,!!localStorage.getItem('mundoPelucheNitidez')]; NIT.clave=''; o.otraVez=sim(()=>.06,60); cero(); o.tarjeta=sim(s=>.010+.05*s*s,40); o.rapido=(cero(),sim(()=>.0166,40)); cero(); sim(s=>.010+.05*s*s,40); o.engano=sim(()=>.05,400); cero(); }finally{ delete P.now; settings.autoRes=false; resScale=1; applySettings(); resize(); } return JSON.stringify(o); })()"""
QUIETO=r"""(()=>{ const o={}, S=TELEPORTS.find(q=>q.id==='parque'); __ve(S.x,S.z); __F(140); const c=cars.find(c=>!c.remote&&!c.sim); let n=0; const f=updateCarVisual; o.dormido=c._vq&&c._vq[6]>120; c.x+=2; c.doorMask=1; __F(1); o.coche=[Math.abs(c.root.position.x-c.x)<1e-6, c.doors[0].f>0]; __F(30); o.puerta=+c.doors[0].f.toFixed(2); c.x-=2; c.doorMask=0; __F(5); CU.x+=30; __F(1); o.cuco=Math.abs(CU.g.position.x-CU.x)<1e-6; CU.x-=30; __F(1);
  const G=ARV; TM.grp && (o.banda=[!!TM.limpio]); const hue=TM.top.geometry.attributes.color.version; player.pos.set(TM.x+8,groundAt(TM.x+8,TM.z+30,99),TM.z+30); yaw=0; __F(20); o.bandaVista=TM.top.geometry.attributes.color.version>hue; return JSON.stringify(o); })()"""
LETRERO=r"""(async()=>{ settings.fps=true; ui('fps').hidden=false; const u0=updateWater; fpsEl.click(); const on=FPSD.on; const t0=performance.now(); while(performance.now()-t0<1500){ __F(1); await new Promise(r=>setTimeout(r,20)); } const t=fpsEl.textContent; fpsEl.click(); settings.fps=false; return JSON.stringify([on,t,FPSD.on,updateWater===u0]); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    for nom,op in (('ultra ligero (como el Huawei)',{'quality':'min','ultra':True,'shadows':False,'draw':30}),('Baja',{'quality':'low'})):
      cx=await b.new_context(viewport={"width":420,"height":200},locale='es-MX',has_touch=True,is_mobile=True); pg=await cx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda c:errs.append(c.text[:200]) if 'lista viva' in c.text or 'medidas' in c.text else None)
      await pg.add_init_script("if(!sessionStorage.x){ sessionStorage.x=1; localStorage.clear(); } localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({**dict(qDef=1,hints=False,weather=False,autoRes=False),**op}))
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=HTML.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_function("!document.getElementById('loader')",timeout=180000); ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev(PRE)
      mal=[]; mx=0
      for id in LUG:
        await ev("(()=>{ const t=TELEPORTS.find(q=>q.id==='%s'); __ve(t.x,t.z,t.yHint); return 1; })()"%id)
        for q in (0,2):
          r=json.loads(await ev("(()=>{ yaw=%d*Math.PI/2; __F(6); return JSON.stringify([...__igual(),scene.children.length]); })()"%q)); mx=max(mx,r[0]); T=r[2]
          if r[1]>0: mal.append((id,q,r))
      ok(not mal and mx<420,nom+': en %d lugares la imagen es idéntica, dando a dibujar cuando mucho %d cosas de %d'%(len(LUG),mx,T),mal[:4])
      o=json.loads(await ev(COSAS)); ok(o['listas'][0]==o['listas'][1]==o['listas'][2] and o['listas'][3]<=1,nom+': cada cosa está en una sola lista',o['listas'])
      ok(o['lejana']<=5 and o['lugar'],nom+': una pieza lejana que se mueve frente a ti aparece',o['lejana']); ok(all(o['guardado']) and o['alUsarlo'] and o['quitado'],nom+': un efecto guardado aparece en el mismo cuadro en que se usa, y al quitarlo se va',(o['guardado'],o['alUsarlo'],o['quitado']))
      ok(all(o['juntada']),nom+': una pieza juntada con otras no se recorre; si se mueve, se separa y se dibuja',o['juntada']); ok(o['zona']<=9 and o['conchitas'][0] and o['conchitas'][1]<=9,nom+': un grupo lejano que llega frente a ti (o al que le ponen algo cerca) aparece',(o['zona'],o['conchitas']))
      ok(all(q[0]>0 and q[0]==q[1] and q[2]==0 for q in o['brinco']),nom+': al brincar a otro lugar el suelo sale completo desde el primer cuadro',o['brinco'])
      ok(all(o['alDibujar']) and o['fin'][0] and o['fin'][1]<=1 and not o['fin'][2],nom+': se puede agregar algo mientras se dibuja y la lista completa queda como estaba',(o['alDibujar'],o['fin']))
      w=json.loads(await ev(MAR)); ok(w['sueltas']==0 and w['tierra'][0]==0 and not w['tierra'][2] and w['mar'][0]>0 and w['mar'][1]==0 and w['mar'][2] and w['mar'][3]==0 and w['mar'][4] and not w['vuelta'][2],nom+': las plantas del mar van por pedazos: en tierra ninguno, al bucear los que tocan',w)
      if op.get('ultra'):
        s=json.loads(await ev(NITI)); ok(s['procesador'][1]==1 and s['procesador'][2]<.12 and all(s['guardado']),'nitidez: si bajar no ayuda (como en el Huawei), regresa al 100 % y ahí se queda',s['procesador']); ok(s['otraVez']==[1,1,0],'y la próxima vez ya ni lo intenta',s['otraVez'])
        ok(s['tarjeta'][1]<.7,'si bajar sí ayuda, baja',s['tarjeta']); ok(s['rapido']==[1,1,0],'si va fluido, no baja',s['rapido']); ok(s['engano'][1]==1,'si ayudó un rato pero ya no sirve, vuelve al 100 %',s['engano'])
        t=json.loads(await ev(LETRERO)); ok(t[0] and 'lista ' in t[1] and 'pintar ' in t[1] and not t[2] and t[3],'al tocar el letrero de FPS sale en qué se va el tiempo; al tocarlo otra vez se quita',t[1])
      q=json.loads(await ev(QUIETO)); ok(q['dormido'] and all(q['coche']) and q['puerta']>.2 and q['cuco'] and q['bandaVista'],nom+': lo estacionado no gasta, pero en cuanto se mueve (coche, puerta, Cuco, la banda) responde',q)
      ok(not errs,nom+': sin errores',errs[:3]); await cx.close()
    print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
