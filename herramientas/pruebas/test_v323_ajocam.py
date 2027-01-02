# El ajolote en 3ª persona (video de Roger, 1 ene): a 60 y a 30 cuadros por segundo no lo empujas, la cámara no brinca, se transparenta si te tapa y con la cámara lejos se ve a tu lado. En la isla y en un planeta.
import asyncio, os, json
s=open('test_v323_reporte.py').read(); exec(s[:s.index("\nasync def m():")],globals())
HE=r"""window.cu=(n,dt)=>{ for(let i=0;i<n;i++) pas(1,dt); }; window.zzP=()=>SP.on?SP.pos:player.pos; window.zzV=()=>(SP.on?SP.vel:player.vel).clone(); window.zzU=()=>SP.on?SP.up:new THREE.Vector3(0,1,0);
window.REL=()=>{ const A=AMG.V[0], u=zzU(), d=A.p.clone().sub(zzP()), v=zzV(); v.addScaledVector(u,-v.dot(u)); const s=v.length(); v.normalize(); return {l:d.dot(new THREE.Vector3().crossVectors(u,v)), f:d.dot(v), g:A.hd.angleTo(v)*57.3, v:s}; };
window.cruza=(z,lado,f0,dt)=>{ camDist=camQ=z; keys.KeyW=keys.KeyS=false; if(!SP.on){ const X0=TR.x+70,Z=TR.z+30; player.pos.set(X0,groundAt(X0,Z,50),Z); player.vel.set(0,0,0); dir(0,1); } cu(Math.round(1/dt),dt); keys.KeyW=true; cu(Math.round(.5/dt),dt); const A=AMG.V[0], v=zzV().normalize(), u=zzU(), r=new THREE.Vector3().crossVectors(u,v); A.p.copy(zzP()).addScaledVector(v,f0).addScaledVector(r,lado); if(SP.on){ const S=SURF.S, d=A.p.clone().sub(S.c).normalize(); A.p.copy(S.c).addScaledVector(d,surfR(S,d)); } else A.p.y=groundAt(A.p.x,A.p.z,A.p.y+30); A.y=undefined; A.hd.copy(r); A.v=0;
  let fr=0, br=0, c0=null, mn=99; const n=Math.round(5/dt); for(let i=0;i<n;i++){ cu(1,dt); if(i*dt>1.5 && REL().f>1) fr++; const q=camera.position.distanceTo(zzP()); if(c0!==null) br=Math.max(br,Math.abs(q-c0)); c0=q; mn=Math.min(mn,q); } const R=REL(); keys.KeyW=false; return [+(fr*dt).toFixed(2),+R.l.toFixed(1),+R.f.toFixed(1),Math.round(R.g),+br.toFixed(2),+mn.toFixed(1)]; }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'min')
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    await ev(PRE); await ev(AJ); await ev(TR+'1'); await ev(EX); await ev(HE); await ev("setCam('third'); const X0=TR.x+70,Z=TR.z+30; player.pos.set(X0,groundAt(X0,Z,50),Z); pas(3); ajo(); 1")
    for nom in ('isla','planeta'):
      if nom=='planeta': await ev("pon(tipos('galleta',8)[1],D0); poco(2500); paso(20); ajo(); 1")
      for dt in ('1/60','1/30'):
        for z,l,f in ((14,0,8),(14,3,6),(14,-3,6),(5.5,0,8)):
          r=await j("return cruza(%s,%s,%s,%s);"%(z,l,f,dt)); ok(r[0]<.25 and r[2]<0 and r[3]<25 and abs(r[1])>4,'%s, %s s: corres hacia él (%s, %s) y se quita a un lado; no lo vas empujando'%(nom,dt,l,f),r); ok(r[4]<1 and r[5]>z*.75 ,'   y la cámara no brinca (distancia %s)'%z,r[4:])
    r=await j("camDist=camQ=9; cu(60,1/60); const A=AMG.V[0], h=camera.position.clone().sub(zzP()); const u=zzU(); h.addScaledVector(u,-h.dot(u)).normalize(); let mn=1; const o=[A.ve]; for(let i=0;i<30;i++){ A.p.copy(zzP()).addScaledVector(h,5); A.hd.crossVectors(u,h); cu(1,1/60); mn=Math.min(mn,A.ve); } o.push(mn); for(let i=0;i<90;i++){ A.p.copy(zzP()).addScaledVector(h,-14); cu(1,1/60); } o.push(A.ve); return o;"); ok(r[1]<.3 and r[2]==1,'si te tapa se transparenta, y al quitarse se vuelve a ver completo',r)
    r=await j("amgSubir(AMG.V[0]); cu(60,1/60); const a=[AMG.A.ve,AMG.mnt]; amgBajar(1); return a;"); ok(r==[1,True],'montado en él siempre se ve',r)
    ok(not er,'sin errores',er[:3]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
