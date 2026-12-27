# v318 (optimización, 26 dic): los teléfonos preparan las formas de dibujar por su lado (KHR_parallel_shader_compile). El navegador de las pruebas no lo hace: aquí se imita, con retraso,
# y se revisa que jugando nunca se use una que no está lista (eso congela el juego), que nada se quede sin dibujar y que la imagen final sea la misma
import os,json
AQ=os.path.dirname(os.path.abspath(__file__)); _s=open(os.path.join(AQ,'test_v318_ligero.py')).read(); _s=_s.replace("await pg.wait_for_timeout(2500)","await pg.wait_for_function('window.__LD&&__LD.done',timeout=240000); await pg.wait_for_timeout(1500)"); exec(_s[:_s.index("async def m():")])   # (primero que termine de cargar)
EXT=r"""<script>{ const G=WebGL2RenderingContext.prototype, X=G.getExtension, L=G.linkProgram, Q=G.getProgramParameter, S=G.getSupportedExtensions, D=%d; window.__pr={mal:[],cual:new Set(),n:0,juega:false}; const T=new WeakMap(); let ocup=0;
 G.getExtension=function(n){ return n==='KHR_parallel_shader_compile'?{COMPLETION_STATUS_KHR:0x91B1}:X.call(this,n); }; G.getSupportedExtensions=function(){ return [...S.call(this),'KHR_parallel_shader_compile']; };
 G.linkProgram=function(p){ const n=performance.now(); ocup=Math.max(ocup,n)+D; T.set(p,ocup); __pr.n++; return L.call(this,p); };   // (se preparan una tras otra, como en un teléfono con un solo hilo para eso)
 const lista=p=>performance.now()>=(T.get(p)||0); G.getProgramParameter=function(p,k){ if(k===0x91B1) return lista(p); if(__pr.juega && !lista(p)){ __pr.mal.push(k); __pr.cual.add(p); } return Q.call(this,p,k); };
 for(const f of ['getUniformLocation','getActiveUniform','getActiveAttrib','useProgram']){ const o=G[f]; G[f]=function(p,...a){ if(p && __pr.juega && !lista(p)){ __pr.mal.push(f); __pr.cual.add(p); } return o.call(this,p,...a); }; } }</script>"""
async def m():
  global html
  async with async_playwright() as p:
    base=html; html=EXT%60+base; b,pg,ev,errs=await abre(p,{'quality':'low'}); J=lambda s: ev("(()=>{ %s })()"%s)
    ok(await J("return LS.hayExt===true || renderer.extensions.has('KHR_parallel_shader_compile')"),'el navegador de mentira avisa que prepara por su lado')
    await J("""window.__viaja=(id,ms)=>{ __va(id); const t=performance.now(); let k=0; while(performance.now()-t<ms){ __F(1); k++; } return k; }; window.__falta=()=>{ const S=SP.on?spaceScene:scene; let n=0; for(const e of LS.L||[]) n++; return n; }; return 1""")
    tot=0
    for id in ['muelle','bosque','meseta','valle','desierto','feria','inicio']:
      await ev("__pr.mal.length=0; __pr.cual.clear(); __pr.juega=true; 1"); 
      for _ in range(12): await ev("__viaja('%s',250); 1"%id if _==0 else "__F(6); 1"); await pg.wait_for_timeout(120)
      r=await ev("__pr.juega=false, [__pr.cual.size,__pr.n]"); tot+=r[0]; ok(r[0]<=3,'al llegar de un salto a «%s» casi nada se usa sin estar listo (solo piezas enormes, que no se pueden esconder)'%id,r)
    for ty in ('bosque','lava'):
      await ev("__pr.mal.length=0; 1"); r=await ev("""(()=>{ let m=null; for(let i=-6;i<7;i++) for(let j=-6;j<7;j++) for(let k=-6;k<7;k++){ const P=planetAt(i,j,k); if(P&&P.type==='%s'&&!P.ast&&P.R<30000&&P.R>3000&&(!m||P.R<m.R)) m=P; } if(!m) return 0; if(SP.on) exitSpace(true); ATM.k=0; ATM.ph=''; enterSpace('walk',{P:m,d:new THREE.Vector3(.3,.5,.8).normalize()}); __F(4); return 1; })()"""%ty)
      if not r: continue
      for _ in range(30): await ev("__F(4); 1"); await pg.wait_for_timeout(120)
      await ev("__pr.mal.length=0; __pr.cual.clear(); __pr.juega=true; 1")
      for _ in range(12): await ev("yaw+=.5; keys.KeyW=true; __F(6); keys.KeyW=false; 1"); await pg.wait_for_timeout(100)
      r=await ev("__pr.juega=false, [__pr.cual.size,__pr.n]"); ok(r[0]==0,'en un planeta de %s, caminando, tampoco'%ty,r)
    ok(tot<=6,'en los siete lugares juntos, unas pocas',tot); await ev("if(SP.on) exitSpace(true); 1")
    # nada se queda esperando para siempre: con el mundo quieto, lo que se dibuja es lo mismo que forzando todo
    for id in ['muelle','valle','feria']:
      await ev("__va('%s'); __F(10); 1"%id)
      for _ in range(40): await ev("__F(4); 1"); await pg.wait_for_timeout(60)
      r=await J("""const g=renderer.getContext(), w=g.drawingBufferWidth, h=g.drawingBufferHeight, f=()=>{ const u=new Uint8Array(w*h*4); g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,u); return u; }; const c=o=>{ LS.on=o; renderer.info.autoReset=true; renderer.render(scene,camera); return [f(),renderer.info.render.calls]; }; const a=c(true), z=c(false); LS.on=false; let d=0; for(let i=0;i<a[0].length;i++) if(Math.abs(a[0][i]-z[0][i])>3) d++; return [d,a[1],z[1]]"""); ok(r[0]==0 and r[1]==r[2],'en «%s» no falta nada por dibujar'%id,r)
    ok(not errs,'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
