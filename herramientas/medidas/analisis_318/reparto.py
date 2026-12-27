# ¿en qué se va el dibujo? puntos de la pantalla contra figuras
exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
Q=sys.argv[1]
J=r"""window.__r=()=>{ const R=renderer, gl=R.getContext(), u=new Uint8Array(4), S=SP.on?spaceScene:scene, fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,u), med=f=>{ if(f) f(); R.render(S,camera); fin(); let m=1e9; for(let k=0;k<5;k++){ const a=performance.now(); R.render(S,camera); fin(); m=Math.min(m,performance.now()-a); } return +m.toFixed(1); };
 const o={}, pr=R.getPixelRatio(), as=camera.aspect; o.todo=med(); const ca=R.shadowMap.autoUpdate; R.shadowMap.autoUpdate=false; o.sinHacerSombras=med(); R.shadowMap.autoUpdate=ca; R.setPixelRatio(pr/12); o.casiSinPuntos=med(); R.shadowMap.autoUpdate=false; o.casiSinPuntosNiSombras=med(); R.shadowMap.autoUpdate=ca; R.setPixelRatio(pr);
 S.overrideMaterial=new THREE.MeshBasicMaterial({color:0x88aa66}); o.todoColorLiso=med(); S.overrideMaterial=null; const tr=[]; S.traverseVisible(q=>{ if(q.material&&!Array.isArray(q.material)&&q.material.transparent&&q.layers.mask&1){ tr.push(q); q.layers.disable(0); } }); o.sinTransparentes=med(); tr.forEach(q=>q.layers.enable(0)); return o; };1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q,w=780,h=360,dpr=2); await ev(J)
    for l in ['inicio','bosque','muelle','pista']: print(Q,l,await ev("(()=>{ %s; __F(30); return JSON.stringify(__r()); })()"%(VA%l)),flush=True)
    await ev("__cdj(0,95); __F(120); 1"); print(Q,'planeta',await ev("(()=>{ __pl(__tipo('bosque')); __F(60); return JSON.stringify(__r()); })()")); await b.close()
asyncio.run(m())
