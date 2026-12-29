# v321 (idea de Roger, 28 dic): IR BIEN AGARRADO (p7_monta.js) y CÓMO SE MUEVE (p8_vuelo.js): el asiento de los 4 avatares en todas las formas, manos y pies en su cuerpo, a la espalda en las que van en dos patas,
# acelerar y frenar poco a poco, curvas inclinadas, 1ª persona sin espejo, picada, 300 m en planetas y 60 m en la isla.
import asyncio, os, json, re, hashlib
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
H=open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read()
# crPunto (en p7_monta.js) hace la misma cuenta que el sombreador de crMat. Si esto cambia: actualizar crPunto y luego esta huella
i=H.index('function crMat('); SOMB=H[i:H.index('\nfunction ',i+20)]; HUELLA='81bcce633268'
ASI=r"""(av=>{ const Q=new Map(); for(let i=-7;i<8;i++) for(let j=-7;j<8;j++) for(let k=-7;k<8;k++){ const P=planetAt(i,j,k); if(!P||P.home) continue; for(const s of speciesOf(P)) if(!s.lc && amgMonta(s) && !Q.has(s.shape)) Q.set(s.shape,s); }
  applyOutfit(plush,av==='f'?{}:{body:{c:'av_chibi',a:'av_amigu',k:'av_cubo'}[av]}); const o={n:Q.size, malo:[], esp:[], mete:[], suelto:[], mano:[], ms:0}, up=new THREE.Vector3(0,1,0), v=new THREE.Vector3(), w=new THREE.Vector3();
  for(const [f,sp] of Q){ crFig(sp); const s=amgTalla(sp,sp.size), c=amgHaz(sp,s); c.nace=1; scene.add(c.o); const t0=performance.now(), it=mtaMide(sp,s,av); let q; do q=it.next(); while(!q.done); o.ms=Math.max(o.ms,performance.now()-t0); const R=q.value; if(!R || !(R.E.length===2) || !Number.isFinite(R.y+R.z)){ o.malo.push(f); continue; } if(R.esp) o.esp.push(f);
    const G=mtaCuerpo(crFig(sp)), pv=MTA_AV[av].pv; let d0=null, dv=0, mm=0;
    for(const e of [0,1]){ const O={p:new THREE.Vector3(0,20,0), up, f:new THREE.Vector3(0,0,1), v:e?14:1, sw:c.cl===2, h:c.cl===0?5:0, pl:false}; c.p.set(0,20,0); c.up.copy(up); c.hd.set(0,0,1); c.swim=c.cl===2?1:0; c.s=s; c.an=null; c.hay=false; c.mta={k:e,re:0,rv:0,ac:0,qt:0,ai:c.cl!==1?undefined:false,a:1,f:0};
      for(let j=0;j<50;j++){ c.p.z+=O.v/30; c.o.visible=true; c.aire=c.cl!==1; amgPinta(c,null,up,1/30,1); c.aire=c.cl===0; mtaPone(c,plush,R,O,1/30,j/30); c.mta.k=e; if(j<8 || j%%7) continue; plush.updateMatrixWorld(true);
        // el centro de su pompa siempre a la misma distancia del punto de la piel donde va sentado, aunque ella se retuerza
        const p=plush.localToWorld(v.set(0,pv,0)), a=mtaPunto(G,c.M.u,R.P0,w).applyMatrix4(c.M.b.matrixWorld), d=p.distanceTo(a); if(d0===null) d0=d; dv=Math.max(dv,Math.abs(d-d0)); if(!Number.isFinite(d)) o.malo.push(f+' nan');
        for(const ar of plush.userData.arms){ const i=ar.userData.side>0?0:1, h=R.E[e].m[i]; if(!h || h.lejos) continue; const T=mtaPunto(G,c.M.u,h,w).applyMatrix4(c.M.b.matrixWorld); const D=mtaBrazo(av), P=ar.userData.joint.localToWorld(v.set(0,-D.l,0)); if(j===49) mm=Math.max(mm,P.distanceTo(T)); } } }
    if(dv>.13) o.suelto.push(f+' '+dv.toFixed(2)); if(mm>.3) o.mano.push(f+' '+mm.toFixed(2)); scene.remove(c.o); c.M.m.dispose(); }
  applyOutfit(plush,{}); mtaSuelta(plush); return JSON.stringify(o); })('%s')"""
