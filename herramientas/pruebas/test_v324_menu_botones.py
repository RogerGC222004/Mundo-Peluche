# v324, menú, viajes y botones: salir al menú limpia todo, los botones miran tu altura, la bandera te baja del globo, la Dulcería no te manda al castillo para tus amigos,
# dos en Cuco no quedan encimados y caer sobre Cuco no te deja adentro.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_secreto_cielo.py','PRE=r"""','async def '+'m():'),globals())
exec(parte('test_v323_grupo.py','H=r"""','async def '+'m():'),globals())
Z=r"""window.z_off=0; { const a=performance.now.bind(performance), d=Date.now.bind(Date); performance.now=()=>a()+z_off; Date.now=()=>d()+z_off; } window.zp=(n,f)=>{ for(let i=0;i<n;i++){ z_off+=1000/30; if(f) f(i); paso(1); } };
window.zb=()=>{ try{ scanActions(); }catch(e){} const L=[]; for(const a of [...(Array.isArray(PA)?PA:[]),actA,actB]) if(a&&a.label&&!L.includes(a.label)) L.push(a.label); return L; };
window.zIr=(x,z,h)=>{ if(SP.on) exitSpace(true); if(player.pg) stopPlay(); player.ac=null; player.pos.set(x,h!==undefined?h:groundAt(x,z,500),z); player.vel.set(0,0,0); player.vy=0; player.swim=false; player.grounded=h===undefined; for(const k of ['KeyW','KeyS','KeyA','KeyD','Space','KeyQ']) keys[k]=false; zp(3); };
// el botón que sale en un punto, a su altura y h metros más arriba (quieto ahí)
window.zAlt=(x,z,y,t,h)=>[0,...h].map(q=>{ zIr(x,z,y+q); player.pos.set(x,y+q,z); player.vy=0; player.vel.set(0,0,0); return zb().some(l=>l.includes(t))?1:0; }); 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); await ev(PRE); await ev(Z)
    async def j(q):
      try: return json.loads(await ev("(async()=>{ const r=await (async()=>{"+q+"})(); return JSON.stringify(r); })()"))
      except Exception as e: return ['FALLA',str(e)[:250]]+[None]*9
    def si(f):
      try: return bool(f())
      except Exception: return False
    MENU="ui('toMenuBtn').click(); startGame(); state='play'; zp(%d);"
    r=await j("const d=trDoor(TR.R+1.6,0); zIr(d.x,d.z); trClimb(true); zp(8); const a=!!player.tramp; "+MENU%90+" return [a,!!player.tramp,!!player.busy,+Math.hypot(player.pos.x-START.x,player.pos.z-START.z).toFixed(1),trOnMat(player.pos.x,player.pos.z,player.pos.y)];")
    ok(si(lambda: r[0] and not r[1] and not r[2] and r[3]<3 and not r[4]),'salir al menú subiendo al trampolín: vuelves al castillo y te puedes mover',r)
    r=await j("zIr(20,60); ESP.bl=true; ESP.open=true; "+MENU%3+" return [!!ESP.bl,!!ESP.open];"); ok(r==[False,False],'y el globo de mano y el paraguas quedan guardados',r)
    r=await j("const o=[]; for(const d of MINIS) if(d.pads && d.e){ const q=bW(d.e,d.pads[0][0],0,d.pads[0][1]); if(Math.hypot(q.x-FAIR.x,q.z-FAIR.z)<FAIR.R) o.push(zAlt(q.x,q.z,groundAt(q.x,q.z,FY+3),d.verb||d.name,[30,200])); } return o;")
    ok(si(lambda: len(r)>=7 and all(q==[1,0,0] for q in r)),'los botones de la Feria salen en el piso y no cayendo del cielo',r)
    r=await j("const o={}; o.topo=zAlt(MS.topoX,MS.topoZ,groundAt(MS.topoX,MS.topoZ,terrainH(MS.topoX,MS.topoZ)+2),'topo',[40,200]); const [x,z]=AR_SPOTS[0].plate; const g=groundAt(x,z,terrainH(x,z)+2); zIr(x,z,g); o.cpuL=zb(); o.cpu=[0,40].map(h=>{ zIr(x,z,g+h); player.pos.set(x,g+h,z); player.vy=0; return (arenaActions()||[]).filter(Boolean).length; }); let P=null; for(let r=0;r<PG.R&&!P;r+=1) for(let a=0;a<6.28;a+=.25){ const X=PG.x+Math.cos(a)*r,Z=PG.z+Math.sin(a)*r,y=groundAt(X,Z,terrainH(X,Z)+1); player.pos.set(X,y,Z); if((pgActions()||[]).some(Boolean)){ P=[X,y,Z]; break; } } o.par=!!P; player.pos.set(P[0],P[1]+40,P[2]); o.parA=(pgActions()||[]).some(Boolean); return o;")
    ok(si(lambda: r['topo']==[1,0,0] and r['cpu'][0]>0 and r['cpu'][1]==0 and r['par'] and not r['parA']),'igual el topo de la mina, las placas de la CPU y el parque',r)
    r=await j("""for(let i=0;i<4000&&!(JI.done&&WI.done);i++){ player.pos.set(i%2?JI.x:WI.x,200,i%2?JI.z:WI.z); paso(1); poco(200); if(i%20==0) await new Promise(q=>setTimeout(q,5)); } const o={l:[!!JI.done,!!WI.done]}; const M=(n,x,z,y,f,h,re=/./)=>{ o[n]=[0,...h].map(q=>{ player.pg=null; player.busy=false; player.pos.set(x,y+q,z); return (f()||[]).some(b=>b&&re.test(b.label))?1:0; }); };
      wiSaveSet('temple',''); const C=JI2.chest; M('cofre',C.x,C.z,C.c.position.y,jiActions,[14,60]); for(const i of [0,1]){ const L=JI2.lev[i]; M('palanca'+i,L.x,L.z,L.g.position.y-1,jiActions,[14,60]); } M('gema',JI2.gems.x,JI2.gems.z,JI2.gems.y,jiActions,[25]); M('tir',JI2.zipBot.x,JI2.zipBot.z,groundAt(JI2.zipBot.x,JI2.zipBot.z,terrainH(JI2.zipBot.x,JI2.zipBot.z)+1),jiActions,[150]); M('mir',JI2.zipTop.x,JI2.zipTop.z,JI.mirador.y,jiActions,[150]); M('liana',JI2.vineStart.x,JI2.vineStart.z,groundAt(JI2.vineStart.x,JI2.vineStart.z,terrainH(JI2.vineStart.x,JI2.vineStart.z)+2),jiActions,[150]); M('puesto',JI2.stand.x,JI2.stand.z+1.5,groundAt(JI2.stand.x,JI2.stand.z+1.5,terrainH(JI2.stand.x,JI2.stand.z)+1),jiActions,[60]);
      const K=WI2.crystal; M('cristal',K.x+1,K.z,groundAt(K.x+1,K.z,K.y-.8),wiActions,[25],/ristal/); M('telesqui',WI2.lift.x+1,WI2.lift.z,groundAt(WI2.lift.x+1,WI2.lift.z,terrainH(WI2.lift.x,WI2.lift.z)+1),wiActions,[150],/telesqu/); return o;""")
    ok(si(lambda: r.pop('l')==[True,True] and len(r)==10 and all(q[0]==1 and not any(q[1:]) for q in r.values())),'los 10 botones de la Isla Selva y del Pico Nevado solo salen a tu altura',r)
    await b.close(); b,pg,ev,e2=await abre(p,'low'); await ev(PRE); await ev(Z); er+=e2
    r=await j("""zIr(20,60); amiga(0,'x'); let A=null; for(let i=0;i<500;i++){ paso(2); poco(300); if(AMG.A&&AMG.A.listo&&!AMG.A.oc){ A=AMG.A; break; } } const c0=A.cl, al=[]; for(const cl of [1,0]){ A.cl=cl; zIr(20,60,groundAt(20,60,50)+6); player.pos.y=groundAt(20,60,50)+6; AMG.mnt=true; AMG.alto=1.6; const y=player.pos.y; amgBajar(); al.push(+(player.pos.y-y).toFixed(2)); } A.cl=1; zIr(20,60); AMG.mnt=true; AMG.alto=1.6; const y=player.pos.y; amgBajar(); al.push(+(player.pos.y-y).toFixed(2)); A.cl=c0; return [c0,...al];""")
    ok(si(lambda: r[1]==0 and r[2]>1 and r[3]>1),'bajarte en el aire de una criatura de tierra ya no te sube (en el piso y volando, como siempre)',r)
    r=await j("""zIr(20,60); player.facing=1; const room=mp.room; let P=null; mp.room={presence:q=>{ P=q; return Promise.resolve(); }}; sendPresence(true); const a=[P.p[0],P.p[2],P.f]; diOpenShop(); sendPresence(true); const b=[P.p[0],P.p[2],P.f]; diShopClosed(); sendPresence(true); const c=[P.p[0],P.p[2],P.f]; mp.room=room; return [a,b,c];""")
    ok(si(lambda: r[0]==r[1]==r[2]),'mientras compras en la Dulcería, tus amigos te ven en su puerta',r)
    r=await j("""const o=[], f0=flags.length; zIr(60,90); flags.push({n:'Prueba',w:'isla',x:60,y:groundAt(60,90,50),z:90,c:'#e5534b'}); for(const g of ['globo','tramp','cohete','pie']){ zIr(20,60); if(g==='globo') blEnter(BL.find(b=>!b.remote&&!b.pilot)); else if(g==='tramp'){ const d=trDoor(TR.R+1.6,0); zIr(d.x,d.z); trClimb(true); } else if(g==='cohete'){ zIr(RK.x+4,RK.z+4); player.rk={ph:'seat',t:0}; } zp(4); goFlag(flags.length-1); zp(60); o.push([g,+Math.hypot(player.pos.x-60,player.pos.z-90).toFixed(1),!!player.balloon,!!player.tramp,!!player.rk,!!player.busy]); player.rk=null; if(player.balloon) blExit(true); player.tramp=null; player.busy=false; } flags.length=f0; return o;""")
    ok(si(lambda: all(q[1]<4 and not any(q[2:]) for q in r)),'la bandera de la isla te lleva aunque vayas en globo, trampolín o cohete',r)
    r=await j("""const o=[]; for(const [lx,lz] of [[0,0],[2,2],[-2,-3],[0,4]]){ const v=CU.g.localToWorld(new THREE.Vector3(lx,0,lz)); zIr(v.x,v.z,CU.y+120); player.pos.set(v.x,CU.y+120,v.z); player.grounded=false; zp(30*14); const q=CU.g.worldToLocal(player.pos.clone()); o.push([+((q.x/CU.A)**2+(q.z/CU.B)**2).toFixed(2),+(player.pos.y-CU.y).toFixed(1)]); } return o;""")
    ok(si(lambda: all(q[0]>.8 or q[1]>2.5 for q in r)),'caer del cielo sobre Cuco no te deja adentro de su caparazón',r)
    ok(not er,'sin errores',er[:3]); await b.close()
    # dos jugadores a Cuco al mismo tiempo
    N=['Ana','Beto']; J=[]; B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n)
    e9=lambda i,x: J[i][2](x)
    async def red():
      P=[json.loads(await e9(i,"MANDA9()")) for i in range(2)]
      for i in range(2): await e9(i,"OYE9(%s)"%json.dumps([{'peer':N[1-i],'presence':P[1-i]}]))
    for i in range(2): await e9(i,"player.pos.set(CU.x+CU.A+2,CU.y+1,CU.z); paso(3); 1")
    await red()
    for i in range(2): await e9(i,"cucoBoard(); paso(3); 1")
    for _ in range(40):
      for i in range(2): await e9(i,"paso(4); 1")
      await red(); await asyncio.sleep(.06)
    r=[json.loads(await e9(i,"JSON.stringify([player.pg&&player.pg.k,player.pg&&player.pg.i,iDriveCuco(),+plush.position.distanceTo([...mp.remotes.values()][0].obj.position).toFixed(1)])")) for i in range(2)]
    ok(si(lambda: r[0][0]==r[1][0]=='cuco' and r[0][1]!=r[1][1] and bool(r[0][2])!=bool(r[1][2]) and r[0][3]>.8),'dos que se suben juntos a Cuco: uno guía y el otro pasa atrás',r)
    ok(not J[0][3] and not J[1][3],'sin errores (dos jugadores)',[J[0][3][:2],J[1][3][:2]]); await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
