# tiempo de pintar y de preparar, versión de ahora contra la copia con ideas (se turnan para que sea parejo)
exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
Q=sys.argv[1]; VS=[v.split(':') for v in sys.argv[2].split(';')]; LUG=sys.argv[3].split(','); W,H,DP=(780,360,2) if len(sys.argv)<5 else (780,360,float(sys.argv[4]))
J=r"""window.__t=()=>{ const gl=renderer.getContext(), u=new Uint8Array(4), S=SP.on?spaceScene:scene, fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,u); let g=0,c=0; for(let q=0;q<4;q++){ __gira(q); __F(4); fin(); let m=1e9; for(let k=0;k<5;k++){ const a=performance.now(); renderer.render(S,camera); fin(); m=Math.min(m,performance.now()-a); } g+=m; } return [+(g/4).toFixed(1),renderer.domElement.width]; };1"""
async def m():
  global html
  async with async_playwright() as p:
    P=[]
    for f,pr in VS:
      src=open(f).read(); tmp='/tmp/t_%s.html'%(pr.replace(',','_') or 'nada'); open(tmp,'w').write("<script>window.__PR='%s'</script>"%pr+src)
      b,pg,ev=await abre(p,{**COMUN,**OPS[Q]},w=W,h=H,dpr=DP,juego=tmp); await pg.wait_for_timeout(2500); await ev(PRE[:PRE.index('/*GLC0*/')]+'window.GLC={z(){}}; '+PRE[PRE.index('/*GLC1*/'):]); await ev("__F(40); 1"); await ev(J); P.append((pr or 'ahora',ev,b))
    T={n:0 for n,_,_ in P}
    for l in LUG:
      r=[]
      for n,ev,b in P: await ev("(()=>{ %s; __F(40); })(); 1"%(VA%l))
      for vuelta in range(2):
        for i,(n,ev,b) in enumerate(P):
          x=json.loads(await ev("JSON.stringify(__t())")); 
          if vuelta==0: r.append(x[0])
          else: r[i]=min(r[i],x[0])
      for (n,_,_),x in zip(P,r): T[n]+=x
      print(l.ljust(10),' '.join('%s %.0f'%(n[:28],x) for (n,_,_),x in zip(P,r)),flush=True)
    a=T[P[0][0]]; print('TOTAL',' · '.join('%s %.0f ms (%+.0f%%)'%(n,v/len(LUG),100*(v/a-1)) for n,v in T.items()))
    for _,_,b in P: await b.close()
asyncio.run(m())
