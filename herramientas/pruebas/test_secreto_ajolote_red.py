# El ajolote entre amigos: Beto se sube con Ana aunque no tenga el logro, cada quien en su cristal; van juntos por tierra, aire y mar, y bajan suave si Ana se va.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals()); exec(parte('test_secreto_cueva.py','PRE=r"""','async def '+'m():'),globals()); exec(parte('test_secreto_ajolote.py','AJ=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); await J[-1][2](PRE); await J[-1][2](AJ); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x); extra=[]
    async def da(n,k=3):
      for _ in range(max(1,n//k)):
        for i in range(2): await ev(i,"pas(%d); poco(60); 1"%k)
        P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
        for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]+[{'peer':q['peer'],'presence':{**P[q['de']],**q['pr']}} for q in extra if q['de']!=i or q.get('todos')]))
    async def j(i,q): return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
    R0="const r=[...mp.remotes.values()].find(r=>r.name==='%s');"
    await ev(0,"LG.x.ajo=1; lgSecClaim('ajo'); AMG.nom=null; 1")
    for i,d in ((0,0),(1,4)): await ev(i,"(()=>{ const X=TR.x+70, Z=TR.z+30+%d; player.pos.set(X,groundAt(X,Z,50),Z); player.swim=false; dir(1,0); return 1; })()"%d)
    await ev(0,"amgLlama('ajolote'); nac(); 1"); await da(60)
    r=await j(1,"return [LG.x.ajo|0,AMG.L.length,[...AMG.R.values()].map(q=>[q.c&&q.c.listo,q.c&&+q.c.s.toFixed(2)]),botones()];"); ok(r[0]==0 and r[1]==0 and r[2] and r[2][0][0] and r[2][0][1]==1 and not any('Subirte' in x for x in r[3]),'Beto ve al ajolote de Ana siguiéndola; todavía no hay a qué subirse',r)
    AC="(()=>{ const r=[...mp.remotes.values()].find(r=>r.name==='Ana'), c=ajoDe(uidOf(r)), v=new THREE.Vector3().crossVectors(c.up,c.hd).normalize().multiplyScalar(3.6); if(SP.on){ SP.pos.copy(r.spPos).add(v); SP.hv=0; AL.S=null; } else { player.pos.set(r.pos.x+v.x,0,r.pos.z+v.z); player.pos.y=groundAt(player.pos.x,player.pos.z,r.pos.y+4); player.vel.set(0,0,0); } return 1; })()"   # Beto se acerca caminando
    await ev(0,"AMG.A=AMG.V[0]; amgSubir(AMG.V[0]); 1"); await da(60); await ev(1,AC); await da(9)
    r=await j(1,R0%'Ana'+"const c=ajoDe(uidOf(r)); return [!!c,c&&+c.s.toFixed(2),c&&r.obj.position.distanceTo(c.M.A.by.placa0.getWorldPosition(new THREE.Vector3())),botones()];"); ok(r[0] and r[1]>.95 and r[2]<1.1 and 'Subirte con Ana' in r[3],'Ana se monta: Beto la ve en el primer cristal y le sale «Subirte con Ana»',r)
    await ev(1,"scanActions(); [actA,actB,actC].find(a=>a&&/Subirte/.test(a.label)).run(); 1"); await da(18)
    r=await j(1,"const c=AJP.c; return [AJP.on,AJP.i,plush.position.distanceTo(c.M.A.by.placa1.getWorldPosition(new THREE.Vector3())),player.pos.distanceTo(plush.position),botones(),camera.position.distanceTo(player.pos)];"); ok(r[0] and r[1]==1 and r[2]<1.1 and r[3]<.05 and r[4]==['Bajarte de Dormilón'] and 4<r[5]<30,'Beto va sentado en el segundo cristal',r)
    r=await j(0,R0%'Beto'+"return [r.aj,r.obj.position.distanceTo(AMG.A.M.A.by.placa1.getWorldPosition(new THREE.Vector3())),AMG.A.lzA[1]>.5,AMG.A.lzA[4]<.4,r.obj.visible];"); ok(r[0] and r[0][1]==1 and r[1]<1.1 and r[2] and r[3] and r[4],'Ana lo ve ahí, y su cristal brilla',r)
    # caminar y volar juntos
    a=await j(1,"return player.pos.toArray();"); await ev(0,"dir(1,0); AMG.ma.y0=yaw; keys.KeyW=true; keys.Space=true; 1"); await da(75); await ev(0,"keys.Space=false; 1"); await da(15)
    r=await j(1,"const c=AJP.c, a=%s; return [AJP.on,Math.hypot(player.pos.x-a[0],player.pos.z-a[2]),alt(),plush.position.distanceTo(c.M.A.by.placa1.getWorldPosition(new THREE.Vector3())),c.qv];"%json.dumps(a)); ok(r[0] and r[1]>20 and r[2]>12 and r[3]<1.1 and r[4]>.9,'vuelan juntos sin despegarse',r)
    r=await j(1,"keys.KeyW=true; keys.Space=true; const p=player.pos.clone(); pas(3); keys.KeyW=keys.Space=false; jump(); camMode='first'; pas(2); const h=camera.position.distanceTo(plush.position); camMode='third'; pas(10); return [AJP.on,!!player.pg,h];"); ok(r[0] and r[1] and 1<r[2]<2.2,'aunque Beto apriete botones, va sentado (y en primera persona ve desde su cristal)',r)
    # otro amigo en el mismo lugar: uno se recorre
    u=await ev(0,"myUid"); ub=await ev(1,"myUid"); extra.append({'peer':'Caro','de':1,'todos':1,'pr':{'id':'0000aaaa','n':'Caro','aj':[u,1],'cy':None}}); await da(18)
    r=await j(1,"return [AJP.on,AJP.i,[...mp.remotes.values()].map(r=>[uidOf(r),r.aj&&r.aj[1]])];"); ok(r[0] and r[1]==2,'si dos escogen el mismo cristal, uno se recorre',r)
    r=await j(0,"return [...mp.remotes.values()].map(r=>{ const b=r.aj&&AMG.A.M.A.by['placa'+r.aj[1]]; return [r.aj&&r.aj[1],b?r.obj.position.distanceTo(b.getWorldPosition(new THREE.Vector3())):99]; });"); ok(sorted(x[0] for x in r)==[1,2] and max(x[1] for x in r)<1.1,'Ana los ve a los dos, cada quien en el suyo',r)
    extra.clear(); await da(12)
    # al agua
    await ev(0,"(()=>{ const a=.3, R=costa(a)+160, x=Math.cos(a)*R, z=Math.sin(a)*R; player.pos.set(x,SEA_Y+3,z); player.vel.set(0,0,0); keys.KeyW=false; touchHold.down=true; return 1; })()"); await ev(1,"(()=>{ const a=.3, R=costa(a)+160; player.pos.set(Math.cos(a)*R,SEA_Y+8,Math.sin(a)*R); camera.position.copy(player.pos); return 1; })()"); await da(75); await ev(0,"touchHold.down=false; 1"); await da(9)
    r=await j(1,"const c=AJP.c; return [AJP.on,c&&c.cl,c&&plush.position.distanceTo(c.M.A.by['placa'+AJP.i].getWorldPosition(new THREE.Vector3())),plush.position.y-SEA_Y];"); ok(r[0] and r[1]==2 and r[2]<1.1 and r[3]<0,'bucean juntos',r)
    await ev(0,"keys.Space=true; 1"); await da(120); await ev(0,"keys.Space=false; 1"); await da(6)
    r=await j(1,"return [AJP.on,AJP.c&&AJP.c.cl,plush.position.y-SEA_Y];"); ok(r[0] and r[1]==0 and r[2]>6,'y salen volando',r)
    # Ana se baja: Beto cae suave
    await ev(0,"(()=>{ const X=TR.x+70, Z=TR.z+30; player.pos.set(X,groundAt(X,Z,50)+26,Z); player.vel.set(0,0,0); player.vy=0; return 1; })()"); await ev(1,"(()=>{ const X=TR.x+70, Z=TR.z+30; player.pos.set(X,groundAt(X,Z,50)+30,Z); camera.position.copy(player.pos); return 1; })()"); await da(30); a=await j(1,"return [AJP.on,alt()];"); await ev(0,"amgBajar(); 1"); vy=0; lo=0
    for _ in range(70):
      await da(6); q=await j(1,"return [AJP.on,player.vy,alt(),player.grounded,player.pg];"); vy=min(vy,q[1])
      if not q[0] and q[3]: break
    ok(a[0] and a[1]>15 and not q[0] and q[3] and q[4] is None and vy>-9,'si Ana se baja en el aire, Beto cae despacito y queda libre',[a,q,vy])
    # bajarse solo
    await ev(0,"(()=>{ const X=TR.x+70, Z=TR.z+30; player.pos.set(X,groundAt(X,Z,50),Z); player.vel.set(0,0,0); return 1; })()"); await ev(1,"(()=>{ const X=TR.x+70, Z=TR.z+33; player.pos.set(X,groundAt(X,Z,50),Z); player.vel.set(0,0,0); return 1; })()"); await da(45); await ev(0,"AMG.A=AMG.V[0]; amgSubir(AMG.V[0]); 1"); await da(45); await ev(1,AC); await da(9)
    r=await j(1,"scanActions(); const q=[actA,actB,actC].find(a=>a&&/Subirte/.test(a.label)); if(!q) return botones(); q.run(); pas(6); const a=AJP.on; scanActions(); actA.run(); pas(60); return [a,AJP.on,player.grounded,Math.abs(plush.rotation.x)+Math.abs(plush.rotation.z)<.1,alt()];"); ok(r[:4]==[True,False,True,True],'Beto también se baja cuando quiere',r)
    # en un planeta
    await ev(0,"amgBajar(); window.PL=tipos('sandia',1,40000)[0]; 1"); 
    for i in range(2): await ev(i,"(()=>{ const P=tipos('sandia',1,40000)[0]; const S=makeSurf(P), R=rngOf(9); let d=null; for(let i=0;i<900&&!d;i++){ const q=rdirOf(R); if(surfSR(S,q)-liquidR(S,q)>8 && flatAt(S,q)) d=q.clone(); } const e=new THREE.Vector3(d.y,-d.x,0).normalize(); d.addScaledVector(e,%f/P.R).normalize(); pon(P,d); return 1; })()"%(i*4))
    await ev(0,"nac(); 1"); await da(45); await ev(0,"AMG.A=AMG.V[0]; amgSubir(AMG.V[0]); 1"); await da(60); await ev(1,AC); await da(9)
    r=await j(1,"const q=(spaceActions()||[]).find(a=>a&&/Subirte/.test(a.label)); if(!q) return ['no',(spaceActions()||[]).map(a=>a&&a.label),SP.pos.distanceTo([...mp.remotes.values()][0].spPos)]; q.run(); return ['si'];"); await ev(0,"keys.KeyW=true; keys.Space=true; 1"); await da(60); await ev(0,"keys.Space=false; 1"); await da(9)
    q=await j(1,"const c=AJP.c; return [AJP.on,c&&plush.position.distanceTo(c.M.A.by['placa'+AJP.i].getWorldPosition(new THREE.Vector3())),SP.pos.distanceTo(SURF.S.c)-surfR(SURF.S,SP.pos.clone().sub(SURF.S.c).normalize()),(spaceActions()||[]).filter(Boolean).map(a=>a.label),camera.position.distanceTo(SP.pos)];"); ok(r==['si'] and q[0] and q[1]<1.1 and q[2]>8 and q[3]==['Bajarte de Dormilón'] and q[4]<45,'en un planeta también van juntos',[r,q])
    r=await j(0,R0%'Beto'+"return [r.aj,r.obj.position.distanceTo(AMG.A.M.A.by.placa1.getWorldPosition(new THREE.Vector3()))];"); ok(r[0] and r[1]<1.1,'y Ana lo ve en su cristal',r)
    await ev(0,"exitSpace(true); 1"); await da(30); mn=0
    for _ in range(60):
      await da(6); q=await j(1,"return [AJP.on,SP.vy,SP.hv,SP.on];"); mn=min(mn,q[1])
      if not q[0] and q[2]<.1: break
    ok(not q[0] and q[2]<.1 and q[3] and mn>-9,'si Ana se va del planeta, Beto baja suave',[q,mn])
    for x in J: ok(not x[3],'sin errores',x[3][:3])
    await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
