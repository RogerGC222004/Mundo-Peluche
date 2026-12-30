# v323 (idea de Roger): el castillo completo. Que se arme, que se pueda caminar igual que antes (4 puertas, 2 escaleras, terraza, misiones) y que lo de arriba sea sólido.
import asyncio, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
AY=r"""window.anda=(x,y,z,yw,n)=>{ player.pos.set(x,y,z); player.vel.set(0,0,0); player.vy=0; yaw=yw; paso(6); keys.KeyW=true; paso(n); keys.KeyW=false; return [player.pos.x,player.pos.y,player.pos.z].map(v=>+v.toFixed(2)); };
window.hacia=(x,z)=>Math.atan2(-x,-z); 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); J=lambda q: ev(q); await ev(AY)
    ok(await ev("!!CNC.M && Object.keys(CNC.M).length>=13 && !CNC.G"),'el castillo se armó')
    r=await ev("(()=>{ teleportTo(TELEPORTS.find(t=>t.id==='inicio')); paso(20); return [+Math.hypot(player.pos.x,player.pos.z).toFixed(1),+player.pos.y.toFixed(2)]; })()"); ok(r[0]<6 and r[1]<.5,'Inicio te deja en el botón de la sala',r)
    r=await ev("obstacles.filter(o=>o.r<3 && o.top>.4 && !(o.bot>3) && (()=>{ const a=Math.min(Math.abs(o.x),Math.abs(o.z)), b=Math.max(Math.abs(o.x),Math.abs(o.z)); return b<23 && a+.1<2.1 && b>3.5 && o.r>.3; })()).map(o=>[+o.x.toFixed(1),+o.z.toFixed(1),+o.r.toFixed(2),+o.top.toFixed(1)])"); ok(len(r)==0,'nada estorba encima de las tiras',r[:6])
    for k,n in enumerate(['+x','+z','-x','-z']):
      for _ in range(4):   # (si un animalito de gomita se atraviesa, te frena: se intenta otra vez)
        r=await ev("(()=>{ const a=%d*Math.PI/2, x=Math.cos(a), z=Math.sin(a); const q=anda(x*2,.2,z*2,hacia(x,z),150); return [q[0]*x+q[2]*z,q[1],Math.abs(q[0]*z-q[2]*x)]; })()"%k);
        if r[0]>22: break
      ok(r[0]>22 and r[2]<2.5,'sale caminando por la puerta '+n,[round(v,1) for v in r])
    for i in (0,1):
      r=await ev("""(()=>{ const S=CAKE_ST, a0=S.a0s[%d], P=a=>[Math.cos(a)*S.SR,Math.sin(a)*S.SR]; let [x,z]=P(a0-.09); player.pos.set(x,groundAt(x,z,.5),z); player.vel.set(0,0,0); player.vy=0; let mx=0; keys.KeyW=true; for(let k=0;k<420;k++){ const a=Math.atan2(player.pos.z,player.pos.x), q=P(a+.12); yaw=hacia(q[0]-player.pos.x,q[1]-player.pos.z); paso(1); mx=Math.max(mx,player.pos.y); if(player.pos.y>CAKE.H-.05) break; } keys.KeyW=false; paso(20); return [mx,player.pos.y,CAKE.H]; })()"""%i); ok(abs(r[1]-r[2])<.1,'sube por la escalera %d hasta la terraza'%(i+1),[round(v,2) for v in r])
    r=await ev("(()=>{ const q=anda(-8.8,CAKE.H+.1,8.8,hacia(1,-1),90); return [Math.hypot(q[0],q[2]),q[1]]; })()"); ok(8.5<r[0]<9.7 and abs(r[1]-7.49)<.1,'en la terraza, la pared del castillo es sólida',[round(v,2) for v in r])
    for sg,n in ((1,'+z'),(-1,'-z')):
      r=await ev("(()=>{ const q=anda(0,CAKE.H+.1,%d*12.6,hacia(0,-(%d)),70), y=q[1]; const f=anda(0,CAKE.H+.1,%d*6,hacia(0,%d),60); return [q[2]*%d,y,f[2]*%d]; })()"%(sg,sg,sg,sg,sg,sg)); ok(r[0]<6 and abs(r[1]-7.55)<.12 and r[2]>10,'se entra y se sale del salón por el lado '+n,[round(v,2) for v in r])
    r=await ev("(()=>{ const o=[]; for(const a of [0,.36,.98,2.6,3.6,4.2]){ const q=anda(Math.cos(a)*3.4,CAKE.H+.1,Math.sin(a)*3.4,hacia(Math.cos(a),Math.sin(a)),110); o.push(+Math.hypot(q[0],q[2]).toFixed(2)); } return o; })()"); ok(all(v<7.6 for v in r),'no se atraviesan sus paredes ni sus ventanas',r)
    r=await ev("(()=>{ const o=[], n=BENCHES.indexOf(CNC_ASI[0]); for(let i=0;i<CNC_ASI.length;i++){ const b=BENCHES[n+i]; player.pos.set(b.x+Math.sin(b.yaw)*1.4,CAKE.H+.1,b.z+Math.cos(b.yaw)*1.4); player.vel.set(0,0,0); player.vy=0; paso(8); const q=pgAct?pgAct():null; startPlay('bench',n+i); paso(20); const y=+(player.pos.y-CAKE.H).toFixed(2), s=!!(player.pg&&player.pg.k==='bench'); stopPlay(); paso(20); o.push([s,y,+(player.pos.y-CAKE.H).toFixed(2)]); } return o; })()".replace("const q=pgAct?pgAct():null; ","")); ok(len(r)==5 and all(v[0] and -.05<v[2]<.6 for v in r),'te sientas en el trono y en las 4 bancas, y te bajas bien',r)
    r=await ev("(()=>{ const o=[]; for(const b of [CNC_ASI[0],CNC_ASI[1]]){ const f=[Math.sin(b.yaw),Math.cos(b.yaw)]; anda(b.x+f[0]*3.6,CAKE.H+.1,b.z+f[1]*3.6,hacia(-f[0],-f[1]),70); scanActions(); o.push(actA&&actA.label); } return o; })()"); ok(r==['Sentarse','Sentarse'],'al llegar caminando sale «Sentarse»',r)
    r=await ev("(()=>{ const o=[]; for(const [x,y] of [[0,CAKE.H+.1],[2.5,.2]]){ player.pos.set(x,y,x?2.5:3); player.vel.set(0,0,0); player.vy=30; player.grounded=false; let m=0; for(let i=0;i<40;i++){ paso(1); m=Math.max(m,player.pos.y); } o.push(+m.toFixed(2)); } return o; })()"); ok(r[0]<12.1 and r[1]<5.2,'la cabeza topa con el techo del salón y de la sala',r)
    r=await ev("(()=>{ const o=[]; for(const [x,y] of [[7.2,CNC.y3+2],[4.4,CNC.y4+2]]){ player.pos.set(x,y,0); player.vel.set(0,0,0); player.vy=0; paso(60); o.push(+player.pos.y.toFixed(2)); } return [o,+CNC.y3.toFixed(2),+CNC.y4.toFixed(2)]; })()"); ok(abs(r[0][0]-r[1])<.1 and abs(r[0][1]-r[2])<.1,'si vuelas puedes pararte en cada piso',r)
    r=await ev("(()=>{ lgTick(); const x=QB.x-Math.cos(QB.a)*1.4, z=QB.z-Math.sin(QB.a)*1.4; player.pos.set(x,groundAt(x,z,2),z); paso(3); const q=questActions(); return q&&q[0].label; })()"); ok('Misiones' in str(r) or 'misiones' in str(r),'el cartel de misiones sigue igual',r)
    r=await ev("(()=>{ const o=[]; for(let i=0;i<72;i++){ const a=i/72*6.283; player.pos.set(Math.cos(a)*(i%2?11.2:5),CAKE.H+.08,Math.sin(a)*(i%2?11.2:5)); player.vel.set(0,0,0); player.vy=0; if(cakeHole(player.pos.x,player.pos.z)) continue; yaw=a*3; paso(8); const c=camera.position; if(cakeSolid(c.x,c.y,c.z)) o.push(i); } return o; })()"); ok(len(r)==0,'la cámara no se mete en el castillo',r)
    r=await ev("(()=>{ const V=(x,y,z)=>{ camera.position.set(x,y,z); CNC.n=0; cncTick(); const M=CNC.M; return [M.altol.visible,M.bajol.visible,M.salal.visible,M.lejosf.visible]; }; return [V(0,4,-5),V(0,4,40),V(0,20,140)]; })()"); ok(r==[[False,True,True,True],[True,True,False,False],[False,False,False,True]],'adentro, cerca y lejos se dibuja lo que toca',r)
    r=await ev("(()=>{ const k=sky.dayK; sky.dayK=0; CNC.n=0; camera.position.set(0,4,-5); cncTick(); const a=[CNC_M.e.emissiveIntensity,CNC.piso.visible]; sky.dayK=1; CNC.n=0; cncTick(); const c=[CNC_M.e.emissiveIntensity,CNC.piso.visible]; sky.dayK=k; return [a,c]; })()"); ok(r[0][0]>1 and r[0][1] and r[1][0]<.3 and not r[1][1],'de noche brillan ventanas, faroles y candelabro',r)
    await ev("mapWrap.hidden=false; drawMap(true); mapWrap.hidden=true; 1")
    for _ in range(3): await ev("frame(); 1")
    ok(not er and not await ev("!!CNC.av"),'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
