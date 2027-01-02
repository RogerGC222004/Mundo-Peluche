# El sombrero antojo con un amigo: ve la comida que traes y cómo cambia, aunque acabe de llegar.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals()); exec(parte('test_secreto_antojo.py','PR=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); await J[-1][2](PR); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def da(n,k=3):
      for _ in range(max(1,n//k)):
        for i in range(2): await ev(i,"for(let i=0;i<%d;i++) paso(1); tic(%d); 1"%(k,k))
        P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
        for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def j(i,q): return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
    V="const r=[...mp.remotes.values()][0]; return [trae(r.obj),r.obj.userData.antK||'',ANU.filter(n=>n.t<.9).length];"
    await ev(0,"viste('c'); player.pos.set(20,groundAt(20,60,50),60); player.vy=0; 1"); await ev(1,"player.pos.set(26,groundAt(26,60,50),60); player.vy=0; 1"); await da(18)
    r=await j(1,V); ok(r[0]=='pastelito','Beto ve el pastelito de Ana en la isla',r)
    # Ana cambia (como si llegara de un planeta de queso): a Beto se le cambia también
    await ev(0,"antCambia(plush,'queso'); antT=99; 1"); await da(3); r=await j(1,V); ok(r[:2]==['queso','queso'] and r[2]==1,'al cambiar, Beto ve el queso y la nubecita',r)
    r=await j(1,"const r=[...mp.remotes.values()][0]; const a=JSON.stringify(r.obj.userData.antK); for(const x of ['hola',-1,99,null,{},1.5]) antParse(r,{anj:x}); return [a,JSON.stringify(r.obj.userData.antK)];"); ok(r[0]==r[1],'un dato malo no le hace nada',r)
    await ev(0,"delete wardrobe.eq.sgor; applyOutfit(plush,wardrobe.eq); 1"); await da(18); r=await j(1,V); q=await ev(0,"antPres()===undefined"); ok(r[0]=='' and q,'al quitárselo, Beto ya no lo ve y no se manda nada de más',[r,q])
    # de lejos
    await ev(0,"viste('c'); player.pos.set(20,groundAt(20,60,50),60); antT=99; 1"); await ev(1,"player.pos.set(20,groundAt(20,125,50),125); player.vy=0; 1"); await da(24); r=await j(1,"const r=[...mp.remotes.values()][0], S=r.obj.userData.sx; return [S.lej,S.antL,S.ant.length];"); ok(r[0]>0 and r[1] and r[2]>3,'de lejos se dibuja el sencillo',r)
    for x in J: ok(not x[3],'sin errores',x[3][:3])
    await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
