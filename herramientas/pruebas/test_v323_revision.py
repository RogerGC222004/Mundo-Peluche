# v323 (revisión del otro chat, 31 dic): el cohete no se parte si el piloto se va (volando con un teléfono trabado, o en pleno despegue), la radio, las luces y los asientos
# no dependen de la hora de cada teléfono, la cabina en Mínima lleva sus colores, medir los letreros no los pinta y la radio descansa en silencio.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
def parte(n,ini,fin):
  t=open(n).read(); i=t.index(ini); return t[i:t.index(fin,i)]
exec(parte('test_v323_grupo.py','H=r"""','async def m():'),globals())
COL=r"""(()=>{ cabYa(); const t=new THREE.WebGLRenderTarget(160,90), cam=new THREE.PerspectiveCamera(75,16/9,.05,50), a=new Uint8Array(160*90*4); cabLuz(0); cabScene.updateMatrixWorld(true); const R=[]; for(const y of [0,1.6,3.1,4.7]){ cam.position.set(0,1.7,0); cam.rotation.set(-.25,y,0,'YXZ'); cam.updateMatrixWorld(); renderer.setRenderTarget(t); renderer.clear(); renderer.render(cabScene,cam); renderer.readRenderTargetPixels(t,0,0,160,90,a); let q=[0,0,0,0]; for(let i=0;i<a.length;i+=4){ q[0]+=a[i]; q[1]+=a[i+1]; q[2]+=a[i+2]; q[3]+=Math.max(a[i],a[i+1],a[i+2])-Math.min(a[i],a[i+1],a[i+2]); } R.push(q.map(v=>v/(160*90))); } renderer.setRenderTarget(null); const m=[0,1,2,3].map(k=>+(R.reduce((s,q)=>s+q[k],0)/4).toFixed(1)); return JSON.stringify([m,CBN.m.cuarto.material.type]); })()"""
async def m():
  async with async_playwright() as p:
    col={}
    for q in ('min','low'):
      b,pg,ev,er=await abre(p,q); col[q]=json.loads(await ev(COL))
      if q=='low':
        r=json.loads(await ev("""(()=>{ const E=[]; for(const m of SUEL.M) if(ltrDe(m.map)) E.push(ltrDe(m.map)); let k=0; for(const m of [...SUEL.M]) k++; const L=[]; scene.traverse(o=>{ const m=o.material; if(m && !Array.isArray(m) && ltrDe(m.map)) L.push(m); }); for(const m of L) if(!SUEL.M.includes(m)){ m._ud=0; m.addEventListener('dispose',()=>{}); SUEL.M.push(m); } for(const m of L) lienzoSuelta(ltrDe(m.map)); const n0=LTR.n, mx=SUEL.max; SUEL.max=1; SUEL.now+=5; solRevisa(); SUEL.max=mx; return JSON.stringify([L.length,LTR.n-n0,LTR.act.size]); })()"""))
        ok(r[0]>10 and r[1]==0 and r[2]==0,'la limpieza mide los letreros sin volver a pintarlos',r)
        r=json.loads(await ev("""(()=>{ const S0=rdSuena, H0=BA.hora, R0=audio.raw, x=new AudioContext(), g=x.createGain(); let n=0, h=1000*180+2; audio.raw=()=>({ctx:{currentTime:0},mus:g}); rdSuena=()=>{ n++; }; BA.hora=()=>h; const X={currentTime:50}; RD.on={x:X,g:{gain:{setTargetAtTime(){}}},r:null,k:-1,a:0,i:0};
          const corre=()=>{ n=0; for(let i=0;i<180;i++){ h+=1/30; X.currentTime+=1/30; rdMusica(true); } return n; }; const o=[corre()]; for(const [k,v] of [['music',0],['master',0],['muted',true]]){ const a=settings[k]; settings[k]=v; corre(); o.push(corre()); settings[k]=a; } o.push(corre()); o.push(RD.on.k===0 && audio.bgQuiet); rdSuena=S0; BA.hora=H0; audio.raw=R0; RD.on=null; audio.bgQuiet=false; return JSON.stringify(o); })()"""))
        ok(r[0]>40 and r[1:4]==[0,0,0] and r[4]>40 and r[5],'en silencio la radio no crea sonidos, y al volver el volumen sigue',r)
      ok(not er,'sin errores en '+q,er[:3]); await b.close()
    A,C=col['min'][0],col['low'][0]; ok(col['min'][1]=='MeshLambertMaterial' and max(abs(A[k]-C[k]) for k in range(3))<22 and abs(A[3]-C[3])<14,'en Mínima la cabina lleva casi los mismos colores que en Baja',col)
    B=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); N=['Ana','Beto','Caro']; J=[]
    for n in N: J.append(await abre3(B)); await J[-1][2](H%n); print('abierto',n,flush=True)
    U=[await j[2]("myUid") for j in J]; vivo=[True]*3; ev=lambda i,x: J[i][2](x)
    async def red():
      P=[json.loads(await ev(i,"MANDA9()")) if vivo[i] else None for i in range(3)]
      for i in range(3):
        if vivo[i]: await ev(i,"OYE9(%s)"%json.dumps([{'peer':N[k],'presence':P[k]} for k in range(3) if k!=i and P[k]]))
    async def da(n,k=4,red=red):
      for _ in range(max(1,n//k)):
        for i in range(3):
          if vivo[i]: await ev(i,"paso(%d); 1"%k)
        await red()
    async def e(i): return json.loads(await ev(i,"JSON.stringify(EST9())"))
    async def T(i,t): return await ev(i,"TOCAB('%s')"%t)
    async def ve(i,k): await ev(i,"removeRemote([...mp.remotes.entries()].find(([q,r])=>r.name==='%s')[0]); 1"%N[k])
    async def suben(orden):
      for i in orden: await ev(i,"PADA9(0); paso(3); 1"); await T(i,'Subir'); await da(240)
    # Ana trae el reloj 1 minuto adelantado; Caro, 1 minuto atrasado
    await ev(0,"{ const D=Date.now; Date.now=()=>D()+60000; } 1"); await ev(2,"{ const D=Date.now; Date.now=()=>D()-60000; } 1")
    await da(8); await suben([0,2]); E=[await e(0),await e(2)]; cr=[json.loads(await ev(i,"JSON.stringify(islandCrew().map(q=>q.uid))")) for i in (0,2)]
    ok(cr==[[U[0],U[2]]]*2 and E[0]['a']==0 and E[1]['a']>0 and E[0]['mio']==1 and E[1]['mio']==0,'maneja quien subió primero, aunque los relojes no coincidan',[(x['a'],x['mio']) for x in E]+cr)
    await ev(0,"cabRadio(); cabLuz(2); TRI.luzT=triAhora(); 1"); await da(8); r0=await ev(2,"JSON.stringify([CBN.radio,CBN.luz])")
    await ev(2,"CBN.sit>=0 && cabLevanta(); CBN.p.set(-1.5,0,2.05); paso(3); window.Z9=[TOCAB('Apagar radio'),TOCAB('Luces')]; 1"); await da(16); r=[json.loads(await ev(i,"JSON.stringify([CBN.radio,CBN.luz])")) for i in (0,2)]
    ok(json.loads(r0)==[True,2] and r==[[False,3],[False,3]],'el del reloj atrasado apaga la radio y cambia la luz, y así se queda para los dos',[r0,r])
    # se van los tres volando con Caro; Caro cierra el juego y al que NO hereda se le traba el teléfono
    for i in (0,2): await ev(i,"rocketGetOff(); paso(4); 1")
    await da(24); await suben([2,0,1]); ok(await T(2,'Despegar'),'despegan con Caro'); await da(250); E=[await e(i) for i in range(3)]; ok(E[2]['mode']=='fly' and E[0]['crew']==E[1]['crew']==U[2],'van los tres en el cohete de Caro',[(x['mode'],x['crew']) for x in E])
    h=0 if U[0]<U[1] else 1; t=1-h; vivo[2]=False; Pt=json.loads(await ev(t,"MANDA9()"))
    await ve(h,2)
    for _ in range(6): await ev(h,"paso(4); OYE9(%s)"%json.dumps([{'peer':N[t],'presence':Pt}]))
    Ph=json.loads(await ev(h,"MANDA9()")); await ev(t,"OYE9(%s)"%json.dumps([{'peer':N[h],'presence':Ph}])); await ve(t,2); await ev(t,"paso(4); 1"); await da(40); E=[await e(i) for i in range(2)]
    ok(E[h]['mode']=='fly' and E[h]['a']==0 and E[t]['mode']=='ride' and E[t]['crew']==U[h] and E[t]['cab'] and E[t]['n']==E[h]['n']==1,'al destrabarse sigue con quien ya maneja: el cohete no se parte',[(x['mode'],x['a'],x['n']) for x in E])
    # otra vez los tres, y Caro cierra el juego mientras el cohete sube
    for i in range(2): await ev(i,"exitSpace(true); TRI.he=''; 1")
    await ev(2,"exitSpace(true); mp.remotes.clear(); 1"); vivo[2]=True; await da(60); await suben([2,0,1]); d=await T(2,'Despegar'); await da(80); E=[await e(i) for i in range(3)]; ok(d and [x['rk'] for x in E]==['launch']*3,'van subiendo los tres',[x['rk'] for x in E])
    vivo[2]=False; await ve(0,2); await ve(1,2); await da(200); E=[await e(i) for i in range(2)]
    ok(E[h]['mode']=='fly' and E[h]['a']==0 and E[t]['mode']=='ride' and E[t]['crew']==U[h] and E[t]['a']>0 and all(x['cab'] and x['n']==1 for x in E),'llegan juntos al espacio: uno en la palanca y el otro en el sofá',[(x['mode'],x['a'],x['n'],x['cab']) for x in E])
    d=max(abs(a-b) for a,b in zip(E[0]['pos'],E[1]['pos'])); ok(d<60,'y en el mismo lugar',d)
    er=[j[3] for j in J]; ok(not any(er),'sin errores con tres jugadores',[x[:3] for x in er]); await B.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
