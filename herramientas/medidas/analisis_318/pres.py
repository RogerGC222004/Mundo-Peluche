exec(open('/home/claude/trabajo/an/base.py').read())
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,'min')
    print(await ev(r"""(()=>{ const L=[]; mp.room={presence(p){ return Promise.resolve(); }, emit(){ return Promise.resolve(); }, leave(){}}; window.__J=null; let last=null, n=0, tam=0, t0=performance.now(), cambia={}, c=0; stick.y=-1; let ms=0; const o=sendPresence; 
     for(let i=0;i<240;i++){ yaw+=.01; mp.lastSent=0; const a=performance.now(); const k0=mp.lastPayload; __F(1); if(mp.lastPayload!==k0){ n++; tam+=mp.lastPayload.length; try{ const P=JSON.parse(mp.lastPayload); if(last){ for(const k in P){ const s=JSON.stringify(P[k]), e=cambia[k]||(cambia[k]=[0,0]); e[0]+=s.length+k.length+4; if(s!==JSON.stringify(last[k])) e[1]++; } c++; } last=P; }catch(e){ return 'no es json '+mp.lastPayload.slice(0,200); } } }
     { const a=performance.now(); for(let i=0;i<200;i++){ mp.lastSent=0; mp.lastPayload=''; sendPresence(true); } ms=(performance.now()-a)/200; }
     mp.room=null; stick.y=0; return JSON.stringify({envios:n,bytes:Math.round(tam/n),ms:+ms.toFixed(3),partes:Object.entries(cambia).map(([k,v])=>[k,Math.round(v[0]/c),Math.round(100*v[1]/c)+'%']).sort((a,b)=>b[1]-a[1]).slice(0,24)}); })()""")); await b.close()
asyncio.run(m())
