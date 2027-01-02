# «El relleno del mundo» entre dos: las mordidas de los dos cuentan, el hoyo se abre para los dos, se ven adentro y salen juntos de la misma burbuja.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")].replace("(amigas|","(relleno|amigas|"),globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals()); exec(parte('test_secreto_relleno.py','IN2=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); await J[-1][2](IN2); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def da(n,k=3):
      for _ in range(max(1,n//k)):
        for i in range(2): await ev(i,"paso(%d); 1"%k)
        P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
        for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def j(i,q): return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
    for i in range(2): await ev(i,"(()=>{ const P=X.P=sand(), d=alto(P); pon(P,d); if(%d){ ve(cerca(SP.pos.clone().sub(P.c).normalize(),0),0); } return 1; })()"%i)
    d=await j(0,"return SP.pos.clone().sub(X.P.c).normalize().toArray();")
    # Ana empieza el hoyo; Beto se para enfrente, del otro lado
    await ev(0,"for(let i=0;i<12;i++) muerde(); 1"); await da(9); r=await j(1,"return [HOY.L.length,HOY.L[0]?hoyN(HOY.L[0]):0,HOY.L[0]?!!HOY.L[0].g:0];"); ok(r==[1,12,True],'Beto ve el hoyo de Ana con sus 12 mordidas',r)
    await ev(1,"(()=>{ const h=HOY.L[0]; SP.pos.copy(h.p).addScaledVector(SP.camFwd,-2.4); AL.S=null; const q=SP.pos.clone().sub(SURF.S.c).normalize(); pisoEn(SURF.S,q,SP.pos); SP.hv=0; mira(h.p); SP.face.copy(SP.camFwd); paso(5); for(let i=0;i<10;i++) muerde(); return 1; })()"); await da(9)
    r=[await j(i,"return [HOY.L.length,hoyN(HOY.L[0]),HOY.L[0].mio,+HOY.L[0].D.toFixed(1)];") for i in range(2)]; ok(r[0][:2]==[1,22] and r[1][:2]==[1,22] and r[1][2]==10 and abs(r[0][3]-r[1][3])<.3,'las de los dos se suman en el mismo hoyo',r)
    await ev(0,"for(let i=0;i<7;i++) muerde(); spaceBite(); 1")
    for _ in range(30):
      await da(3)
      if await ev(0,"!!DEN.tu") and await ev(1,"!!DEN.tu"): break
    r=[await j(i,"return [hoyN(HOY.L[0]),DEN.tu?DEN.tu.ph:null];") for i in range(2)]; ok(r[0]==[30,r[0][1]] and r[0][1] and r[1][1],'a las 30 se rompe para los dos: caen juntos',r)
    await da(36); r=await j(0,"const r=[...mp.remotes.values()][0]; return [DEN.tu&&DEN.tu.ph,r.dnt,r.obj.visible,+r.obj.position.distanceTo(SP.pos).toFixed(1)];"); ok(r[0]=='tubo' and r[1] and r[2] and r[3]<14,'y en el túnel Ana ve caer a Beto junto a ella',r)
    for k in range(40):
      await da(15); 
      if await ev(0,"!DEN.tu&&!DEN.cae") and await ev(1,"!DEN.tu&&!DEN.cae"): break
    r=[await j(i,"const r=[...mp.remotes.values()][0]; return [SURF.S.key,r.obj.visible,+r.obj.position.distanceTo(SP.pos).toFixed(1)];") for i in range(2)]; ok(r[0][0].endswith('/d') and r[0][0]==r[1][0] and r[0][1] and r[1][1] and r[0][2]<30,'adentro se ven',r)
    k=await j(0,"return X.b=DEN.B[0].k;"); Q="(()=>{ const b=DEN.B.find(b=>b.k===%d); ve(b.d,1.3); SP.pos.addScaledVector(SP.camFwd,%s); return 1; })()"
    await ev(0,Q%(k,'.5')); await da(30); await ev(1,Q%(k,'-.5')); 
    for _ in range(40):
      await da(3)
      if await ev(0,"!!DEN.tu"): break
    await da(6); r=[await j(i,"return DEN.tu?DEN.tu.ph:null;") for i in range(2)]; ok(r[0] is not None and r[1] is not None,'los que están en la burbuja salen juntos, aunque uno se haya parado después',r)
    vio=False
    for _ in range(60):
      await da(6)
      if await ev(0,"DBR.length>1"): vio=True
      if await ev(0,"!DEN.tu&&!DEN.cae") and await ev(1,"!DEN.tu&&!DEN.cae"): break
    r=[await j(i,"const r=[...mp.remotes.values()][0]; return [SURF.S.key,r.obj.visible,+r.obj.position.distanceTo(SP.pos).toFixed(1)];") for i in range(2)]; ok(r[0][0]==r[1][0] and not r[0][0].endswith('/d') and r[0][1] and r[0][2]<20 and r[0][2]>.5,'afuera aparecen juntos, sin encimarse',r); ok(vio,'y Ana ve brotar a Beto del suelo')
    # basura por la red
    await ev(0,"(()=>{ const r={uid:'x'}; for(const a of [null,5,['a'],['0,0,0',1,2,3,4,5],[X.P.key,NaN,1,1,3,0],[X.P.key+'/d',1,0,0,9,9],['home',1,0,0,30,300],[{},1,0,0,3,0]]) denParse(r,{hoy:a,brt:a,dnt:a}); return 1; })()"); r=await j(0,"return HOY.L.length;"); ok(r<=1,'los mensajes mal hechos no hacen nada',r)
    for x in J: ok(not x[3],'sin errores',x[3][:3])
    await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
