# ¿qué se dibuja sin verse (tapado por otra cosa)? con preguntas a la tarjeta: segundo dibujado encima de la profundidad ya lista
exec(open('/home/claude/trabajo/an/base.py').read())
J=r"""window.__tap=()=>{ const gl=renderer.getContext(), rb=renderer.renderBufferDirect, Q=[]; renderer.info.autoReset=false; renderer.render(scene,camera); renderer.info.reset(); const ac=renderer.autoClear, sa=renderer.shadowMap.autoUpdate, bg=scene.background; renderer.autoClear=false; renderer.shadowMap.autoUpdate=false; scene.background=null;
 renderer.renderBufferDirect=function(c,S,g,m,o,gr){ if(c!==camera) return rb.apply(this,arguments); const t0=renderer.info.render.triangles, q=gl.createQuery(); gl.beginQuery(gl.ANY_SAMPLES_PASSED,q); rb.apply(this,arguments); gl.endQuery(gl.ANY_SAMPLES_PASSED); Q.push([o,q,renderer.info.render.triangles-t0,m]); }; renderer.render(scene,camera); renderer.renderBufferDirect=rb; renderer.autoClear=ac; renderer.shadowMap.autoUpdate=sa; scene.background=bg; renderer.info.autoReset=true; gl.finish(); return Q; };
 window.__lee=(Q,W)=>{ const gl=renderer.getContext(); let t=0,n=0,T=0; for(const [o,q,k,m] of Q){ const v=gl.getQueryParameter(q,gl.QUERY_RESULT); gl.deleteQuery(q); T+=k; const e=W.get(o)||[0,0,0,0]; e[0]++; if(!v){ t+=k; n++; e[1]++; e[3]+=k; } e[2]=Math.max(e[2],k); W.set(o,e); } return [Q.length,n,T,t]; };
 window.__nom=o=>{ let q=o, s=''; for(let i=0;i<5&&q&&q!==scene;i++){ s=(q.name||q.type)+(q.isInstancedMesh?q.count:'')+'>'+s; q=q.parent; } const g=o.geometry, b=g.boundingSphere?g.boundingSphere.center.clone().applyMatrix4(o.matrixWorld):o.position; return s+' '+b.toArray().map(x=>x.toFixed(0)).join()+' r'+(g.boundingSphere?g.boundingSphere.radius*o.matrixWorld.getMaxScaleOnAxis():0).toFixed(1)+' '+(o.material.name||o.material.type||'')+(o.material.color?'#'+o.material.color.getHexString():'')+' '+(o._ln||''); };1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,sys.argv[1],w=500,h=230); await ev(J+"; window.__W=new Map(); 1")
    import math
    P=[]
    for r in (30,45,70):
      for k in range(8): a=k*math.pi/4+.2; P.append(['castillo %d %d'%(r,k),math.sin(a)*r,math.cos(a)*r,3,a])
    if len(sys.argv)>2: P=json.loads(await ev("JSON.stringify(TELEPORTS.flatMap(t=>[0,1.57,3.14,4.71].map(y=>[t.id,t.x,t.z,t.yHint||99,y])))"))
    if os.environ.get('POCOS'): P=P[::5]
    for n,x,z,y,a in P: print(n,await ev("(()=>{ player.pos.set(%f,groundAt(%f,%f,%f),%f); player.vel.set(0,0,0); player.vy=0; player.swim=false; yaw=%f; pitch=-.1; __F(14); window.__q=__tap(); return 1; })()"%(x,x,z,y,z,a)) and (await pg.wait_for_timeout(60)) or await ev("__lee(__q,__W)"),flush=True)
    r=json.loads(await ev("JSON.stringify([...__W].map(([o,e])=>[e[3],e,__nom(o)]).sort((a,b)=>b[0]-a[0]).slice(0,45))")); [print(x) for x in r]; await b.close()
asyncio.run(m())
