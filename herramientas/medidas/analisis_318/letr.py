# ¿los letreros se ven igual que antes? todos los que usan textTex, flechas, carteles… comparados punto por punto (clásico, con IA y en inglés)
exec(open('/home/claude/trabajo/an/base.py').read())
J=r"""window.__let=()=>{ const o=[], S=new Set(), K=new Set(); scene.traverse(q=>{ for(const m of Array.isArray(q.material)?q.material:[q.material]){ const t=m&&m.map; if(!t||S.has(t)) continue; S.add(t); const i=t.image; if(!(i instanceof HTMLCanvasElement)||!i.__txt||K.has(i)) continue; K.add(i); const x=document.createElement('canvas'); x.width=i.width; x.height=i.height; const g=x.getContext('2d'); g.drawImage(i,0,0); const d=new Uint32Array(g.getImageData(0,0,x.width,x.height).data.buffer); let h=2166136261, n=0; for(let k=0;k<d.length;k++){ h=Math.imul(h^d[k],16777619); if(d[k]>>>24) n++; } const p=new THREE.Vector3().setFromMatrixPosition(q.matrixWorld); o.push([p.toArray().map(v=>v.toFixed(1)).join()+'|'+q.rotation.y.toFixed(2),i.width+'x'+i.height,h>>>0,n]); } }); return o; };1"""
async def m():
  import pickle
  R={}
  async with async_playwright() as p:
    for j in sys.argv[1:3]:
      globals()['J_']=j; b,pg,ev=await abre(p,{**COMUN,**OPS['low']},w=500,h=230,dpr=1,juego=j); await pg.wait_for_timeout(2500); await ev(PRE); await ev("__F(40); 1"); await ev(J); r={}
      r['clásico']=json.loads(await ev("texIASet(false); JSON.stringify(__let())")); await ev("I18N.set('en'); 1"); await pg.wait_for_timeout(600); r['inglés']=json.loads(await ev("JSON.stringify(__let())")); await ev("I18N.set('es'); 1"); await pg.wait_for_timeout(300); r['ia']=[]
      R[j]=r; print(j,{k:len(v) for k,v in r.items()}, await ev("typeof LTR!=='undefined'?JSON.stringify([LTR.k,LTR.n,LTR.act.size]):'-'"),flush=True); await b.close()
  a,c=[R[j] for j in sys.argv[1:3]]
  for k in a:
    A={(x[0],x[1]):x for x in a[k]}; C={(x[0],x[1]):x for x in c[k]}; f=[x for x in A if x not in C]; g=[x for x in C if x not in A]; d=[(x,A[x][2:],C[x][2:]) for x in A if x in C and A[x][2]!=C[x][2]]; print(k,'iguales',sum(1 for x in A if x in C and A[x][2]==C[x][2]),'faltan',len(f),f[:5],'nuevos',len(g),g[:5],'distintos',len(d),d[:12])
asyncio.run(m())
