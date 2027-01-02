# La cueva de la fosa con un amigo: se ven adentro, las placas se encienden para los dos, el que llega de golpe la tiene armada y se ve el casco.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals()); exec(parte('test_secreto_cueva.py','PRE=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); await J[-1][2](PRE); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def da(n,k=3):
      for _ in range(max(1,n//k)):
        for i in range(2): await ev(i,"pas(%d); 1"%k)
        P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
        for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def j(i,q): return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
    await ev(0,"irC(-16,0); cueTick(.03,1); 1"); await ev(1,"irC(-15,3); cueTick(.03,1); 1"); await da(24)
    r=await j(1,"const r=[...mp.remotes.values()][0]; return [CUE.listo,+(r.pos.x-CUE.X).toFixed(1),+(r.pos.y-CUE.Y-cuPiso(r.pos.x-CUE.X,r.pos.z-CUE.Z)).toFixed(2),r.obj.visible,CUE.sb.count];"); ok(r[0]==1 and abs(r[1]+16)<.3 and abs(r[2])<.3 and r[3] and r[4]==2,'Beto ve a Ana parada en la cueva, los dos con su sombrita',r)
    await ev(0,"(()=>{ const [x,z]=cuPla(4); irC(x,z); })(); 1"); await da(30); r=await j(1,"return [CUE.lz.map(v=>+v.toFixed(2)),CUE.en];"); ok(r[0][4]>.9 and max(r[0][:4])<.05 and r[1]==-1,'Ana pisa la placa azul y a Beto también se le enciende',r)
    await ev(0,"irC(-16,0); 1"); await da(60); r=await j(1,"return Math.max(...CUE.lz);"); ok(r<.06,'al bajarse, se apaga',r)
    await ev(0,"wardrobe.own.push('sx_casco'); wardrobe.eq=phAvEq('k'); wardrobe.eq.sgor='sx_casco'; applyOutfit(plush,wardrobe.eq); 1"); await da(24); r=await j(1,"const r=[...mp.remotes.values()][0]; sxTick(.03); let n=0; r.obj.traverse(q=>{ if(q.userData.cxHalo && q.visible) n++; }); return [r.obj.userData.outfit.sgor,n];"); ok(r==['sx_casco',2],'Beto ve el casco de Ana con sus luces',r)
    await ev(0,"(()=>{ const q=BENCHES.findIndex(b=>b.y<-300); startPlay('bench',q); })(); 1"); await da(18); r=await j(1,"const r=[...mp.remotes.values()][0], q=BENCHES.find(b=>b.y<-300); return [!!r.pl,Math.hypot(r.obj.position.x-q.x,r.obj.position.z-q.z)];"); ok(r[0] and r[1]<.6,'Ana se sienta en un cojín y Beto la ve sentada',r)
    for x in J: ok(not x[3],'sin errores',x[3][:3])
    await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
