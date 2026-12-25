# cada opción prendida y apagada, por calidad, en 4 lugares; cuadros con readPixels para que cuente también pintar
import sys,json,asyncio
Q=sys.argv[1]; sys.argv=['x','/home/claude/mundo-peluche.html']; exec(open('/tmp/cv.py').read())
PRE=r"""window.requestAnimationFrame=()=>0; startGame(); settings.autoRes=false; window.__env={p:.25,w:'clear'}; freeEnvSky=()=>__env; window.__px=new Uint8Array(4); window.__gl=renderer.getContext();
 window.__F=(n,rp)=>{ const R=renderer, o=[]; for(let i=0;i<n;i++){ capLast=0; const t=performance.now(); let d=0; const r0=R.render; R.render=function(){ const a=performance.now(); r0.apply(this,arguments); d+=performance.now()-a; }; frame(); R.render=r0; const e=performance.now(); if(rp) __gl.readPixels(0,0,1,1,__gl.RGBA,__gl.UNSIGNED_BYTE,__px); o.push([e-t,performance.now()-t,R.info.render.calls,R.info.render.triangles]); } return o; }; window.__med=a=>{ const b=[...a].sort((x,y)=>x-y); return b[b.length>>1]; };
 window.__ir=(x,z)=>{ player.pos.set(x,groundAt(x,z,99),z); player.vel.set(0,0,0); player.vy=0; player.swim=false; __F(30); }; window.__mide=()=>{ __F(3,1); const B=__F(9,1); return [__med(B.map(b=>b[0])),__med(B.map(b=>b[1])),B[8][2],B[8][3]]; };
 window.__nieve=(s,w)=>{ WX.fs=s; WX.fw=w; WX.s=s; WX.w=w; }; 1"""
CASOS=[('normal (día, despejado)',"1","1"),
 ('sombras al revés',"settings.shadows=!settings.shadows; applySettings()","settings.shadows=!settings.shadows; applySettings()"),
 ('noche',"__env={p:.75,w:'clear'}","__env={p:.25,w:'clear'}"),
 ('lluvia, suelo mojado',"__env={p:.25,w:'rain'}; __nieve(0,1)","__env={p:.25,w:'clear'}; __nieve(0,0)"),
 ('nieve en el suelo',"__env={p:.25,w:'snow'}; __nieve(1,0)","__env={p:.25,w:'clear'}; __nieve(0,0)"),
 ('tormenta de noche',"__env={p:.75,w:'storm'}; __nieve(0,1)","__env={p:.25,w:'clear'}; __nieve(0,0)"),
 ('niebla',"__env={p:.25,w:'fog'}","__env={p:.25,w:'clear'}"),
 ('estilo Peluche mejorado al revés',"settings.vstyle=settings.vstyle==='mejor'?'peluche':'mejor'; applySettings()","settings.vstyle=settings.vstyle==='mejor'?'peluche':'mejor'; applySettings()"),
 ('ver a 100 m',"window.__d=settings.draw; settings.draw=100; applySettings()","settings.draw=__d; applySettings()"),
 ('ver a 350 m',"window.__d=settings.draw; settings.draw=350; applySettings()","settings.draw=__d; applySettings()"),
 ('resolución al 70%',"resScale=.7; settings.autoRes=true; applySettings(); settings.autoRes=false","applySettings()"),
 ('lo más ligero (sin sombras, 100 m)',"window.__d=settings.draw; window.__s=settings.shadows; settings.draw=100; settings.shadows=false; applySettings()","settings.draw=__d; settings.shadows=__s; applySettings()"),
 ('lo más pesado (tormenta, noche, sombras, 350 m)',"__env={p:.75,w:'storm'}; __nieve(0,1); window.__d=settings.draw; window.__s=settings.shadows; settings.draw=350; settings.shadows=true; applySettings()","__env={p:.25,w:'clear'}; __nieve(0,0); settings.draw=__d; settings.shadows=__s; applySettings()"),
 ('normal otra vez',"1","1")]
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abre(p,{'quality':'min','ultra':True} if Q=='ultra' else {'quality':Q},w=500,h=230,dpr=2); await pg.wait_for_timeout(2500); await ev(PRE); await ev("__F(20); 1")
    T=json.loads(await ev("JSON.stringify(TELEPORTS.filter(t=>['inicio','barco','bosque'].includes(t.id)).map(t=>[t.id,t.x,t.z]))")); print('#####',Q,await ev("JSON.stringify({sombras:settings.shadows,estilo:settings.vstyle,ver:settings.draw,climas:Object.keys(WEATHERS),px:[renderer.domElement.width,renderer.domElement.height]})")); print('ms preparar / ms con pintar / dibujos / miles de triángulos, en',[t[0] for t in T])
    for nm,on,off in CASOS:
      o=[]
      for id,x,z in T:
        try:
          await ev("__ir(%f,%f); 1"%(x,z)); await ev(on+"; 1"); await ev("__F(12,1); 1"); r=json.loads(await ev("JSON.stringify(__mide())")); await ev(off+"; 1"); o.append('%4.1f %4.0f %4d %4d'%(r[0],r[1],r[2],r[3]//1000))
        except Exception as e: o.append('ERR '+str(e)[:80])
      print('%-46s'%nm,' | '.join(o),flush=True)
    await b.close()
asyncio.run(m())
