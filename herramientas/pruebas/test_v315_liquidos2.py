# v315 (ronda 3): leche, espeso, slime, lava y mercurio en los lagos de los planetas. Los 28 biomas llevan la simulación; en la leche se nada (y se ve cerquita), en lo espeso
# te hundes y se estiran hilitos, en el slime rebotas, la lava se enciende donde pisas y se enfría, y en el mercurio casi caminas encima y te patinas.
import os
_d=os.path.dirname(os.path.abspath(__file__)); _s=open(os.path.join(_d,'test_v315_liquidos.py')).read(); exec(_s[:_s.index('async def m():')])
LLEGA=r"""(()=>{ window.__llega=(ty,sm,min,f)=>{ for(let k=0;k<6;k++){ const P=__tipo(ty,f); const o=__orilla(P,sm+k,Math.min(4,min*1.4)); if(!o) continue; const S=__en(P,o.d); __pon(S,o.d,o.hondo); for(let i=0;i<4;i++){ qtSync(camera.position,9000); __run(.3); } const h=__hondo(S,o,min); if(!h) continue; __pon(S,h,o.hondo); __run(.6); window.__o=o; window.__h=h; return S; } return null; };
 window.__limpio=()=>{ const s=myStn; for(let p=0;p<s.A.length;p++) s.A[p]=0; s.sp.length=0; }; return 1; })()"""
