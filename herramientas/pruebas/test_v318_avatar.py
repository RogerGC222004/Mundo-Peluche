# v318 (optimización, 26 dic): ronda 2. Tu peluche y los de tus amigos en pocos dibujos (JP): la misma imagen, punto por punto
import asyncio,json,os,sys
from playwright.async_api import async_playwright
AQ=os.path.dirname(os.path.abspath(__file__)); T3=os.path.join(AQ,'threerepo/build/three.min.js'); JUEGO=os.environ.get('JUEGO','/home/claude/mundo-peluche.html'); REAL=open(T3).read()
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(JUEGO).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''): RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t,x,flush=True)
# (v323: el castillo del inicio ya tiene techo; «lo más alto» era el techo: ahora se para en la terraza, como al jugar. Y se apaga la sombra guardada, que se renueva cada 0.6 s y cambia por puntitos entre las dos fotos: tiene su prueba en test_v323_ritmo)
PRE=r"""window.requestAnimationFrame=()=>0; if(typeof SQ!=="undefined") SQ.on=false; startGame(); settings.fpsCap='free'; settings.autoRes=false; freeEnvSky=()=>({p:.455,w:'clear'}); window.__F=n=>{ for(let i=0;i<n;i++){ capLast=0; frame(); } };
 window.__va=(id)=>{ const t=TELEPORTS.find(q=>q.id===id); if(SP.on) exitSpace(true); player.pos.set(t.x,groundAt(t.x,t.z,t.yHint||(id==='inicio'?9:99)),t.z); player.vel.set(0,0,0); player.vy=0; player.swim=false; };
 window.__jp=o=>{ const R=JP.R.get(o||plush); return !!(R&&R.H&&R.H.parent); }; window.__listo=(o,n=600)=>{ let k=0; while(k<n && !__jp(o)){ frame(); k++; const t=performance.now(); while(performance.now()-t<3); } return __jp(o); };
 /* el mismo instante dibujado de las dos formas (juntado y pieza por pieza): cuántos puntos cambian y cuántos dibujos lleva */
 window.__dos=(S,cam)=>{ const g=renderer.getContext(), w=g.drawingBufferWidth, h=g.drawingBufferHeight, fo=()=>{ renderer.info.reset(); renderer.render(S||scene,cam||camera); const u=new Uint8Array(w*h*4); g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,u); return [u,renderer.info.render.calls,renderer.info.render.triangles,g.getError()]; }; camera.updateMatrixWorld(); jpTick(); const n=[...JP.R.values()].filter(R=>R.H&&R.H.parent).length, a=fo(); const M=[]; for(const R of JP.R.values()) if(R.H&&R.H.parent){ for(const p of R.P){ M.push([p.m,p.m.layers.mask]); p.m.layers.mask=1; } R.H.visible=false; } const b=fo(); for(const [m,k] of M) m.layers.mask=k; for(const R of JP.R.values()) if(R.H) R.H.visible=true;
   let d=0, mx=0; for(let i=0;i<a[0].length;i++){ const e=Math.abs(a[0][i]-b[0][i]); if(e>mx) mx=e; if(e>6 && (i&3)<3) d++; } return {n, dif:d, max:mx, dib:[b[1],a[1]], tri:[b[2],a[2]], err:a[3]}; };
 window.__ropa=e=>{ wardrobe.eq=e; applyOutfit(plush,e); return __listo(); }; __F(30); 1"""
