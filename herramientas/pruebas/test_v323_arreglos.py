# v323 (lista de Roger, ronda 1): tu foto llega sin detener el juego, las sombras se preparan sin fallar, el castillo va en pocos dibujos,
# nada de frutas sueltas en el centro, y el aviso si el teléfono apaga los gráficos.
import asyncio, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); J=lambda s: ev(s)
    # C
    r=json.loads(await ev("""(()=>{ const g=renderer.getContext(), o=g.readPixels; window.LEE=0; g.readPixels=function(...a){ if(typeof a[6]!=='number') LEE++; return o.apply(this,a); };
      PLATE.me.url=''; PLATE.me.img=null; PH_L.p=null; const x=plMeShoot(); return JSON.stringify([x,LEE,!!PH_L.p,PLATE.me.url]); })()"""))
    ok(r[0] and r[1]==0 and r[2] and not r[3],'tu foto se pide sin detener el juego',r)
    for _ in range(60):
      await pg.wait_for_timeout(100)
      if await ev("!!PLATE.me.img"): break
    ok(await ev("!!PLATE.me.img && /^data:image/.test(PLATE.me.url) && PLATE.me.url.length>1500"),'y llega sola un poco después',await ev("PLATE.me.url.length"))
    ok(await ev("(()=>{ PH_L.p={s:null}; const x=plMeShoot(); PH_L.p=null; return x===false && PLATE.me.key===''; })()"),'si se está leyendo otra, espera su turno')
    ok(await ev("(()=>{ const u=plushPhoto(plush); return typeof u==='string' && u.length>1500; })()"),'«Tomar foto» la sigue dando al momento')
    # D
    r=json.loads(await ev("""(()=>{ let mal=0, bien=0, n=0; const M=[]; for(const q of [0,1]){ const g=new THREE.BoxGeometry(1,1,1); if(q) g.setAttribute('color',new THREE.Float32BufferAttribute(new Float32Array(72).fill(1),3)); const o=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:'#88aa22'})); o.castShadow=true; o.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking, alphaTest:q?.01:0}); o.userData.noBatch=true; o.position.set(player.pos.x+2+q,player.pos.y+1,player.pos.z+2); scene.add(o); M.push(o); }
      settings.shadows=true; const dibuja=()=>{ renderer.shadowMap.needsUpdate=true; LS.on=true; renderer.render(scene,camera); LS.on=false; }; dibuja(); const S=LS.q.filter(e=>e.sombra); for(const e of LS.q.slice()){ try{ lsPide(e); if(e.sombra){ bien++; e.id=e.p.id; } }catch(x){ mal++; } }
      const D=M.map(o=>o.customDepthMaterial), pr=D.map(d=>(renderer.properties.get(d).currentProgram||{}).id), n0=renderer.info.programs.length; for(const e of LS.q) (e.m._ls||(e.m._ls=[0,0,0,0]))[e.t>>4]|=1<<(e.t&15); LS.q.length=0; dibuja();
      const pr2=D.map(d=>(renderer.properties.get(d).currentProgram||{}).id); M.forEach(o=>scene.remove(o)); return JSON.stringify([S.length,bien,mal,pr,pr2]); })()"""))
    ok(r[0]>0 and r[1]>0 and r[2]==0,'las sombras nuevas se preparan sin fallar',r)
    ok(r[3]==r[4] and all(x is not None for x in r[3]),'y lo preparado es justo lo que se usa al dibujar',r[3:])
    # 5 y frutas
    r=json.loads(await ev("(()=>{ let n=0, sp=0; for(const g of scene.children) if(g.isGroup && g.children.some(o=>o.material&&o.material.customProgramCacheKey&&o.material.customProgramCacheKey()==='cakeLiso')) n+=g.children.length; scene.traverse(o=>{ if(o.userData.splitPart && o.parent.isInstancedMesh) sp++; }); return JSON.stringify([n,sp,FR.meshes.length]); })()"))
    ok(0<r[0]<=6,'los adornos del castillo van en pocas piezas',r[0]); ok(r[1]==0,'no quedan frutas sueltas en el centro',r[1])
    r=json.loads(await ev("(()=>{ const m=FR.meshes[1]; m.count=1; m.setMatrixAt(0,new THREE.Matrix4().makeTranslation(player.pos.x,player.pos.y+1,player.pos.z)); m.layers.enable(0); let n=0; const rb=renderer.renderBufferDirect; renderer.renderBufferDirect=function(c,S,g,mt,o,gr){ if(o===m && c===camera) n++; return rb.call(this,c,S,g,mt,o,gr); }; renderer.render(scene,camera); renderer.renderBufferDirect=rb; m.count=0; return JSON.stringify(n); })()"))
    ok(r==2,'la naranja del minijuego se sigue dibujando con su cáscara',r)
    ok(not er,'sin errores',er[:4])
    # 7
    await ev("coins=777; window.GX=renderer.getContext().getExtension('WEBGL_lose_context'); GX.loseContext(); 1"); await pg.wait_for_timeout(1200)
    ok(await ev("localStorage.getItem('mundoPelucheMonedas')==='777' && !GLP.el"),'al apagarse los gráficos se guarda; aún sin aviso')
    await ev("GX.restoreContext(); 1"); await pg.wait_for_timeout(2500)
    ok(await ev("!GLP.el && !renderer.getContext().isContextLost()"),'si regresan solos no sale nada')
    await pg.evaluate("1"); await ev("scene.updateMatrixWorld(); for(let i=0;i<3;i++) renderer.render(scene,camera); window.JP2=renderer.domElement.toDataURL('image/jpeg',.8); 1")
    import base64; open('/tmp/regreso.jpg','wb').write(base64.b64decode((await pg.evaluate("window.JP2")).split(',')[1]))
    await ev("GX.loseContext(); 1"); await pg.wait_for_function("__T.ev('!!GLP.el')",polling=300,timeout=60000); await pg.wait_for_timeout(1200)
    t=await ev("GLP.el?GLP.el.innerText:''"); ok('se apagó' in t and 'Volver a abrir' in t,'si no regresan sale el aviso',t.replace('\n',' | '))
    await pg.screenshot(path='/tmp/aviso.png')
    async with pg.expect_navigation(timeout=60000): await pg.click('#glpAv button')
    await pg.wait_for_function("window.__T&&window.__LD&&__LD.done",timeout=150000); ok(await ev("coins===777"),'el botón vuelve a abrir el juego con tu progreso')
    await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
