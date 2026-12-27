# trabajo de la página (no del juego 3D) mientras juegas: acomodar, pintar, juntar capas
import asyncio,json,sys,collections
sys.argv=['x','/home/claude/mundo-peluche.html']; exec(open('/tmp/cv.py').read())
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abre(p,{'quality':'min','ultra':True,'cons':'nunca','fpsCap':'free','autoRes':False},w=780,h=360,dpr=1); await ev("startGame(); 1"); await pg.wait_for_timeout(9000)
    await ev("window.__n=0; { const f=frame; frame=function(){ __n++; return f.apply(this,arguments); }; } 1")
    C=await pg.context.new_cdp_session(pg)
    async def mide(n,js,seg=5):
      E=[]; fin=asyncio.Event(); h1=lambda e:E.extend(e['value']); h2=lambda e:fin.set(); C.on('Tracing.dataCollected',h1); C.on('Tracing.tracingComplete',h2)
      n0=await ev("performance.now()"); await ev(js+'; 1'); f0=await ev("renderer.info.render.frame"); await C.send('Tracing.start',{'transferMode':'ReportEvents','traceConfig':{'includedCategories':['devtools.timeline','disabled-by-default-devtools.timeline.invalidationTracking']}}); await pg.wait_for_timeout(seg*1000); f1=await ev("renderer.info.render.frame"); await C.send('Tracing.end'); await fin.wait(); C.remove_listener('Tracing.dataCollected',h1); C.remove_listener('Tracing.tracingComplete',h2)
      S=collections.Counter(); K=collections.Counter(); 
      for e in E:
        if e.get('ph')=='X' and e['name'] in('Layout','UpdateLayoutTree','Paint','PrePaint','Layerize','Commit','UpdateLayer','RasterTask','CompositeLayers','HitTest','ParseHTML','FunctionCall','FireAnimationFrame','TimerFire'): S[e['name']]+=e.get('dur',0)/1000; K[e['name']]+=1
      inv=collections.Counter(); 
      for e in E:
        if 'Invalidat' in e['name']:
          d=e.get('args',{}).get('data',{}); inv[(e['name'][:34],str(d.get('nodeName',''))[:70],str(d.get('reason') or d.get('extraData') or '')[:50])]+=1
      nf=max(1,K['FireAnimationFrame']); print('==',n,'cuadros',nf,'|',' · '.join('%s %.1f/cuadro %.2f ms'%(k,K[k]/nf,S[k]/nf) for k in S if k not in('FunctionCall',))); [print('     ',v,*k) for k,v in inv.most_common(9)]
    await mide('quieto','0'); await mide('caminando',"stick.y=-1"); await mide('girando',"stick.y=0; window.__g=setInterval(()=>{ yaw+=.05; },30)"); await ev("clearInterval(__g); 1"); await mide('mapa abierto',"openMapBtn()"); await mide('pausa',"closeMap(); show('pause')"); await mide('menu',"show('menu')")
    await b.close()
asyncio.run(m())
