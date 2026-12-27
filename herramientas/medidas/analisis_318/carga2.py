import sys,json,asyncio,collections
Q=sys.argv[1]; sys.argv=['x','/home/claude/mundo-peluche.html']; s=open('/tmp/cv.py').read(); s=s.replace('await pg.goto("https://test.local/",timeout=120000)','globals().__setitem__("C",await pg.context.new_cdp_session(pg)); await C.send("Profiler.enable"); await C.send("Profiler.setSamplingInterval",{"interval":500}); await C.send("Profiler.start"); await pg.goto("https://test.local/",timeout=120000)'); exec(s)
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abre(p,{'quality':Q},w=330,h=150,dpr=1); P=(await C.send('Profiler.stop'))['profile']; N={x['id']:x for x in P['nodes']}; own=collections.Counter()
    for i,q in enumerate(P['samples']): own[q]+=P['timeDeltas'][i]/1000
    sys.setrecursionlimit(20000)
    def tot(i): return own[i]+sum(tot(c) for c in N[i].get('children',[]))
    for x in P['nodes']:
      if x['callFrame']['functionName'] in('window.__mpMain','warmUp'):
        T=tot(x['id']); 
        if T<200: continue
        print('==',x['callFrame']['functionName'],round(T),'propio',round(own[x['id']])); A=collections.Counter()
        for c in x.get('children',[]): f=N[c]['callFrame']; A[(f['functionName'] or 'anon')+':'+str(f['lineNumber']+1)]+=tot(c)
        r=0
        for k,v in A.most_common(70): r+=v; print('  %5d %s'%(v,k))
        print('  resto',round(sum(A.values())-r),'en',len(A))
    await b.close()
asyncio.run(m())
