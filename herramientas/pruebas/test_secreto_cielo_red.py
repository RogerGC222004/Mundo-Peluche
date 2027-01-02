# «Más allá del cielo» con un amigo: te ve en el espacio montado en tu criatura, con tus premios puestos y tu estela.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals()); exec(parte('test_secreto_cielo.py','PRE=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); await J[-1][2](PRE); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def red():
      P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
      for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def da(n,k=4):
      for _ in range(max(1,n//k)):
        for i in range(2): await ev(i,"paso(%d); poco(300); sxTick(%d/30); 1"%(k,k))
        await red()
    async def j(i,q): return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
    await ev(0,"for(const k of LG_SEC[0][4]) wardrobe.own.push(k); wardrobe.eq=Object.assign(phAvEq('a'),{sgor:'sx_burbuja',scap:'sx_capa',sest:'sx_estela'}); applyOutfit(plush,wardrobe.eq); player.pos.set(20,groundAt(20,60,50),60); amiga(0,'v'); 1")
    for _ in range(40):
      if await ev(0,"(()=>{ paso(2); poco(800); return !!(AMG.A&&AMG.A.listo&&!AMG.A.oc); })()"): break
    await ev(0,"sube()"); r=await j(0,"const a=truco(.25,60); paso(40); return [a,SP.mode];"); ok(r[1]=='monta','Ana sale al espacio en su criatura',r)
    await da(12); r=await j(1,"const r=[...mp.remotes.values()][0]; return [r.sp&&r.sp[0],r.obj.visible];"); ok(r==[6,False],'desde la isla, Beto no la ve flotando por ahí',r)
    q=await j(0,"return [SP.pos.toArray(),SP.up.toArray()];"); await ev(1,"enterSpace('fly',{noFade:1}); SP.pos.fromArray(%s).addScaledVector(new THREE.Vector3().fromArray(%s),25); SP.speed=0; cabLevanta&&0; 1"%(json.dumps(q[0]),json.dumps(q[1])))
    V="SP.speed=0; SP.pos.copy(window.PB||(window.PB=SP.pos.clone())); const r=[...mp.remotes.values()][0], o=r.obj, q=AMG.R.get(r), c=q&&q.c; camera.position.copy(o.position).add(new THREE.Vector3(0,3,9)); return [r.sp[0],o.visible,o.parent===spaceScene,!!(c&&c.listo&&c.o.visible),c?+c.o.position.distanceTo(o.position).toFixed(1):-1,o.userData.sx?[!!o.userData.sx.cap,!!o.userData.sx.buj,!!o.userData.sx.est]:null];"
    await ev(0,"keys.KeyW=true; 1"); r=None
    for _ in range(30):
      await da(8); r=await j(1,V)
      if r[3]: break
    await da(16); r=await j(1,V); ok(r[:4]==[6,True,True,True] and 0<=r[4]<4,'en el espacio Beto la ve montada en su criatura',r); ok(r[5]==[True,True,True],'con su casco, su capa y su estela',r[5])
    r=await j(1,"const r=[...mp.remotes.values()][0], E=r.obj.userData.sx.est; return [E.q.parent===spaceScene, E.H.length, r.obj.position.toArray().every(Number.isFinite)];"); ok(r[0] and r[1]>3 and r[2],'y su estela la sigue',r)
    await ev(0,"keys.KeyW=false; keys.KeyQ=true; let_n=0; for(let i=0;i<1200&&SP.on;i++) paso(1); keys.KeyQ=false; 1"); await da(24); r=await j(1,"const r=[...mp.remotes.values()][0]; return [r.sp,r.obj.parent===spaceScene];"); ok(r==[None,False],'y cuando Ana vuelve a la isla, ya no está en el espacio',r)
    for x in J: ok(not x[3],'sin errores',x[3][:3])
    await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
