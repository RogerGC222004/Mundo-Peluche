# v324: los amigos se ven a su altura de verdad (montaña, vuelo, estación) y el pasajero de las naves especiales sí llega al espacio.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    N=['Ana','Beto']; J=[]; B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def k(i,q): return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
    async def red():
      P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
      for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def da(n,c=4):
      for _ in range(max(1,n//c)):
        for i in range(2): await ev(i,"paso(%d); 1"%c)
        await red()
    await da(8); o=[]
    for q in ("const T=TELEPORTS.find(t=>t.id==='mirador'); player.pos.set(T.x,groundAt(T.x,T.z,T.yHint),T.z);","player.pos.set(20,groundAt(20,60,50)+150,60);","player.pos.set(STN.X,STN_Y,STN.Z+4);"):
      a=await k(0,q+" player.vy=0; player.vel.set(0,0,0); return player.pos.y;"); await red(); await ev(1,"updateRemotes(1,clock.elapsedTime); updateRemotes(1,clock.elapsedTime); 1"); o.append([round(a),round(await ev(1,"[...mp.remotes.values()][0].obj.position.y"))])
    ok(all(abs(x[0]-x[1])<3 for x in o) and o[0][0]>200 and o[2][0]==2600,'tu amigo te ve a tu altura: en el Mirador, volando alto y en la estación',o)
    for nave in ('platillo','autobus'):
      await ev(0,"stnGetVeh('%s'); 1"%nave)
      for i in (0,1): await ev(i,"if(SP.on) exitSpace(true); player.rk=null; keys.Space=false; 1")
      for _ in range(40):
        for i in (0,1): await ev(i,"player.pos.set(RKS[0].x+4,RKS[0].h,RKS[0].z+3); player.vel.set(0,0,0); poco(200); 1")
        await da(8)
        if await ev(0,"!!islandRocket.ship") and await ev(1,"!!islandRocket.ship || RK.i===0"): break
      a=await ev(0,"TOCAB('Subir')"); await da(200); c=await ev(1,"TOCAB('Subir')"); await da(240); d=await ev(0,"TOCAB('Despegar')"); await da(40); f=[await k(i,"return player.rk&&player.rk.ph;") for i in (0,1)]
      await ev(0,"if(player.rk&&player.rk.ph==='ifly') ISF.p.y=ISF_TOP-25; keys.Space=true; 1"); S=[]
      for _ in range(70): await da(8); S.append([await k(i,"return SP.on?SP.mode:(player.rk?player.rk.ph:'pie');") for i in (0,1)])
      await ev(0,"keys.Space=false; 1"); R=[x for i,x in enumerate(S) if not i or S[i-1]!=x]; d2=await k(1,"const r=[...mp.remotes.values()][0]; return [SP.crew===uidOf(r), Math.round(SP.pos.distanceTo(_ct.set(r.sp[1],r.sp[2],r.sp[3])))];")
      ok(a and c and d and f==['ifly','ibus'] and S[-1]==['fly','ride'] and d2[0] and d2[1]<9000,   # (la nave va a 25,000 m/s: entre un aviso y otro avanza unos 3 km)
         'en %s, el pasajero llega al espacio con el piloto y ahí se queda'%nave,[f,R,d2])
    ok(not J[0][3] and not J[1][3],'sin errores (dos jugadores)',[J[0][3][:2],J[1][3][:2]]); await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
