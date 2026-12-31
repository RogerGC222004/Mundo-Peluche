# v289 (ronda 2): el traje de astronauta (Personalizar → Astronauta, con monedas) en los 4 avatares, encima de la ropa;
# los trajes de colores (15 estrellas) y los cohetes de colores (20 estrellas) con Cometín; los amigos los ven.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    warns=[]; pg.on("console", lambda m: warns.append(m.text[:200]) if m.type in ('warning','error') and any(k in m.text for k in ('traje','ropa','avatar','jetpack','especiales')) and 'shopOpen' not in m.text else None)
    await pg.add_init_script("if(!sessionStorage.getItem('keep')) localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.EH=id=>{ if(!id){ holding=false; applyHeld(); renderHotbar(); return; } if(!wardrobe.own.includes('es_'+id)) wardrobe.own.push('es_'+id); const k=espKey(id); let i=INV.findIndex(S=>S&&S.k===k); if(i<0){ INV[0]={k,n:1}; i=0; } else if(i>=INV_BAR){ const t=INV[0]; INV[0]=INV[i]; INV[i]=t; i=0; } invChanged(); selectedSlot=i; holding=true; applyHeld(); renderHotbar(); };
      window.__run=(sec)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); update(.05,t); } };
      window.FIRST=cat=>{ const it=SHOP.find(i=>i.cat===cat && !i.hide); return it?it.id:null; };
      window.TAGS=o=>[...new Set((o.userData.cloth||[]).map(m=>(m.userData&&m.userData.stG||'').split('|')[0]).filter(Boolean))].sort();
      window.PIECES=o=>{ let n=0; o.traverse(m=>{ if(m.isMesh && m.visible){ let v=true; for(let q=m;q;q=q.parent) if(!q.visible){ v=false; break; } if(v) n++; } }); return n; };
      return 1; })()""")
    # 1. Personalizar → Astronauta
    a=json.loads(await ev("""(()=>{ const c=SHOP_CATS.find(c=>c.id==='astronauta'), L=SHOP.filter(it=>it.cat==='astronauta'); return JSON.stringify({c:!!c && !!c.all, ids:L.map(i=>i.id), p:L.map(i=>i.price), st:L.map(i=>i.star), slot:[...new Set(L.map(i=>i.slot))], th:L.every(i=>/^data:image\\/svg/.test(astroSvgUrl(i.astro))), out:OUT_SLOTS.includes('astro'), rk:SHOP.filter(i=>i.rk).map(i=>[i.id,i.hide,i.star])}); })()"""))
    ok(a['c'] and a['ids']==['as_traje','as_clasico','as_galaxia','as_lunar','as_solar'] and a['p']==[200,0,0,0,0] and a['st']==[0,15,15,15,15] and a['slot']==['astro'] and a['th'] and a['out'],
       'Personalizar tiene «Astronauta» (para los 4 avatares): el traje por 200 monedas y 4 de colores por 15 estrellas (con Cometín), con su dibujito', a)
    ok(a['rk']==[['rk_caramelo',1,20],['rk_cometa',1,20],['rk_peluche',1,20],['rk_dorado',1,20]], 'los 4 cohetes de colores (20 estrellas) no salen en Personalizar', a['rk'])
    th=await pg.evaluate("""async()=>{ const out=[]; for(const k of ['traje','clasico','galaxia','lunar','solar']){ const im=new Image(); im.src=__T.ev("astroSvgUrl('"+k+"')"); try{ await im.decode(); out.push(im.width>0); }catch(e){ out.push(false); } } return out; }""")
    ok(all(th), 'los dibujitos de los 5 trajes se ven', th)
    s=json.loads(await ev("""(()=>{ const o={}; coins=1000; openShop(); shopCat='astronauta'; renderShop(); o.cards=[...ui('shopGrid').querySelectorAll('.shop-item .st')].map(e=>e.textContent.trim());
      shopPick(SHOP_BY.as_galaxia); o.star=[ui('shopBuyBtn').disabled, ui('shopBuyTxt').textContent]; ui('shopBuyBtn').onclick(); o.notBought=!wardrobe.own.includes('as_galaxia') && coins===1000;
      o.tryOn=astroOf(previewEq())===ASTRO.galaxia;
      shopPick(SHOP_BY.as_traje); ui('shopBuyBtn').onclick(); o.bought=[wardrobe.own.includes('as_traje'), wardrobe.eq.astro, coins]; closeShop(); return JSON.stringify(o); })()"""))
    ok(s['cards'][0].endswith('200') and all('15' in c and 'Michi galáctico' in c for c in s['cards'][1:]) and s['star'][0] and 'Michi galáctico' in s['star'][1] and s['notBought'] and s['tryOn'],
       'los de colores dicen «⭐ 15 · Cometín»: te los puedes probar pero no se compran con monedas', s)
    ok(s['bought']==[True,'as_traje',800], 'el traje normal se compra con 200 monedas y te lo pones', s['bought'])
    # 2. los 4 avatares, encima de la ropa
    av=json.loads(await ev("""(()=>{ const SET={f:{top:FIRST('sudaderas'), shoes:FIRST('zapatos'), hat:FIRST('gorras'), gloves:FIRST('guantes'), glasses:FIRST('gafas')},
        c:{body:'av_chibi', ctop:FIRST('carriba'), cbot:FIRST('cabajo'), cshoe:FIRST('czapatos'), chat:FIRST('cgorros'), chair:'hp_largo', ceyes:'co_cafe'},
        a:{body:'av_amigu', atop:FIRST('aarriba'), abot:FIRST('aabajo'), ashoe:FIRST('azapatos'), ahat:FIRST('agorros'), aeyes:'ae_negro'},
        k:{body:'av_cubo', ktop:FIRST('karriba'), kbot:FIRST('kabajo'), kshoe:FIRST('kzapatos'), khat:FIRST('kgorros')}};
      const out={}; for(const k in SET){ const eq=SET[k]; for(const q in eq) if(eq[q]==null) delete eq[q]; const o=makePlush(1); scene.add(o);
        applyOutfit(o,eq); const before={tags:TAGS(o), n:PIECES(o), hair:o.userData.ch?!!o.userData.ch.hair:null};
        applyOutfit(o,{...eq, astro:'as_traje'}); const u=o.userData, mid={tags:TAGS(o), n:PIECES(o), hat:(u.hatParts||[]).length, pack:!!(u.astroPack&&u.astroPack.length&&u.astroPack.every(m=>m.visible)), hair:u.ch?!!u.ch.hair:null, look:u.av==='k'?[cbLook({...eq,astro:'as_traje'}).top.tk, cbLook({...eq,astro:'as_traje'}).hat.hk]:null, glass:0};
        o.traverse(m=>{ if(m.isMesh && m.material && m.material.transparent && m.material.isMeshBasicMaterial) mid.glass++; });
        applyOutfit(o,eq); const after={tags:TAGS(o), hair:u.ch?!!u.ch.hair:null, pack:u.astroPack};
        out[k]={before, mid, after}; scene.remove(o); }
      return JSON.stringify(out); })()"""))
    f=av['f']; c=av['c']; a2=av['a']; k=av['k']
    ok('top' in f['before']['tags'] and f['mid']['tags']==['astro','glasses'] and f['mid']['hat']>0 and f['mid']['pack'] and f['mid']['glass']>=1 and f['after']['tags']==f['before']['tags'],
       'Frijolito: con el traje no se arma la sudadera, gorro, guantes ni zapatos (las gafas sí); casco de burbuja con vidrio y mochila; al quitártelo regresa todo', f)
    ok('ctop' in c['before']['tags'] and c['before']['hair'] and c['mid']['tags']==['astro'] and not c['mid']['hair'] and c['mid']['pack'] and c['mid']['glass']>=1 and c['after']['tags']==c['before']['tags'] and c['after']['hair'],
       'Chibi: con el traje se guarda su ropa y su peinado (no atraviesan el casco); al quitártelo regresan', c)
    ok('ctop' in a2['before']['tags'] and a2['mid']['tags']==['astro'] and a2['mid']['pack'] and a2['mid']['glass']>=1 and a2['after']['tags']==a2['before']['tags'],
       'Amigurumi: igual, con el traje tejido', a2)
    ok(k['mid']['look']==['astro','astrosuit'] and k['mid']['pack'] and k['mid']['glass']>=1 and k['mid']['n']<=k['before']['n']+4,
       'Cubito: traje, casco con ventana, guantes y botas de cubitos (casi no agrega piezas)', k)
    ok(all(v['mid']['n']<=v['before']['n']+12 for v in (f,c,a2)), 'el traje cuesta casi lo mismo que la ropa de siempre (piezas: Frijolito %d→%d, Chibi %d→%d, Amigurumi %d→%d)'%(f['before']['n'],f['mid']['n'],c['before']['n'],c['mid']['n'],a2['before']['n'],a2['mid']['n']))
    # 3. con el jetpack, la mochila del traje se quita (el jetpack va en su lugar)
    j=json.loads(await ev("""(()=>{ const o={}; for(const b of ['', 'av_chibi','av_cubo']){ if(b) wardrobe.eq.body=b; else delete wardrobe.eq.body; wardrobe.eq.astro='as_traje'; applyOutfit(plush,wardrobe.eq); EH('jetpack'); __run(.2);
        const u=plush.userData; const r=[u.astroPack.every(m=>!m.visible), (u.espParts||[]).length>0]; EH(null); __run(.2); r.push(u.astroPack.every(m=>m.visible)); o[b||'f']=r; }
      delete wardrobe.eq.body; applyOutfit(plush,wardrobe.eq); return JSON.stringify(o); })()"""))
    ok(all(v==[True,True,True] for v in j.values()), 'con el jetpack en la mano la mochila del traje se esconde y sale el jetpack; al soltarlo regresa la mochila', j)
    # 4. tus amigos lo ven
    pr=json.loads(await ev("""(()=>{ const L=outfitList(espEq()), eq=parseOutfit(['as_galaxia', 'av_chibi']), o=makePlush(0); scene.add(o); applyOutfit(o,eq); const r=[L.includes('as_traje'), eq.astro, TAGS(o), (o.userData.astroPack||[]).length>0]; scene.remove(o); return JSON.stringify(r); })()"""))
    ok(pr[0] and pr[1]=='as_galaxia' and pr[2]==['astro'] and pr[3], 'el traje va en tu presencia y tus amigos lo ven puesto', pr)
    # 5. con Cometín: trajes y cohetes de colores
    st=json.loads(await ev("""(()=>{ const o={}; stnGo(); invAdd('estrella',60); openFishOv('stn'); const rows=()=>[...ui('fishBody').querySelectorAll('.fish-row')].map(r=>[r.querySelector('b').textContent, r.querySelector('.sbtn').textContent]);
      o.chips=[...ui('fishBody').querySelectorAll('.fish-chips .chip')].map(b=>b.textContent); o.cosas=rows().length;
      stnTab='trajes'; renderStnOv(); o.trajes=rows(); o.tip=ui('fishBody').querySelector('.stn-tip').textContent; [...ui('fishBody').querySelectorAll('.sbtn')][2].click(); o.lunar=[wardrobe.own.includes('as_lunar'), wardrobe.eq.astro, invCount('estrella'), rows()[2]];
      stnTab='cohetes'; renderStnOv(); o.cohetes=rows(); [...ui('fishBody').querySelectorAll('.sbtn')][4].click(); o.dorado=[wardrobe.rk, islandRocket.sk, myRocket.sk, islandRocket.roles.white[0].material===rkSkinMats('dorado').white, spacePresence().rs, invCount('estrella'), rows()[4][1], rows()[0][1]];
      [...ui('fishBody').querySelectorAll('.sbtn')][0].click(); o.normal=[wardrobe.rk, islandRocket.sk, islandRocket.roles.white[0].material===rkMats.white, spacePresence().rs]; [...ui('fishBody').querySelectorAll('.sbtn')][4].click();
      closeFishOv(); return JSON.stringify(o); })()"""))
    ok(st['chips']==['Mascotas','Cosas','Trajes','Cohetes','Naves','Vender'] and st['cosas']==2 and [r[0] for r in st['trajes']]==['Traje clásico','Traje galaxia','Traje lunar','Traje solar'] and all(r[1]=='Canjear · 15 ⭐' for r in st['trajes']) and 'Personalizar' in st['tip'],
       'Cometín tiene pestañas: Cosas (Estrellita y jetpack), Trajes (4 de colores, 15 estrellas) y Cohetes', st)
    ok(st['lunar']==[True,'as_lunar',45,['Traje lunar','Quitártelo']], 'canjear un traje te lo pone al instante (y cuesta 15 estrellas)', st['lunar'])
    ok([r[0] for r in st['cohetes']]==['Cohete normal','Cohete caramelo','Cohete cometa','Cohete de peluche','Cohete dorado'] and st['dorado'][:6]==['dorado','dorado','dorado',True,'dorado',25] and st['dorado'][6]=='Usando ✓' and st['dorado'][7]=='Usar',
       'canjear un cohete (20 estrellas) lo usa: el de la isla y el del espacio cambian y va en tu presencia', st['dorado'])
    ok(st['normal']==['','',True,None], 'puedes volver al cohete normal (y luego al tuyo) cuando quieras', st['normal'])
    # 6. el cohete de un amigo se ve de su color   (v323: el color va en la figura del acolchado, ya no en telas sueltas)
    rr=json.loads(await ev("""(()=>{ const r={}; parseSpace(r,{rs:'cometa'}); const R=remoteRocketFor(r,true); const a=[r.rs, R.sk, R.m.cuerpo.geometry===rkzGeo('cometa',R.nv).cuerpo]; parseSpace(r,{rs:'nada'}); const R2=remoteRocketFor(r,true); a.push(R2.sk); R2.g.parent&&R2.g.parent.remove(R2.g); remoteRockets.delete(r); return JSON.stringify(a); })()"""))
    ok(rr==['cometa','cometa',True,''], 'el cohete de tus amigos se ve del color que escogieron (y uno que no existe, normal)', rr)
    # 7. se guarda (al volver a abrir el juego)
    await ev("saveWardrobe(); sessionStorage.setItem('keep','1'); 1")
    await pg.reload(); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    sv=json.loads(await ev("JSON.stringify([wardrobe.rk, wardrobe.eq.astro, wardrobe.own.filter(i=>/^(as|rk)_/.test(i)).sort(), islandRocket.sk, myRocket.sk])"))
    ok(sv==['dorado','as_lunar',['as_lunar','as_traje','rk_dorado'],'dorado','dorado'], 'al volver a abrir el juego sigues con tu traje y tu cohete', sv)
    # 8. fotos 3D sin fondo de lo que faltaba (y retratos sin fondo)
    ph=json.loads(await ev("""(()=>{ const ok=u=>/^data:image\/(webp|png)/.test(u||''); const o={};
      o.cuerpo=SHOP.filter(i=>i.cat==='cuerpo').map(i=>ok(itemPhoto(i))); o.esp=ESP_DEF.map(e=>ok(itemPhoto(SHOP_BY['es_'+e.id]))); o.astro=Object.keys(ASTRO).map(k=>ok(itemPhoto(SHOP_BY['as_'+k])));
      o.otros=[...['','caramelo','cometa','peluche','dorado'].map(k=>ok(phRocket(k))), ...TBL_BOARDS.map(b=>ok(phBoard(b.id))), ...JSK_D.map(D=>ok(phJsk(D.id))), ...CROPS.map(c=>ok(phCrop(c))), ...PICKS.map((P,i)=>ok(phPick(i)))];
      const hp=SHOP.find(i=>i.cat==='cpelo'); o.retrato=/contain/.test(chSwatch(hp)||'') && ok((chSwatch(hp).match(/url\("([^"]*)"/)||[])[1]) && shopPor(hp);
      o.cls=['astronauta','especiales','cuerpo'].map(c=>{ shopCat=c; return 1; }); return JSON.stringify(o); })()"""))
    ok(all(ph['cuerpo']) and len(ph['cuerpo'])==4 and all(ph['esp']) and len(ph['esp'])==18 and all(ph['astro']) and all(ph['otros']) and len(ph['otros'])==5+20+4+8+5 and ph['retrato'],
       'fotos 3D sin fondo: 4 cuerpos, 18 objetos especiales, 5 trajes, 5 cohetes, 20 tablas, 4 motos, 8 semillas y 5 picos; los peinados sin fondo', ph)
    rw=json.loads(await ev("""(()=>{ const o={}; coins=5000; openShop(); for(const c of ['astronauta','especiales','cuerpo','cpelo']){ if(c==='cpelo'){ wardrobe.eq.body='av_chibi'; } shopCat=c; renderShop(); o[c]=[...ui('shopGrid').querySelectorAll('.sw')].every(e=>e.classList.contains('ph')); } delete wardrobe.eq.body; closeShop();
      openFishOv('stn'); stnTab='cohetes'; renderStnOv(); o.stn=ui('fishBody').querySelectorAll('.farm-ic').length; closeFishOv(); return JSON.stringify(o); })()"""))
    await pg.wait_for_timeout(300)
    rw2=json.loads(await ev("(()=>{ openFishOv('stn'); stnTab='cohetes'; renderStnOv(); const n=ui('fishBody').querySelectorAll('.farm-ic img.ph-ic').length; closeFishOv(); return JSON.stringify(n); })()"))
    ok(rw['astronauta'] and rw['especiales'] and rw['cuerpo'] and rw['cpelo'] and rw['stn']==5 and rw2==5, 'en las tiendas salen como la ropa (sin el circulito) y en Cometín los cohetes con su foto', [rw,rw2])
    await ev("I18N.set('en'); 1")
    en=json.loads(await ev("JSON.stringify(['Astronauta','Traje galaxia','Cohete dorado','Canjéalo con el Michi galáctico en la estación espacial','Trajes','Cohetes'].map(t=>I18N.t(t)))"))
    await ev("I18N.set('es'); 1")
    ok(en==['Astronaut','Galaxy suit','Golden rocket','Trade for it with Space Kitty at the space station','Suits','Rockets'], 'en inglés', en)
    ok(not errs and not warns, 'sin errores', (errs[:3], warns[:3]))
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
