# Logro secreto «Clavado celestial»: bajarte de tu criatura en lo más alto y caer en el trampolín; el paracaídas con su botón y el confeti al rebotar.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
t=open('test_secreto_cielo.py').read(); i=t.index('PRE=r"""'); exec(t[i:t.index('async def '+'m():',i)],globals())
PR2=r"""window.arriba=(dx=0,dz=0,h=60)=>{ if(!AMG.mnt) amgSubir(); player.pos.set(TR.x+dx,TR.top+h,TR.z+dz); player.vel.set(0,0,0); player.vy=0; keys.Space=true; for(let i=0;i<60;i++) paso(1); keys.Space=false; for(let i=0;i<20;i++) paso(1); return +(player.pos.y-TR.top).toFixed(1); };
window.cae=(f,dt=1/30)=>{ amgBajar(); let mx=0, n=0, reb=0; const r0=LG.s.rebote||0; for(;n<400;n++){ paso(1,dt); sxTick(dt); pcaTick(dt); sxRebTick(dt); mx=Math.min(mx,player.vy); if(f) f(n); if((LG.s.rebote||0)>r0){ reb=1; break; } if(player.grounded) break; } return [reb,Math.round(-mx),+(n*dt).toFixed(1),LG.x.clavado|0]; };
window.botones=()=>{ scanActions(); return [actA,actB,actC].filter(Boolean).map(a=>a.label); };
window.viv=()=>{ let n=0; if(SXC.m) for(let i=0;i<SXC.N;i++) if(SXC.t-SXC.V.array[i*4+3]<1.5) n++; return n; };
window.ponte=L=>{ for(const k of ['sx_paraca','sx_confeti','sx_capa']) if(!wardrobe.own.includes(k)) wardrobe.own.push(k); wardrobe.eq=phAvEq(L[0]); for(const k of L.slice(1)) wardrobe.eq[SHOP_BY[k].slot]=k; applyOutfit(plush,wardrobe.eq); }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'min'); con=[]; pg.on('console',lambda m: con.append(m.text[:300]) if m.type=='warning' else None)
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    async def lista():
      for _ in range(40):
        if await ev("(()=>{ paso(2); poco(800); return !!(AMG.A&&AMG.A.listo&&!AMG.A.oc); })()"): return True
        await pg.wait_for_timeout(150)
      return False
    await ev(PRE); await ev(PR2); await ev("player.pos.set(TR.x+12,groundAt(TR.x+12,TR.z,50),TR.z); player.vel.set(0,0,0); amiga(0,'v'); 1"); ok(await lista(),'la criatura está lista')
    r=await j("lgOpen(); const R=[...document.querySelectorAll('.lg-sec')].map(d=>[d.querySelector('b').textContent,d.querySelector('small').textContent,[...d.querySelectorAll('.lg-pr span')].map(s=>s.textContent).join('')]); ui('lgOv').hidden=true; return R;"); ok(['Logro secreto','Lo que sube alto merece buen aterrizaje.','??'] in r and len(r)>=3,'sale en la lista con su pista y 2 premios en «?»',r)
    h=await j("return arriba();"); ok(55<h<=61,'arriba del trampolín llegas al tope de siempre',h)
    r=await j("arriba(0,0,35); const y=player.pos.y; player.pos.y=TR.top+35; return cae();"); ok(r[0]==1 and r[3]==0,'desde media altura rebotas, pero no es el clavado',r); await ev("amgSubir(); paso(5); 1")
    r=await j("arriba(14,0); return cae();"); ok(r[0]==0 and r[3]==0,'si caes afuera del trampolín, tampoco',r); await ev("amgSubir(); paso(5); 1")
    r=await j("arriba(); return cae((n)=>{ if(n===20) amgSubir(); if(n===24) amgBajar(); if(n===24) window.Y24=player.pos.y-TR.top; });"); ok(r[3]==0 or (await ev("Y24"))>=50,'si te vuelves a subir en el camino, cuenta desde donde te bajaste la última vez',[r,await ev("Y24")]); await ev("LG.x.clavado=0; amgSubir(); paso(5); 1")
    for dt in ('1/60','1/30','1/20'):
      r=await j("arriba(3.5,-2); const a=cae(null,%s); const c=viv(); LG.x.clavado2=LG.x.clavado; LG.x.clavado=0; return [a,c,+player.vy.toFixed(1)];"%dt); ok(r[0][0]==1 and r[0][3]==1 and r[1]>20 and r[2]>8,'desde lo más alto al trampolín: ¡logro! con confeti y rebote (cuadros de %s s)'%dt,r); await ev("for(let i=0;i<20;i++) paso(1); amgSubir(); paso(5); 1")
    r=await j("LG.x.clavado=1; lgOpen(); const c=[...document.querySelectorAll('.lg-sec')].find(d=>d.querySelector('b').textContent==='Clavado celestial'); c.querySelector('button').click(); ui('lgOv').hidden=true; return [wardrobe.own.includes('sx_paraca'),wardrobe.own.includes('sx_confeti'),wardrobe.eq.scap,wardrobe.eq.sreb,LG.x.clavado];"); ok(r==[True,True,'sx_paraca','sx_confeti',2],'lo reclamas y te da el paracaídas y el confeti',r)
    # el paracaídas
    r=await j("const S=plush.userData.sx; sxTick(.03); return [!!S.par,S.par.ce.visible,S.par.ab.visible];"); ok(r==[True,True,False],'en el suelo es la mochilita de osito, cerrada',r)
    r=await j("arriba(); amgBajar(); const o=[]; let n=0; for(;n<200;n++){ paso(1); sxTick(1/30); pcaTick(1/30); const B=botones(); if(B.includes('Abrir paracaídas')) break; } o.push(+(n/30).toFixed(1),Math.round(player.pos.y-TR.top)); botones(); actA.run(); let m=0; for(let i=0;i<45;i++){ paso(1); sxTick(1/30); pcaTick(1/30); } o.push(+player.vy.toFixed(1),botones()[0],plush.userData.sx.par.ab.visible,+plush.userData.sx.op.toFixed(2),+Math.abs(plush.userData.arms[0].rotation.z).toFixed(1)); const y=player.pos.y; keys.KeyW=true; const x=player.pos.clone(); for(let i=0;i<60;i++){ paso(1); sxTick(1/30); pcaTick(1/30); } keys.KeyW=false; o.push(+((y-player.pos.y)/2).toFixed(1),Math.round(Math.hypot(player.pos.x-x.x,player.pos.z-x.z))); return o;")
    ok(.36<r[0]<1.2 and r[1]>40 and -3.2<r[2]<-2 and r[3]=='Cerrar paracaídas' and r[4] and r[5]>.95 and 2<r[6]<2.7 and 2<r[7]<3.2 and r[8]>5,'cayendo de muy alto sale su botón; lo abres, bajas despacito, agarras las cuerditas y lo manejas',r)
    r=await j("let n=0; for(;n<900&&!player.grounded&&!player.swim;n++){ paso(1); sxTick(1/30); pcaTick(1/30); } const a=[player.grounded,PCA.on]; for(let i=0;i<30;i++){ paso(1); sxTick(1/30); pcaTick(1/30); } return [...a,plush.userData.sx.par.ce.visible,botones().some(x=>/paraca/.test(x)),LG.x.clavado];"); ok(r[:4]==[True,False,True,False],'al tocar el suelo se guarda solo',r)
    r=await j("LG.x.clavado=0; const q=()=>{ for(let i=0;i<40;i++){ paso(1); sxTick(1/30); pcaTick(1/30); } }; amgSubir(); paso(5); arriba(); amgBajar(); q(); const a=pcaAccion(); if(a) a.run(); q(); const c=pcaAccion(); c&&c.run(); for(let i=0;i<200&&!player.grounded;i++){ paso(1); pcaTick(1/30); } return [!!a,!!c,LG.x.clavado,PCA.on];"); ok(r[:2]==[True,True] and r[2]==0 and not r[3],'con ayuda del paracaídas no cuenta como clavado, y lo puedes cerrar en el aire',r); await ev("LG.x.clavado=2; 1")
    r=await j("player.pos.set(TR.x+12,groundAt(TR.x+12,TR.z,50),TR.z); player.vy=0; paso(10); jump(); let b=0; for(let i=0;i<40;i++){ paso(1); pcaTick(1/30); if(pcaAccion()) b=1; } return b;"); ok(r==0,'en un salto normal no sale el botón',r)
    # el confeti
    r=await j("if(SXC.m) SXC.V.array.fill(-99); SXR.t=0; player.pos.set(TR.x,TR.top+4,TR.z); player.vy=0; player.grounded=false; const n0=SXR.n; let n=0; for(;n<90&&SXR.n===n0;n++){ paso(1); sxRebTick(1/30); } const a=viv(); for(let i=0;i<12;i++){ paso(1); sxRebTick(1/30); } const c=viv(); wardrobe.eq.sreb=undefined; SXR.t=0; if(SXC.m) SXC.V.array.fill(-99); for(let i=0;i<90;i++){ paso(1); sxRebTick(1/30); } const d=viv(); wardrobe.eq.sreb='sx_confeti'; return [a,c,d];"); ok(r[0]>=16 and r[1]>r[0] and r[2]==0,'al rebotar truena confeti y deja un rastro al subir; sin el premio, no',r)
    # en un planeta
    await ev("pon(tipos('galleta',8)[1],D0); poco(2000); paso(10); 1"); r=await j("SP.hv=120; SP.vy=0; SP.pos.addScaledVector(SP.up,120); const q=n=>{ for(let i=0;i<n;i++){ paso(1); sxTick(1/30); pcaTick(1/30); } }; q(25); const a=(spaceActions()[0]||{}).label; spaceActions()[0].run(); q(50); const v=SP.vy, k=plush.userData.sx.op; for(let i=0;i<1800&&SP.hv>.3;i++) q(1); q(5); return [a,+v.toFixed(1),+k.toFixed(2),PCA.on,Math.round(SP.hv)];"); ok(r[0]=='Abrir paracaídas' and -3.2<r[1]<-2 and r[2]>.95 and not r[3] and r[4]==0,'también funciona en los planetas',r)
    r=await j("exitSpace(true); paso(5); const o=[]; for(const av of 'fcak'){ ponte([av,'sx_paraca']); sxTick(.03); const S=plush.userData.sx; o.push(!!S.par); ponte([av,'sx_capa']); o.push(!!plush.userData.sx.cap&&!plush.userData.sx.par); } return o;"); ok(all(r),'sirve para los cuatro avatares y usa el mismo lugar que la capa',r)
    ok(not er and not con,'sin errores',[er[:3],con[:4]]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
