# v323 (mejoras 17 y 3): figuras quietas en menos espacio y soltar de la tarjeta lo que no se ha dibujado; al volver, la imagen es idéntica.
import asyncio, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
JS=r"""window.PIXV=()=>{ renderer.shadowMap.needsUpdate=true; renderer.render(scene,camera); const g=renderer.getContext(), w=renderer.domElement.width,h=renderer.domElement.height,a=new Uint8Array(w*h*4); g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,a); return a; };
window.DF=(A,B)=>{ let d=0; for(let i=0;i<A.length;i++) if(Math.abs(A[i]-B[i])>3) d++; return d; };
window.IR=(id)=>{ const T=TELEPORTS.find(t=>t.id===id); player.pos.set(T.x,T.y!==undefined?T.y:groundAt(T.x,T.z,T.top||60)+.1,T.z); player.vy=0; paso(25,1/20); let n=0; while(POCO.q.length&&n++<300) pocoTick(200); for(let j=0;j<8;j++) icullTick(); jpTick(); lejosVe(); updateSky(.03); PIXV(); }; GXT.foto=1; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low'); await ev(JS)
    r=json.loads(await ev("JSON.stringify([CMP.n,CMP.b/1e6,TERRAIN_LOD[0].hi.attributes.normal.array.constructor.name,TERRAIN_LOD[0].hi.attributes.color.array.constructor.name,sphereG.attributes.normal.array.constructor.name])"))
    ok(r[0]>300 and r[1]>8 and r[2]=='Int16Array' and r[3]=='Uint16Array' and r[4]=='Float32Array','se ahorran varios MB, sin tocar las figuras que usan otras funciones',r)
    r=json.loads(await ev("""(()=>{ const g=new THREE.SphereGeometry(1,24,16), n=g.attributes.normal.clone(); const b=cmpAttr(n,'normal',false); let mx=0; for(let i=0;i<n.count;i++) mx=Math.max(mx,Math.abs(n.getX(i)-b.getX(i)),Math.abs(n.getY(i)-b.getY(i)),Math.abs(n.getZ(i)-b.getZ(i)));
      const q=[0,1,2].map(i=>{ const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial()); m.position.x=i*2; m.updateMatrixWorld(); compactaGeo(m.geometry,new Map(),false); return m; }); const s=batchSig(q[0])===batchSig(new THREE.Mesh(new THREE.BoxGeometry(1,1,1))), c=batchCandidate(q[0]), M=mergeInto(q,false,false,false); let mal=0; for(let i=0;i<M.attributes.normal.count;i++) if(Math.abs(Math.hypot(M.attributes.normal.getX(i),M.attributes.normal.getY(i),M.attributes.normal.getZ(i))-1)>.02) mal++; return JSON.stringify([mx,s,c,M.attributes.position.count,mal]); })()"""))
    ok(r[0]<.005 and r[1] and r[2] and r[3]==72 and r[4]==0,'la luz casi no cambia y lo compactado se puede volver a juntar',r)
    r=json.loads(await ev("""(()=>{ IR('inicio'); IR('feria'); IR('inicio'); PIXV(); const A=PIXV(), CT=DF(A,PIXV()), n0=renderer.info.memory.geometries, mx=SUEL.max; SUEL.max=1e5; SUEL.now+=500; PIXV(); solRevisa(); const q=SUEL.n+SUEL.nt; SUEL.max=5; solRevisa(); const n1=renderer.info.memory.geometries, B=PIXV(); SUEL.now+=500; solRevisa(); const n2=renderer.info.memory.geometries, C=PIXV(); SUEL.max=mx; IR('feria'); return JSON.stringify([q,n0,n1,DF(A,B),n2,DF(A,C),SUEL.G.length,renderer.info.memory.geometries,renderer.getContext().getError(),CT]); })()"""))
    ok(r[0]==0,'debajo del límite no suelta nada',r[0]); ok(r[2]<r[1] and r[3]<r[9]+1000,'suelta lo que no se ve, y la vista no cambia',r[1:4]); ok(r[4]<r[2] and r[5]<r[9]+1000 and r[8]==0,'aun soltando todo, regresa idéntico',r[4:])
    r=json.loads(await ev("""(()=>{ const n=SUEL.G.length, g=new THREE.BoxGeometry(1,1,1), m=new THREE.Mesh(g,new THREE.MeshStandardMaterial()); m.position.copy(player.pos); m.frustumCulled=false; scene.add(m); PIXV(); const a=SUEL.G.includes(g); scene.remove(m); g.dispose(); m.material.dispose(); solRevisa(); return JSON.stringify([a,SUEL.G.includes(g),SUEL.M.includes(m.material)]); })()"""))
    ok(r==[True,False,False],'lo que el juego ya soltó no se queda apuntado',r)
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