async def abre(p,op):
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":420,"height":220},locale='es-MX',has_touch=True,is_mobile=True); errs=[]
  pg.on("pageerror",lambda e:errs.append(str(e)[:300])); pg.on("console",lambda m:errs.append(m.text[:300]) if (m.type=='warning' and 'Error' in m.text) or m.type=='error' and 'ERR_' not in m.text else None)
  await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({'qDef':1,'weather':False,'cons':'nunca',**op}))
  async def r(r):
    u=r.request.url
    if u.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
    elif "three" in u: await r.fulfill(body=REAL,content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*",r); await pg.goto("https://test.local/",timeout=120000); await pg.wait_for_function("window.__T",timeout=180000); await pg.wait_for_timeout(2500)
  ev=lambda s: pg.evaluate("s=>__T.ev(s)",s); await pg.wait_for_function("__T.ev('FELT_V.vivo')",timeout=120000); return b,pg,ev,errs
ROPA={'sin ropa':"{}",'con mucha ropa':"{top:'sd_roja',hat:'go_azul',gloves:'gu_rojos',socks:'ca_azules',shoes:'zt_verdes',glasses:'ga_sol'}",'Chibi':"{body:'av_chibi',ctop:'ra_rayas',cbot:'rb_mezclilla',cshoe:'rz_tenis',chat:'rg_gorra',cacb:'rc_mochila'}",'Amigurumi':"{body:'av_amigu',ahat:'arg_gorra',aacn:'arc_bufanda'}",'Cubito':"{body:'av_cubo',ktop:'kt_roja_c',kbot:'kb_azul_l',kshoe:'ks_verde'}"}
async def m():
  async with async_playwright() as p:
    b,pg,ev,errs=await abre(p,{'quality':'low'})
    r=await ev("(()=>{ const R=JP.R.get(plush); return [JP.on,!!(R&&R.H&&R.H.parent)]; })()"); ok(r==[True,True],'al terminar de cargar tu peluche ya está juntado',r); await ev(PRE); J=lambda s: ev("(()=>{ %s })()"%s)
    for n,e in ROPA.items():
      r=await J("__va('inicio'); const l=__ropa(%s); const o=[]; for(const [q,pre] of [[0,''],[2.4,'w'],[1.1,'j'],[4,'v']]){ yaw=q; keys.KeyW=pre==='w'; if(pre==='j'){ player.vy=7; player.grounded=false; } if(pre==='v') player.facing=yaw+Math.PI; __F(7); keys.KeyW=false; o.push(__dos()); } return [l,o,JP.R.get(plush).F.length]"%e)
      dr=[[x['dib'][0],x['dib'][1]] for x in r[1]]; ok(r[0] and all(x['dif']<=6 and x['max']<=20 and x['err']==0 and x['n']==1 for x in r[1]) and all(a-c>=(12 if n=='sin ropa' else 20) for a,c in dr),n+': idéntico en 4 poses, con menos dibujos',(dr,max(x['max'] for x in r[1]),sum(x['dif'] for x in r[1]),'figuras',r[2]))
    # de lejos (figura sencilla), 1ª persona y manchas
    r=await J("__ropa({}); __va('inicio'); __F(10); const p=camera.position.clone(); const o={}; const d=__dos(); plushLod(plush); const cp=camera.position.clone(); camera.position.add(new THREE.Vector3(0,14,46)); camera.lookAt(plush.position); camera.updateMatrixWorld(); plushLod(plush); for(let i=0;i<14;i++) renderer.render(scene,camera); o.lo=plush.userData.body.geometry===FJ_GEO.lo; o.l=__dos(); o.u=JP.R.get(plush).F.map(f=>[f.geometry.drawRange.start,f.geometry.drawRange.count]); camera.position.copy(cp); plushLod(plush); o.g=plush.userData.body.geometry===FJ_GEO.body; return o"); ok(r['lo'] and r['l']['dif']<=6 and r['l']['max']<=24 and r['l']['tri'][0]==r['l']['tri'][1] and r['u'][0][0]>0,'de lejos usa la figura sencilla del cuerpo, igual que antes',r)
    r=await J("setCam('first'); __F(12); const a=__dos(); setCam('third'); __F(6); return [a,__dos(),__jp()]"); ok(r[0]['dif']<=6 and r[1]['dif']<=6,'en 1ª persona y al volver a 3ª, igual',r)
    r=await J("const o=[__jp()]; stTouch(myStn,3,1.2,1,0,0); __F(4); o.push(__jp(),plush.userData.body.layers.mask&1,!!plush.userData.body.material.userData.stOrig); const S=myStn; stClear(S); S.sp.length=0; stApply(plush,S,.1); o.push(S.on); o.push(__listo()); return o"); ok(r[0] and r[1]==False and r[2]==1 and r[3] and r[5],'manchado: cada pieza con su mancha, como siempre; ya limpio se vuelve a juntar',r)
    # cambios sobre la marcha
    r=await J("const o=[]; const b=plush.userData.arms[0].userData.low; b.visible=false; __F(1); o.push(__jp(),__dos().dif); b.visible=true; __F(1); o.push(__dos().dif); recolor(plush,3); jpTick(); o.push(__jp()); o.push(__listo(),__dos().dif); const m=new THREE.Mesh(new THREE.SphereGeometry(.3,8,6),felt('#ff0000')); m.position.y=2; plush.add(m); __F(1); o.push(__jp(),__dos().dif,m.layers.mask); plush.remove(m); return o"); ok(r==[True,0,0,False,True,0,True,0,1],'esconder un brazo, cambiar de color o ponerle algo: siempre se ve igual',r)
    r=await J("const o=[]; const u=plushPhoto(plush); o.push(u.length>2000,plush.parent===scene,__jp()); JP.on=false; jpTick(); const u2=plushPhoto(plush); JP.on=true; o.push(u===u2,__listo()); return o"); ok(r[0] and r[1] and r[3] and r[4],'tu foto sale idéntica',r)
    r=await J("let n=0; plush.traverse(q=>{ if(q.userData.jp && q.isMesh) n++; }); const mide=()=>new THREE.Box3().setFromObject(plush).getSize(new THREE.Vector3()).toArray().map(v=>+v.toFixed(3)).join(); const a=mide(), j=__jp(); JP.on=false; jpTick(); const c=mide(); JP.on=true; __listo(); return [n,j,a===c,a]"); ok(r[0]==0 and r[1] and r[2],'quien recorre o mide las piezas del peluche no encuentra la figura juntada',r)
    # amigos
    r=await J(r"""__va('inicio'); yaw=0; __F(5); const P=player.pos, eq=[{},{top:'sd_azul',hat:'go_roja',shoes:'za_tenis'},{body:'av_chibi',ctop:'ra_azul',cbot:'rb_shorts',cshoe:'rz_negros'},{body:'av_cubo',ktop:'kt_roja_l',kbot:'kb_roja_l',kshoe:'ks_azul'},{body:'av_amigu'}]; const F=[]; for(let i=0;i<5;i++){ const q=makePlush(i+1); q.userData.isPlushRoot=true; applyOutfit(q,eq[i]); q.position.set(P.x-4+i*2,P.y,P.z-4); scene.add(q); const r={obj:q,spl:false}; F.push(r); }
      const v0=mp.remotes.values.bind(mp.remotes); const tick=jpTick; const dib=()=>{ mp.remotes.values=function*(){ yield* v0(); yield* F; }; try{ tick(); }finally{ mp.remotes.values=v0; } }; let k=0; const listos=()=>F.every(r=>__jp(r.obj)); while(k<3000 && !listos()){ dib(); k++; const t=performance.now(); while(performance.now()-t<2); } jpTick=dib; let x; try{ x=__dos(); }finally{ jpTick=tick; } const piezas=F.map(r=>JP.R.get(r.obj)&&JP.R.get(r.obj).P&&JP.R.get(r.obj).P.length), figs=F.map(r=>JP.R.get(r.obj)&&JP.R.get(r.obj).F&&JP.R.get(r.obj).F.length); const li=listos(); for(const r of F) scene.remove(r.obj); jpTick(); return [li,x,piezas,figs,JP.R.size,F.every(r=>r.obj.userData.body.layers.mask===1)]"""); ok(r[0] and r[1]['n']==6 and r[1]['dif']<=3 and r[1]['dib'][0]-r[1]['dib'][1]>90 and r[4]==1 and r[5],'5 amigos con distintos avatares: idénticos y con muchos menos dibujos; al irse no queda nada',r)
    # el espejo y otra cámara el mismo instante
    r=await J("const c=camera.clone(); c.position.copy(plush.position).add(new THREE.Vector3(0,1.2,3)); c.lookAt(plush.position.x,plush.position.y+1,plush.position.z); c.updateMatrixWorld(); return __dos(scene,c)"); ok(r['dif']<=6,'visto de frente con otra cámara, igual',r)
    ok(not errs,'sin errores (Baja)',errs[:3]); await b.close()
    b,pg,ev,errs=await abre(p,{'quality':'min','ultra':True,'draw':60}); await ev(PRE); J=lambda s: ev("(()=>{ %s })()"%s)
    r=await J("__va('inicio'); const l=__ropa(%s); yaw=1; __F(5); return [l,__dos()]"%ROPA['con mucha ropa']); ok(r[0] and r[1]['dif']<=6 and r[1]['dib'][0]-r[1]['dib'][1]>=20,'ultra ligero: igual y con menos dibujos',r)
    ok(not errs,'sin errores (ultra ligero)',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
