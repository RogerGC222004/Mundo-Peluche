exec(open('/home/claude/trabajo/an/base.py').read())
import base64
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,'low',420,200)
    print(JUEGO, await ev(r"""(()=>{ const g=renderer.getContext(), w=g.drawingBufferWidth, h=g.drawingBufferHeight, U=[new Uint8Array(w*h*4),new Uint8Array(w*h*4)]; const foto=(k)=>{ camera.updateMatrixWorld(); renderer.render(scene,camera); g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,U[k]); };
     const T=TELEPORTS.find(q=>q.id==='bosque'); __lugar(T.x,T.z); __F(30); const L=[], cajas=[]; let k=0; for(const [dy,kw] of [[.05,0],[.2,0],[1.4,0],[3.1,0],[.12,1]]){ keys.KeyW=!!kw; for(let i=0;i<8;i++){ yaw+=dy; __F(1); foto(0); VIVO.on=false; foto(1); VIVO.on=true; let n=0,x0=1e9,x1=-1,y0=1e9,y1=-1; for(let j=0;j<w*h;j++){ const a=j*4; if(Math.abs(U[0][a]-U[1][a])+Math.abs(U[0][a+1]-U[1][a+1])+Math.abs(U[0][a+2]-U[1][a+2])>12){ n++; const x=j%w,y=(j/w)|0; x0=Math.min(x0,x); x1=Math.max(x1,x); y0=Math.min(y0,y); y1=Math.max(y1,y); } } L.push(n); if(n>40) cajas.push([dy,i,n,x0,x1,y0,y1]); } keys.KeyW=false; } return JSON.stringify([w,h,L.join(' '),cajas]); })()""")); await b.close()
asyncio.run(m())
