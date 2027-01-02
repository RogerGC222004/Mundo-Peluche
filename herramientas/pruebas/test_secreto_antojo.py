# Logro secreto «El relleno del mundo»: se consigue al caer adentro, y su premio es el sombrero antojo, que cambia con lo que hay de comer en cada planeta.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")].replace("(amigas|","(relleno|amigas|"),globals())
t=open('test_secreto_sabores.py').read(); i=t.index('IN2=r"""'); exec(t[i:t.index('SAB=[',i)],globals())
PR=r"""window.viste=av=>{ if(!wardrobe.own.includes('sx_antojo')) wardrobe.own.push('sx_antojo'); wardrobe.eq=phAvEq(av); wardrobe.eq.sgor='sx_antojo'; applyOutfit(plush,wardrobe.eq); };
window.tic=(n=12)=>{ for(let i=0;i<n;i++){ sxTick(1/30); antTick(1/30); } };
// qué comida trae puesta de verdad (por sus piezas; en el Cubito, por sus cubitos)
window.trae=o=>{ const S=new Set(); o.traverse(q=>{ if(q.isMesh && q.geometry && q.geometry.userData.ant) S.add(q.geometry.userData.ant[0]); }); return [...S].join(); }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,os.environ.get('CAL','low')); con=[]; pg.on('console',lambda m: con.append(m.text[:300]) if m.type=='warning' else None); await ev(IN2); await ev(PR)
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    FILA="lgOpen(); const R=[...document.querySelectorAll('.lg-sec')].map(d=>[d.querySelector('b').textContent,d.querySelector('small').textContent,[...d.querySelectorAll('.lg-pr span')].map(s=>s.textContent).join('')]); ui('lgOv').hidden=true; return R;"
    r=await j(FILA); ok(['Logro secreto','¿De qué están rellenos los planetas?','?'] in r and not any('antojo' in x[0] or 'relleno del' in x[0] for x in r),'sale en la lista con su pista y su premio en «?»',r)
    # conseguirlo: no al escarbar, sí al caer adentro
    r=await j("const P=X.P=tipos('galleta',1,40000)[0]; pon(P,alto(P)); for(let i=0;i<4;i++) muerde(); return LG.x.relleno|0;"); await pg.wait_for_timeout(1700); ok(r==0 and (await ev("LG.x.relleno|0"))==0,'escarbar tantito no lo da',r)
    await ev("entra(X.P); 1"); await pg.wait_for_timeout(1700); r=await j("return [SURF.S.key===X.P.key+'/d',LG.x.relleno|0,lgClaimable()>0];"); ok(r==[True,1,True],'al caer adentro: ¡logro!',r)
    r=await j("lgOpen(); const c=[...document.querySelectorAll('.lg-sec')].find(d=>d.querySelector('b').textContent==='El relleno del mundo'); const q=c.querySelector('small').textContent; c.querySelector('button').click(); ui('lgOv').hidden=true; return [q,wardrobe.own.includes('sx_antojo'),wardrobe.eq.sgor,LG.x.relleno];"); ok(r==['Escarbaste hasta caer adentro de un planeta de comida',True,'sx_antojo',2],'lo reclamas y te da el sombrero antojo, ya puesto',r)
    r=await j("viste('f'); tic(); return [trae(plush),antPres()];"); ok(r[0]=='galleta','adentro de la galleta es de galleta',r)
    # en cada planeta de comida
    for k,q in (('pastel','pastel'),('sandia','sandia'),('queso','queso'),('helado','helado'),('chocolate','fresa'),('gomita','gomita'),('algodon','algodon'),('pan','pan'),('malvavisco','malvavisco'),('caramelo','caramelo'),('galleta','galleta')):
      r=await j("const P=tipos('%s',1,90000)[0]; pon(P,alto(P)); tic(); const n=ANU.filter(N=>N.t<.9&&N.m.visible).length, a=trae(plush), p=ANT_N[antPres()]; tic(40); return [a,p,n,ANU.filter(N=>N.t<.9).length,plush.userData.sx?1:0];"%k); ok(r[0]==q and r[1]==q and r[2]>=1 and r[3]==0,f'planeta de {k}: cambia solo, con su nubecita de migajas',r)
    r=await j("const o=[]; for(const k of PT_LIST.filter(k=>!PTYPES[k].ed)){ const P=tipos(k,1,1e6)[0]; if(!P) continue; pon(P,dryNear(makeSurf(P),D0)); tic(); o.push(trae(plush)); if(o.length>=4) break; } return o;"); ok(len(r)>=3 and set(r)=={'galleta'},'en los planetas que no se comen se queda el último',r)
    r=await j("exitSpace(true); paso(5); tic(); return [SP.on,trae(plush)];"); ok(r==[False,'pastelito'],'en la isla, un pastelito',r)
    # los cuatro avatares, las 12 comidas; y al quitártelo regresa tu gorro
    r=await j("""const o={}; for(const av of 'fcak'){ const L=[]; viste(av); for(const k of ANT_N){ antCambia(plush,k); if(av==='k'){ let n=0; plush.userData.cb.head.traverse(q=>{ if(q.isMesh) n+=q.geometry.attributes.position.count; }); L.push(n); } else L.push(trae(plush)); } antCambia(plush,'pastelito'); o[av]=av==='k'?new Set(L).size:L.join()===ANT_N.join(); } return o;"""); ok(r['f'] and r['c'] and r['a'] and r['k']>=11,'los cuatro avatares con sus 12 comidas',r)
    r=await j("""const o=[]; for(const [av,s] of [['f','hat'],['c','chat'],['a','ahat'],['k','khat']]){ viste(av); const it=SHOP.find(i=>i.slot===s); wardrobe.eq[s]=it.id; const a=wardrobe.eq[s]; applyOutfit(plush,wardrobe.eq); const con=av==='k'||trae(plush)==='pastelito'; delete wardrobe.eq.sgor; applyOutfit(plush,wardrobe.eq); o.push(con&&trae(plush)===''&&plush.userData.outfit[s]===a); } return o;"""); ok(all(r),'al quitártelo regresa tu gorro de siempre',r)
    # de lejos, más sencillo
    r=await j("viste('c'); const n=()=>{ let t=0; plush.traverse(q=>{ if(q.isMesh&&q.visible&&q.geometry.userData.ant||q.userData.antL) t+=q.geometry.attributes.position.count/3; }); return t; }; const S=plush.userData.sx, cu=()=>S.ant.reduce((a,[q])=>a+(q.visible?q.geometry.attributes.position.count/3:0),0); antLejos(plush,S,1); const lo=cu(); antLejos(plush,S,0); return [cu(),lo];"); ok(r[1]<r[0]*.5,'de lejos pesa menos de la mitad',r)
    r=await j("const e=SHOP_BY.sx_antojo; const u=itemPhoto(e); viste('k'); const v=itemPhoto(e); return [u.length>800,v.length>800,u!==v,I18N.t?1:0];"); ok(r[:3]==[True,True,True],'tiene su foto en Personalizar',r)
    ok(not er and not con,'sin errores',[er[:3],con[:4]]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
