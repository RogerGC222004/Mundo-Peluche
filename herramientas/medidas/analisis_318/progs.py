# qué dibujos nuevos (programas) se preparan jugando, dónde y de quién son
exec(open('/home/claude/trabajo/an/base.py').read())
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,sys.argv[1] if len(sys.argv)>1 else 'low')
    print(await ev(r"""(()=>{ const g=renderer.getContext(); for(const n of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear']) g[n]=()=>{}; const out=[]; let donde='', quien=''; const rb=renderer.renderBufferDirect; renderer.renderBufferDirect=function(c,s,geo,m,o){ quien=[m.type,m.name,(m.customProgramCacheKey?String(m.customProgramCacheKey()):'').slice(0,40),JSON.stringify(m.defines||{}),o.isInstancedMesh?'inst':o.isSkinnedMesh?'huesos':'',o.receiveShadow?'rs':'',m.vertexColors?'vc':'',m.map?'map':'',m.normalMap?'nm':'',m.transparent?'T':'',m.side,Object.keys(o.userData).join('/').slice(0,50),geo.type,geo.attributes.position.count,s&&s.fog?s.fog.type||'fog':''].join(' '); const n=renderer.info.programs.length; const r=rb.apply(this,arguments); if(renderer.info.programs.length>n) out.push(donde+' · DIBUJO · '+quien); quien=''; return r; };
      const lp=g.linkProgram.bind(g); let tot={}; g.linkProgram=function(x){ if(!quien){ const st=new Error().stack.split('\n').slice(2).map(l=>(l.match(/at (?:\w+\.)?([\w$]+)/)||[])[1]).filter(f=>f&&f.length>3).slice(0,9).join('<'); out.push(donde+' · ANTES · '+st); } tot[donde]=(tot[donde]||0)+1; return lp(x); };
      const W=(n,ms)=>{ const t=performance.now(); let k=0; while(k<n){ __F(1); k++; const a=performance.now(); while(performance.now()-a<(ms||4)); } };
      const V=(id)=>{ const t=TELEPORTS.find(q=>q.id===id); donde=id; __lugar(t.x,t.z,t.yHint); W(60); };
      donde='inicio'; W(150); for(const id of ['feria','muelle','bosque','desierto','meseta','valle','mundo','selva','dulce','invierno','mina']) V(id);
      donde='mar'; { const [x,z]=pW(5,140); player.pos.set(x,SEA_Y-8,z); player.swim=true; W(60); player.swim=false; } V('inicio'); donde='espacio'; enterSpace('fly'); W(100);
      for(const t of ['bosque','pantano','cristal']){ donde='planeta '+t; (P=>{ if(SP.on) exitSpace(true); enterSpace('walk',{P,d:new THREE.Vector3(.3,.5,.8).normalize()}); })(__tipo?__tipo(t):null); W(120); } donde='estacion'; exitSpace(true); stnGo(); W(60);
      return JSON.stringify(tot)+'\n'+out.join('\n'); })()""")); await b.close()
asyncio.run(m())
