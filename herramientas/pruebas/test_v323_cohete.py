# v323 (ideas de Roger, 30 dic): cohete ACOLCHADO por fuera: una sola figura de tela con 3 niveles de detalle, sus 4 colores, tres plataformas en fila,
# la ranura por donde entra y sale la escalera, y subir pisando cada escalón con las manos agarradas (el Chibi, en los escalones). También en planetas, hangar y con amigos.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); J=lambda q:ev("JSON.stringify((()=>{"+q+"})())")
    async def j(q): return json.loads(await J(q))
    await ev("GXT.foto=1; player.pos.copy(rkLocal(0,0,16,new THREE.Vector3())); paso(30); poco(3000); 1")
    # 1. tres plataformas
    a=await j("""const o={n:RKS.length, d:[], suelo:[], mio:[islandRocket.g.position.x===RK.x]}; for(let i=0;i<3;i++) for(let k=i+1;k<3;k++) o.d.push(+Math.hypot(RKS[i].x-RKS[k].x,RKS[i].z-RKS[k].z).toFixed(1));
      for(const P of RKS){ let mn=9,mx=-9; for(let i=0;i<24;i++){ const h=terrainH(P.x+Math.cos(i*.2618)*8.7,P.z+Math.sin(i*.2618)*8.7)-P.h; mn=Math.min(mn,h); mx=Math.max(mx,h); } o.suelo.push([+mn.toFixed(2),+mx.toFixed(2)]); }
      o.est=RKS.map(P=>obstacles.filter(q=>!q.walk&&q.top>P.h+.3&&Math.hypot(q.x-P.x,q.z-P.z)<8.7&&Math.hypot(q.x-P.x,q.z-P.z)>7.1).length); o.g=sideRockets.map((R,i)=>+Math.hypot(R.g.position.x-RKS[i+1].x,R.g.position.z-RKS[i+1].z).toFixed(2)); return o;""")
    ok(a['n']==3 and min(a['d'])>22 and a['g']==[0,0], 'tres plataformas en fila, cada una con su cohete, sin encimarse', a['d'])
    ok(all(q[0]>-.8 and q[1]<.02 for q in a['suelo']), 'las plataformas tocan el suelo y el pasto no las tapa', a['suelo'])
    # 2. el modelo
    a=await j("""const o={}, T=l=>Object.values(rkzGeo('',l)).reduce((a,g)=>a+g.index.count/3,0); o.t=[T(0),T(1),T(2)]; const B=new THREE.Box3().setFromObject(makeRocket().g); o.alto=+B.max.y.toFixed(1); o.ancho=+Math.max(B.max.x,B.max.z).toFixed(1);
      o.nan=[]; for(const id in RKZ.C) for(let l=0;l<3;l++){ const G=rkzGeo(id,l); for(const k in G) for(const at of ['position','normal','color']) if(!G[k].attributes[at].array.every(Number.isFinite)) o.nan.push(id+l+k+at); }
      const G=rkzGeo('',1).cuerpo, P=G.attributes.position, N=G.attributes.normal; let mal=0, n=0; for(let i=0;i<360;i++){ const r=Math.hypot(P.getX(i),P.getZ(i)); if(r<2) continue; n++; if((P.getX(i)*N.getX(i)+P.getZ(i)*N.getZ(i))/r<-.2) mal++; } o.adentro=[mal,n];
      const cols=id=>{ const c=rkzGeo(id,2).cuerpo.attributes.color.array; return [c[60],c[61],c[62]].map(v=>v.toFixed(2)).join(); }; o.col=new Set(Object.keys(RKZ.C).map(cols)).size; o.dib=0; const R=makeRocket(); R.g.traverse(m=>{ if(m.isMesh && m.parent!==R.solido && m.parent!==R.flames) o.dib++; }); return o;""")
    ok(a['t'][0]<18500 and a['t'][1]<10500 and a['t'][2]<3300 and a['dib']==4, 'el cohete son 4 piezas y pesa menos de lejos y en Mínima', [a['t'],a['dib']])
    ok(not a['nan'] and a['adentro'][0]==0 and 22<a['alto']<24 and a['ancho']<8, 'la figura está completa: sin números rotos ni caras al revés; mide lo mismo de alto que antes', a)
    ok(a['col']==5, 'el normal y los 4 de colores se ven distintos', a['col'])
    a=await j("""camera.position.copy(rkLocal(0,8,18,new THREE.Vector3())); shipTickAll(.03); const x=islandRocket.nv; camera.position.copy(rkLocal(0,8,90,new THREE.Vector3())); shipTickAll(.03); return [x,islandRocket.nv];""")
    ok(a==[1,2], 'de cerca lleva más detalle que de lejos', a)
    # 3. subir pisando cada escalón, con los 4 avatares
    for av,bd,nm in (('f','','frijolito'),('c','av_chibi','Chibi'),('a','av_amigu','Amigurumi'),('k','av_cubo','Cubito')):
      a=await j("""applyOutfit(plush,'%s'?{body:'%s'}:{}); poco(2500); player.pos.copy(rkLocal(0,0,RK_LADDER_Z+.9,new THREE.Vector3())); paso(4); const o={}; rocketActions()[0].run(); const v=new THREE.Vector3(), pasos=[[],[]]; let pie=0, mano=0, n=0, mx=0; const ES=Array.from({length:RK_ESN},(_,i)=>{ const q=rkEsc((i+.35)/RK_ESN,new THREE.Vector3()); return q; });
        const aRK=w=>{ const c=Math.cos(RK.yaw), s=Math.sin(RK.yaw), x=w.x-RK.x, z=w.z-RK.z; return w.set(x*c-z*s,w.y-RK.h,x*s+z*c); };
        for(let f=0;f<150;f++){ paso(1); if(!player.rk||player.rk.ph!=='climb') break; const k=player.rk.t/RK_TIEMPO; if(k<.15||k>.78) continue; plush.updateMatrixWorld(true); n++; let mejor=9, mm=9;
          plush.userData.legs.forEach((l,i)=>{ const F=l.userData.foot; if(!F) return; aRK(F.getWorldPosition(v)); let b=0,bd=9; ES.forEach((q,e)=>{ const d=Math.hypot(q.y+.1-v.y,q.z-v.z); if(d<bd){ bd=d; b=e; } }); mejor=Math.min(mejor,bd); if(pasos[i][pasos[i].length-1]!==b) pasos[i].push(b); }); pie=Math.max(pie,mejor);
          plush.userData.arms.forEach(q=>{ const J=q.userData.joint; v.set(0,-ARM_LOW,0); J.localToWorld(v); aRK(v); let d=9; if('%s'==='c') ES.forEach(e=>{ d=Math.min(d,Math.hypot(e.y-v.y,e.z-v.z)); }); else { const t=THREE.MathUtils.clamp(1-v.y/RK_RAN[0],0,1), e=rkEsc(t,new THREE.Vector3()); d=Math.hypot(Math.abs(v.x)-RK_ESX,(v.z-e.z)*.9); } mm=Math.min(mm,d); }); mano=Math.max(mano,mm); }
        o.n=n; o.pie=+pie.toFixed(2); o.mano=+mano.toFixed(2); o.pasos=[new Set(pasos[0]).size,new Set(pasos[1]).size]; paso(60); o.ph=player.rk&&player.rk.ph; o.rx=+plush.rotation.x.toFixed(2); rocketGetOff(); paso(4); o.fin=[!player.rk,plush.visible,+plush.rotation.x.toFixed(2)]; return o;"""%(bd,bd,av))
      ok(a['pie']<.3 and min(a['pasos'])>=4 and a['ph']=='seat' and a['fin']==[True,True,0], nm+': siempre lleva un pie en un escalón, los dos pies avanzan y al bajar queda derecho', a)
      ok(a['mano']<.34, nm+(': las manos van en los escalones' if av=='c' else ': las manos van agarradas de los lados'), a['mano'])
    await ev("applyOutfit(plush,{}); 1")
    # 4. la escalera se guarda antes de levantarse y vuelve a salir
    a=await j("""const o={}; player.pos.copy(rkLocal(0,0,RK_LADDER_Z+.9,new THREE.Vector3())); paso(4); rocketActions()[0].run(); paso(200); o.seat=[player.rk.ph,islandRocket.es]; rocketActions()[0].run(); let y=0; for(let i=0;i<60&&islandRocket.es>0;i++){ paso(1); y=islandRocket.g.position.y-RK.h; } o.alto=+y.toFixed(2); o.vis=islandRocket.lad.visible; paso(20); o.sube=+(islandRocket.g.position.y-RK.h).toFixed(1); rocketGetOff(); islandRocket.g.position.y=RK.h; islandRocket.flames.visible=false; paso(50); o.sale=[islandRocket.es,islandRocket.lad.visible,islandRocket.lad.position.length()]; o.otros=sideRockets.map(R=>R.g.visible&&R.lad.visible); return o;""")
    ok(a['seat']==['seat',1] and a['alto']<.05 and not a['vis'] and a['sube']>.2, 'al despegar, la escalera entra por la ranura antes de que el cohete se levante', a)
    ok(a['sale']==[1,True,0] and a['otros']==[True,True], 'y vuelve a salir; los otros dos cohetes siguen en su lugar', a['sale'])
    # 5. no se atraviesa en la isla
    a=await j("""const o=[]; for(const P of RKS) for(let k=0;k<8;k++){ const g=k*Math.PI/4+.2; player.pos.set(P.x+Math.sin(g)*13,P.h,P.z+Math.cos(g)*13); player.vel.set(0,0,0); yaw=g; setCam('third'); keys.KeyW=true; let m=99; for(let i=0;i<70;i++){ paso(1); m=Math.min(m,Math.hypot(player.pos.x-P.x,player.pos.z-P.z)); } keys.KeyW=false; paso(2); o.push(+m.toFixed(1)); } return o;""")
    ok(min(a)>4.2 and min(a)<9, 'en la isla no se atraviesa ninguno de los tres', [min(a),max(a)])
    # 6. un amigo que sube y uno que despega
    a=await j("""const o={}, r=makeRemote(1,'Ana'); r.uid='ana'; mp.remotes.set('ana',r); const w=(k)=>{ rkEsc(1-k,_rt); return rkLocal(0,_rt.y-.05,_rt.z+.55,new THREE.Vector3()); }; const pon=k=>{ r.pos.copy(w(k)); r.target.copy(r.pos); r.obj.position.copy(r.pos); }; pon(.4); r.obj.visible=true; rkSubeRem(r,.03); o.sube=[!!r.trepa,+r.obj.rotation.x.toFixed(2),+r.obj.userData.legs[0].rotation.x.toFixed(2)]; r.obj.position.y=RK.h; r.obj.position.x+=8; rkSubeRem(r,.03); o.baja=[!!r.trepa,r.obj.rotation.x];
      r.rk=[2,0,1]; r.rs=''; updateSpaceRemotes(.03,1); shipTickAll(.03); const R=remoteRockets.get(r); o.des=[R.g.visible,R.lad.visible]; r.rk=null; mp.remotes.delete('ana'); updateSpaceRemotes(.03,1); return o;""")
    ok(a['sube'][0] and a['sube'][1]>.3 and a['sube'][2]<-.2 and a['baja']==[False,0], 'a un amigo también se le ve subir pisando, y se endereza al bajar', a)
    ok(a['des']==[True,False], 'el cohete de un amigo despega con su escalera guardada', a['des'])
    # 7. planeta: escalera afuera, no se atraviesa ni flota
    a=await j("""const P=tipos('galleta',8)[1], o={}; pon(P,D0,{noRocket:1}); poco(2500); const S=SURF.S, d=SP.pos.clone().sub(S.c).normalize(); parkRocket(S,rkSeco(S,d,SP.camFwd,14)); myRocket.g.visible=true; paso(50); poco(2000); o.es=[myRocket.es,myRocket.lad.visible,+myRocket.door.rotation.y.toFixed(1)]; const c=myRocket.g.position.clone(), u=arribaDe(S,SP.rocketAt.d,new THREE.Vector3()), f=[]; for(let k=0;k<4;k++){ const a=Math.PI/4+k*Math.PI/2, p=new THREE.Vector3(Math.sin(a)*5.8,.2,Math.cos(a)*5.8).applyQuaternion(myRocket.g.quaternion).add(c), q=p.clone().sub(S.c), L=q.length(); f.push(+(L-surfR(S,q.normalize())).toFixed(2)); } o.aletas=f;
      const a=new THREE.Vector3(1,0,0).addScaledVector(u,-u.x).normalize(), b=new THREE.Vector3().crossVectors(u,a), m=[]; for(let k=0;k<6;k++){ const g=k*Math.PI/3, l=a.clone().multiplyScalar(Math.cos(g)).addScaledVector(b,Math.sin(g)), q=c.clone().addScaledVector(l,13).sub(S.c).normalize(); SP.pos.copy(S.c).addScaledVector(q,surfR(S,q)); SP.hv=0; SP.vy=0; SP.vel.set(0,0,0); SP.up.copy(arribaDe(S,q,new THREE.Vector3())); SP.camFwd.copy(l).negate(); SP.face.copy(SP.camFwd); keys.KeyW=true; let x=99; for(let i=0;i<70;i++){ paso(1); const v=SP.pos.clone().sub(c); v.addScaledVector(u,-v.dot(u)); x=Math.min(x,v.length()); } keys.KeyW=false; paso(3); m.push(+x.toFixed(1)); } o.cerca=m; rkJunto(S,SP.rocketAt.d,8.2); paso(3); o.near=!!nearRocket(); startTakeoff(); paso(34); o.guarda=[myRocket.es,+myRocket.g.position.distanceTo(SP.anim.from).toFixed(2)]; return o;""")
    ok(a['es']==[1,True,-1.6] and a['near'], 'en un planeta la escalera está afuera, la puerta abierta y te puedes subir', a['es'])
    ok(max(a['aletas'])<.45, 'en un planeta ninguna aleta queda en el aire', a['aletas'])
    ok(min(a['cerca'])>4.2, 'en un planeta no se atraviesa (antes se podía pasar por debajo)', a['cerca'])
    ok(a['guarda']==[0,0], 'al despegar de un planeta también se guarda antes', a['guarda'])
    # 8. hangar
    a=await j("""exitSpace(true); hgBuild(); stnSkyBuild(); stnShow(true); hgCall(0); paso(45); const o=[STN.hr.es,STN.hr.lad.visible]; hgBoard(); paso(3); player.rk.ph='hoff'; player.rk.t=0; paso(36); o.push(STN.hr.lad.visible); return o;""")
    ok(a==[1,True,False], 'en el hangar de la estación, igual', a)
    ok(not er, 'sin errores', er[:3]); await b.close()
  print('RESUMEN %d de %d'%(sum(RES),len(RES)))
asyncio.run(m())
