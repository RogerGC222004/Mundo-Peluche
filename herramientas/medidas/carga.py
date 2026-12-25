import sys,json,asyncio,collections
sys.argv=['x','/home/claude/mundo-peluche.html']; s=open('/tmp/cv.py').read(); s=s.replace('await pg.goto("https://test.local/",timeout=120000)','globals().__setitem__("C",await pg.context.new_cdp_session(pg)); await C.send("Profiler.enable"); await C.send("Profiler.setSamplingInterval",{"interval":1000}); await C.send("Profiler.start"); await pg.goto("https://test.local/",timeout=120000)').replace('await pg.wait_for_function("__T.ev(\'COS.on\')",timeout=60000)','0'); exec(s)
def prof(P,n=45):
  N={x['id']:x for x in P['nodes']}; par={}; [par.__setitem__(c,x['id']) for x in P['nodes'] for c in x.get('children',[])]; S=collections.Counter(); I=collections.Counter()
  for i,q in enumerate(P['samples']):
    d=P['timeDeltas'][i]/1000; f=N[q]['callFrame']; k=f['functionName'] or '(anon):%d'%f['lineNumber']
    if k in('(idle)',): continue
    S[k]+=d; v=set(); x=q
    while x is not None: f=N[x]['callFrame']; v.add(f['functionName'] or '(anon):%d'%f['lineNumber']); x=par.get(x)
    for k in v: I[k]+=d
  print('  total',round(sum(S.values()))); print('  adentro:',', '.join('%s %d'%a for a in I.most_common(n))); print('  propio:',', '.join('%s %d'%a for a in S.most_common(25)))
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abre(p,{'quality':'low'},w=330,h=150,dpr=1); t=await pg.evaluate("performance.now()"); print('carga',round(t)); prof((await C.send('Profiler.stop'))['profile'],90)
    await pg.wait_for_timeout(4000); await C.send('Profiler.start'); await ev("startGame(); 1"); await pg.wait_for_timeout(1500); print('primer 1.5 s'); prof((await C.send('Profiler.stop'))['profile'])
    await ev("window.requestAnimationFrame=()=>0; 1")
    for i in ('selva','barco','desierto','dulce','aero'):
      await C.send('Profiler.start'); await ev("(()=>{ const t=TELEPORTS.find(q=>q.id==='%s'); player.pos.set(t.x,groundAt(t.x,t.z,99),t.z); for(let i=0;i<16;i++){ capLast=0; frame(); } })(); 1"%i); print('llegar',i); prof((await C.send('Profiler.stop'))['profile'],24)
    await b.close()
asyncio.run(m())
