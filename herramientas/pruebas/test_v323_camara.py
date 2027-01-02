# v323 (idea de Roger, 31 dic): en 3ª persona la cámara se acerca y se aleja con dos dedos (o con la rueda) y se queda guardado.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
DED=r"""window.ded=(t,id,x,y)=>canvas.dispatchEvent(new PointerEvent(t,{pointerId:id,pointerType:'touch',clientX:x,clientY:y,bubbles:true}));
window.pelliz=(a,b,n=10)=>{ const X=500,Y=150; ded('pointerdown',1,X-a/2,Y); ded('pointerdown',2,X+a/2,Y); for(let i=1;i<=n;i++){ const d=a+(b-a)*i/n; ded('pointermove',1,X-d/2,Y); ded('pointermove',2,X+d/2,Y); miraYa(); } ded('pointerup',1,X-b/2,Y); ded('pointerup',2,X+b/2,Y); };
window.cuad=n=>{ for(let i=0;i<n;i++){ paso(1); camZTick(1/30); frCam9(); } }; window.frCam9=()=>{}; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); await ev(DED)
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    await ev("setCam('third'); player.pos.set(20,groundAt(20,60,50),60); cuad(10); 1")
    r=await j("const o=[camDist], y=yaw, p=pitch; pelliz(300,120); cuad(40); o.push(+camDist.toFixed(1)); pelliz(100,320); cuad(40); o.push(+camDist.toFixed(1)); return [...o,yaw===y&&pitch===p];"); ok(r[0]==5.5 and r[1]>12 and r[2]<r[1]/2.5 and r[3],'juntar los dedos aleja, separarlos acerca, y la vista no gira',r)
    r=await j("for(let i=0;i<4;i++) pelliz(400,60); cuad(60); const a=camDist; for(let i=0;i<5;i++) pelliz(60,400); cuad(60); return [a,camDist];"); ok(r==[18,2.5],'con sus topes: de 2.5 a 18 m',r)
    r=await j("const y=yaw; ded('pointerdown',5,300,150); ded('pointermove',5,360,150); miraYa(); ded('pointerup',5,360,150); const a=yaw-y, c=camQ; const y2=yaw; ded('pointerdown',1,300,100); ded('pointerdown',2,500,100); ded('pointerup',1,300,100); ded('pointermove',2,505,100); miraYa(); const d=yaw-y2; ded('pointerup',2,505,100); return [+a.toFixed(3),camQ===c,+d.toFixed(3)];"); ok(abs(r[0])>.1 and r[1] and 0<abs(r[2])<.06,'con un dedo sigues volteando, y al soltar uno la vista no brinca',r)
    r=await j("const st=ui('stick'), c=camQ; st.setPointerCapture=()=>{}; st.dispatchEvent(new PointerEvent('pointerdown',{pointerId:9,pointerType:'touch',clientX:60,clientY:300,bubbles:true})); const y=yaw; ded('pointerdown',1,500,100); ded('pointermove',1,560,100); miraYa(); ded('pointerup',1,560,100); st.dispatchEvent(new PointerEvent('pointerup',{pointerId:9,pointerType:'touch',bubbles:true})); return [camQ===c,Math.abs(yaw-y)>.1];"); ok(r==[True,True],'caminar con la palanca y voltear con el otro dedo no mueve la distancia',r)
    r=await j("const c=camQ; setCam('first'); pelliz(300,120); setCam('third'); const a=camQ===c; canvas.dispatchEvent(new WheelEvent('wheel',{deltaY:300})); return [a,camQ>c];"); ok(r==[True,True],'en 1ª persona no cambia, y la rueda del ratón también sirve',r)
    await ev("pelliz(300,150); 1"); await pg.wait_for_timeout(900); r=await j("return [JSON.parse(localStorage.getItem('mundoPelucheOpciones')).camD,+camQ.toFixed(2)];"); ok(r[0]==r[1],'se queda guardado para la próxima vez',r)
    r=await j("camQ=camDist=14; for(let i=0;i<40;i++) update(1/30,clock.elapsedTime+=1/30); return +camera.position.distanceTo(player.pos).toFixed(1);") ; print('   distancia de verdad',r)
    ok(not er,'sin errores',er[:3]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