async def m():
  async with async_playwright() as p:
    b,ev,errs=await abre(p,'low'); await ev(LLEGA)
    r=json.loads(await ev(r"""(()=>{ const t=Object.keys(STY).filter(k=>k!=='neon' && !k.startsWith('d_')), sin=t.filter(k=>{ const S={sty:STY[k]}; return !lvKind(S) || !STY[k].sh || !STY[k].dp; }), n={}; for(const k of t) n[STY[k].lq]=(n[STY[k].lq]||0)+1; return JSON.stringify({t:t.length,sin,n,viejo:typeof liquidMat}); })()"""))
    ok(r['t']==28 and not r['sin'] and len(r['n'])==7 and r['viejo']=='undefined','los 28 biomas llevan su líquido de verdad (7 líquidos) y ya no queda el plano viejo',r)
    # ---- leche ----
    r=json.loads(await ev(r"""(()=>{ const out={}, S=__llega('galleta',1,3.2); __limpio(); __run(3); out.sup=__m(); __anda(1.2,1); out.nada=__m(); pitch=.05; touchHold.down=true; __run(1.6); out.hondo=__m(); out.ve=spaceScene.fog.far; out.bajo=LV.bajo; touchHold.down=false; out.man=[+myStn.A[5].toFixed(2),+myStn.A[1].toFixed(2)]; touchHold.up=true; __run(1); touchHold.up=false; __run(4); out.fin=__m(); return JSON.stringify(out); })()"""))
    ok(r['sup']['sw'] and r['nada']['v']>2 and r['hondo']['y']<r['sup']['y']-.8 and abs(r['fin']['y']-r['sup']['y'])<.25,'en la leche se nada, se bucea y se vuelve a subir',[round(r[k]['y'],2) for k in('sup','hondo','fin')])
    ok(r['bajo'] and r['ve']<14 and .1<r['man'][0]<=.41,'buceando en la leche se ve solo de cerca, y sales blanquito',[r['ve'],r['man']])
    # ---- espeso ----
    r=json.loads(await ev(r"""(()=>{ const out={}, S=__llega('chocolate',1,1.8); __limpio(); __anda(2,1); out.anda=__m(); const p=lvXZ(SP.pos.clone().sub(SURF.S.c).normalize()).slice(); let hoyo=0; for(let i=-6;i<=6;i++) for(let j=-6;j<=6;j++) hoyo=Math.min(hoyo,lvSimAlto(p[0]+i*.2,p[1]+j*.2)); out.hoyo=hoyo; out.man=[myStn.A[5],myStn.col.toString(16)]; __run(5); out.quieto=__m(); const cam=camera.position.clone().sub(S.c), cr=cam.length(); out.cam=cr-nivelR(S,cam.normalize()); pitch=.6; __run(.5); const c2=camera.position.clone().sub(S.c), r2=c2.length(); out.cam=Math.min(out.cam,r2-nivelR(S,c2.normalize())); pitch=-.2;
      touchHold.up=true; __run(.1); touchHold.up=false; let hi=0, alto=0; for(let k=0;k<14;k++){ __run(.05); hi=Math.max(hi,LV.him?LV.him.count:0); alto=Math.max(alto,SP.hv); } out.hilos=hi; out.alto=alto; __run(3); out.queda=LV.hi.length; touchHold.down=true; __run(1); touchHold.down=false; out.sw=!!SP.sw; let r1=0; for(let i=-6;i<=6;i++) for(let j=-6;j<=6;j++) r1=Math.min(r1,lvSimAlto(p[0]+i*.2,p[1]+j*.2)); out.luego=r1; return JSON.stringify(out); })()"""))
    ok(.5<r['anda']['wd']<.75 and r['quieto']['wd']>.85 and r['anda']['v']<3.2 and r['sw'],'en lo espeso te hundes, quieto un poco más, vas lento y (desde la v316) con «Tirarse» se bucea',[round(r['anda']['wd'],2),round(r['quieto']['wd'],2),round(r['anda']['v'],2)])
    ok(r['cam']>.2,'la cámara nunca se mete al chocolate',round(r['cam'],2))
    ok(r['hoyo']<-.08 and r['luego']>r['hoyo']*.5,'tu camino se marca en el chocolate y se cierra despacio',[round(r['hoyo'],2),round(r['luego'],2)])
    ok(r['hilos']>=3 and r['queda']==0 and r['alto']<1.4,'al brincar se estiran hilitos y luego se cortan',[r['hilos'],round(r['alto'],2)])
    ok(r['man'][0]>.8 and r['man'][1][-6:]=='5a2e16','te embarra de su color',r['man'])
    # ---- slime ----
    r=json.loads(await ev(r"""(()=>{ const out={}, S=__llega('juguetes',1,1.2); __limpio(); __run(1); out.quieto=__m(); __pon(S,__h,__o.hondo,4); const V=[]; let a=0; for(let k=0;k<120;k++){ __run(.05); if(SP.vy>a+2 && SP.vy>1) V.push(+SP.vy.toFixed(1)); a=SP.vy; } out.reb=V; out.fin=__m(); let mx=0; touchHold.up=true; for(let k=0;k<240;k++){ __run(.05); mx=Math.max(mx,SP.hv); } touchHold.up=false; out.max=mx; let ola=0; for(let i=-8;i<=8;i++) ola=Math.max(ola,Math.abs(LV.wv.act?wvAt(i):0)); function wvAt(i){ const p=lvXZ(SP.pos.clone().sub(SURF.S.c).normalize()); const W=LV.wv, x=Math.floor((p[0]+i*.2)/.2)-W.ox, z=Math.floor(p[1]/.2)-W.oz; return W.h[z*128+x]||0; } out.ola=ola; __run(8); out.calma=__m(); return JSON.stringify(out); })()"""))
    ok(len(r['reb'])>=2 and r['reb'][0]>r['reb'][1] and r['fin']['hv']==0,'al caer en el slime rebotas cada vez menos hasta quedarte quieto',r['reb'])
    ok(3<r['max']<5.6 and r['calma']['hv']==0,'con «Saltar» apretado rebotas más alto, con tope',round(r['max'],2)); ok(r['ola']>.002,'el slime tiembla',round(r['ola'],4))
    # ---- lava ----
    r=json.loads(await ev(r"""(()=>{ const out={}, S=__llega('lava',1,1.2); __limpio(); LV.K.bu=0; /* (sin burbujas: si una truena justo ahí, lo vuelve a calentar) */ const cal=p=>{ let m=0; for(let j=-2;j<=2;j++) for(let i=-2;i<=2;i++) m=Math.max(m,LV.esp[((Math.floor(p[1]/.2)+j)&127)*128+((Math.floor(p[0]/.2)+i)&127)]); return m; }; const p0=lvXZ(SP.pos.clone().sub(SURF.S.c).normalize()).slice(); let br=0, a=0; for(let k=0;k<50;k++){ stick.y=-.8; __run(.05); if(SP.vy>a+2) br++; a=SP.vy; } stick.y=0; const p1=lvXZ(SP.pos.clone().sub(SURF.S.c).normalize()).slice(); out.lejos=Math.hypot(p1[0]-p0[0],p1[1]-p0[1]); out.cal=cal(p0); for(let k=0;k<700;k++) __run(.05); out.frio=cal(p0); for(let k=0;k<200;k++){ __run(.05); if(SP.vy>a+2) br++; a=SP.vy; } out.br=br; LV.K.bu=.8; out.man=Math.max(...myStn.A); return JSON.stringify(out); })()"""))
    ok(r['lejos']>3 and r['cal']>.4 and r['frio']<.12,'donde pisas la lava queda al rojo vivo y luego se enfría',[round(r['cal'],2),round(r['frio'],2)]); ok(r['br']>=2 and r['man']<.05,'la lava hace cosquillas (das brinquitos) y no mancha',[r['br'],r['man']])
    # ---- mercurio ----
    r=json.loads(await ev(r"""(()=>{ const out={}, S=__llega('metal',1,1.2); __limpio(); __anda(2,1); out.anda=__m(); __run(.3); out.pat=__m().v; __run(3); out.fin=__m().v; out.man=Math.max(...myStn.A); __pon(S,__h,__o.hondo,2.5); let g=0; for(let k=0;k<30;k++){ __run(.05); g=Math.max(g,LV.dm && LV.dm.visible?LV.dm.count:0); } out.gotas=g; out.metal=LV.dm?LV.dm.material.metalness:0; return JSON.stringify(out); })()"""))
    ok(r['anda']['wd']<.16 and r['anda']['v']>2.4,'en el mercurio casi caminas encima',[round(r['anda']['wd'],2),round(r['anda']['v'],2)]); ok(r['pat']>.8 and r['fin']<.1 and r['man']<.05,'te patinas tantito y no mancha',[round(r['pat'],2),r['man']]); ok(r['gotas']>4 and r['metal']>.8,'al caer saltan bolitas de metal',r['gotas'])
    # ---- hojas en el néctar, criaturas y cambio de planeta ----
    r=json.loads(await ev(r"""(()=>{ const out={}, S=__llega('flores',1,1.2); let h=0; for(const n of QT.live) if(n.m) for(const M of n.m) if(M.geometry.attributes.aHo) h++; out.hojas=h; out.cr=['pastel','queso','gomita','lava','metal','pantano','bosque'].map(k=>lvHunde({isSurf:1,sty:STY[k]})); lvHilo(); LV.bb.push({x:0,y:0,z:0,r:.1,R:.1,t:0,T:9}); exitSpace(true); __run(.2); out.fin=[LV.S,LV.hi.length,LV.bb.length,SU!==LV.su]; return JSON.stringify(out); })()"""))
    ok(r['hojas']>0,'las hojas del néctar suben y bajan con él',r['hojas']); ok(r['cr'][4]<r['cr'][2]<r['cr'][1]<=r['cr'][6],'las criaturas se meten según qué tan pesado es el líquido',r['cr']); ok(r['fin']==[None,0,0,True],'al irte no queda nada (hilitos, burbujas) y el Modo libre está intacto',r['fin'])
    ok(not errs,'sin errores (Baja)',errs[:3]); await b.close()
    # ---- Media y Mínima: todos se dibujan ----
    for q in ('mid','min'):
      b,ev,errs=await abre(p,q); await ev(LLEGA); L=[]
      for t in ('pastel','queso','gomita','lava','metal'):
        L.append(json.loads(await ev(r"""(()=>{ const S=__llega('%s',1,1.2); if(!S) return '["%s",0]'; __anda(.6,1); renderer.render(spaceScene,camera); const K=lvKind(S), pr=renderer.info.programs.filter(p=>p.cacheKey.includes('LV_K')).length, m=__m(); return JSON.stringify(['%s',pr,LV.on,+m.wd.toFixed(2),!!m.sw,renderer.getContext().getError()]); })()"""%(t,t,t))))
      ok(all(x[1]>0 and x[5]==0 and x[2]==(q=='mid') and (x[4] or x[3]>.05 or x[0]=='lava') for x in L) and not errs,'los cinco se dibujan y se sienten en calidad '+q,[L,errs[:2]]); await b.close()
  print(sum(RES),'de',len(RES),'BIEN')
asyncio.run(m())
