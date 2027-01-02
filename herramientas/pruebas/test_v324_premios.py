# v324, monedas y premios: la campana da boletos una vez por subida, la garra entrega lo que ibas a agarrar, el estambre no avanza solo, entrar y salir de la rueda no cuenta como jugado,
# picar sin flecha corta el combo del baile, los cofres del día aguantan cambios de hora, nada queda bloqueado por una hora mala y el cofre del mapa espera al mapa en el piso.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
t=open('test_v324_menu_botones.py').read(); i=t.index('Z=r"""'); exec(t[i:t.index('async def m():',i)],globals())
H=r"""window.zHora=d=>{ const D=window.zD||(window.zD=Date), o=d*864e5; window.Date=class extends D{ constructor(...a){ if(a.length) super(...a); else super(D.now()+o); } static now(){ return D.now()+o; } }; }; 1"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'min'); await ev(Z); await ev(H)
    async def j(q):
      try: return json.loads(await ev("(async()=>{ const r=await (async()=>{"+q+"})(); return JSON.stringify(r); })()"))
      except Exception as e: return ['FALLA',str(e)[:250]]+[None]*9
    def si(f):
      try: return bool(f())
      except Exception: return False
    r=await j("""['F','E','Z','T'].forEach(i=>cdjPide(i,true)); for(let i=0;i<60;i++){ zIr(cdjX(-109.5,130),cdjZ(-109.5,130),CDJ.y+.1); await new Promise(r=>setTimeout(r,20)); } BOL.h=0; BOL.p=0; BOL.d=''; const arriba=s=>{ for(let i=0;i<30*s;i++){ player.pos.set(cdjX(-109.5,141.5),CDJ.y+14,cdjZ(-109.5,141.5)); player.vy=0; zp(1); } return BOL.h; }, abajo=()=>{ for(let i=0;i<30;i++){ player.pos.set(cdjX(-109.5,130),CDJ.y+.1,cdjZ(-109.5,130)); player.vy=0; zp(1); } }; const o=[arriba(30)]; o.push(CDJ.camT>0); abajo(); o.push(arriba(8)); abajo(); o.push(arriba(8)); return o;""")
    ok(r==[5,True,10,15],'la campana de la torre da 5 boletos por subida, no cada 4 segundos',r)
    r=await j("""cdjPide('B',true); for(let i=0;i<60&&!GAR[0].F;i++) await new Promise(r=>setTimeout(r,50)); const p=arcUV(GAR[0].F,0,2.3), o=[]; for(const [t,bien] of [[.1,1],[.5,1],[1.2,1],[2,1],[.5,0]]){ zIr(cdjX(p[0],p[1]),cdjZ(p[0],p[1]),CDJ.y); zp(3); BOL.g={}; BOL.n=100; GAR[0].vac.fill(0); garJuega(0); zp(2); const D=garD(); if(!D) return 'no'; D.G.x=bien?GAR_S[5][0]:GAR_C[0]; D.G.z=bien?GAR_S[5][1]:GAR_C[1]; GAR.def.input(player.mg,'g',true); const meta=D.G.meta; zp(Math.round(t*30)); stopMini(); zp(330); o.push([BOL.n,Object.keys(BOL.g||{}).length,meta>=0]); } return o;""")
    ok(si(lambda: all(q[0]==80 and q[1]==(1 if q[2] else 0) for q in r) and sum(q[2] for q in r)>=4),'la garra: si sales mientras baja y lo ibas a agarrar, te da el peluche',r)
    r=await j("""const J=AJ.estambre, R=(k,f)=>{ const G=J.nuevo({seed:100+k,yo:0,n:1}), i={x:0,y:0}; for(let t=0;t<90*30&&!G.fin;t++){ if(f) f(i,G,t); G.paso(1/30,i); } return J.bol(G.pts,0,1); }; const q=[],g=[]; for(let k=0;k<12;k++){ q.push(R(k)); g.push(R(k,(i,G,t)=>{ const r=G.red(); i.x=Math.cos(t*.02+k); i.y=Math.sin(t*.02+k); })); } return [Math.max(...q),q.reduce((a,b)=>a+b)/12,g.reduce((a,b)=>a+b)/12];""")
    ok(si(lambda: r[0]<=4 and r[1]<3 and r[2]>r[1]),'Estambres enredados: sin tocar la palanca casi no da boletos',r)
    r=await j("""const d=MINIS.find(q=>q.id==='rueda'), o=[LG.s.feria|0]; for(let k=0;k<5;k++){ startMini(d); zp(5); mgEl('mgExit').click(); zp(2); if(player.mg) stopMini(); } o.push(LG.s.feria|0); startMini(d); zp(30*16); if(player.mg&&!player.mg.over) mgEl('mgExit').click(); zp(2); if(player.mg) stopMini(); o.push(LG.s.feria|0); return o;""")
    ok(si(lambda: r[1]==r[0] and r[2]==r[0]+1),'subirse a la rueda y salir enseguida no cuenta; pasear un rato, sí',r)
    r=await j("""const d=MINIS.find(q=>q.id==='baile'); const F=loco=>{ startMini(d); const M=player.mg; for(let i=0;i<30*150&&!M.over;i++){ zp(1); const D=M.data; if(loco){ for(const k of [0,1,2,3]) d.input(M,k,true); } } const D=M.data, r=[M.score,D.best,D.perfect+D.good,D.notes.length]; r.push([...document.querySelectorAll('body *')].some(e=>e.children.length===0&&/Qué pasos/.test(e.textContent)&&e.offsetParent!==null)); if(player.mg) stopMini(); return r; }; return F(true);""")
    ok(si(lambda: r[1]<12 and not r[4]),'Baile: picar las cuatro flechas sin parar ya no da combo ni «¡Qué pasos!»',r)
    r=await j("""const T={isla:[chestDone,()=>localStorage.setItem(CHEST_KEY,today())],pir:[desDone,()=>localStorage.setItem(DES_KEY,today())],canon:[canyonDone,()=>localStorage.setItem(CANYON_KEY,today())],mina:[mchDone,()=>{ mine.chest=today(); saveMine(); }],cristal:[wiCrystalDone,()=>wiSaveSet('crystal',today())],templo:[jiChestDone,()=>wiSaveSet('temple',today())],gema:[jiGemDone,()=>wiSaveSet('gem',today())]}, o={}; for(const k in T){ const v=[]; for(const d of [0,1,0,1,0,2,-1]){ zHora(d); const ya=T[k][0](); v.push(ya?1:0); if(!ya) T[k][1](); } o[k]=v.join(''); } zHora(0); return o;""")
    ok(si(lambda: len(r)==7 and all(v=='0011100' for v in r.values())),'los 7 cofres del día: cambiar la hora de ida y vuelta ya no los vuelve a abrir, y un día nuevo sí',r)
    r=await j("""const o={}, A=365*864e5; localStorage.setItem(WRK.key,String(Date.now()+A)); o.barco=wrkNext()<=Date.now(); localStorage.setItem(WRK.key,String(Date.now())); o.espera=Math.round((wrkNext()-Date.now())/60000); localStorage.removeItem(WRK.key); const V={id:'zz',k:1}; let tot=0; try{ tot=veinRespawn(V.k); }catch(e){} mine.veins.zz=Date.now()+A; o.veta=veinReady(V); mine.veins.zz=Date.now()+tot*.9; o.vetaN=veinReady(V); delete mine.veins.zz; o.tot=tot; const T=TF.items[0]||JI_FRUITS[0]; if(T&&T.root){ T.until=Date.now()+A; tfTick(T,.03); o.arbol=T.until<=Date.now(); T.until=Date.now()+TF.REGEN*.9; tfTick(T,.03); o.arbolN=T.until>Date.now(); T.until=0; } return o;""")
    ok(si(lambda: r['barco'] and r['espera']==30 and r['veta'] and not r['vetaN'] and r.get('arbol',True) and r.get('arbolN',True)),'si la hora estuvo mal, el barco, las vetas y los árboles vuelven; con la hora bien esperan lo de siempre',r)
    r=await j("""zIr(20,60); for(let i=0;i<INV.length;i++) INV[i]={k:'cc:'+SHL_T[i%6][0],n:INV_MAX}; invChanged(); TQ.m=null; for(let i=0;i<20&&!TQ.m;i++) tqNew(); const id=TQ.m&&TQ.m.id, piso=DR.mine.filter(d=>d.k==='tmapa').length; zp(60); const a=TQ.m&&TQ.m.id===id; for(let i=0;i<3;i++) INV[i]=null; invChanged(); DR.mine.length=0; zp(60); const sin=!TQ.m; for(let i=0;i<INV.length;i++) INV[i]=null; invChanged(); return [!!id,piso,a,sin];""")
    ok(r==[True,1,True,True],'con el inventario lleno, el mapa del tesoro cae al piso y su cofre lo espera; si el mapa se pierde, el cofre se va',r)
    ok(not er,'sin errores',er[:3]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