VUE=r"""(()=>{ const o={}, A=AMG.A; paso(12); amgSubir(); o.mnt=AMG.mnt; const lib=()=>{ for(const k of Object.keys(keys)) keys[k]=false; }; keys.Space=true; paso(70); lib(); paso(25); for(let i=0;i<90&&!A.mta;i++) paso(1); o.pose=!!A.mta;
  keys.KeyW=true; paso(6); const v1=SP.vel.length(); paso(14); const v2=SP.vel.length(); paso(60); const v3=SP.vel.length(); o.ac=[v1,v2,v3].map(v=>+v.toFixed(1)); o.k=+A.mta.k.toFixed(2);
  let ro=0, me=0, a0=null; for(let i=0;i<24;i++){ yaw+=.06; paso(1); ro=Math.max(ro,A.ro); const f=SP.face.clone(); if(a0) me=Math.max(me,a0.angleTo(f)); a0=f; } o.curva=[+ro.toFixed(2),+me.toFixed(3)]; for(let i=0;i<24;i++){ yaw-=.06; paso(1); ro=Math.min(ro,A.ro); } o.otro=+ro.toFixed(2); paso(30); o.derecho=+A.ro.toFixed(2);
  lib(); paso(8); const f1=SP.vel.length(); paso(80); o.frena=[+f1.toFixed(1),+SP.vel.length().toFixed(1)];
  // 1ª persona: caminando, ella y la vista giran exactamente juntas; quieto, volteas sin que gire
  setCam('first'); keys.KeyW=true; paso(30); let dif=0; for(let i=0;i<20;i++){ yaw+=.07; paso(1); dif=Math.max(dif,Math.abs(crAng(SP.up,SP.face,SP.camFwd))); } o.espejo=+dif.toFixed(3); lib(); paso(120); const g=SP.face.clone(); yaw+=.5; paso(10); o.voltea=[+g.angleTo(SP.face).toFixed(3),+Math.abs(crAng(SP.up,SP.face,SP.camFwd)).toFixed(2)]; yaw+=.9; paso(10); o.tope=+Math.abs(crAng(SP.up,SP.face,SP.camFwd)).toFixed(2); setCam('third');
  // sube hasta 300 m, y en picada agarra vuelo
  keys.Space=true; paso(300); o.h10=+SP.hv.toFixed(0); let mx=0; for(let i=0;i<900;i++){ paso(1); mx=Math.max(mx,SP.hv); } lib(); o.max=+mx.toFixed(1); keys.KeyW=true; paso(60); const n0=SP.vel.length(); keys.KeyQ=true; paso(70); o.pic=[+n0.toFixed(1),+SP.vel.length().toFixed(1),+A.pi.toFixed(2),+SP.vy.toFixed(1)]; keys.KeyQ=false; paso(30); o.plan=+SP.vel.length().toFixed(1); keys.KeyQ=true; let mn=1e9; for(let i=0;i<900;i++){ paso(1); mn=Math.min(mn,SP.hv); } lib(); paso(60); o.fijo=+SP.hv.toFixed(2); o.min=+mn.toFixed(2); o.sigue=AMG.mnt;
  // acaricia cuando están quietos, y al bajarte todo vuelve a su lugar
  paso(200); o.acar=A.mta.qt>3; amgBajar(); paso(3); o.fin=[AMG.mnt,A.mta===null,+plush.quaternion.angleTo(new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3().crossVectors(SP.up,SP.face).normalize(),SP.up,SP.face))).toFixed(2)]; return JSON.stringify(o); })()"""
