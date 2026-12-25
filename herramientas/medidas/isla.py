import sys,json,asyncio,collections
F='/home/claude/mundo-peluche.html'; Q=sys.argv[1]; PROF=len(sys.argv)>2; sys.argv=['x',F]; exec(open('/tmp/cv.py').read())
PRE=r"""window.requestAnimationFrame=()=>0; startGame(); settings.autoRes=false; window.__F=n=>{ const R=renderer, o=[]; for(let i=0;i<n;i++){ capLast=0; const t=performance.now(); let d=0; const r0=R.render; R.render=function(){ const a=performance.now(); r0.apply(this,arguments); d+=performance.now()-a; }; frame(); R.render=r0; o.push([performance.now()-t-d,d,R.info.render.calls,R.info.render.triangles]); } return o; }; window.__med=a=>{ const b=[...a].sort((x,y)=>x-y); return +b[b.length>>1].toFixed(1); };
 window.__lugar=(x,z,yh)=>{ player.pos.set(x,groundAt(x,z,yh||99),z); player.vel.set(0,0,0); player.vy=0; player.swim=false; const A=__F(24); let c=[0,0,0]; const D=[],U=[]; for(let q=0;q<4;q++){ yaw=q*Math.PI/2; __F(2); const B=__F(8); for(const b of B){ U.push(b[0]); D.push(b[1]); if(b[3]>c[1]) c=[b[2],b[3],q]; } } yaw=c[2]*Math.PI/2; const I=renderer.info; return {peorLlegar:Math.round(Math.max(...A.map(a=>a[0]+a[1]))),logica:__med(U),dibujo:__med(D),dib:c[0],tri:c[1],prog:I.programs.length,tex:I.memory.textures,geo:I.memory.geometries}; }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abre(p,({'quality':'min','ultra':True} if Q=='ultra' else {'quality':Q}),w=330,h=150,dpr=1); await pg.wait_for_timeout(2500); await ev(PRE); await ev("__F(40); 1")
    T=json.loads(await ev("JSON.stringify(TELEPORTS.map(t=>[t.id,t.x,t.z,t.yHint||0]))")); print('lugar peorLlegar logica dibujo dib tri(mil) prog tex geo'); R=[]
    for id,x,z,yh in T:
      try: r=json.loads(await ev("JSON.stringify(__lugar(%f,%f,%f))"%(x,z,yh)))
      except Exception as e: print(id,'ERR',str(e)[:150]); continue
      R.append((id,r)); print('%-11s %4d %5.1f %5.1f %4d %5d %4d %4d %5d'%(id,r['peorLlegar'],r['logica'],r['dibujo'],r['dib'],r['tri']//1000,r['prog'],r['tex'],r['geo']),flush=True)
    print('MEM',await ev("(()=>{ const S=new Set(); let t=0; const add=x=>{ if(!x||!x.isTexture||S.has(x)) return; S.add(x); const i=x.image; if(i&&i.width) t+=i.width*i.height*4*(x.generateMipmaps?1.33:1); }; let gb=0; const G=new Set(), B=new Set(), BB=[]; scene.traverse(o=>{ if(o.geometry&&!G.has(o.geometry)){ G.add(o.geometry); for(const a of [...Object.values(o.geometry.attributes),o.geometry.index]){ const r=a&&(a.isInterleavedBufferAttribute?a.data.array:a.array); if(r&&!B.has(r.buffer)){ B.add(r.buffer); gb+=r.byteLength; const k=(a.isInterleavedBufferAttribute?'i':'')+(o.name||Object.keys(o.userData).slice(0,3).join('+'))+' v'+a.count; BB.push([Math.round(r.byteLength/1e4)/100,k]); } } } if(o.isInstancedMesh) gb+=o.instanceMatrix.array.byteLength; const m=o.material; (Array.isArray(m)?m:[m]).forEach(q=>{ if(q) for(const k in q) add(q[k]); }); }); return JSON.stringify({texMB:Math.round(t/1e6),texN:S.size,geoMB:Math.round(gb/1e6),geoN:G.size,grandes:BB.sort((a,b)=>b[0]-a[0]).slice(0,14),heapMB:Math.round(performance.memory.usedJSHeapSize/1e6),gordas:[...S].map(x=>[x.image&&x.image.width||0,x.image&&x.image.height||0]).filter(a=>a[0]>=1024).length}); })()"))
    if PROF:
      c=await pg.context.new_cdp_session(pg); await c.send('Profiler.enable'); await c.send('Profiler.setSamplingInterval',{'interval':500}); I=collections.Counter(); S=collections.Counter(); nf=0
      for id,x,z,yh in [t for t in T if t[0] in('inicio','muelle','bosque','barrio1','valle','selva','desierto','meseta')]:
        await ev("__lugar(%f,%f,%f); 1"%(x,z,yh)); await c.send('Profiler.start'); await ev("__F(60); 1"); P=(await c.send('Profiler.stop'))['profile']; nf+=60; N={n['id']:n for n in P['nodes']}; par={}; [par.__setitem__(ch,n['id']) for n in P['nodes'] for ch in n.get('children',[])]
        for i,s in enumerate(P['samples']):
          d=P['timeDeltas'][i]/1000; k=N[s]['callFrame']['functionName']; 
          if k in('(idle)','(program)'): continue
          S[k]+=d; v=set(); q=s
          while q is not None: v.add(N[q]['callFrame']['functionName']+(':'+str(N[q]['callFrame']['lineNumber']) if not N[q]['callFrame']['functionName'] else '')); q=par.get(q)
          for q in v: I[q]+=d
      print('ms por cuadro (con lo de adentro):',', '.join('%s %.2f'%(k,v/nf) for k,v in I.most_common(110))); print('propio:',', '.join('%s %.2f'%(k,v/nf) for k,v in S.most_common(35)))
    await b.close()
asyncio.run(m())
