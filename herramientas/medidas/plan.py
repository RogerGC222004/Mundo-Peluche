import sys,json,asyncio
Q=sys.argv[1]; sys.argv=['x','/home/claude/mundo-peluche.html']; src=open('/tmp/isla.py').read(); PRE=src[src.index('PRE=r"""')+8:src.index('async def m')].rstrip().rstrip('"'); exec(open('/tmp/cv.py').read())
PRE=PRE.rstrip(' 1').rstrip('"')+r"""1; freeEnvSky=()=>({p:.25,w:'clear'}); window.__tipo=ty=>{ for(let i=-6;i<7;i++) for(let j=-6;j<7;j++) for(let k=-6;k<7;k++){ const P=planetAt(i,j,k); if(P && P.type===ty && P.R<30000) return P; } return null; };
 window.__aqui=()=>{ const A=__F(30), D=[],U=[]; let c=[0,0]; const f0=SP.camFwd&&SP.camFwd.clone(); for(let q=0;q<4;q++){ if(SP.on&&SP.mode==='walk') SP.camFwd.applyAxisAngle(SP.up,Math.PI/2); else yaw=q*Math.PI/2; __F(2); for(const b of __F(8)){ U.push(b[0]); D.push(b[1]); if(b[3]>c[1]) c=[b[2],b[3]]; } } const I=renderer.info; return JSON.stringify({peorLlegar:Math.round(Math.max(...A.map(a=>a[0]+a[1]))),logica:__med(U),dibujo:__med(D),dib:c[0],tri:c[1],prog:I.programs.length,tex:I.memory.textures,geo:I.memory.geometries}); };
 window.__pl=P=>{ if(SP.on) exitSpace(true); ATM.k=0; ATM.ph=''; const t=performance.now(); enterSpace('walk',{P,d:new THREE.Vector3(.3,.5,.8).normalize()}); __F(8); for(let i=0;i<5;i++){ qtSync(camera.position,9000); __F(3); } window.__ent=Math.round(performance.now()-t); for(let i=0;i<80&&ATM.ph;i++) __F(1); return __aqui(); }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abre(p,{'quality':'min','ultra':True} if Q=='ultra' else {'quality':Q},w=330,h=150,dpr=1); await pg.wait_for_timeout(2500); await ev(PRE); await ev("__F(20); 1"); print('#####',Q,'peorLlegar logica dibujo dib tri(mil) prog tex geo')
    async def f(n,s):
      try: r=json.loads(await ev(s)); print('%-14s %5d %5.1f %5.1f %4d %5d %4d %4d %5d'%(n,r['peorLlegar'],r['logica'],r['dibujo'],r['dib'],r['tri']//1000,r['prog'],r['tex'],r['geo']),flush=True)
      except Exception as e: print(n,'ERR',str(e)[:160].replace('\n',' '),flush=True)
    for t in json.loads(await ev("JSON.stringify(Object.keys(STY).filter(k=>k!=='neon'))")): await f(t,"(()=>{ const P=__tipo('%s'); if(!P) throw 'no hay'; return __pl(P); })()"%t)
    await f('Luna Queso',"__pl(planetByKey('moon')||planetByKey('queso')||planetByKey('luna'))"); await f('Luna Neón',"__pl(NEON)"); await f('volar',"(()=>{ exitSpace(true); enterSpace('fly'); return __aqui(); })()"); await f('estación',"(()=>{ exitSpace(true); stnGo(); return __aqui(); })()")
    await f('mina',"(()=>{ player.pos.set(ME.x,ME.y,ME.z); __F(5); caveEnter(); __F(60); return __aqui(); })()"); await f('estadio',"(()=>{ if(MS.inC&&typeof caveExit==='function') caveExit(); player.pos.set(STAD.x,groundAt(STAD.x,STAD.z,99),STAD.z); return __aqui(); })()"); await f('béisbol dentro',"(()=>{ player.pos.set(BBS.x,groundAt(BBS.x,BBS.z,99),BBS.z); return __aqui(); })()"); await f('bajo el mar',"(()=>{ const [x,z]=pW(5,140); player.pos.set(x,SEA_Y-8,z); player.swim=true; return __aqui(); })()"); await f('Modo fiesta',"(()=>{ PF.T=10; PF.nb=3; pfStartSolo(); __F(30); return __aqui(); })()")
    await b.close()
asyncio.run(m())