TER=r"""(()=>{ const o={}, A=AMG.A; paso(12); amgSubir(); for(let i=0;i<120&&!A.mta;i++) paso(1); o.pose=!!A.mta; paso(20); o.k0=+A.mta.k.toFixed(2); keys.KeyW=true; paso(60); o.k1=+A.mta.k.toFixed(2); o.v=+SP.vel.length().toFixed(1); let ro=0; for(let i=0;i<20;i++){ yaw+=.07; paso(1); ro=Math.max(ro,A.ro); } o.ro=+ro.toFixed(2); keys.KeyW=false; paso(5); const v=SP.vel.length(); paso(30); o.fr=[+v.toFixed(1),+SP.vel.length().toFixed(1)]; o.cab=[plush.userData.mtaH===undefined||plush.userData.mtaH===null]; amgBajar(); return JSON.stringify(o); })()"""
ISL=r"""(()=>{ const o={}, A=AMG.A; paso(25); amgSubir(); keys.Space=true; let mx=0; for(let i=0;i<460;i++){ paso(1); mx=Math.max(mx,player.pos.y-Math.max(player.groundY,waterSurfaceY(player.pos.x,player.pos.z))); } keys.Space=false; o.max=+mx.toFixed(1); o.mnt=AMG.mnt;
  // por arriba del estadio sí pasas, y no bajas adentro
  player.pos.set(STAD.x,60,STAD.z); player.vel.set(0,0,0); paso(10); o.est=AMG.mnt; keys.KeyQ=true; paso(260); keys.KeyQ=false; o.techo=[AMG.mnt,+player.pos.y.toFixed(1)]; player.pos.set(20,groundAt(20,60,50)+20,60); paso(10); keys.KeyW=true; paso(50); let dif=0; setCam('first'); paso(10); for(let i=0;i<20;i++){ yaw+=.07; paso(1); const d=player.facing-yaw-Math.PI; dif=Math.max(dif,Math.abs(Math.atan2(Math.sin(d),Math.cos(d)))); } o.espejo=+dif.toFixed(3); setCam('third'); keys.KeyW=false; keys.KeyQ=true; paso(200); keys.KeyQ=false; o.min=+(player.pos.y-player.groundY).toFixed(2); amgBajar(); paso(30); o.fin=[AMG.mnt,player.grounded]; return JSON.stringify(o); })()"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low')
    async def espera():
      for _ in range(14):
        if await ev("(()=>{ paso(2); poco(1200); return !!(AMG.A&&AMG.A.listo&&AMG.A.o.visible); })()"): return True
        await pg.wait_for_timeout(150)
      return False
    hu=hashlib.sha1(re.sub(r'\s+','',SOMB).encode()).hexdigest()[:12]; ok(hu==HUELLA,'el sombreador de las criaturas es el mismo que copia crPunto (si no: actualizar crPunto y la huella)',hu)
    for av in 'fcak':
      a=json.loads(await ev(ASI%av)); ok(a['n']>=28 and not a['malo'],'%s: asiento en todas las formas (%d)'%(av,a['n']),a['malo']); ok(not a['suelto'],'%s: no se despega aunque ella se retuerza'%av,a['suelto']); ok(len(a['mano'])<=2,'%s: las manos llegan a su cuerpo'%av,a['mano']); ok({'alto','bolitas','estrella','huevo','pera'}<=set(a['esp']) and not {'dino','pez','abeja','gusano','manta','tortuga','caracol'}&set(a['esp']),'%s: a la espalda en las altas y de dos patas; sentado en las demás'%av,a['esp'])
    await ev("X.S=pon(tipos('galleta',8)[0],D0); 1"); await ev(llama('0')); ok(await espera(),'viene la voladora'); v=json.loads(await ev(VUE)); ok(v['mnt'] and v['pose'],'montado con su postura nueva'); ok(v['ac'][0]<v['ac'][1]*.75<v['ac'][2]*.75 and v['ac'][2]>13,'acelera poco a poco',v['ac']); ok(v['k']>.6,'y se acuesta al ir rápido',v['k'])
    ok(v['curva'][0]>.35 and v['otro']<-.35 and abs(v['derecho'])<.08,'se inclina hacia cada lado y se endereza',[v['curva'],v['otro'],v['derecho']]); ok(v['curva'][1]<.12,'sin jalones al girar',v['curva'][1]); ok(v['frena'][0]>9 and v['frena'][1]<2.5,'frena poco a poco',v['frena'])
    ok(v['espejo']<.02,'1ª persona: ella y la vista giran juntas',v['espejo']); ok(v['voltea'][0]<.02 and .4<v['voltea'][1]<.6 and .7<v['tope']<.8,'quieto, volteas la cabeza sin que gire (hasta cierto punto)',[v['voltea'],v['tope']])
    ok(v['h10']>90 and 298<v['max']<301.5,'sube rápido y hasta 300 m',[v['h10'],v['max']]); ok(v['pic'][1]>v['pic'][0]*1.35 and v['pic'][2]<-.3 and v['plan']>v['pic'][0]*1.2,'en picada agarra vuelo, baja la nariz y luego planea',[v['pic'],v['plan']]); ok(v['min']>=0 and v['fijo']>.35 and v['sigue'],'baja y queda flotando bajito',[v['min'],v['fijo']]); ok(v['acar'] and v['fin'][0] is False and v['fin'][1] and v['fin'][2]<.2,'quietos la acaricia; al bajarte quedas parado',v['fin'])
    await ev("X.S=pon(tipos('galleta',8)[0],D0); 1"); await ev(llama('1')); await espera(); t=json.loads(await ev(TER)); ok(t['pose'] and t['k0']<.1 and t['k1']>.6 and t['v']>11.5,'terrestre: erguido parado, agachado corriendo',t); ok(.05<t['ro']<.26 and t['fr'][1]<1,'se ladea poquito y frena',[t['ro'],t['fr']])
    ok(not er,'sin errores en el planeta',er[:4]); await b.close(); b,pg,ev,er=await abre(p,'low')   # (otro navegador: uno solo se quedaba sin memoria)
    await ev("player.pos.set(20,groundAt(20,60,50),60); yaw=2.4; paso(12); 1"); await ev(llama('0')); await espera(); i=json.loads(await ev(ISL)); ok(57<i['max']<61.5 and i['mnt'],'isla: hasta 60 m',i['max']); ok(i['est'] and i['techo'][0] and 27<i['techo'][1]<30.5,'por arriba del estadio pasas, pero no bajas adentro',i['techo']); ok(i['espejo']<.02 and i['min']>=0 and i['fin']==[False,True],'isla: 1ª persona junta y aterriza',i)
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
