import sys,json,asyncio,collections
F,Q=sys.argv[1],sys.argv[2]; sys.argv=['x',F]; exec(open('/tmp/cv.py').read().replace('await pg.wait_for_function("__T.ev(\'COS.on\')",timeout=60000)','0'))
INS=r"""(()=>{ const R=renderer, gl=R.getContext(); window.__L=[]; window.__E=[]; let F=null, up=0, upN=0, ct=0, cn=0;
 const w=(o,n,f)=>{ const a=o[n]; o[n]=function(){ const t=performance.now(), r=a.apply(this,arguments); f(performance.now()-t,arguments); return r; }; };
 w(gl,'texImage2D',(d,a)=>{ up+=d; upN++; }); w(gl,'texSubImage2D',(d)=>{ up+=d; upN++; }); w(gl,'linkProgram',d=>{ cn++; ct+=d; }); w(gl,'getProgramParameter',d=>{ ct+=d; });
 const st=window.setTimeout; window.setTimeout=function(f,ms){ const q=new Error().stack.split('\n')[2]; const a=[...arguments]; if(typeof f==='function') a[0]=function(){ const t=performance.now(); f.apply(this,arguments); const d=performance.now()-t; if(d>12) __E.push([Math.round(t),Math.round(d),String(f).slice(0,90)]); }; return st.apply(window,a); };
 const ra=window.requestAnimationFrame; window.requestAnimationFrame=function(f){ return ra.call(window,function(ts){ const t=performance.now(); up=ct=0; upN=cn=0; f(ts); const d=performance.now()-t; __L.push([Math.round(t),+d.toFixed(1),R.info.render.calls,R.info.render.triangles,R.info.programs.length,R.info.memory.textures,R.info.memory.geometries,+up.toFixed(1),upN,+ct.toFixed(1),cn]); }); }; return 1; })()"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abre(p,{'quality':Q},w=330,h=150,dpr=1); print('carga ms',await pg.evaluate("Math.round(performance.now())")); await ev(INS); c=await pg.context.new_cdp_session(pg); await c.send('Profiler.enable'); await c.send('Profiler.setSamplingInterval',{'interval':1000})
    await pg.wait_for_timeout(3000); await ev("window.__t0=performance.now(); 1"); await c.send('Profiler.start'); await ev("startGame(); 1"); await pg.wait_for_timeout(12000); P1=(await c.send('Profiler.stop'))['profile']; await c.send('Profiler.start'); await pg.wait_for_timeout(12000); P2=(await c.send('Profiler.stop'))['profile']
    L,E,t0=json.loads(await pg.evaluate("JSON.stringify([__L,__E,__t0])"))
    print('seg n  media  peor  dib  tri  prog tex geo | subir ms(n) compilar ms(n)')
    for s in range(-3,24):
      X=[x for x in L if s<=(x[0]-t0)/1000<s+1]
      if X: print(s,len(X),round(sum(x[1] for x in X)/len(X),1),max(x[1] for x in X),X[-1][2],X[-1][3],X[-1][4],X[-1][5],X[-1][6],'|',round(sum(x[7] for x in X)),sum(x[8] for x in X),round(sum(x[9] for x in X)),sum(x[10] for x in X))
    print('tareas sueltas >12ms:'); [print(' ',round((e[0]-t0)/1000,1),e[1],e[2]) for e in E[:25]]
    for nm,P in (('0-12 s',P1),('12-24 s',P2)):
      N={n['id']:n for n in P['nodes']}; par={}; [par.__setitem__(ch,n['id']) for n in P['nodes'] for ch in n.get('children',[])]; S=collections.Counter(); I=collections.Counter(); dt=P['timeDeltas']; tot=0
      for i,s in enumerate(P['samples']):
        d=dt[i]/1000; k=N[s]['callFrame']['functionName']
        if k in('(idle)','(program)'): continue
        tot+=d; S[k or '(anon) '+str(N[s]['callFrame']['lineNumber'])]+=d; v=set(); x=s
        while x is not None: f=N[x]['callFrame']; q=f['functionName'] or '(anon) '+str(f['lineNumber']); v.add(q); x=par.get(x)
        for q in v: I[q]+=d
      print('==',nm,'js total',round(tot)); print(' propio:',', '.join('%s %d'%(k,v) for k,v in S.most_common(28))); print(' con lo de adentro:',', '.join('%s %d'%(k,v) for k,v in I.most_common(75)))
    await b.close()
asyncio.run(m())
