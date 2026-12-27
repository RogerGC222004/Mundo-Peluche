exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
Q=sys.argv[1]; NF=80
def prof(P,nf,ni,ns):
  N={x['id']:x for x in P['nodes']}; par={}; [par.__setitem__(c,x['id']) for x in P['nodes'] for c in x.get('children',[])]; S=collections.Counter(); I=collections.Counter()
  for i,q in enumerate(P['samples']):
    d=P['timeDeltas'][i]/1000; k=N[q]['callFrame']['functionName']
    if k in('(idle)','(program)','(root)'): continue
    S[k or '(anon):%d'%N[q]['callFrame']['lineNumber']]+=d; v=set(); x=q
    while x is not None: f=N[x]['callFrame']; v.add(f['functionName'] or '(anon):%d'%f['lineNumber']); x=par.get(x)
    for k in v: I[k]+=d
  return I,S
NO=set('(root) __F frame ev evaluate  renderer.render R.render (anon)'.split())
MUDO="window.__mudo=window.__mudo||(()=>{ const g=renderer.getContext(), N=['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear'], P=WebGL2RenderingContext.prototype, o=N.map(n=>P[n]); return v=>N.forEach((n,i)=>{ if(v) g[n]=function(){}; else delete g[n]; }); })(); __mudo(1); 1"
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q); c=await pg.context.new_cdp_session(pg); await c.send('Profiler.enable'); await c.send('Profiler.setSamplingInterval',{'interval':200}); TI=collections.Counter(); TS=collections.Counter(); tn=0
    L=[('i '+t) for t in ['inicio','pista','muelle','barco','mina','bosque','meseta','valle','barrio1','globos','desierto','selva','futbol']]+['c sala','c Trampolines','c Arcade','c Pelotas','x 8 amigos','e volar','e luna queso','p1','l modo libre']
    E['p1']=("(P=>{ __pl(P); })(__tipo('bosque'))",50); E['l modo libre']=("exitSpace(true); freeEnter(); FREE.play=true",60)
    for n in L:
      pre,nf=E[n]
      try:
        await ev("window.__mudo&&__mudo(0); (()=>{ %s; __F(%d); const g=renderer.getContext(), q=new Uint8Array(4); g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,q); })(); 1"%(pre,max(60,nf))); await pg.wait_for_timeout(200); await ev(MUDO)
        for modo,js in (('girando',"for(let i=0;i<%d;i++){ yaw+=.03; if(SP.on&&SP.mode==='walk') SP.camFwd.applyAxisAngle(SP.up,.03); __F(1); }"%NF),('corriendo',"stick.y=-1; __F(%d); stick.y=0; __F(3)"%NF)):
          await c.send('Profiler.start'); t0=time.time(); await ev("(()=>{ %s })(); 1"%js); P=(await c.send('Profiler.stop'))['profile']; I,S=prof(P,NF,0,0); tot=sum(S.values())/NF
          up=I.get('update',0)/NF; re=max(I.get('render',0),I.get('this.render',0),I.get('R.render',0))/NF
          print('==',n,modo,'total %.2f ms  update %.2f  render %.2f  GC %.2f'%(tot,up,re,S.get('(garbage collector)',0)/NF),flush=True)
          print('   ',' · '.join('%s %.2f'%(k,v/NF) for k,v in I.most_common(75) if v/NF>=.03 and k not in NO)[:1500]); tn+=NF
          TI.update(I); TS.update(S)
      except Exception as e: print(n,'ERR',str(e)[:200])
    print('######## PROMEDIO',Q,'(ms por cuadro)'); print('CON LO DE ADENTRO',' · '.join('%s %.3f'%(k,v/tn) for k,v in TI.most_common(150) if k not in NO)); print('PROPIO',' · '.join('%s %.3f'%(k,v/tn) for k,v in TS.most_common(70)))
    await b.close()
asyncio.run(m())
