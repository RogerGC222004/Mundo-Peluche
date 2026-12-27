exec(open('/home/claude/trabajo/an/base.py').read())
async def m():
  async with async_playwright() as p:
    for q in ('low','ultra'):
      b,pg,ev=await abrir(p,q)
      print(q,await ev(r"""(()=>{ const T=TELEPORTS.find(q=>q.id==='inicio'); __lugar(T.x,T.z,T.yHint); __F(10); const out=[]; const g=renderer.getContext(); const D={}; for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']) D[k]=g[k].bind(g);
        const mudo=si=>{ for(const k in D) g[k]=si?()=>{}:D[k]; }; const med=(n)=>{ const L=[]; for(let i=0;i<n;i++){ const t=performance.now(); __F(1); L.push(performance.now()-t); } L.sort((a,b)=>a-b); return L[n>>1]; };
        const espera=(on)=>{ JP.on=on; let k=0; while(k++<500){ __F(1); const R=JP.R.get(plush); if(on?(R&&R.H&&R.H.parent):!R) break; const t=performance.now(); while(performance.now()-t<3); } __F(40); };
        for(const [n,eq] of [['sin ropa',{}],['con ropa',{top:'sd_roja',hat:'go_azul',gloves:'gu_rojos',socks:'ca_azules',shoes:'zt_verdes',glasses:'ga_sol'}]]){ applyOutfit(plush,eq); mudo(true); const R=[[],[]]; for(let v=0;v<3;v++) for(const on of [true,false]){ espera(on); R[on?0:1].push(+med(60).toFixed(2)); } mudo(false); espera(true); const t0=performance.now(); let nt=0; for(let i=0;i<4000;i++){ jpTick(); } const tick=(performance.now()-t0)/4000; const R1=JP.R.get(plush), t1=performance.now(); for(let i=0;i<4000;i++) jpHuesos(R1); const hu=(performance.now()-t1)/4000; const t2=performance.now(); JP.on=false; jpTick(); JP.on=true; const RR={o:plush}; const g2=jpArma(RR); let mxs=0, tot=0, n2=0; for(;;){ const a=performance.now(); const r=g2.next(); const d=performance.now()-a; mxs=Math.max(mxs,d); tot+=d; n2++; if(r.done) break; } out.push([n,'cuadro ms (sin dibujar) junto',R[0],'suelto',R[1],'revisar',+tick.toFixed(4),'huesos',+hu.toFixed(4),'armar total',+tot.toFixed(1),'peor paso',+mxs.toFixed(1),n2].join(' ')); } return out.join('\n'); })()""")); await b.close()
asyncio.run(m())
