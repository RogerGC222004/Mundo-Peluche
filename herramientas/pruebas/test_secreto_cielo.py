# Logro secreto «Más allá del cielo»: el truco de bajarte y subirte rápido, salir al espacio montado, volver por el cielo, el logro y sus 4 premios.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
PRE=r"""window.amiga=(k,id)=>{ if(AMG.mnt) amgBajar(1); AMG.E=[]; if(!AMG.L.some(r=>r.id===id)) AMG.L.push({id,k:ESP3[k].key,n:'Nube',s:amgTalla(ESP3[k],ESP3[k].size),t:1}); amgLlama(id); paso(3); return 1; };
window.EST=()=>({on:SP.on, mo:SP.mode, m:AMG.mnt, ph:ATM.ph, surf:SURF.on, hv:Math.round(SP.hv||0), alt:SP.near?Math.round(SP.nearD):-1, ce:MAC.ce, y:Math.round(player.pos.y-player.groundY), lg:LG.x.cielo|0, b:((SP.on?spaceActions():[])||[]).filter(a=>a).map(a=>a.label), vis:plush.visible, cr:!!(AMG.A&&AMG.A.o.visible), par:plush.parent===spaceScene, d:AMG.A?+AMG.A.o.position.distanceTo(plush.position).toFixed(1):-1});
// toca el botón de bajarse y subirse cada T segundos (con Saltar apretado), hasta que salga o pase el tiempo
window.truco=(T,seg,fin)=>{ keys.Space=true; let t=0, n=0, mx=0; for(let i=0;i<30*seg;i++){ t+=1/30; if(t>=T && !MAC.sal && SP.mode!=='monta'){ t=0; n++; if(AMG.mnt) amgBajar(); else amgSubir(); } paso(1); mx=Math.max(mx,SP.on?SP.hv:player.pos.y-player.groundY); if(SP.mode==='monta'||MAC.sal){ keys.Space=false; return [true,n,Math.round(mx),+(i/30).toFixed(1)]; } } keys.Space=false; if(!AMG.mnt) amgSubir(); return [false,n,Math.round(mx),seg]; };
window.sube=()=>{ if(!AMG.mnt) amgSubir(); keys.Space=true; for(let i=0;i<30*40;i++) paso(1); keys.Space=false; return 1; }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'min'); con=[]; pg.on('console',lambda m: con.append(m.text[:300]) if m.type=='warning' else None)
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    async def lista():
      for _ in range(40):
        if await ev("(()=>{ paso(2); poco(800); return !!(AMG.A&&AMG.A.listo&&!AMG.A.oc); })()"): return True
        await pg.wait_for_timeout(150)
      return False
    await ev(PRE); await ev("player.pos.set(20,groundAt(20,60,50),60); player.vel.set(0,0,0); amiga(0,'v'); 1"); ok(await lista(),'la criatura voladora está lista')
    r=await j("lgOpen(); const R=[...document.querySelectorAll('.lg-sec')].map(d=>[d.querySelector('b').textContent,d.querySelector('small').textContent,[...d.querySelectorAll('.lg-pr span')].map(s=>s.textContent).join('')]); ui('lgOv').hidden=true; return R;")
    ok(['Logro secreto','No todos los viajes al espacio empiezan en un cohete.','????'] in r,'en la lista sale como «Logro secreto», con su pista y los premios en «?»',r)
    await ev("sube()"); e=await j("return EST();"); ok(e['m'] and 55<e['y']<=61 and not e['on'],'sin el truco, el límite de siempre (60 m)',[e['y']])
    r=await j("return truco(.45,40);"); ok(not r[0] and r[2]<70,'sin llevar el ritmo (2 toques por segundo) no te lleva al espacio',r)
    r=await j("const a=truco(.25,1.6); const c=MAC.ce; for(let i=0;i<30*12;i++) paso(1); return [a,c,MAC.ce,Math.round(player.pos.y-player.groundY)];"); ok(not r[0][0] and r[1]>0 and r[2]==0 and r[3]<=61,'si paras, el techo regresa a su lugar',r)
    r=await j("return truco(.25,60);"); ok(r[0] and 14<r[3]<45,'con el truco (4 toques por segundo) pasas el cielo de la isla',r); print('   toques, altura, segundos:',r[1:],flush=True)
    await ev("paso(30)"); ok(await lista(),'la criatura llega contigo'); await ev("paso(20)"); e=await j("return EST();"); ok(e['on'] and e['mo']=='monta' and e['m'] and e['vis'] and e['cr'] and e['par'] and e['d']<4 and e['lg']==1,'estás en el espacio montado en ella y tienes el logro',e)
    r=await j("const a=SP.pos.clone(); keys.KeyW=true; paso(90); keys.KeyW=false; const o=[+SP.vel.length().toFixed(1),+SP.pos.distanceTo(a).toFixed(0)]; const h=SP.nearD; keys.Space=true; paso(60); keys.Space=false; o.push(Math.round(SP.nearD-h)); const f0=SP.camFwd.clone(); yaw+=1; paso(5); o.push(+f0.angleTo(SP.camFwd).toFixed(2)); return o;"); ok(10<r[0]<22 and r[1]>20 and r[2]>10 and abs(r[3]-1)<.1,'vuelas a su velocidad de siempre: avanzas, subes y volteas',r)
    ok(await ev("camera.position.distanceTo(SP.pos)<16 && camera.near<=1 && (spaceCamera(.03),true)"),'la cámara va contigo'); e=await j("paso(60); return EST();"); ok(any('Llamar a mi' in x for x in e['b']) and len(e['b'])==1,'puedes llamar a tu cohete',e['b'])
    # de regreso a la isla
    r=await j("keys.KeyQ=true; let n=0; while(SP.on && n++<900) paso(1); keys.KeyQ=false; return [n,EST()];"); await ev("paso(20)"); ok(await lista(),'lista en la isla'); await ev("paso(10)"); e=await j("return EST();"); ok(not e['on'] and e['m'] and e['y']>30 and e['vis'] and not e['par'],'bajando entras por las nubes y sigues volando en ella sobre la isla',[r[0],e['y'],e['m']])
    # otra vez, y dos veces más sin dejar de tocar el botón aunque ya vayas saliendo (antes ese toque te bajaba y cancelaba el viaje)
    await ev(r"""window.seguido=(T,seg)=>{ keys.Space=true; let t=0, fin=0; for(let i=0;i<30*seg;i++){ t+=1/30; if(t>=T){ t=0; if(SP.on){ const B=(spaceActions()||[])[0]; if(B) B.run(); } else if(AMG.mnt) amgBajar(); else amgSubir(); } paso(1); if(SP.on && ++fin>75) break; } keys.Space=false; return [SP.on,SP.mode,AMG.mnt]; }; 1""")
    for k in (2,3):
      await ev("sube()"); r=await j("return seguido(.2,60);"); ok(r==[True,'monta',True],'vez %d, sin dejar de tocar: también sales, y no se llama al cohete por accidente'%k,r); await lista(); await ev("keys.KeyQ=true; { let n=0; while(SP.on && n++<1500) paso(1); } keys.KeyQ=false; paso(20); 1"); await lista()
    # el premio
    r=await j("const g=lgClaimable(); lgOpen(); const c=document.querySelector('.lg-sec'), t=c.querySelector('b').textContent; c.querySelector('button').click(); ui('lgOv').hidden=true; return [g>=1,t,LG_SEC[0][4].every(k=>wardrobe.own.includes(k)),['sgor','scap','sest'].map(k=>wardrobe.eq[k]),LG.x.cielo,SX.L.size,!!plush.userData.sx,document.querySelectorAll('.lg-sec.full').length];")
    ok(r[0] and r[1]=='Más allá del cielo' and r[2] and r[3]==['sx_corona','sx_capa','sx_estela'] and r[4]==2 and r[5]>=1 and r[6] and r[7]==1,'lo reclamas: te da los 4 premios y te pone corona, capa y estela',r)
    r=await j("const a={Logros:JSON.stringify({x:{cielo:2},s:{},c:{}}),Ropa:JSON.stringify({own:['sx_capa'],eq:{}})}, o=mergeSaves(a,{Logros:JSON.stringify({x:{cielo:1}})}); return JSON.parse(o.Logros).x;"); ok(r=={'cielo':2},'pasa a otro teléfono con tu progreso',r)
    r=await j("const E=plush.userData.sx.est; if(AMG.mnt) amgBajar(1); player.pos.set(20,groundAt(20,60,50),60); paso(5); sxTick(.03); const q=()=>{ let n=0; for(let i=0;i<EST_N;i++) if(E.q.material.uniforms.uT.value-E.B.array[i*4]<EST_V) n++; return n; }; for(let i=0;i<90;i++){ sxTick(.03); paso(1); } const a=q(); keys.KeyW=true; for(let i=0;i<60;i++){ paso(1); plush.updateMatrixWorld(); sxTick(1/30); } keys.KeyW=false; const n=q(); for(let i=0;i<95;i++){ paso(1); sxTick(1/30); } return [a,n,q(),E.q.visible];"); ok(r[0]==0 and r[1]>20 and r[2]==0 and not r[3],'la estela sale al correr y se apaga sola',r)
    # la física de la capa
    r=await j("""const S=plush.userData.sx.cap, U=S.U.uP.value, R=[], ang=()=>Math.atan2(U[0].z-U[6].z,U[0].y-U[6].y)*57.3, go=(n,f)=>{ for(let i=0;i<n;i++){ paso(1,1/60); sxTick(1/60); if(f) f(); } }; if(AMG.mnt) amgBajar(1); player.pos.set(20,groundAt(20,60,50),60); player.vy=0; go(150); const o=[ang()]; let m=0, a=null, b=null; go(60,()=>{ const q=U[6].clone(); if(a&&b) m=Math.max(m,a.clone().sub(b).sub(b.clone().sub(q)).length()); a=b; b=q; }); o.push(m); 
      keys.KeyW=true; go(90); o.push(ang()); let n=0, v=0; a=b=null; go(60,()=>{ const q=U[6].clone(); if(a){ v+=q.clone().addScaledVector(b,-2).add(a).length(); n++; } a=b; b=q; }); o.push(v/n); keys.KeyW=false; go(150); o.push(ang()); player.pos.y+=12; player.grounded=false; go(50); o.push(ang()); o.push(U.every(p=>p.toArray().every(Number.isFinite))); go(120); return o;"""); ok(r[0]<32 and r[1]<.002 and 35<r[2]<80 and r[3]<.012 and r[4]<32 and r[5]>80 and r[6],'la capa cuelga quieta, se levanta al correr sin vibrar, baja al parar y vuela al caer',[round(x,4) for x in r[:6]])
    # acostado en una criatura (reporte de Roger: la capa se doblaba hacia arriba como aleta)
    r=await j("""const o=[], A0=AMG.A; AMG.A=null; AMG.mnt=true; for(const g of [60,90,115]) for(const v of [0,16]){ const q=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1,0,0),g/57.3), S=plush.userData.sx.cap; for(let i=0;i<120;i++){ for(const l of plush.userData.legs) l.rotation.x=-1.2; plush.quaternion.copy(q); plush.position.set(20,60,v*i/30); camera.position.set(25,62,v*i/30); plush.updateMatrixWorld(true); sxTick(1/30); } if(plush.userData.sx.lej) o.push([9,0]); const U=S.U.uP.value; let m=0; for(let i=1;i<7;i++) m=Math.max(m,S.z[i]-U[i].z); o.push([+(m/S.al).toFixed(2),+((S.yN-U[6].y)/S.al).toFixed(2)]); } AMG.mnt=false; AMG.A=A0; plush.quaternion.identity(); paso(5); return o;"""); ok(all(a<.35 and b>.65 for a,b in r),'acostado en tu criatura, la capa queda a lo largo de la espalda',r)
    # desde un planeta y de regreso
    await ev("pon(tipos('galleta',8)[1],D0); poco(2500); paso(20); amiga(0,'v'); 1"); ok(await lista(),'lista en el planeta'); await ev("sube()"); e=await j("return EST();"); ok(290<e['hv']<=301,'en un planeta, su límite de siempre (300 m)',e['hv'])
    r=await j("return truco(.25,60);"); ok(r[0],'también se sale desde un planeta',r); r=await j("paso(40); return EST();"); ok(r['mo']=='monta' and not r['surf'] and r['m'] and r['alt']>600,'quedas arriba de su cielo',r)
    r=await j("keys.KeyQ=true; let n=0; while(SP.mode==='monta' && n++<1500) paso(1); keys.KeyQ=false; paso(30); return [n,EST(),SP.planet&&SP.planet.name];"); ok(r[1]['mo']=='walk' and r[1]['m'] and r[1]['hv']>150,'y vuelves a entrar volando en ella',[r[0],r[1]['hv'],r[2]])
    # el cohete
    await ev("for(let i=0;i<400&&ATM.ph;i++){ paso(1); } sube()"); r=await j("const a=truco(.25,60); paso(150); const b=spaceActions().find(x=>x&&x.label.includes('Llamar')); b.run(); paso(10); return [a[0],SP.mode,AMG.mnt,myRocket.g.visible,plush.visible,SP.pos.toArray().every(Number.isFinite)];"); ok(r==[True,'fly',False,True,False,True],'llamas a tu cohete y sigues en él',r)
    await ev("exitSpace(true); paso(20)"); e=await j("return EST();"); ok(not e['on'] and not e['m'],'y vuelves a la isla normal',[e['on']])
    ok(not er and not con,'sin errores',[er[:3],con[:4]]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
