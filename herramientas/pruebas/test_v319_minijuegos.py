# v319 (Roger, 27 dic): los minijuegos, la feria y las islas de alrededor, de cojín y peluche. Todo se arma sin errores, en pocos dibujos y sin pasarse de triángulos
import os,json,sys
AQ=os.path.dirname(os.path.abspath(__file__)); _s=open(os.path.join(AQ,'test_v318_ligero.py')).read(); _s=_s.replace("await pg.wait_for_timeout(2500)","await pg.wait_for_function('window.__LD&&__LD.done',timeout=240000); await pg.wait_for_timeout(1200)"); exec(_s[:_s.index('async def m():')])
Q=sys.argv[1] if len(sys.argv)>1 else 'min'; ISL={'w':12,'j':26,'d':24}
async def m():
  async with async_playwright() as p:
    b,pg,ev,errs=await abre(p,{'quality':Q})
    # 1) nada de esto se arma al cargar: espera a que te acerques
    r=await ev("[MIJ.L.length, MIJ.L.filter(S=>S.st===2&&Math.hypot(camera.position.x-S.x,camera.position.z-S.z)-S.R>400).length, new Set(MIJ.L.map(S=>S.id)).size]"); ok(r[0]>=46 and r[1]==0 and r[2]==r[0],'cada sitio con su nombre, y los lejanos esperan',r)
    # 1b) las tres islas lejanas se arman completas y apuntan sus sitios
    r=await ev("(()=>{ const o={}; for(const [k,g,I] of [['w',wiBuildGen,WI],['j',jiBuildGen,JI],['d',diBuildGen,DI]]){ try{ const G=g(); let n=0; while(!G.next().done && n++<1e6); o[k]=[I.done, MIJ.L.filter(S=>S.id.startsWith(k+'_')).length]; }catch(e){ o[k]=[String(e&&e.stack).slice(0,300),0]; } } return o; })()"); ok(all(v[0] is True and v[1]>=ISL.get(k,0) for k,v in r.items()),'las islas lejanas se arman completas',r)
    # 2) todos se arman bien, en pocas piezas y con medida
    r=await ev("""(()=>{ const o={}; for(const S of MIJ.L){ if(S.st<2) for(const _ of mijHaz(S)); let t=0,nan=0; for(const [m] of S.m){ const g=m.geometry; t+=g.index.count/3*(m.isInstancedMesh?m.count:1); const P=g.attributes.position.array; for(let i=0;i<P.length;i+=7) if(!Number.isFinite(P[i])) nan++; } o[S.id]=[S.st,S.m.length,Math.round(t),nan,!g0(S)]; } function g0(S){ return S.m.every(([m])=>m.geometry.boundingSphere&&Number.isFinite(m.geometry.boundingSphere.radius)); } return o; })()""")
    tope={'min':58000,'low':90000}.get(Q,230000); mal={k:v for k,v in r.items() if v[0]!=2 or v[1]<1 or v[1]>14 or v[2]>tope or v[3] or v[4]}
    tot=sum(v[2] for v in r.values()); top=sorted(((v[2],k) for k,v in r.items()),reverse=True)[:6]; print('  más pesados:',top,'total',tot); ok(not mal,'todos se arman, en pocas piezas cada uno',mal or len(r))
    # 3) se ven de cerca y se apagan de lejos; lo menudo, solo muy cerca
    r=await ev("""(()=>{ const S=MIJ.L.find(S=>S.id==='e_papa'), o=[], p=camera.position.clone(); for(const d of [5,120,900]){ camera.position.set(S.x+S.R+d,S.y+3,S.z); MIJ.q=4; mijTick(); o.push(S.m.map(([m,k])=>k+(m.visible?1:0)).join()); } camera.position.copy(p); return o; })()"""); ok('n1' in r[0] and 'f1' in r[0] and 'n0' in r[1] and '1' not in r[2].replace('n0',''),'cerca se ven; lejos se apagan',r)
    # 4) lo que se mueve ya usa las figuras nuevas y se juega igual
    r=await ev("""(()=>{ const c=makeBumperCar(3); mzBuild(1234); mijSetos(); return {car:c.children.length, bal:c.userData.bals.length, set:[MZ.seto.count,MZ.boxes.length], ent:AR_SPOTS.slice(0,16).map(A=>obstacles.filter(o=>o&&Math.hypot(o.x-A.plate[0],o.z-A.plate[1])<4.2).length)}; })()"""); ok(r['car']==1+r['bal'] and r['set'][0]==r['set'][1] and min(r['ent'])>=2,'carritos, setos y postes de la entrada',r)
    # 5) islas: las bancas nuevas están desde el principio (su número viaja a los amigos), la liana va contigo y los letreros chicos ya juntados sí se dan a dibujar
    r=await ev("(()=>{ const n=BENCHES.findIndex(b=>Math.hypot(b.x-WI.x,b.z-WI.z)<WI.R), B=BENCHES.slice(n,n+11), d=[[WI,4],[JI,3],[DI,4]].map(([I,k],i)=>{ const L=B.splice(0,k); return L.every(b=>Math.hypot(b.x-I.x,b.z-I.z)<I.R && Math.abs(b.y-.5-terrainH(b.x,b.z))<.3); }); player.pos.set(JI.x,40,JI.z); jiVineStart(); for(let i=0;i<20;i++) jiVineRide(player.pg,.05); const v=JI2.vines[0]; v.updateMatrixWorld(true); const e=new THREE.Vector3(0,-8.2,0).applyMatrix4(v.matrixWorld), p=jiVinePose(0,player.pg.vine.a).pos; stopPlay(); return [d,+Math.hypot(e.x-p[0],e.z-p[2]).toFixed(2),+player.pg===null]; })()"); ok(r[0]==[True,True,True] and r[1]<.1,'bancas de las islas y liana',r)
    # 6) en todas las calidades los setos del laberinto son una pared de verdad (en Mínima llegaron a desaparecer al probar una figura muy gruesa)
    r=await ev("(()=>{ const g=MZ.seto.geometry.clone(); g.computeBoundingSphere(); const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({side:THREE.DoubleSide})), R=new THREE.Raycaster(); let n=0, k=0; for(let x=-1.4;x<=1.41;x+=.35) for(let y=.3;y<4;y+=.6){ k++; R.set(new THREE.Vector3(x,y,5),new THREE.Vector3(0,0,-1)); if(R.intersectObject(m).length) n++; } return [n,k,g.index.count/3,MZ.seto.count]; })()"); ok(r[0]==r[1] and r[3]>200,'los setos tapan completo',r)
    ok(not errs,'sin errores',errs[:4]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
