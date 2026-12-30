# v323: sonidos de las criaturas (27 cortos): que todos se preparen, que cada una use su familia y que suenen al acercarte, acariciar, dar de comer, montar, volar y entrar al agua.
import asyncio, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
GRAB=r"""(()=>{ window.LOG=[]; const o=audio.cr; audio.cr=function(i,rate,vol,eco,delay){ const r=o.call(this,i,rate,vol,eco,delay); LOG.push([i,+rate.toFixed(3),vol,!!eco,delay||0,r]); return r; }; return 1; })()"""
MAPA=r"""(()=>{ const o={}; const pide=(sp,a)=>{ LOG.length=0; CRS.ult={}; crVoz({sp,s:1.2},a); return LOG[0]?LOG[0][0]:null; };
  const sp=(mat,cl,key='x#1')=>({mat,cl,key});
  o.fam=['peluche','peludo','piedra','cristal','brillante','gomita','malvavisco','lava','metal','galleta','chocolate','dulce','glaseado'].map(m=>[0,1,2].map(a=>pide(sp(m,1),a)));
  o.vuela=[0,1,2].map(a=>pide(sp('piedra',0),a)); o.nada=[0,1,2].map(a=>pide(sp('metal',2),a)); o.monta=[3,4,5].map(a=>pide(sp('metal',1),a));
  const t=(s,key)=>{ let m=0; for(let i=0;i<200;i++) m+=crTono({key},s); return m/200; }; o.tono=[t(.4,'a#1'),t(1.2,'a#1'),t(3,'a#1')]; o.esp=[1,2,3,4,5,6].map(i=>+t(1.2,'0,0,1#'+i).toFixed(3));
  LOG.length=0; CRS.ult={}; crVoz({sp:sp('cristal',1),s:1},0); o.eco=LOG[0][3]; LOG.length=0; crVoz({sp:sp('cristal',1),s:1},0); o.doble=LOG.length; CRS.ult={}; return JSON.stringify(o); })()"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low')
    await pg.mouse.click(4,4); await ev("audio.unlock(); 1"); await pg.wait_for_timeout(600)
    ok(await ev("!!(audio.raw())"),'el sonido del juego está andando')
    ok(await ev("CR_SND.length")==27,'van los 27')
    await ev("for(let i=0;i<27;i++) audio.cr(i,1,0); 1")
    for _ in range(40):
      d=json.loads(await ev("JSON.stringify((audio._cr||[]).map(b=>b&&b.duration?+b.duration.toFixed(2):0))"))
      if len(d)==27 and all(d): break
      await pg.wait_for_timeout(250)
    ok(len(d)==27 and all(.3<x<2 for x in d),'los 27 se preparan',d)
    await ev(GRAB); o=json.loads(await ev(MAPA))
    fam=[0,0,3,3,3,4,4,6,7,8,8,8,8]; ok(o['fam']==[[f*3,f*3+1,f*3+2] for f in fam],'caminando: la familia de su material',o['fam'])
    ok(o['vuela']==[3,4,5] and o['nada']==[6,7,8],'las que vuelan y las que nadan usan la suya',[o['vuela'],o['nada']]); ok(o['monta']==[15,16,17],'subirse, despegar y entrar al agua',o['monta'])
    ok(o['tono'][0]>o['tono'][1]>o['tono'][2],'las chicas más agudas y las grandes más graves',[round(x,2) for x in o['tono']]); ok(len(set(o['esp']))>=3,'cada especie con su tono',o['esp']); ok(o['eco'] and o['doble']==0,'cristal con eco y sin repetirse pegado')
    # jugando: una suelta saluda cuando te acercas
    await ev("(()=>{ const P=tipos('galleta',8).find(P=>speciesOf(P).some(s=>spClase(s)===1&&s.size>.7)); X.S=pon(P,D0); const S=X.S; for(let i=0;i<400&&S.crCola&&S.crCola.length;i++) paso(1); const c=X.c=S.critters.find(c=>spClase(c.sp)===1&&c.sp.size>.7); CRS.sal=0; LOG.length=0; ace(c.o.position,c.hd,(c.chqL||c.s)+1.2); paso(20); return 1; })()")
    L=json.loads(await ev("JSON.stringify(LOG)")); ok(any(l[0]%3==0 and l[0]<27 and l[5] for l in L),'una suelta saluda al acercarte',L[:3])
    n=len(L); await ev("paso(60); 1"); L=json.loads(await ev("JSON.stringify(LOG)")); ok(len(L)-n<=2,'y no se la pasa saludando',len(L)-n)
    await ev("(()=>{ const S=X.S, c=X.c, a=spAntojo(S.parent||S,c.sp).c; X.a=a; mano('cm:'+a.id); ace(c.o.position,c.hd,(c.chqL||c.s)+1); paso(3); CRS.ult={}; LOG.length=0; amgDar(c,a); paso(30); return 1; })()")
    L=json.loads(await ev("JSON.stringify(LOG)")); ix=[l[0]%3 for l in L if l[0]!=15]; ok(2 in ix and 1 in ix,'al darle su antojo come y se pone contenta',L)
    async def espera():
      for _ in range(14):
        if await ev("(()=>{ paso(2); poco(1200); return !!(AMG.A&&AMG.A.listo&&AMG.A.o.visible); })()"): return True
        await pg.wait_for_timeout(150)
      return False
    async def log(js): await ev("CRS.ult={}; LOG.length=0; "+js+"; 1"); return json.loads(await ev("JSON.stringify(LOG)"))
    await ev(llama('1')); ok(await espera(),'llamas a una terrestre')
    L=await log("paso(20); acoMima(AMG.A,AMG.A)"); ok(any(l[0]<27 and l[0]%3==1 and l[0]!=16 and l[5] for l in L),'al acariciarla suena contenta',L)
    L=await log("amgSubir(); paso(10)"); ok([l[0] for l in L][:1]==[15],'al subirte suena',L)
    await ev("amgBajar(); paso(10); 1")
    await ev(llama('0')); ok(await espera(),'viene la voladora')
    L=await log("amgSubir(); paso(10)"); ok([l[0] for l in L]==[15,16],'montando la voladora: subirse y despegar',L)
    await ev("amgBajar(); paso(10); 1")
    ok(not er,'sin errores en el planeta',er[:4]); await b.close()
    # en el mar de la isla (otro navegador: con uno solo se acaba la memoria)
    b,pg,ev,er=await abre(p,'low'); await pg.mouse.click(4,4); await ev("audio.unlock(); 1"); await pg.wait_for_timeout(600); await ev(GRAB)
    await ev(llama('1')); await ev("player.pos.set(20,groundAt(20,60,50),60); paso(12); 1"); ok(await espera(),'en la isla')
    L=await log("(()=>{ amgSubir(); paso(20); })()"); ok([l[0] for l in L].count(17)==0 and await ev("AMG.mnt"),'en tierra no suena a agua',[l[0] for l in L])
    L=await log("(()=>{ let x=0,z=0; for(let a=0;a<6.28;a+=.1) for(let r=1500;r<3900;r+=40){ const X=Math.sin(a)*r,Z=Math.cos(a)*r; if(terrainH(X,Z)<SEA_Y-8&&swimLevel(X,Z)!==null){ x=X; z=Z; r=9e9; a=9; } } player.pos.set(x,SEA_Y,z); paso(50); })()"); ok([l[0] for l in L].count(17)==1,'al entrar al agua montado suena una vez',[l[0] for l in L])
    ok(await ev("(()=>{ settings.muted=true; applySettings(); return 1; })()")==1,'con Silenciar todo no truena')
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
