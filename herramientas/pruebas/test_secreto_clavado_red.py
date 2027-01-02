# «Clavado celestial» con un amigo: ve tu mochilita, tu paracaídas abierto y tu confeti al rebotar.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals()); exec(parte('test_secreto_clavado.py','PR2=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); await J[-1][2](PR2); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def da(n,k=3):
      for _ in range(max(1,n//k)):
        for i in range(2): await ev(i,"for(let i=0;i<%d;i++){ paso(1); pcaTick(1/30); sxRebTick(1/30); sxTick(1/30); } 1"%k)
        P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
        for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def j(i,q): return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
    V="const r=[...mp.remotes.values()][0], S=r.obj.userData.sx; return [!!(S&&S.par),S&&S.par?S.par.ce.visible:null,S&&S.par?S.par.ab.visible:null,S?+S.op.toFixed(1):-1,+Math.abs(r.obj.userData.arms[0].rotation.z).toFixed(1)];"
    await ev(0,"ponte(['a','sx_paraca','sx_confeti']); player.pos.set(20,groundAt(20,60,50),60); player.vy=0; 1"); await ev(1,"player.pos.set(26,groundAt(26,60,50),60); player.vy=0; 1"); await da(12)
    r=await j(1,V); ok(r[:3]==[True,True,False],'Beto ve la mochilita de osito de Ana',r)
    await ev(0,"player.pos.y+=50; player.grounded=false; 1"); await da(24); await ev(0,"const A=pcaAccion(); A&&A.run(); 1"); await da(45); r=await j(1,V); ok(r[1]==False and r[2] and r[3]==1 and r[4]>2,'y su paracaídas abierto, con las manos en las cuerditas',r)
    await ev(0,"PCA.on=false; player.pos.set(TR.x,TR.top+4,TR.z); player.vy=0; player.grounded=false; 1"); await ev(1,"player.pos.set(TR.x+12,groundAt(TR.x+12,TR.z,50),TR.z); if(SXC.m) SXC.V.array.fill(-99); 1"); await da(30); r=await j(1,"return [viv(),SXC.m?SXC.m.visible:false];"); ok(r[0]>20 and r[1],'y su confeti al rebotar',r)
    for x in J: ok(not x[3],'sin errores',x[3][:3])
    await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
