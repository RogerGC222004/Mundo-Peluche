# cuánta memoria de paso (basura) se crea por cuadro y dónde
exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
c=open('/home/claude/trabajo/an/cpu.py').read(); i=c.index('MUDO="'); exec(c[i:c.index('\n',i)])
Q=sys.argv[1]
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q); C=await pg.context.new_cdp_session(pg); await C.send('HeapProfiler.enable'); await ev(MUDO); TT=collections.Counter(); TI=collections.Counter(); nT=0
    for n in ['i inicio','i bosque','i muelle','i desierto','c sala','c Arcade','x 8 amigos','e luna queso','x mapa abierto']:
      pre,nf=E[n]; await ev("(()=>{ %s; __F(150); })(); 1"%pre); await pg.wait_for_timeout(200)
      NF=200; await C.send('HeapProfiler.startSampling',{'samplingInterval':2048,'includeObjectsCollectedByMajorGC':True,'includeObjectsCollectedByMinorGC':True}); await ev("stick.y=-.5; for(let i=0;i<%d;i++){ yaw+=.01; __F(1); } stick.y=0; 1"%NF); P=(await C.send('HeapProfiler.stopSampling'))['profile']
      S=collections.Counter(); I=collections.Counter()
      def anda(nd,via):
        k=(nd['callFrame']['functionName'] or 'anon')+':'+str(nd['callFrame']['lineNumber']+1); s=nd['selfSize']; v=via|{k}; S[k]+=s
        for q in v: I[q]+=s
        for h in nd.get('children',[]): anda(h,v)
      sys.setrecursionlimit(5000); anda(P['head'],frozenset()); tot=sum(S.values())/NF/1024; nT+=NF; TT.update(S); TI.update(I)
      print('==',Q,n,'%.0f kB por cuadro (%.1f MB por segundo a 30)'%(tot,tot*30/1024),' propio:',' · '.join('%s %.1f'%(k,v/NF/1024) for k,v in S.most_common(12)),flush=True)
    print('PROPIO',' · '.join('%s %.2f'%(k,v/nT/1024) for k,v in TT.most_common(40))); print('ADENTRO',' · '.join('%s %.2f'%(k,v/nT/1024) for k,v in TI.most_common(60))); await b.close()
asyncio.run(m())
