exec(open('/home/claude/trabajo/an/base.py').read())
async def m():
  async with async_playwright() as p:
    for q in sys.argv[1:]:
      b,pg,ev=await abrir(p,q); R=[]; await ev("(()=>{ const g=renderer.getContext(); for(const n of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear']) g[n]=()=>{}; return 1; })()")
      for eq in ("{}","{top:'sd_roja',hat:'go_azul',gloves:'gu_rojos',socks:'ca_azules',shoes:'zt_verdes',glasses:'ga_sol'}"):
        await ev("wardrobe.eq=%s; applyOutfit(plush,wardrobe.eq); 1"%eq); L=[]
        for t in ('inicio','bosque','muelle','valle','mundo','desierto'):
          await ev("(()=>{ const t=TELEPORTS.find(q=>q.id==='%s'); __lugar(t.x,t.z,t.yHint); __F(20); return 1; })()"%t); await pg.wait_for_timeout(200)
          L.append(await ev("(()=>{ const t0=performance.now(); while(performance.now()-t0<4500) __F(1); let c=0; for(let q=0;q<4;q++){ yaw=q*Math.PI/2; __F(3); renderer.info.autoReset=false; renderer.info.reset(); __F(2); c+=renderer.info.render.calls/2; renderer.info.autoReset=true; } return c/4; })()"))
        R.append(sum(L)/len(L)); print(L, await ev('JSON.stringify([state,SP.on,document.hidden,!!player.mg,ARENA_ANY=0])') if 0 else await ev('JSON.stringify([state,SP.on,document.hidden,!!player.mg,renderer.getContext().isContextLost()])'));
      print(JUEGO.split('/')[-1],q,'dibujos por cuadro, sin ropa %.0f · con ropa %.0f'%tuple(R),flush=True); await b.close()
asyncio.run(m())
