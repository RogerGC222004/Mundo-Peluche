# cuánto cuesta PINTAR cada material (tiempo del pintor de la compu, con la imagen grande): se esconde un grupo y se ve cuánto baja
exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
Q=sys.argv[1]; L=json.loads(sys.argv[2])
J=r"""window.__gpu=()=>{ const gl=renderer.getContext(), px=new Uint8Array(4), S=SP.on?spaceScene:scene, R=renderer; const fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);
 const o0=R.renderBufferDirect; let filt=null; const key=(m,ob)=>{ const f=m.fragmentShader?'S':''; return (m.type.replace('Mesh','').replace('Material',''))+'|'+(m.customProgramCacheKey?String(m.customProgramCacheKey()).slice(0,40).replace(/\s+/g,' '):'')+(m.transparent?'|T':'')+(m.alphaTest>0?'|A':'')+(ob._ln?'|'+ob._ln.split('<')[0]:''); };
 const ks=new Map(); R.renderBufferDirect=function(cam,sc,g,mat,ob,gr){ const s=!!(cam&&cam.isOrthographicCamera&&(mat.isMeshDepthMaterial||mat.isMeshDistanceMaterial)); const k=s?'(sombras)':key(mat,ob); if(filt===null){ const e=ks.get(k)||[0,0]; const c=R.info.render.triangles; o0.apply(R,arguments); e[0]++; e[1]+=R.info.render.triangles-c; ks.set(k,e); return; } if(filt===k) return; if(filt==='*'&&!s) return; o0.apply(R,arguments); };
 const med=f=>{ filt=f; let m=1e9; for(let i=0;i<5;i++){ fin(); const t=performance.now(); R.render(S,camera); fin(); m=Math.min(m,performance.now()-t); } return m; };
 med(null); for(const e of ks.values()){ e[0]/=5; e[1]/=5; } filt='nada'; const T=med('nada'), out=[]; const L=[...ks.keys()]; for(const k of L){ const t=med(k); out.push([+(T-t).toFixed(1),Math.round(ks.get(k)[0]),Math.round(ks.get(k)[1]/1000),k]); } const vac=med('*'); const T2=med('nada'); R.renderBufferDirect=o0; out.sort((a,b)=>b[0]-a[0]); return {T:+T.toFixed(1),T2:+T2.toFixed(1),vac:+vac.toFixed(1),px:[R.domElement.width,R.domElement.height],L:out.slice(0,16)}; };1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q,w=780,h=360,dpr=2); await ev(J)
    for n in L:
      pre,nf=E[n]; await ev("(()=>{ %s; __F(%d); })(); 1"%(pre,min(nf,40)))
      for q in (0,2): r=json.loads(await ev("(()=>{ %s __F(3); return JSON.stringify(__gpu()); })()"%("yaw=(window.__y0||0)+%d*Math.PI/2;"%q))); print('==',Q,n,'giro',q,{k:r[k] for k in('T','T2','vac','px')},flush=True); [print('   ',*x) for x in r['L']]
    await b.close()
asyncio.run(m())
