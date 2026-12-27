exec(open('/home/claude/trabajo/an/base.py').read())
J=r"""window.__cas=(lista)=>{ const gl=renderer.getContext(), w=gl.drawingBufferWidth, h=gl.drawingBufferHeight, foto=()=>{ renderer.render(scene,camera); const u=new Uint8Array(w*h*4); gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,u); return u; };
 const den=[]; scene.traverse(o=>{ if(!(o.isMesh||o.isPoints)||!(o.layers.mask&1)) return; const g=o.geometry; if(!g.boundingSphere) g.computeBoundingSphere(); let c, r; if(o.isInstancedMesh){ const a=(o.userData.ic&&o.userData.ic.M)||o.instanceMatrix.array, n=a.length/16; let mx=0; let y0=1e9,y1=-1e9; for(let i=0;i<n;i++){ mx=Math.max(mx,Math.hypot(a[i*16+12],a[i*16+14])); y0=Math.min(y0,a[i*16+13]); y1=Math.max(y1,a[i*16+13]); } if(o.parent!==scene) return; o._q=[mx,y0,y1]; } else { c=g.boundingSphere.center.clone().applyMatrix4(o.matrixWorld); r=g.boundingSphere.radius*o.matrixWorld.getMaxScaleOnAxis(); o._q=[Math.hypot(c.x,c.z)+r*.7,c.y-r,c.y+r]; } if(o._q[0]<19*CS && o!==plush){ let q=o,p=false; while(q){ if(q===plush) p=true; q=q.parent; } if(!p) den.push(o); } });
 const tri=()=>{ renderer.info.autoReset=false; renderer.info.reset(); renderer.render(scene,camera); const r=[renderer.info.render.calls,renderer.info.render.triangles]; renderer.info.autoReset=true; return r; };
 const R=[]; for(const [n,x,z,y,yw] of lista){ player.pos.set(x,groundAt(x,z,y),z); player.vel.set(0,0,0); player.vy=0; yaw=yw; pitch=-.1; __F(40); const a=foto(), b0=foto(), t0=tri(); const L=[]; for(const o of den){ if(!o.visible) continue; o.layers.disable(0); o._off=1; } const c=foto(), t1=tri(); for(const o of den) if(o._off){ o.layers.enable(0); o._off=0; } let d0=0,d1=0; for(let i=0;i<a.length;i+=4){ if(Math.abs(a[i]-b0[i])+Math.abs(a[i+1]-b0[i+1])>12) d0++; if(Math.abs(a[i]-c[i])+Math.abs(a[i+1]-c[i+1])+Math.abs(a[i+2]-c[i+2])>12) d1++; }
  R.push([n,camera.position.toArray().map(q=>+q.toFixed(1)),t0,t1,d0,d1]); }
 return [den.length,den.map(o=>{ const g=o.geometry; return [o.type+(o.isInstancedMesh?o.count:''),Math.round((g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:1)),o._q.map(q=>+q.toFixed(1))]; }).sort((a,b)=>b[1]-a[1]).slice(0,30),R]; };1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,sys.argv[1],w=780,h=360); await ev(J); L=[['centro bajo %d'%k,0,0,.5,k*1.57] for k in range(4)]
    import math
    for r in (30,45,70):
      for k in range(6): a=k*math.pi/3+.2; L.append(['fuera %d %d'%(r,k),math.sin(a)*r,math.cos(a)*r,3,a])
    r=await ev("__cas(%s)"%json.dumps(L)); print(r[0]); [print('  ',x) for x in r[1]]; [print(x) for x in r[2]]; print(await ev('[CS,CAKE.H]')); await b.close()
asyncio.run(m())
