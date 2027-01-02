# Logro secreto «El relleno del mundo», parte 3B: los once sabores por dentro. Cada uno: queda debajo del mar, se escarba y se entra, tiene lo suyo, lo que se ve es lo que choca, se sale por su burbuja, no pesa de más y no deja telas de otros sabores.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")].replace("(amigas|","(relleno|amigas|"),globals())
IN2=r"""window.muerde=()=>{ for(let i=0;i<60&&!tocasPiso();i++) paso(1); spaceBite(); paso(17); };
window.alto=P=>{ const S=makeSurf(P), R=rngOf(9); for(let i=0;i<900;i++){ const q=rdirOf(R), g=surfSR(S,q)-liquidR(S,q); if(g>25 && flatAt(S,q)) return q.clone(); } return dryNear(S,D0); };
window.entra=P=>{ if(!SURF.on||SURF.P!==P||SURF.S.dentro) pon(P,alto(P)); const h=hoyNuevo(P,SP.pos.clone().sub(P.c).normalize()); h.mio=30; hoyCambia(h); let n=0; while(!DEN.tu&&n++<160) paso(1); n=0; while(DEN.tu&&n++<2500) paso(1,.02); n=0; while((SP.hv>.02||DEN.cae)&&n++<1500) paso(1); paso(10); return SURF.S; };
window.ve=(d,h=0)=>{ pisoEn(SURF.S,d,SP.pos); SP.pos.addScaledVector(d,h); AL.S=null; SP.hv=h; SP.vy=0; SP.vel.set(0,0,0); SP.up.copy(d); };
// lo dibujado contra lo que choca, en todas las alturas y todos los lados
window.orilla=it=>{ const G=DEN.im.col.geometry, M=new THREE.Mesh(G,new THREE.MeshBasicMaterial({side:THREE.DoubleSide})), rc=new THREE.Raycaster(); M.scale.set(it.r,it.h,it.r); M.rotation.y=it.gi; M.updateMatrixWorld(true); let e=0; for(let k=0;k<140;k++){ const a=k*2.399, y=.02*it.h+((k*.137)%1)*it.h*.95, d=new THREE.Vector3(Math.cos(a),0,Math.sin(a)); rc.set(d.clone().multiplyScalar(70).setY(y),d.clone().negate()); const q=rc.intersectObject(M)[0]; if(!q) return 99; const p=q.point; colUsa(SURF.S); e=Math.max(e,Math.abs(denColD(it.r,it.h/2,it.gi,p.x,p.y-it.h/2,p.z))); } return +e.toFixed(3); };
// lo enorme: que un punto cualquiera de su figura quede cerca de un cuerpo sólido (nada grande que se atraviese)
window.enorme=m=>{ colUsa(SURF.S); const G=denMonG().g, P=G.attributes.position, o=denMonSol(m); let mal=0, n=0; for(let i=0;i<P.count;i+=7){ const y=P.getY(i); if(y<.3) continue; n++; if(solD(o,P.getX(i)*m.s,y*m.s,P.getZ(i)*m.s)>1.1*m.s) mal++; } return [n,+(mal/n).toFixed(2)]; }; 1"""
SAB=['sandia','queso','chocolate','galleta','pastel','helado','gomita','algodon','pan','malvavisco','caramelo']
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,os.environ.get('CAL','low')); await ev(IN2)
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    r=await j("return [PT_LIST.filter(k=>PTYPES[k].ed).sort().join(),Object.keys(DEN_T).sort().join(),PT_LIST.length];"); ok(r[0]==r[1] and r[2]==22,'todos los planetas de comida tienen su relleno, y los del espacio siguen siendo los mismos',r[2])
    r=await j("const o=[]; for(const k in DEN_T) for(const P of tipos(k,3,90000)){ const Q=denDe(P), R=rngOf(5); let lo=1e12, hi=0, g=1e9; surfPrep(Q); for(let i=0;i<2500;i++){ const d=rdirOf(R), t=techoR(Q,d); lo=Math.min(lo,surfSR(P,d)); hi=Math.max(hi,t); g=Math.min(g,t-surfSR(Q,d)); } o.push([k,Math.round(lo-hi),Math.round(g)]); } return [o.length,Math.min(...o.map(x=>x[1])),Math.min(...o.map(x=>x[2])),o.filter(x=>x[1]<=0||x[2]<12)];")
    ok(r[0]>=30 and r[3]==[],'los once quedan completos debajo del punto más hondo de su mar, y siempre cabes',r)
    L=[k for k in SAB if not os.environ.get('SAB') or k in os.environ['SAB'].split(',')]; T=[]; nombres=set()
    for k in L:
      # escarbar de verdad en un lugar cualquiera (también ladeado): las 30 mordidas cuentan
      r=await j("const P=X.P=tipos('%s',1,40000)[0], S=makeSurf(P), R=rngOf(21); let d=null, t=-1; for(let i=0;i<160;i++){ const q=rdirOf(R), g=surfSR(S,q)-liquidR(S,q); if(g<14) continue; const w=1-arribaDe(S,q,new THREE.Vector3()).dot(q); if(w>t && w<.12){ t=w; d=q.clone(); } } pon(P,d); const o=[]; for(let i=0;i<34&&!HOY.L.some(h=>h.B===P&&hoyAb(h));i++){ muerde(); o.push(1); } const h=HOY.L.find(h=>h.B===P); let n=0; while(!DEN.tu&&n++<160) paso(1); return [o.length,h?hoyN(h):-1,!!DEN.tu,+Math.acos(1-t).toFixed(2)];"%k)
      cava=r; print("   cava",k,r,flush=True)
      await ev("(()=>{ let n=0; while(DEN.tu&&n++<2500) paso(1,.02); n=0; while((SP.hv>.02||DEN.cae)&&n++<1500) paso(1); paso(10); return 1; })()")
      r=await j("""const S=SURF.S, T=DEN_T[S.dentro.type], C=DEN.L.filter(i=>!i.cu).sort((a,b)=>a._D-b._D), M=DEN.L.filter(i=>i.mo); const c=C.slice(0,3).map(orilla), e=M.slice(0,2).map(i=>enorme(i.mo));
        let junto=0; for(const i of M) for(const b of DEN.B) if(b.d.distanceTo(i.mo.d)*S.R<i.mo.r+3) junto++; for(const n of QT.shown) for(const a of (n.ads||[])){ const d=n.solP.clone().add(a.p).sub(S.c).normalize(); for(const b of DEN.B) if(b.d.distanceTo(d)*S.R<2.5) junto++; }
        const aire=C.slice(0,8).filter(i=>{ const a=new THREE.Vector3(i.d.y,-i.d.x,0).normalize(), b=new THREE.Vector3().crossVectors(i.d,a), w=i.r*Math.max(1.1,colR0(0,0)); for(let q=0;q<25;q++){ const d=i.d.clone().addScaledVector(a,Math.cos(q*.2513)*w/S.R).addScaledVector(b,Math.sin(q*.2513)*w/S.R).normalize(); if(i.p.distanceTo(S.c)>surfSR(S,d)) return true; } return false; }).length;
        return [S.key===X.P.key+'/d',S.dentro.type,S.critters.length,c,e,M.length,junto,aire,ui('spTxt').textContent,Object.keys(DTX).filter(q=>q!=='grano'&&!q.startsWith('g_')&&q.split('_')[0]!==S.dentro.type&&DTQ[q]!==S.dentro.type).length,Object.keys(denMs).length,(spaceActions()||[]).filter(Boolean).length];""")
      nombres.add(r[8].split('·')[-1].strip()); a=r
      # cuánto pesa, viendo a todos lados
      q=await j("""renderer.info.autoReset=true; let m=[0,0]; for(let i=0;i<6;i++){ SP.camFwd.applyAxisAngle(SP.up,1.047); paso(3); camera.updateMatrixWorld(); renderer.info.autoReset=false; renderer.info.reset(); dibS(spaceScene,camera); m=[Math.max(m[0],renderer.info.render.calls),Math.max(m[1],renderer.info.render.triangles)]; } renderer.info.autoReset=true; return m;"""); T.append((k,*q))
      # en la gomita rebotas un poquito al caer; en los demás no
      if k in('gomita','pastel'):
        q=await j("ve(denLibre(SURF.S,DEN.B[1].d)); paso(40); SP.hv=.05; SP.vy=8.2; const H=[]; for(let i=0;i<110;i++){ paso(1); H.push(SP.hv); } let b=0; for(let i=1;i<H.length-1;i++) if(H[i]<=.001&&H[i+1]>.001) b++; return [b,+Math.max(...H).toFixed(1),+H[H.length-1].toFixed(2)];"); ok((q[0]==1 if k=='gomita' else q[0]==0) and q[1]>1 and q[2]==0,f'{k}: al brincar '+('el suelo te rebota un poquito y luego se calma' if k=='gomita' else 'no rebota'),q)
      # salir
      r=await j("const S=SURF.S, b=DEN.B[0]; ve(b.d,1.3); let n=0; while(!DEN.tu&&n++<220) paso(1); const t=n/30; n=0; while(DEN.tu&&n++<2500) paso(1,.02); let h=0; for(let i=0;i<60;i++){ paso(1); h=Math.max(h,SP.hv); } n=0; while(SP.hv>.02&&n++<1500) paso(1); paso(5); const d=SP.pos.clone().sub(SURF.S.c).normalize(); return [+t.toFixed(1),SURF.S.key===X.P.key,+h.toFixed(0),surfR(SURF.S,d)>liquidR(SURF.S,d)-.1,DEN.im===null,+spSun.intensity.toFixed(2)];")
      ok(cava[1]==30 and cava[2],f'{k}: las 30 mordidas cuentan aunque el suelo esté ladeado, y caes',cava)
      ok(a[0] and a[1]==k and a[2]==0 and max(a[3])<.2 and all(e[1]<.1 for e in a[4]) and (k=='sandia' or a[5]>0) and a[6]==0 and a[7]==0 and a[9]==0 and a[10]<=1 and a[11]==0,f'{k}: adentro, lo que se ve es lo que choca, nada tapa las burbujas ni queda en el aire, y no quedan telas de otro sabor',a[2:])
      ok(r[0]>2.5 and r[1] and 20<r[2]<45 and r[3] and r[4] and r[5]==1.15,f'{k}: su burbuja te saca a tierra seca',r)
    # la luna de queso también tiene relleno
    r=await j("const S=entra(MOON); const a=[S.key,S.dentro===MOON,S.R>60,DEN.B.length>0]; const b=DEN.B[0]; ve(b.d,1.3); let n=0; while(!DEN.tu&&n++<220) paso(1); n=0; while(DEN.tu&&n++<2500) paso(1,.02); for(let i=0;i<900&&(i<60||SP.hv>.02);i++) paso(1); return [...a,SURF.S===MOON||SURF.P===MOON,+SP.hv.toFixed(1)];"); ok(r[1:]==[True,True,True,True,0],'la luna de queso también, y se sale igual',r)
    for t in T: print('   ',*t)
    ok(max(t[1] for t in T)<125 and max(t[2] for t in T)<420000,'ninguno pesa de más (en Baja)',[max(t[1] for t in T),max(t[2] for t in T)])
    ok(len(nombres)==len(L),'cada uno con su letrero',sorted(nombres))
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
