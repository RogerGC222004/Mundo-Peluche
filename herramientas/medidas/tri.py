import sys,json,asyncio
F=sys.argv[1]; QS=sys.argv[2].split(','); FULL=len(sys.argv)>3; sys.argv=['x',F]; exec(open('/tmp/cv.py').read().replace('await pg.wait_for_function("__T.ev(\'COS.on\')",timeout=60000)','0'))
MED=r"""(()=>{ const R=renderer, o0=R.renderBufferDirect, M=new Map(); let last=0; const P={main:[0,0],sombra:[0,0]}; R.renderBufferDirect=function(cam,sc,g,mat,ob,gr){ const a=R.info.render.triangles, c=R.info.render.calls; o0.apply(this,arguments); const d=R.info.render.triangles-a, s=!!(cam&&cam.isOrthographicCamera&&(mat.isMeshDepthMaterial||mat.isMeshDistanceMaterial)); const p=P[s?'sombra':'main']; p[0]+=R.info.render.calls-c; p[1]+=d; let n='', x=ob, k=0; while(x&&k++<9){ if(x.name) n=n||x.name; if(x.userData){ const u=Object.keys(x.userData).filter(q=>!/^(noBatch|ic|cull)/.test(q)).slice(0,2).join('+'); if(!n&&u&&x!==scene) n='{'+u+'}'; } x=x.parent; } const col=mat.color?'#'+mat.color.getHexString():''; const key=(s?'S ':'')+(n||'?')+' g'+(g.attributes.position?g.attributes.position.count:0)+(ob.isInstancedMesh?' x'+ob.count:'')+' '+(ob.isSkinnedMesh?'piel ':'')+mat.type.replace('Mesh','').replace('Material','')+(mat.name?':'+mat.name:'')+' '+col+(mat.transparent?' transp':''); const e=M.get(key)||[0,0]; e[0]++; e[1]+=d; M.set(key,e); };
 frame(); R.renderBufferDirect=o0; const L=[...M].sort((a,b)=>b[1][1]-a[1][1]); return JSON.stringify({P,tot:[R.info.render.calls,R.info.render.triangles],L:L.slice(0,45),pr:R.info.programs.length,res:[R.domElement.width,R.domElement.height],sh:R.shadowMap.enabled,far:camera.far,min:L.filter(x=>x[1][1]/x[1][0]<120).reduce((a,x)=>a+x[1][0],0)}); })()"""
async def m():
  async with async_playwright() as p:
    for q in QS:
      b,pg,ev=await abre(p,{'quality':q},w=660,h=300,dpr=2); await ev("startGame(); 1"); await pg.wait_for_timeout(7000); await ev("window.__raf=requestAnimationFrame; window.requestAnimationFrame=()=>0; 1")
      for nm,pre in (('inicio','0'),)+((('muelle','player.pos.set(0,0,0),0'),) if 0 else ()):
        r=json.loads(await ev(MED)); print('=====',q,nm,{k:r[k] for k in('P','tot','pr','res','sh','far','min')})
        for k,v in r['L'][:45 if FULL else 12]: print('  ',v[0],v[1],k[:120])
      if q=='low':
        for i,(x,z) in enumerate([(30,-60),(-70,20),(60,60),(-40,-70),(0,90)]):
          r=json.loads(await ev("(()=>{ player.pos.set(%d,groundAt(%d,%d,99),%d); player.swim=false; for(let i=0;i<70;i++) update(1/30,clock.elapsedTime+=1/30); return 0; })(),%s"%(x,z,x,z,MED))); print('  lugar',x,z,r['P'],r['tot'],[ (v[1],k[:50]) for k,v in r['L'][:4]])
      await b.close()
asyncio.run(m())
