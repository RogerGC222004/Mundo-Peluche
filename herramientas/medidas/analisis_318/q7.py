exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
async def m():
  async with async_playwright() as p:
    for q in ('low','ultra'):
      b,pg,ev=await abrir(p,q); R=[]
      for l in T[::4]:
        x=json.loads(await ev(r"""(()=>{ %s; __F(24); const n=()=>{ let c=0; for(let q=0;q<4;q++){ __gira(q); __F(3); c+=renderer.info.render.calls; } return c/4; }; const a=n(); const L=[]; plush.traverse(x=>{ if(x.isMesh){ L.push([x,x.layers.mask]); x.layers.mask=0; } }); const b=n(); for(const [x,m] of L) x.layers.mask=m; return JSON.stringify([a,b]); })()"""%(VA%l))); R.append((l,*x))
      a=sum(r[1] for r in R)/len(R); s=sum(r[2] for r in R)/len(R); print(q,'dibujos con tu peluche %.0f, sin él %.0f → %.0f (%.0f%%)'%(a,s,a-s,100*(a-s)/a)); print('  ',' '.join('%s %.0f/%.0f'%r for r in R))
      print('   ',await ev(r"""(()=>{ const t=TELEPORTS[0]; __lugar(t.x,t.z); __F(40); const g=renderer.getContext(), u=new Uint8Array(4), fin=()=>g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,u), med=()=>{ fin(); let m=1e9; for(let k=0;k<3;k++){ const a=performance.now(); __F(10); fin(); m=Math.min(m,(performance.now()-a)/10); } return +m.toFixed(1); }; const o={}; o.jugando=med(); openMapBtn(); __F(6); o.mapa=med(); const r0=renderer.render; renderer.render=()=>{}; o.mapaSinMundo=med(); renderer.render=r0; closeMap(); show('pause'); __F(2); o.pausa=med(); renderer.render=()=>{}; o.pausaSinMundo=med(); renderer.render=r0; show('play'); openInv(); __F(3); o.inventario=med(); return JSON.stringify(o); })()"""),flush=True)
      await b.close()
asyncio.run(m())
