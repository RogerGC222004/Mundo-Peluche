exec(open('/home/claude/trabajo/an/base.py').read())
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,sys.argv[1] if len(sys.argv)>1 else 'low')
    await ev("(()=>{ const g=renderer.getContext(); for(const n of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear']) g[n]=()=>{}; return 1; })()")
    # calentar el motor de JS: una vuelta de prueba no se puede (se arma una sola vez); se mide en frío, como pasa de verdad
    print(await ev(r"""(()=>{ const out=[]; for(const [n,G,I] of [['invierno',wiBuildGen,WI],['selva',jiBuildGen,JI],['dulce',diBuildGen,DI]]){ if(I.done){ out.push(n+' ya'); continue; } const g=G(), L=[]; let i=0; for(;;){ const t=performance.now(), r=g.next(), d=performance.now()-t; L.push([+d.toFixed(1),i++]); if(r.done) break; } const tot=L.reduce((a,b)=>a+b[0],0); out.push(n+' pasos '+L.length+' total '+tot.toFixed(0)+' ms · peores '+L.slice().sort((a,b)=>b[0]-a[0]).slice(0,14).map(x=>x[1]+':'+x[0]).join(' ')); 
       const A=[...ARV.K.values()].filter(q=>q.nuevo); const t=performance.now(); arvListo(); out.push('   árboles nuevos '+A.length+' '+(performance.now()-t).toFixed(0)+' ms'); } return out.join('\n'); })()""")); await b.close()
asyncio.run(m())
