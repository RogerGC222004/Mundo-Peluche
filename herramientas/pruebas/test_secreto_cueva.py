# Logro secreto «Donde el mar se abre»: la entrada en la fosa, la corriente, el chorro, la cueva (paredes, laguna, cristales, asientos), la salida y el casco de explorador en los 4 avatares.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
PRE=r"""window.pas=(n,dt=1/30)=>{ for(let i=0;i<n;i++){ paso(1,dt); cueTick(dt,clock.elapsedTime); } };
window.irE=(x,y,z)=>{ const q=cueMun(x,y,z); player.pos.set(...q); player.vel.set(0,0,0); player.vy=0; player.swim=true; player.grounded=false; };
window.irC=(x,z)=>{ player.pos.set(CUE.X+x,CUE.Y+cueSue(x,z)+.05,CUE.Z+z); player.vel.set(0,0,0); player.vy=0; player.swim=false; player.grounded=true; CUE.py=-1e9; };
window.loc=()=>[player.pos.x-CUE.X,player.pos.y-CUE.Y,player.pos.z-CUE.Z]; window.afu=()=>{ const e=cueAfu(player.pos.x,player.pos.y+.9,player.pos.z); return [e.x,e.y,e.z]; };
window.botones=()=>{ scanActions(); return [actA,actB,actC].filter(Boolean).map(a=>a.label); };
window.dir=(x,z)=>{ yaw=Math.atan2(-x,-z); };
window.dentro=()=>{ const [x,y,z]=loc(); return Math.hypot(x,z)<cueR(Math.atan2(z,x),Math.max(1.2,y+.4))+.05 && y>=cuPiso(x,z)-.35; }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'min'); con=[]; pg.on('console',lambda m: con.append(m.text[:300]) if m.type in('warning','error') else None)
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    await ev(PRE)
    r=await j("return [CUE.pide,CUE.listo,POCO.k.has('cueva1')];"); ok(r==[False,0,False],'lejos de la fosa no se arma nada',r)
    r=await j("lgOpen(); const R=[...document.querySelectorAll('.lg-sec')].map(d=>[d.querySelector('b').textContent,d.querySelector('small').textContent]); ui('lgOv').hidden=true; return R;"); ok(['Logro secreto','El mar también tiene puertas.'] in r,'sale en la lista solo con su pista',r)
    r=await j("irE(-60,8,-10); pas(2); let n=0, mx=0; while(!CUE.listo && n<9000){ const a=performance.now(); pocoTick(3); mx=Math.max(mx,performance.now()-a); n++; } return [CUE.listo,!!CUE.e,!!CUE.c,n,Math.round(mx)];"); ok(r[0]==1 and r[1] and r[2] and r[3]>100,'al acercarte a la fosa se arma poco a poco',r)
    r=await j("const o=[]; for(const [x,y,z] of [[-25,1,2],[-12,0,12]]){ irE(x,y,z); const a=afu(); keys.Space=false; pas(20); const b=afu(); o.push(+(b[0]-a[0]).toFixed(2)); } return o;"); ok(all(abs(v)<.6 for v in r),'lejos o a un lado de la boca la corriente no jala',r)
    r=await j("irE(5,5,6); player.pos.y=cueMun(5,5,6)[1]; pas(6); const a=afu(); irE(0,6.2,0); pas(6); const b=afu(); return [Math.hypot(a[1]/4.9,a[2]/5.55),b];"); ok(r[0]>1.3 and (r[1][0]<-1 or r[1][1]>6.4),'las piedras de la entrada no se atraviesan',r)
    r=await j("irE(-13,1,1); const o=[]; for(let i=0;i<260 && !CUE.ph;i++) pas(1); return [CUE.ph,player.busy,afu()];"); ok(r[0]=='entra' and r[1]=='cueva','la corriente te mete al túnel sin tocar nada',r)
    for _ in range(60):
      if await ev("CUE.ph==='chorro'"): break
      await pg.wait_for_timeout(100)
    r=await j("const a=[CUE.ph,loc()[0]<-38,LG.x.mar|0]; const Y=[]; for(let i=0;i<80 && CUE.ph;i++){ pas(1); Y.push(loc()); } return [a,CUE.ph,player.busy,player.swim,loc(),Math.max(...Y.map(v=>v[1])),Math.abs(Math.sin(player.facing)-1)<.01,Math.abs(yaw+Math.PI/2)<.01];"); ok(r[0]==['chorro',True,0] and r[1]=='' and r[2]==False and r[3] and -25<r[4][0]<-21 and r[6] and r[7],'el chorro te avienta a la laguna y quedas de frente al ajolote',r)
    for _ in range(40):
      if await ev("LG.x.mar|0"): break
      await pg.wait_for_timeout(150)
    r=await j("return LG.x.mar|0;"); ok(r==1,'¡logro!',r)
    r=await j("pas(40); const a=[player.swim,loc()[1]]; return [a,uwDepth(),underwaterView,CUE.c.visible,CUE.e.visible,scene.fog.far>0];"); ok(r[0][0] and -1.9<r[0][1]<-1 and r[1]==0 and not r[2] and r[3] and not r[4],'nadas en la laguna (sin medidor de profundidad ni vista de buzo)',r)
    r=await j("dir(1,0); keys.KeyW=true; pas(70); keys.KeyW=false; return [player.swim,player.grounded,loc()];"); ok(not r[0] and r[1] and r[2][0]>-19,'sales caminando por la orilla',r)
    # las placas
    await ev("LG.x.ajo=2; 1")   # (con el ajolote ya despierto: pisar las placas en orden no empieza su escena)
    r=await j("const o=[]; for(let i=0;i<6;i++){ const [x,z]=cuPla(i); irC(x,z); CUE.seq.length=i?CUE.seq.length:0; pas(14); o.push([CUE.en,+CUE.lz[i].toFixed(2),player.grounded]); } return [o,CUE.seq];"); ok(all(v[0]==i and v[1]>.9 and v[2] for i,v in enumerate(r[0])) and r[1]==[0,1,2,3,4,5],'cada placa se enciende al pisarla, en su orden',r)
    r=await j("irC(-16,0); pas(60); return [CUE.en,Math.max(...CUE.lz)];"); ok(r[0]==-1 and r[1]<.05,'al bajarte se apagan',r)
    r=await j("const D=[]; for(let i=0;i<5;i++){ const a=cuPla(i), b=cuPla(i+1); D.push(Math.hypot(a[0]-b[0],a[1]-b[1])-3.44); } return D;"); ok(all(1.3<v<2 for v in r),'entre placa y placa hay de 1.3 a 2 m',r)
    r=await j("const o=[]; for(let i=0;i<5;i++){ const a=cuPla(i), b=cuPla(i+1); irC(a[0],a[1]); dir(b[0]-a[0],b[1]-a[1]); pas(3); keys.KeyW=true; keys.ShiftLeft=true; let s=0, l=-1; for(let k=0;k<50;k++){ if(k===4) jump(); pas(1); if(player.grounded && k>8){ l=cueEnPla(player.pos); if(l>=0) break; } } keys.KeyW=keys.ShiftLeft=false; o.push(l); } return o;"); ok(r==[1,2,3,4,5],'se alcanzan de un brinco',r)
    # paredes y cosas sólidas
    r=await j("let mal=[], n=0; for(let k=0;k<20;k++){ const a=k*.314; irC(-8,-3); dir(Math.cos(a),Math.sin(a)); keys.KeyW=true; keys.ShiftLeft=true; for(let i=0;i<190;i++){ pas(1,1/20); if(CUE.ph) break; if(!dentro()){ mal.push([k,i,loc().map(v=>+v.toFixed(1))]); break; } n++; } keys.KeyW=keys.ShiftLeft=false; if(CUE.ph) break; } return [mal,n,CUE.ph];"); ok(r[0]==[] and r[2]=='','corriendo hacia todos lados no te sales de la cueva',r)
    r=await j("irC(-6,0); dir(1,0); keys.KeyW=true; pas(120); keys.KeyW=false; const l=loc(); return [l,Math.hypot(l[0]-CUV.nido[0]+5.9,l[2])];"); ok(r[1]>2.7,'al ajolote dormido no lo atraviesas',r)
    r=await j("const o=[]; for(const [x,z,r0] of CUV.obC.slice(0,400)){ if(Math.hypot(x,z)>28 || cuLagQ(x,z)<1.15) continue; irC(x+r0+1.5,z); if(!dentro()) continue; dir(-1,0); keys.KeyW=true; pas(25); keys.KeyW=false; const l=loc(); o.push(Math.hypot(l[0]-x,l[2]-z)-r0); } return [Math.min(...o),o.length];"); ok(r[0]>.3 and r[1]>5,'las piedras y los hongos grandes son sólidos',r)
    r=await j("irC(-34,4); player.pos.y=CUE.Y-1.2; player.swim=true; player.grounded=false; dir(-.2,1); keys.KeyW=true; let mx=-9; for(let i=0;i<120;i++){ pas(1); mx=Math.max(mx,loc()[1]); if(CUE.ph) break; } keys.KeyW=false; return [mx,CUE.ph,loc()];"); ok(r[0]<1.6 and r[1]=='','desde el agua no trepas la pared de la rampita',r)
    # cámara
    r=await j("let mal=0, n=0; for(const [x,z] of [[-36.5,9.6],[-8,0],[20,-12],[-6,-24],[-6,18],[-20,3]]){ for(let k=0;k<8;k++){ irC(x,z); yaw=k*.785; pitch=k&1?.3:-.3; pas(12); const c=camera.position, X=c.x-CUE.X, Y=c.y-CUE.Y, Z=c.z-CUE.Z; n++; if(Y<cuPiso(X,Z)+.1 || Math.hypot(X,Z)>cueR(Math.atan2(Z,X),Y)+.2 || Y>cueTope(X,Z)+1) mal++; } } return [mal,n];"); ok(r[0]==0,'la cámara no se sale de la cueva',r)
    # asientos
    r=await j("const o=[]; for(const q of BENCHES.filter(b=>b.y<-300)){ const x=q.x-CUE.X, z=q.z-CUE.Z; irC(x+Math.sin(q.yaw)*1.1,z+Math.cos(q.yaw)*1.1); pas(2); const B=botones(); if(B.includes(q.hama?'Acostarse':'Sentarse')){ actA.run(); pas(6); const y=player.pos.y+.415-q.y; const e=!!player.pg && (!q.hama || plush.rotation.x<-1.2); stopPlay(); pas(4); o.push([e,+y.toFixed(2),enCue(),dentro()]); } else o.push(B); } return o;"); ok(len(r)==6 and all(len(v)==4 and v[0]==True and v[2] and v[3] for v in r),'te sientas en los 5 cojines, te acuestas en la hamaca y te levantas',r)
    r=await j("const [x0,z0]=CUV.des, D=[]; for(let i=0;i<5;i++) for(let k=0;k<i;k++) D.push(Math.hypot(CU_COJ[i].x-CU_COJ[k].x,CU_COJ[i].z-CU_COJ[k].z)-.62*(CU_COJ[i].s+CU_COJ[k].s)*1.19); const o=[]; for(const q of CU_COJ){ const l=Math.hypot(q.x,q.z), X=x0+q.x*(1+2.3/l), Z=z0+q.z*(1+2.3/l); irC(X,Z); dir(-q.x,-q.z); keys.KeyW=true; pas(50); keys.KeyW=false; const p=loc(); o.push(Math.hypot(p[0]-x0-q.x,p[2]-z0-q.z)); } return [Math.min(...D),Math.min(...o)];"); ok(r[0]>.15 and r[1]>1.1,'los cojines no se enciman ni se atraviesan',r)
    r=await j("const q=CU_COJ[0], [x0,z0]=CUV.des; irC(x0+q.x,z0+q.z); player.pos.y+=1.6; player.grounded=false; pas(30); const a=loc()[1]-cuPiso(x0,z0); const H=cuHam(), p=H.pt(.5,0), n=[H.s[0],H.s[2]], L=[]; for(const e of [1,-1]){ irC(p[0]+n[0]*2.2*e,p[2]+n[1]*2.2*e); dir(-n[0]*e,-n[1]*e); keys.KeyW=true; pas(45); keys.KeyW=false; const l=loc(); L.push(((l[0]-p[0])*n[0]+(l[2]-p[2])*n[1])*e); } return [a,L];"); ok(.6<r[0]<1 and min(r[1])>.4,'arriba de un cojín te puedes parar, y la hamaca no se atraviesa',r)
    # el arco: el aire no es agua
    r=await j("const T=(x,y,z,d)=>{ const h=traceShot(new THREE.Vector3(CUE.X+x,CUE.Y+y,CUE.Z+z),new THREE.Vector3(...d).normalize(),90); return h?[h.kind,+(h.p.x-CUE.X).toFixed(1),+(h.p.y-CUE.Y).toFixed(1)]:null; }; return [T(-12,1.6,-4,[0,0,-1]),T(-12,1.6,-4,[0,1,0]),T(-12,1.6,-4,[.2,-1,0]),T(-18.5,1.6,-3,[-1,-.5,0]),T(-12,4,0,[1,0,0])];"); ok([v and v[0] for v in r]==['solid','solid','ground','water','solid'],'las flechas pegan en paredes, techo, piso y ajolote; agua, solo la laguna',r)
    # los pececitos llevan los ojitos de todas las criaturas
    r=await j("pas(3); const L=GOOGLY.list.filter(e=>CUV.po.some(o=>o===e.g.parent)); const a=L.map(e=>e.pp.x+e.pp.y); pas(40); camera.position.copy(CUV.po[2].position).add(new THREE.Vector3(CUE.X,CUE.Y+1,CUE.Z)); camera.updateMatrixWorld(); dibS(scene,camera); if(!(GOOGLY.I.w.visible && GOOGLY.I.w.count>=8 && GOOGLY.I.w.userData.caveKeep)) return [0,0,0,0]; return [CUV.po.length,L.length,L.some((e,i)=>Math.abs(e.pp.x+e.pp.y-a[i])>.01),CUV.po.every((o,i)=>{ const m=new THREE.Matrix4(); CUV.pez.getMatrixAt(i,m); return Math.hypot(m.elements[12]-o.position.x,m.elements[14]-o.position.z)<.01; })];"); ok(r[0]==8 and r[1]==16 and r[2] and r[3],'los pececitos llevan ojitos saltones que rebotan y van con ellos',r)
    # los avisos de las olas
    r=await j("const N=[], f0=SWELL.near; const s0=swCoastS, prueba=y=>{ SERIE.said.clear(); SERIE.last=-1e9; SERIE.t=0; const x=player.pos.x, z=player.pos.z; player.pos.y=y; document.querySelectorAll('.note,.flash').forEach(e=>e.remove()); const A=SERIE.said.size; const w=k=>({id:400+k,px:x+300,pz:z,nx:-1,nz:0,tx:0,tz:1,Lh:200,amp:3,tube:true,tOff:false}); SWELL.near=[w(0),w(1)]; serieTick(1); const n=SERIE.said.size; SWELL.near=f0; return n; }; irE(-60,8,0); const a=prueba(-150); irC(-12,0); const b=prueba(CUE.Y+1); irE(-60,8,0); const c=prueba(SEA_Y-.5); return [a,b,c];"); ok(r==[0,0,1],'los avisos de olas salen en la superficie, no en lo hondo ni en la cueva',r)
    # volver por la rampa
    r=await j("irC(-25.5,15.6); let ph='', n=0; const W=[[-31,13.8],[-36.5,9.6],[-40.6,4.6],[-42,1]]; let k=0; for(;n<700 && !CUE.ph;n++){ const l=loc(), t=W[Math.min(k,3)]; if(Math.hypot(l[0]-t[0],l[2]-t[1])<.9 && k<3) k++; dir(t[0]-l[0],t[1]-l[2]); keys.KeyW=true; pas(1); } keys.KeyW=false; return [CUE.ph,n,k,loc()];"); ok(r[0]=='sale','por la rampa caminas hasta el túnel y te lleva afuera',r)
    for _ in range(60):
      if await ev("CUE.ph===''"): break
      await pg.wait_for_timeout(100)
    r=await j("const a=afu(); pas(60); return [a,enCue(),player.swim,player.busy,CUE.ph,afu()];"); ok(-10<r[0][0]<-7 and not r[1] and r[2] and not r[3] and r[4]=='','sales al mar, frente a la entrada, y la corriente no te vuelve a jalar luego luego',r)
    # entrar y salir muchas veces, luego luego y desde donde sea
    o=[]; cam=0
    for (x,y,z) in ((-8.5,-.9,0),(-6,1,3),(-3,2,-2),(-9,-2,-4),(-2.5,0,1.5),(-7,4,5)):
      r=await j("irE(%s,%s,%s); CUE.no=performance.now()+6000; CUE.bien=null; yaw=Math.atan2(-CUE.ex,-CUE.ez); pitch=0; let i=0, c=0; for(;i<260 && !CUE.ph;i++){ const e=afu(), d=[2-e[0],-e[1],-e[2]]; if(e[0]>-2.6||1){ const q=e[0]<-2.4&&Math.hypot(e[1],e[2])>2?[-2.6-e[0],-e[1],-e[2]]:d, X=q[0]*CUE.ex-q[2]*CUE.ez, Z=q[0]*CUE.ez+q[2]*CUE.ex; yaw=Math.atan2(-X,-Z); } keys.KeyW=true; keys.Space=e[1]<-.5; keys.KeyQ=e[1]>.5; if(e[1]>.5) player.vy-=.12; pas(1); c=Math.max(c,camera.position.distanceTo(player.pos)); } keys.KeyW=keys.Space=keys.KeyQ=false; return [CUE.ph,i,c,afu()];"%(x,y,z)); o.append([r[0],r[1],[round(v,1) for v in r[3]]]); cam=max(cam,r[2])
      for _ in range(60):
        if await ev("CUE.ph!=='entra'"): break
        await pg.wait_for_timeout(100)
      await ev("for(let i=0;i<90 && CUE.ph;i++) pas(1); cueSale(); 1")
      for _ in range(60):
        if await ev("CUE.ph===''"): break
        await pg.wait_for_timeout(100)
    ok(all(v[0]=='entra' for v in o),'recién salido vuelves a entrar, seis veces seguidas',o); ok(cam<16,'y la cámara nunca se va lejos',cam)
    r=await j("const R=rngOf(5), mal=[]; let cm=0, n=0, hun=0; for(let k=0;k<46;k++){ const a=k*.7, d=7+7*R(); irE(-1+Math.cos(a)*d*.8,2+6*R(),Math.sin(a)*d); { const e=cueAfu(player.pos.x,player.pos.y,player.pos.z); const g=cuePiso(e.x,e.z); if(e.y<g+.3) player.pos.y=CUE.y+g+.4; } CUE.bien=null; CUE.no=performance.now()+1e5; pitch=-.5+R(); for(let i=0;i<70;i++){ if(i%23===0) yaw=R()*6.28; if(k&1){ const e=afu(); const X=(3-e[0])*CUE.ex+e[2]*CUE.ez, Z=(3-e[0])*CUE.ez-e[2]*CUE.ex; yaw=Math.atan2(-X,-Z); } keys.KeyW=true; player.vy-=(k%3)*.05; pas(1,1/20); n++; if(CUE.ph){ CUE.ph=''; player.busy=false; break; } const e=afu(), c=camera.position.distanceTo(player.pos), C=cueAfu(camera.position.x,camera.position.y,camera.position.z,{}); if(i>12) cm=Math.max(cm,c); const g=cuePiso(e[0],e[2]), T=cueTun(e[1],e[2]); if(e[1]-.9<g-1.3 && !(T<1.25 && e[0]<3.6)) mal.push([k,i,e.map(v=>+v.toFixed(1)),+g.toFixed(1)]); if(i>12 && C.y<cuePiso(C.x,C.z) && !(cueTun(C.y,C.z)<1.1)) hun++; } keys.KeyW=false; } CUE.ph=''; fade(false,10); return [mal.slice(0,4),mal.length,cm,n,hun];"); ok(r[1]==0 and r[2]<16,'nadando contra la entrada por todos lados no atraviesas el cerro ni el túnel, y la cámara te sigue',r); ok(r[4]<r[3]*.01,'la cámara no se mete en el cerro',r[4])
    r=await j("const o=[]; for(const x of [3,5,7,9]) o.push(+cuePiso(x,0).toFixed(1)); return [o,cuePiso(3,0,-1),cuePiso(-4,0)];"); ok(min(r[0])>3.9 and r[1]==-2.7 and r[2]<-2,'el cerro tapa el túnel por arriba y por atrás',r)
    await pg.wait_for_timeout(600)
    # volver a entrar no repite el logro; el premio
    r=await j("lgOpen(); const c=[...document.querySelectorAll('.lg-sec')].find(d=>d.querySelector('b').textContent==='Donde el mar se abre'); c.querySelector('button').click(); ui('lgOv').hidden=true; return [wardrobe.own.includes('sx_casco'),wardrobe.eq.sgor,LG.x.mar];"); ok(r==[True,'sx_casco',2],'lo reclamas y te da el casco de explorador',r)
    for av,n in (('f','Frijolito'),('c','Chibi'),('a','Amigurumi'),('k','Cubito')):
      r=await j("wardrobe.eq=phAvEq('%s'); wardrobe.eq.sgor='sx_casco'; applyOutfit(plush,wardrobe.eq); irC(-12,4); pas(3); sxTick(.03); const S=plush.userData.sx; let lu=0; plush.traverse(q=>{ if(q.userData.cxHalo && q.visible) lu++; }); player.pos.set(TR.x+12,groundAt(TR.x+12,TR.z,50),TR.z); GXT.foto=true; updateSky(.1); const d0=sky.dayK; sky.dayK=1; sxTick(.03); let dia=0; plush.traverse(q=>{ if(q.userData.cxHalo && q.visible) dia++; }); GXT.foto=false; return [!!S,S&&S.g.length,lu,dia];"%av); ok(r[0] and r[1]>=1 and r[2]==2 and r[3]==0,n+' con su casco: sus lucecitas se encienden en la cueva y de día no',r)
    r=await j("GXT.foto=false; const it=SHOP_BY.sx_casco; return !!itemPhoto(it);"); ok(r,'su foto en Personalizar',r)
    r=await j("player.pos.set(TR.x+12,groundAt(TR.x+12,TR.z,50),TR.z); for(let i=0;i<30;i++) cueTick(1,clock.elapsedTime); return [CUE.listo,CUE.pide,!!CUE.c];"); ok(r==[0,False,False],'al irte lejos, la cueva se quita para no ocupar memoria',r)
    r=await j("irC(-8,2); cueTick(.03,1); return [CUE.listo,!!CUE.c,CUE.c&&CUE.c.visible!==undefined,enCue()];"); ok(r[0]==1 and r[1],'si llegas de golpe (con un amigo), se arma de una vez',r)
    ok(not er and not [c for c in con if 'cueva' in c.lower() or 'secretos' in c.lower() or 'poco a poco' in c],'sin errores',[er[:3],con[:4]]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
