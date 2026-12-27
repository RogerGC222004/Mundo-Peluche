exec(open('/home/claude/trabajo/an/base.py').read())
exec(open('/home/claude/trabajo/an/esc.py').read())
import re
Dsrc=open('/home/claude/trabajo/an/desg.py').read(); i=Dsrc.rindex('D=r"""'); D=Dsrc[i+6:Dsrc.index('"""',i+6)]
Q=sys.argv[1]; F=re.compile(sys.argv[2]) if len(sys.argv)>2 else None; SAL=sys.argv[3] if len(sys.argv)>3 else 'gen_'+Q
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q); await ev(D); out={}
    for t in json.loads(await ev("JSON.stringify(Object.keys(STY).filter(k=>k!=='neon'))")): E['p '+t]=(PLAN%t,50)
    E.update(LIB)
    for n,(pre,nf) in E.items():
      if F and not F.search(n): continue
      try: await asyncio.wait_for(ev("(()=>{ %s; })(); 1"%pre),300); await pg.wait_for_timeout(300); r=json.loads(await asyncio.wait_for(ev("JSON.stringify(__aqui(%d))"%nf),300)); r['z']=json.loads(await ev("JSON.stringify(__dz(500,'tri'))")); r['donde']=json.loads(await ev("JSON.stringify([state,SP.on,player.pos.x|0,player.pos.y|0,player.pos.z|0,CDJ.sal,AR.me&&AR.me.a,AR.me&&AR.me.st])"))
      except Exception as e: print(n,'ERR',str(e)[:220].replace('\n',' '),flush=True); continue
      out[n]=r; z=r['z']['P']; print(n.ljust(24),r['peor'],r['log'],r['dib'],'| dc',r['dc'],'tri',r['tri'],'| principal',z['main'],'sombra',z['sombra'],'transp',z['transp'],'| uni',r['uni'],'prog',r['prog'],'tex',r['tex'],'kB',r['bufB']//1000,'|',r['texs'],r['geos'],r['donde'],flush=True)
      json.dump(out,open('/home/claude/trabajo/an/%s.json'%SAL,'w'))
    await b.close()
asyncio.run(m())
