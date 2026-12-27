# ¿las islas que se arman al llegar quedan iguales en dos versiones?
exec(open('/home/claude/trabajo/an/base.py').read())
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,'low')
    print(JUEGO.split('/')[-1],await ev(r"""(()=>{ const g=renderer.getContext(); for(const n of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','clear']) g[n]=()=>{}; const o=[]; const antes=new Set(); scene.traverse(q=>antes.add(q)); const ob0=obstacles.length; for(const id of ['invierno','selva','dulce']){ const t=TELEPORTS.find(q=>q.id===id), I={invierno:WI,selva:JI,dulce:DI}[id]; __lugar(t.x,t.z,t.yHint); let k=0; while(!I.done&&k<4000){ __F(1); k++; const a=performance.now(); while(performance.now()-a<3); } for(let i=0;i<200;i++){ __F(1); const a=performance.now(); while(performance.now()-a<3); }
        const H=new Map(); let n=0,tr=0,pm=0,sx=0; scene.traverse(q=>{ if(antes.has(q)) return; antes.add(q); if(!q.isMesh) return; if(q.userData.batchShared||q.userData.jp||(BATCH.batches&&[...BATCH.batches].some(b=>b.mesh===q))) return; if(q.userData.ic&&q.userData.ic.arv) return; if(q.userData.cap) return; n++; const g=q.geometry; tr+=(g.index?g.index.count:g.attributes.position.count)/3; pm+=g.attributes.position.count; q.updateMatrixWorld(); sx+=q.matrixWorld.elements[12]%7; });
        o.push(id+' mallas '+n+' triángulos '+Math.round(tr)+' puntos '+pm+' lugar '+sx.toFixed(1)+' obst '+obstacles.length); }
      o.push('arv '+[...ARV.K.values()].map(G=>G.k+':'+G.it.length/10+(G.L?'':'SIN')).join(' ')); return o.join('\n'); })()""")); await b.close()
asyncio.run(m())
