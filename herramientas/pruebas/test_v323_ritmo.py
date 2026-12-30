# v323 (lista de Roger, ronda 2): dibujar seguido lo del mismo programa, ritmo y turnos de los animales, y la sombra de lo quieto guardada.
import asyncio, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
JS=r"""window.IR=(id)=>{ const T=TELEPORTS.find(t=>t.id===id), q=[T.x,T.y!==undefined?T.y:groundAt(T.x,T.z,T.top||60)+.1,T.z]; player.pos.set(...q); player.vy=0; pitch=-.15; paso(25,1/20); let n=0; while(POCO.q.length&&n++<300) pocoTick(200); paso(10); for(let j=0;j<8;j++) icullTick(); jpTick(); lejosVe(); updateSky(.03); scene.updateMatrixWorld(); };
window.PIX=()=>{ const g=renderer.getContext(), w=renderer.domElement.width,h=renderer.domElement.height,a=new Uint8Array(w*h*4); g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,a); return a; };
window.DIF=(A,B)=>{ let n=0; for(let i=0;i<A.length;i+=4) if(Math.max(Math.abs(A[i]-B[i]),Math.abs(A[i+1]-B[i+1]),Math.abs(A[i+2]-B[i+2]))>8) n++; return n/(A.length/4)*100; };
window.PINTA=()=>{ renderer.shadowMap.needsUpdate=true; renderer.render(scene,camera); };
window.CAMB=()=>{ const g=renderer.getContext(), o=g.useProgram; let n=0,l=null; g.useProgram=function(p){ if(p!==l){ n++; l=p; } return o.call(this,p); }; PINTA(); g.useProgram=o; return n; };
GXT.foto=1; for(let i=0;i<5;i++) updateSky(.05); 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); await ev(JS); J=lambda s: ev(s)
    # 5: orden
    for z in ['inicio','parque','desierto']:
      await ev("IR('%s'); PINTA(); PINTA(); 1"%z)
      r=json.loads(await ev("(()=>{ SQ.on=false; renderer.setOpaqueSort(null); const a=CAMB(), A=PIX(); renderer.setOpaqueSort(ordenPg); const b=CAMB(), B=PIX(); SQ.on=true; return JSON.stringify([a,b,DIF(A,B)]); })()"))
      ok(r[1]<=r[0] and r[2]==0,z+': menos cambios de programa y la misma imagen',r)
    # 1 y 3: la regla
    r=json.loads(await ev("""(()=>{ const c=camera.position, f=new THREE.Vector3(); camera.getWorldDirection(f); const o={}; for(const [n,d] of [['cerca',10],['medio',40],['lejos',80],['muy',150],['atras',-40]]){ const L=[...Array(16)].map(()=>({})), pf=[]; let si=0, su=0; for(let i=0;i<64;i++){ ritCuadro(); let k=0; for(const a of L){ const q=aniToca(a,c.x+f.x*d,c.y+f.y*d,c.z+f.z*d,2,1/30); if(q){ k++; si++; su+=q; } } if(i>15) pf.push(k); } o[n]=[+(si/64/16).toFixed(2),+((su+L.reduce((x,a)=>x+a._ja,0))/16).toFixed(3),Math.max(...pf)]; } return JSON.stringify(o); })()"""))
    ok(r['cerca'][0]==1 and .48<r['medio'][0]<.56 and .24<r['lejos'][0]<.32 and .12<r['muy'][0]<.2 and .12<r['atras'][0]<.2,'cada cuadro, 1 de 2, 1 de 4 y 1 de 8; atrás también 1 de 8',r)
    ok(all(abs(v[1]-64/30)<.02 for v in r.values()),'nadie pierde tiempo: caminan lo mismo')
    ok(r['medio'][2]==8 and r['lejos'][2]==4 and r['muy'][2]==2,'se turnan: nunca todos en el mismo cuadro')
    r=json.loads(await ev("""(()=>{ const a={}, c=camera.position, f=new THREE.Vector3(); camera.getWorldDirection(f); for(let i=0;i<12;i++){ ritCuadro(); aniToca(a,c.x-f.x*20,c.y,c.z-f.z*20,2,1/30); } ritCuadro(); const x=aniToca(a,c.x+f.x*20,c.y+f.y*20,c.z+f.z*20,2,1/30); return JSON.stringify(x); })()"""))
    ok(r>0,'al voltear a verlo se mueve de inmediato',r)
    # animales de verdad
    for z,L in [('bosque','FORA.list'),('desierto','DESA.list'),('meseta','MF.list'),('invierno','WI2.peng'),('selva','JI2.animals')]:
      await ev("IR('%s'); paso(150); 1"%z)
      r=json.loads(await ev("""(()=>{ const P=A=>A.G?A.G.position:A.g?A.g.position:A, L=()=>%s||[]; const M=new Map(); let mx=0, nan=0; RIT.si=RIT.no=0; for(let i=0;i<90;i++){ paso(1); for(const A of L()){ const p=P(A), q=M.get(A), ve=RIT.f.containsPoint(p); if(![p.x,p.y,p.z].every(Number.isFinite)) nan++; if(q&&q[2]&&ve){ const d=Math.hypot(p.x-q[0],p.z-q[1]); if(d>mx) mx=d; } M.set(A,[p.x,p.z,ve]); } } return JSON.stringify([L().length,+mx.toFixed(2),nan,RIT.si,RIT.no]); })()"""%L))
      ok(r[0]>0 and r[2]==0 and r[1]<1.6,z+': a la vista se mueven sin brincos raros (cuántos, paso mayor, malos, movidos, descansos)',r)
      if z in('bosque','desierto','meseta'): ok(r[4]>r[3]*.2,z+': varios descansan',[r[3],r[4]])
    r=json.loads(await ev("""(()=>{ IR('meseta'); paso(120); const m=new THREE.Matrix4(), v=new THREE.Vector3(); let mal=0, n=0; for(const A of MF.list){ if(A.ix===undefined || A.ix>=MF.I.body.count || Math.hypot(A.x-player.pos.x,A.z-player.pos.z)>94) continue; MF.I.body.getMatrixAt(A.ix,m); v.setFromMatrixPosition(m); n++; if(Math.hypot(v.x-A.x,v.z-A.z)>.6) mal++; } return JSON.stringify([n,mal]); })()"""))
    ok(r[0]>0 and r[1]==0,'honguitos: cada quien se dibuja en su lugar',r)
    r=json.loads(await ev("""(()=>{ IR('parque'); paso(60); let mx=0, n=0, act=0; const M=new Map(); for(let i=0;i<60;i++){ paso(1); for(const c of critters) if(c.vis&&!c.off&&!c.first){ const q=M.get(c); if(q){ const d=Math.hypot(c.pos.x-q[0],c.pos.z-q[1]); if(d>mx) mx=d; } M.set(c,[c.pos.x,c.pos.z]); n++; } else M.delete(c); } return JSON.stringify([n/60,+mx.toFixed(2),EYE_N]); })()"""))
    ok(r[0]>0 and r[2]>0,'animalitos de la isla: activos y con ojitos',r)
    # 7: sombra guardada
    r=json.loads(await ev("""(()=>{ IR('parque'); const o=[]; SQ.t=-1e9; PINTA(); const n0=SQ.n; for(let i=0;i<5;i++){ SQ.t=performance.now(); PINTA(); } o.push(SQ.n-n0); const F=on=>{ SQ.on=on; SQ.t=on?SQ.t:SQ.t; const t=SQ.t; PINTA(); const X=PIX(); SQ.on=true; SQ.t=t; return X; };
      o.push(DIF(F(true),F(false)));
      const g=new THREE.Mesh(new THREE.BoxGeometry(1.5,3,1.5),new THREE.MeshStandardMaterial({color:'#cc4444'})); g.castShadow=true; g.userData.noBatch=g.userData.noCol=true; const p=player.pos, f=new THREE.Vector3(); camera.getWorldDirection(f); g.position.set(p.x+f.x*5,p.y+1.5,p.z+f.z*5); scene.add(g); scene.updateMatrixWorld(); SQ.t=-1e9; PINTA(); const L0=SQ.L.includes(g);
      let peor=0; for(let i=0;i<6;i++){ g.position.x+=.4; SQ.t=performance.now(); PINTA(); const X=PIX(); const t=SQ.t; SQ.on=false; PINTA(); const Y=PIX(); SQ.on=true; SQ.t=t; peor=Math.max(peor,DIF(X,Y)); } o.push(L0,SQ.D.includes(g),peor);
      SQ.t=performance.now(); PINTA(); const n1=SQ.n; scene.remove(g); g._sqm=0; SQ.L.push(g); SQ.t=performance.now(); PINTA(); o.push(SQ.n-n1); return JSON.stringify(o); })()"""))
    ok(r[0]==0,'quieto no se vuelve a pintar lo quieto',r[0]); ok(r[1]<.02,'y se ve igual que pintándolo todo',r[1])
    ok(r[2] and r[3] and r[4]<.05,'algo que empieza a moverse no deja sombra fantasma',r[2:5]); ok(r[5]==1,'algo que se quita: se vuelve a pintar',r[5])
    r=json.loads(await ev("""(()=>{ const o=[]; const cu=f=>{ SQ.t=-1e9; PINTA(); SQ.t=performance.now(); const n=SQ.n; f(); updateSky(.001); camera.updateMatrixWorld(); PINTA(); return SQ.n-n; }; o.push(cu(()=>{ camera.rotation.y+=.6; })); o.push(cu(()=>{ player.pos.x+=3.5; })); o.push(cu(()=>{ player.pos.x+=.5; })); return JSON.stringify(o); })()"""))
    ok(r==[1,1,0],'se actualiza al girar y al avanzar 3 m, no con un pasito',r)
    r=json.loads(await ev("""(()=>{ const n=SQ.n+SQ.no; const p=player.pg; player.pg={k:'x'}; PINTA(); player.pg=p; const a=SQ.n+SQ.no-n; set('quality','high'); for(let i=0;i<2;i++) PINTA(); const c=SQ.n+SQ.no-n; set('quality','low'); PINTA(); PINTA(); return JSON.stringify([a,c,SQ.n+SQ.no-n,SQ.on,!!SQ.s]); })()"""))
    ok(r[0]==0 and r[1]==0 and r[2]>0 and r[3] and r[4],'en juegos y en calidades altas va como antes; al volver a Baja, guardada',r)
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
