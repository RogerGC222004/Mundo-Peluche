# v324, cosas que se quedaban raras: el balde que dejas lejos regresa, la mascota te espera si vuelas alto, las gaviotas se apartan de lado del helicóptero, no hay muñecos de nieve en el barco,
# caer de la Meseta sin brincos, una pelota del Modo libre la carga una sola persona y desde las gradas se ve el partido de tus amigos.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def '+'m():'),globals())
exec(parte('test_v324_menu_botones.py','Z=r"""','async def '+'m():'),globals())
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); await ev(Z)
    async def j(q):
      try: return json.loads(await ev("(async()=>{ const r=await (async()=>{"+q+"})(); return JSON.stringify(r); })()"))
      except Exception as e: return ['FALLA',str(e)[:250]]+[None]*9
    def si(f):
      try: return bool(f())
      except Exception: return False
    r=await j("""const b=PIER.buckets[0], o=[], lejos=()=>+Math.hypot(b.pos.x-b.home.x,b.pos.z-b.home.z).toFixed(1); b.items=[0,1]; zIr(b.home.x+1,b.home.z,b.home.y); takeBucket(b); zIr(20,60); dropBucket(); o.push(lejos()); const pasa=(s,x,z)=>{ for(let i=0;i<s;i++){ player.pos.set(x,groundAt(x,z,60),z); paso(5,.2); } }; pasa(240,20,60); o.push(lejos()); pasa(4,90,60); o.push(lejos(),b.o.position.distanceTo(b.home)<.01,b.items.length); zIr(b.home.x+1,b.home.z,b.home.y); takeBucket(b); pasa(200,20,60); o.push(player.bucket); dropBucket(); pasa(60,90,60); o.push(lejos()); return o;""")
    ok(si(lambda: r[0]>20 and r[1]==r[0] and r[2]==0 and r[3] and r[4]==2 and r[5]==0 and r[6]>20),'el balde que dejas lejos regresa al muelle con sus peces a los 3 minutos (no si estás junto a él, ni antes)',r)
    r=await j("""pets.own=['conejo'].filter(k=>PET_BY[k]).length?['conejo']:[Object.keys(PET_BY)[0]]; pets.eq=pets.own[0]; const zp=(n,f)=>window.zp(n,i=>{ if(f) f(i); petsUpdate(1/30,clock.elapsedTime); }); zIr(20,60); zp(60); const I=myPet.inst, o=[!!I&&I.P.root.visible]; const g=groundAt(20,60,50); let n=0, v0=I.P.root.visible, sal=0, py=I.y; for(let i=0;i<30*12;i++){ player.pos.set(20,g+30+Math.sin(i*.05),60); player.vy=0; player.grounded=false; zp(1); if(I.P.root.visible!==v0){ n++; v0=I.P.root.visible; } if(Math.abs(I.y-py)>3) sal++; py=I.y; } o.push(n,sal,I.P.root.visible); zIr(20,60); zp(60); o.push(I.P.root.visible,+Math.hypot(I.x-20,I.z-60).toFixed(1)); zIr(START.x,START.z,START.top); zp(40); o.push(I.P.root.visible); let T=null; for(let r=300;r<3000&&!T;r+=20) for(let a=0;a<6.28;a+=.3){ const x=Math.cos(a)*r,z=Math.sin(a)*r; if(SEA_Y-terrainH(x,z)>30&&SEA_Y-terrainH(x,z)<45){ T=[x,z]; break; } } player.pos.set(T[0],SEA_Y-.4,T[1]); player.swim=true; player.grounded=false; for(let i=0;i<60;i++){ player.pos.y=SEA_Y-.4; player.swim=true; zp(1); } o.push(I.P.root.visible); return o;""")
    ok(si(lambda: r[0] and r[1]<=1 and r[2]==0 and not r[3] and r[4] and r[5]<8 and r[6] and r[7]),'volando alto, tu mascota te espera (sin aparecer y caerse) y vuelve al bajar; en el castillo y nadando sigue contigo',r)
    r=await j("""const i=aircraft.findIndex(a=>a.T.kind==='heli'), q=player.ac, o=[]; const prueba=(G,ac)=>{ G.q=null; player.ac=ac?{i,mode:'seated',seat:0}:null; let mx=0,my=0; player.pos.set(100,20,100); for(let k=0;k<900;k++){ player.pos.y=20+k*.1; chqEsquiva(G,100+chqX(G),22+Math.max(0,k*.1-0)*0+chqY(G),100.4+chqZ(G),3,1/30); mx=Math.max(mx,G.q?Math.hypot(G.q.x,G.q.z):0); my=Math.max(my,G.q?Math.abs(G.q.y):0); } return [+mx.toFixed(1),+my.toFixed(1)]; }; o.push(prueba({},true)); const P={}; player.ac={i,mode:'seated',seat:0}; let al=0; for(let k=0;k<900;k++){ const y=22+chqY(P); player.pos.set(100,y-1.8,100); chqEsquiva(P,100+chqX(P),y,100.2+chqZ(P),3,1/30); al=Math.max(al,chqY(P)); } o.push(+al.toFixed(1)); player.ac=null; const A={}; for(let k=0;k<900;k++){ const y=22+chqY(A); player.pos.set(100,y-1.8,100); chqEsquiva(A,100+chqX(A),y,100.2+chqZ(A),3,1/30); } o.push(+Math.hypot(A.q.x,A.q.y,A.q.z).toFixed(1)); player.ac=q||null; return o;""")
    ok(si(lambda: r[0][0]>5 and r[0][0]<=8.1 and r[1]<1 and r[2]<=8.1),'las gaviotas se apartan de lado del helicóptero y nunca se alejan más de 8 m',r)
    r=await j("""const s=[SH.x,SH.z,SH.v], n0=WX.sm.length; WX.s=1; const [x,z]=[SH.x,SH.z]; shipOnDeck=true; player.pos.set(x,SH.DECK+.05,z); player.grounded=true; paso(2); const d=shipOnDeck; wxMakeSnowman(); const a=WX.sm.length-n0; zIr(20,60); wxMakeSnowman(); const c=WX.sm.length-n0; return [d,a,c];""")
    ok(si(lambda: r[0] and r[1]==0 and r[2]==1),'en la cubierta del barco no se hacen muñecos de nieve; en tierra, sí',r)
    r=await j("""const M={}; let n=0; const R=(()=>{ let s=7; return ()=>(s=(s*16807)%2147483647)/2147483647; })(); const corre=(x0,z0,y0,w,N,nom)=>{ zIr(x0,z0,y0); player.grounded=true; yaw=w; keys.KeyW=true; for(let i=0;i<N;i++){ const a=player.pos.clone(); paso(1); if(i<3||a.y>MES.top-.3) continue; const d=Math.hypot(player.pos.x-a.x,player.pos.z-a.z); M[nom]=Math.max(M[nom]||0,+d.toFixed(2)); n++; } keys.KeyW=false; }; const bajo=[]; for(let k=0;k<48;k++){ const f=k/48*6.283, r=mesRim(f)-6; corre(MES.x+Math.cos(f)*r,MES.z+Math.sin(f)*r,MES.top+.1,Math.atan2(-Math.cos(f),-Math.sin(f)),150,'orilla'); bajo.push(player.pos.y<MES.top-3); } for(const S of MES.slabs) for(let k=0;k<4;k++){ const a=k*1.57; corre(S.x+(S.r1?S.r1*.8*Math.cos(a):0),S.z+(S.r1?S.r1*.8*Math.sin(a):0),Math.max(S.h0,S.h1)+.3,R()*6.28,120,'subida'); } return [n,bajo.filter(Boolean).length,M];""")
    ok(si(lambda: r[1]>35 and all(v<=1 for v in r[2].values())),'caer por la orilla de la Meseta: resbalas poco a poco, sin brincos',r)
    ok(not er,'sin errores',er[:3]); await b.close()
    # dos jugadores
    N=['Ana','Beto']; J=[]; B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); await J[-1][2](Z); print('abierto',n,flush=True)
    ev=lambda i,x: J[i][2](x)
    async def k(i,q):
      try: return json.loads(await ev(i,"JSON.stringify((()=>{"+q+"})())"))
      except Exception as e: return ['FALLA',str(e)[:200]]+[None]*9
    async def red():
      P=[json.loads(await ev(i,"MANDA9()")) for i in range(2)]
      for i in range(2): await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    async def da(n,c=4):
      for _ in range(max(1,n//c)):
        for i in range(2): await ev(i,"for(const r of mp.remotes.values()){ if(r.fbm) r.fbmT=performance.now(); } zp(%d); 1"%c)
        await red()
    # el partido desde las gradas
    await ev(0,"player.pos.set(FB.plate[0],STAD.h+.1,FB.plate[1]); paso(4); fbPlay(0,1); 1"); await ev(1,"player.pos.set(STAD.x,STAD.h+6,STAD.z+STAD.TS*(STAD.OZ+2)); player.grounded=true; 1"); await da(40)
    async def ve(): return [await k(i,"return [FB.ents.length,STAD_FX.score.join('-'),STAD_FX.clock,+(FB.p.x-STAD.x).toFixed(1),+(FB.p.z-STAD.z).toFixed(1),!!FB.M,FB.act,FB.ents.slice(0,20).sort((a,b)=>a.id-b.id).map(e=>[+(e.pos.x-STAD.x).toFixed(1),+(e.pos.z-STAD.z).toFixed(1)])];") for i in range(2)]
    await ev(1,"player.pos.set(STAD.x,STAD.h+6,STAD.z+STAD.TS*(STAD.OZ+2)); 1"); await da(160); a=await ve(); await ev(0,"FB.M.t=95; STAD_FX.score=[2,1]; stadBoard(); 1"); await da(40); c=await ve()
    def cerca(q): return max([max(abs(u[0]-v[0]),abs(u[1]-v[1])) for u,v in zip(q[0][7],q[1][7])]+[99 if not q[1][7] else 0])
    ok(si(lambda: a[1][0]==a[0][0]>=20 and not a[1][5] and not a[1][6] and cerca(a)<4 and c[1][1]=='2-1' and c[1][2]>='01:3' and abs(c[0][3]-c[1][3])<8),'desde las gradas ves el partido de tu amigo: los jugadores, el balón, el marcador y el reloj',[[x[:7] for x in a+c],cerca(a) if si(lambda: cerca(a)+1) else None])
    await ev(1,"player.pos.set(FB.plate[0],STAD.h+.1,FB.plate[1]); player.vel.set(0,0,0); paso(2); fbJoin(fbFindNetMatch(),1); 1"); await da(60); r=await k(1,"return [!!FB.M, FB.me&&FB.me.team, FB.ents.length, STAD_FX.score.join('-')];"); ok(si(lambda: r[0] and r[1]==1 and r[2]>=19 and r[3]=='2-1'),'y de ahí te puedes unir, como siempre',r)
    await ev(1,"fbMatchEnd(); player.pos.set(STAD.x,STAD.h+6,STAD.z+STAD.TS*(STAD.OZ+2)); 1"); await da(40); r=[await k(1,"return [FB.ents.length];")]; await ev(0,"fbMatchEnd(); 1"); await da(40); r.append(await k(1,"return [FB.ents.length,STAD_FX.score.join('-'),STAD_FX.clock];")); ok(si(lambda: r[0][0]>=20 and r[1][0]==1 and r[1][2]=='00:00'),'cuando termina, la cancha vuelve a como estaba',r)
    # una pelota, una persona (Modo libre)
    await ev(0,"fnReset(); freeLimits(true); FNET.on=true; FNET.host=true; FNET.code='X'; FNET.hostPid=MY_PID; FNET.hostName='Ana'; FREE.loaded=null; freeEnter('net'); fnHostInit(); 1"); await ev(0,"zp(4); const q=freeAddDyn(Object.keys(FREE_PHYS_BY).find(k=>/futbol|pelota|balon/i.test(k))||'pelota',FREE.X+2,FREE.Y+.5,FREE.Z); fnLocalAdd(q); window.zN=q.nid; 1"); await da(20)
    for _ in range(12):
      if await ev(1,"FNET.on && FREE.dyn.length>0"): break
      await da(20); await asyncio.sleep(.25)
    for quien in (0,1):
      pass
    G="(()=>{ const d=FREE.dyn[0]; if(!d) return 0; player.pos.set(d.root.position.x-1,FREE.Y+.05,d.root.position.z); freeGrab(d); return 1; })()"; x=[await ev(0,G),await ev(1,G)]; o=[await k(i,"return !!FREE.hold;") for i in (0,1)]
    for _ in range(10): await da(8); await asyncio.sleep(.1)
    o+=[await k(i,"return !!FREE.hold;") for i in (0,1)]; await ev(1,"freeGrab(FREE.dyn[0]); 1"); o.append(await k(1,"return !!FREE.hold;")); await ev(0,"freeRelease(0); 1"); await da(24); await ev(1,G); await da(8)
    for _ in range(8): await da(8); await asyncio.sleep(.1)
    o+=[await k(0,"return !!FREE.hold;"),await k(1,"return !!FREE.hold;")]
    ok(x==[1,1] and o==[True,True,True,False,False,False,True],'si dos agarran la misma pelota, se la queda uno; cuando la suelta, el otro ya la puede tomar',[x,o])
    ok(not J[0][3] and not J[1][3],'sin errores (dos jugadores)',[J[0][3][:2],J[1][3][:2]]); await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
