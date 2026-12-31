# v323 (Roger, 30 dic): al bajarte de tu criatura en un planeta caes normal (antes muy lento), y «Morder» y «Plantar bandera» salen solo con los pies en el piso.
import json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
r=open('test_v323_vuelo_lago.py').read(); exec(r[r.index('LAGO=r"""'):r.index('ALTO=')])
AYU=r"""(()=>{ window.zzL=()=>spaceActions().filter(Boolean).map(a=>a.label);
  window.zzV=()=>{ const l=zzL(); return [l.includes('Morder'),l.includes('Plantar bandera')]; };
  window.zzBan=v=>{ if(v){ window.zzH=hotbar[0]; hotbar[0]='flag'; selectedSlot=0; holding=true; } else { hotbar[0]=window.zzH; holding=false; } };
  window.zzBoton=()=>{ zzBan(0); const m=zzL().includes('Morder'); zzBan(1); const f=zzL().includes('Plantar bandera'); zzBan(0); return [m,f]; };
  window.zzHaz=()=>{ const P=SP.planet, n=(P.bites||[]).length, k=flags.length, u=JSON.stringify(flags[k-1]||0); SP.chomp=0; spaceBite(); plantFlag(); return [(P.bites||[]).length-n, +(JSON.stringify(flags[flags.length-1]||0)!==u)]; };
  return 1; })()"""
VUELO=r"""(()=>{ const o={}; paso(12); amgSubir(); keys.Space=true; for(let i=0;i<600&&SP.hv<40;i++) paso(1); keys.Space=false; amgBajar(); const h=SP.hv; let n=0,mv=0; while(SP.hv>.05 && !SP.sw && n<3000){ paso(1,1/60); n++; mv=Math.min(mv,SP.vy); if(n===20){ o.aire=zzBoton(); o.hazAire=zzHaz(); o.h1=+SP.hv.toFixed(1); } }
  o.alto=+h.toFixed(1); o.seg=+(n/60).toFixed(1); o.rapidez=+(-mv).toFixed(1); o.soft=!!SP.soft; return JSON.stringify(o); })()"""
# en el lago: buscar la orilla, donde los pies sí tocan el fondo
ORILLA=r"""(()=>{ const S=SURF.S, d0=SP.pos.clone().sub(S.c).normalize(), R=rngOf(9), a=new THREE.Vector3(), q=new THREE.Vector3(), o={};
  for(let i=0;i<4000;i++){ const b=rdirOf(R); a.copy(d0).lerp(b,.02+.3*R()).normalize(); const pr=liquidR(S,a)-surfR(S,a); if(pr>.12 && pr<.4){ q.copy(a); break; } }
  SP.pos.copy(S.c).addScaledVector(q,surfR(S,q)); SP.hv=0; SP.vy=0; SP.vel.set(0,0,0); SOL.h=0; SOL.at.copy(SP.pos); paso(60);
  return JSON.stringify({wd:+SP.wd.toFixed(2), sobre:LV.sobre, sw:SP.sw, v:zzBoton()}); })()"""
ISLA=r"""(()=>{ const o={}; exitSpace(true); player.pos.set(20,groundAt(20,60,50),60); player.vy=0; player.vel.set(0,0,0); paso(30);
  const T=()=>(toolActions()||[]).filter(Boolean).some(a=>a.label==='Plantar bandera');
  zzBan(1); o.piso=T(); let sin=0; keys.KeyW=true; for(let i=0;i<300;i++){ paso(1); if(!player.swim && player.vy>-1 && !T()) sin++; } keys.KeyW=false; o.parpadeo=sin; paso(30);
  player.pos.y+=15; player.vy=1.5; player.grounded=false; paso(5); o.aire=T(); const k=flags.length, u=JSON.stringify(flags[k-1]||0); plantFlag(); o.hazAire=+(JSON.stringify(flags[flags.length-1]||0)!==u);
  for(let i=0;i<600&&!player.grounded;i++) paso(1); paso(5); o.otra=T(); plantFlag(); o.planta=+(JSON.stringify(flags[flags.length-1]||0)!==u);
  let x=0,z=0; for(let a=0;a<6.28;a+=.1) for(let r=1500;r<3900;r+=40){ const X=Math.sin(a)*r,Z=Math.cos(a)*r; if(terrainH(X,Z)<SEA_Y-8&&swimLevel(X,Z)!==null){ x=X; z=Z; r=9e9; a=9; } } player.pos.set(x,SEA_Y,z); paso(60); o.nada=[!!player.swim,T()]; zzBan(0); return JSON.stringify(o); })()"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); J=lambda t: json.loads(t)
    l=J(await ev(LAGO)); await ev(AYU); P=await ev("!!SP.planet.edible"); ok(P and l['mud'],'en un lago de un planeta de comida',l)
    v=await ev("JSON.stringify(zzBoton())"); ok(J(v)==[False,False],'parado encima de lo hondo (tus pies no tocan el fondo) no salen los botones',v)
    h=J(await ev("(()=>{ keys.KeyQ=true; paso(120); keys.KeyQ=false; const o={sw:SP.sw, v:zzBoton(), haz:zzHaz()}; keys.Space=true; paso(200); keys.Space=false; paso(60); return JSON.stringify(o); })()")); ok(h['sw'] and h['v']==[False,False] and h['haz']==[0,0],'buceando tampoco, y no se puede',h)
    o=J(await ev(ORILLA)); ok(o['wd']>.05 and not o['sobre'] and o['v']==[True,True],'en lo bajito, tocando el fondo, sí salen',o)
    await ev("(()=>{ const P=SP.planet; AMG.eq=''; AMG.L.push({id:'0',k:ESP3['0'].key,n:'Sake',s:amgTalla(ESP3['0'],ESP3['0'].size),t:1}); amgLlama('0'); paso(3); poco(1500); return 1; })()")
    for _ in range(20):
      if await ev("(()=>{ paso(2); poco(1200); return !!(AMG.A&&AMG.A.listo); })()"): break
    s=J(await ev("JSON.stringify([SP.hv,zzBoton(),(zzBan(1),zzHaz()),(zzBan(0),0)])")); ok(s[1]==[True,True] and s[2]==[1,1],'en tierra firme salen y sirven: muerdes y plantas',s)
    c=J(await ev(VUELO)); ok(c['alto']>30 and c['seg']<4 and c['rapidez']>12 and not c['soft'],'al bajarte volando caes normal, no flotando',c)
    ok(c.get('aire')==[False,False] and c.get('hazAire')==[0,0] and c.get('h1',0)>5,'cayendo no salen los botones ni se puede',(c.get('h1'),c.get('aire'),c.get('hazAire')))
    i=J(await ev(ISLA)); ok(i['piso'] and i['parpadeo']==0,'en la isla, caminando, «Plantar bandera» sale sin parpadear',i)
    ok(not i['aire'] and i['hazAire']==0 and i['otra'] and i['planta']==1,'en el aire no; al tocar el piso sí',i)
    ok(i['nada'][0] and not i['nada'][1],'nadando en el mar tampoco',i['nada'])
    ok(not er,'sin errores',er[:4]); await b.close()
  print('RESULTADO',sum(RES),'de',len(RES))
asyncio.run(m())
