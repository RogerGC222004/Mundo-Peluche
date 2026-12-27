exec(open('/home/claude/trabajo/an/base.py').read())
Q=sys.argv[1]; L=json.loads(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 22; ORD=sys.argv[4] if len(sys.argv)>4 else 'tri'
D=r"""window.__dz=(N,ord)=>{ const R=renderer, o0=R.renderBufferDirect, M=new Map(); const P={main:[0,0],sombra:[0,0],transp:[0,0]}; const nm=ob=>{ let n='', x=ob, k=0, via=''; while(x&&k++<9&&x!==scene&&x!==spaceScene){ if(x.name&&!n) n=x.name; const u=Object.keys(x.userData||{}).filter(q=>!/^(noBatch|ic$|cull|_)/.test(q)).slice(0,3).join('+'); if(!n&&u) n='{'+u+'}'; x=x.parent; } return n||'?'; };
 R.renderBufferDirect=function(cam,sc,g,mat,ob,gr){ const a=R.info.render.triangles, c=R.info.render.calls; o0.apply(this,arguments); const d=R.info.render.triangles-a, nn=R.info.render.calls-c, s=!!(cam&&cam.isOrthographicCamera&&(mat.isMeshDepthMaterial||mat.isMeshDistanceMaterial)); const p=P[s?'sombra':'main']; p[0]+=nn; p[1]+=d; if(!s&&mat.transparent){ P.transp[0]+=nn; P.transp[1]+=d; }
  const key=(s?'S ':'')+nm(ob)+' g'+(g.attributes.position?g.attributes.position.count:0)+(ob.isInstancedMesh?' INST':'')+(ob.isSkinnedMesh?' PIEL':'')+' '+mat.type.replace('Mesh','').replace('Material','')+(mat.name?':'+mat.name:'')+(mat.color?' #'+mat.color.getHexString():'')+(mat.transparent?' T':'')+(ob.frustumCulled?'':' nofc')+' y'+Math.round(ob.matrixWorld.elements[13]); const e=M.get(key)||[0,0,0,ob]; e[0]+=nn; e[1]+=d; if(ob.isInstancedMesh) e[2]+=ob.count; M.set(key,e); };
 for(let q=0;q<4;q++){ __gira(q); R.renderBufferDirect=o0; __F(4); R.renderBufferDirect=arguments.callee?0:0; } };1"""
D=r"""window.__dz=(N,ord)=>{ const R=renderer, o0=R.renderBufferDirect, M=new Map(); const P={main:[0,0],sombra:[0,0],transp:[0,0]}; const nm=ob=>{ let n='', x=ob, k=0; while(x&&k++<9&&x!==scene&&x!==spaceScene){ if(x.name&&!n) n=x.name; const u=Object.keys(x.userData||{}).filter(q=>!/^(noBatch|ic$|cull|_)/.test(q)).slice(0,3).join('+'); if(!n&&u) n='{'+u+'}'; x=x.parent; } return n||'?'; };
 const f=function(cam,sc,g,mat,ob,gr){ const a=R.info.render.triangles, c=R.info.render.calls; o0.apply(R,arguments); const d=R.info.render.triangles-a, nn=R.info.render.calls-c, s=!!(cam&&cam.isOrthographicCamera&&(mat.isMeshDepthMaterial||mat.isMeshDistanceMaterial)); const p=P[s?'sombra':'main']; p[0]+=nn; p[1]+=d; if(!s&&mat.transparent){ P.transp[0]+=nn; P.transp[1]+=d; }
  const key=(s?'S ':'')+nm(ob)+' g'+(g.attributes.position?g.attributes.position.count:0)+(ob.isInstancedMesh?' INST':'')+(ob.isSkinnedMesh?' PIEL':'')+' '+mat.type.replace('Mesh','').replace('Material','')+(mat.name?':'+mat.name:'')+(mat.color?' #'+mat.color.getHexString():'')+(mat.transparent?' T':'')+(ob.frustumCulled?'':' nofc')+(ob._ln?'  @'+ob._ln:''); const e=M.get(key)||[0,0,0]; e[0]+=nn; e[1]+=d; if(ob.isInstancedMesh) e[2]+=ob.count; M.set(key,e); };
 for(let q=0;q<4;q++){ __gira(q); __F(3); R.renderBufferDirect=f; __F(1); R.renderBufferDirect=o0; }
 for(const k in P) P[k]=P[k].map(x=>Math.round(x/4)); return {P,L:[...M].sort((a,b)=>ord==='dc'?b[1][0]-a[1][0]:b[1][1]-a[1][1]).slice(0,N).map(([k,v])=>[(v[0]/4).toFixed(1),Math.round(v[1]/400)/10,Math.round(v[2]/4),k])}; };1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,Q); await ev(D)
    for n,pre in L:
      try: await ev("(()=>{ %s; __F(24); })(); 1"%pre); r=json.loads(await ev("JSON.stringify(__dz(%d,'%s'))"%(N,ORD)))
      except Exception as e: print(n,'ERR',str(e)[:200]); continue
      print('=====',Q,n,r['P'],flush=True)
      for x in r['L']: print('  ',x[0],x[1],'k',x[2] or '',x[3][:210])
    await b.close()
asyncio.run(m())
