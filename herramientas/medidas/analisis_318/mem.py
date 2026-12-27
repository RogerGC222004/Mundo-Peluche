exec(open('/home/claude/trabajo/an/base.py').read())
Q=sys.argv[1]
M=r"""window.__mem=()=>{ const tx=new Map(), ge=new Map(), S=new Set(), G=new Set(), B=new Set(); let tG=0,tC=0,gB=0,inst=0; const esc=[scene,spaceScene,typeof studio!=='undefined'?studio:null].filter(Boolean);
 const tex=t=>{ if(!t||!t.isTexture||S.has(t)) return; S.add(t); const Lz=t.source&&t.source.luego, i=Lz?Lz.c||(renderer.properties.get(t).__webglTexture?{width:Lz.w,height:Lz.h,_v:1}:null):t.image; if(!i||!(i.width||i.videoWidth)) return; const ch=t.format===THREE.RedFormat||t.format===THREE.LuminanceFormat?1:t.format===THREE.RGFormat?2:4, by=(t.type===THREE.FloatType?4:t.type===THREE.HalfFloatType?2:1), b=i.width*i.height*ch*by*(i.depth||1)*(t.generateMipmaps&&t.minFilter!==THREE.LinearFilter?1.333:1); const sub=renderer.properties.get(t).__webglTexture!==undefined; if(sub) tG+=b; const lienzo=i instanceof HTMLCanvasElement||(typeof OffscreenCanvas!=='undefined'&&i instanceof OffscreenCanvas); if(lienzo) tC+=i.width*i.height*4; const k=(t._ln||'?').split('<').slice(0,2).join('<')+' '+i.width+'x'+i.height+(lienzo?' lienzo':i instanceof ImageBitmap?' bitmap':i.data?' datos':' img')+(sub?'':' (sin subir)')+(t.generateMipmaps?'':' sinmip'); const e=tx.get(k)||[0,0]; e[0]++; e[1]+=b; tx.set(k,e); };
 const mat=m=>{ if(!m) return; if(Array.isArray(m)){ m.forEach(mat); return; } for(const k in m){ const v=m[k]; if(v&&v.isTexture) tex(v); } if(m.uniforms) for(const k in m.uniforms){ const v=m.uniforms[k].value; if(v&&v.isTexture) tex(v); } };
 let obj=0, mu=0, mats=new Set(); for(const sc of esc) sc.traverse(o=>{ obj++; if(o.matrixAutoUpdate) mu++; if(o.material){ (Array.isArray(o.material)?o.material:[o.material]).forEach(m=>mats.add(m)); mat(o.material); } const g=o.geometry; if(o.isInstancedMesh) inst+=o.instanceMatrix.array.byteLength+(o.instanceColor?o.instanceColor.array.byteLength:0); if(g&&!G.has(g)){ G.add(g); for(const a of [...Object.values(g.attributes),g.index]){ if(!a) continue; const r=a.isInterleavedBufferAttribute?a.data.array:a.array; if(!r||B.has(r)) continue; B.add(r); gB+=r.byteLength; const k=(g._ln||o._ln||'?').split('<').slice(0,2).join('<'); const e=ge.get(k)||[0,0]; e[0]++; e[1]+=r.byteLength; ge.set(k,e); } } });
 const top=(M,n)=>[...M].sort((a,b)=>b[1][1]-a[1][1]).slice(0,n).map(([k,v])=>[v[0],+(v[1]/1e6).toFixed(2),k]);
 return {obj,mu,mats:mats.size,texN:S.size,texMB:+(tG/1e6).toFixed(1),lienzosMB:+(tC/1e6).toFixed(1),geoN:G.size,geoMB:+(gB/1e6).toFixed(1),instMB:+(inst/1e6).toFixed(1),info:renderer.info.memory,progs:renderer.info.programs.length,heap:Math.round(performance.memory.usedJSHeapSize/1e6),tx:top(tx,34),ge:top(ge,40)}; };1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q); await ev(M); c=await pg.context.new_cdp_session(pg); await c.send('HeapProfiler.enable')
    async def di(n,full=1):
      await c.send('HeapProfiler.collectGarbage'); r=json.loads(await ev("JSON.stringify(__mem())")); print('=====',Q,n,{k:v for k,v in r.items() if k not in('tx','ge')},flush=True)
      if full: print(' TEXTURAS'); [print('  ',*x) for x in r['tx']]; print(' FIGURAS'); [print('  ',*x) for x in r['ge']]
    await di('inicio')
    T=json.loads(await ev("JSON.stringify(TELEPORTS.map(t=>[t.id,t.x,t.z,t.yHint||0]))"))
    for id,x,z,yh in T: await ev("__lugar(%f,%f,%f); __F(12); 1"%(x,z,yh))
    await di('recorrida la isla'); await ev("__cdj(0,95); __F(60); 1"); await pg.wait_for_timeout(500)
    for u,v in [(-110,106),(110,106),(-110,18),(110,18),(-110,-58),(110,-58),(-35,-110),(35,-110)]: await ev("__cdj(%d,%d); __F(40); 1"%(u,v)); await pg.wait_for_timeout(200)
    await di('y Mundo Peluche',0)
    for t in ['bosque','desierto','algodon','pantano','cristal','hongos','flores','playa','otono','juguetes']: await ev("(P=>{ if(P) __pl(P); })(__tipo('%s')); 1"%t); await pg.wait_for_timeout(200)
    await di('y 10 planetas'); await ev("exitSpace(true); const _t=TELEPORTS[0]; __lugar(_t.x,_t.z); __F(60); 1"); await di('de regreso en el inicio',0); await b.close()
asyncio.run(m())
