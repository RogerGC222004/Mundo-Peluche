# v292: «¿El doble?» dentro del aviso de monedas (30 s, se cierra con su ✕, no con un toque), en las ventanas de resultados
# (feria, minijuegos grandes, béisbol y la ventana nueva del fútbol), tablas y motos con anuncios, estrellas fugaces
# (máximo 15 al día y estrellas-juguete en la isla) y el texto de privacidad con «Máximo 30 al día».
import asyncio, os, json
from playwright.async_api import async_playwright
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fuentes import fuentes
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheMonedas','5000'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if await fuentes(r): return
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__adOk=true; ADS.show=async()=>window.__adOk;
      window.__clr=()=>{ TOAST_AD.slice().forEach(adToastDrop); ui('toast').hidden=true; TOAST_OLD.slice().forEach(toastDropOld); }; return 1; })()""")
    # 1. el mensaje del premio va dentro del aviso con el botón (salga antes o después del adOffer)
    r=json.loads(await ev("""(()=>{ __clr(); addCoins(100); adOffer(100); flashNote('¡100 monedas en el cofre de la pirámide! Vuelve mañana por más');
      const a=document.querySelectorAll('.toast-ad'), o={n1:a.length, t1:a[0]&&a[0].querySelector('.ta-t').textContent, toast1:ui('toast').hidden, x:!!(a[0]&&a[0].querySelector('.ta-x')), btn:a[0]&&a[0].querySelector('.ta-ad').textContent};
      __clr(); flashNote('⚓ El cofre del barco hundido: 20 monedas.'); adOffer(20); const c=document.querySelectorAll('.toast-ad'); o.n2=c.length; o.t2=c[0]&&c[0].querySelector('.ta-t').textContent; o.toast2=ui('toast').hidden;
      __clr(); adOffer(30,'🌌 ¡Qué bonita aurora! +30 monedas'); o.t3=document.querySelector('.toast-ad .ta-t').textContent; o.tm=!!TOAST_AD[0].tm; return JSON.stringify(o); })()"""))
    ok(r['n1']==1 and r['t1'].startswith('¡100 monedas en el cofre') and r['toast1'] and r['x'] and 'doble' in r['btn'] and r['n2']==1 and r['t2'].startswith('⚓') and r['toast2'] and r['t3'].startswith('🌌') and r['tm'],
       '🪙 el aviso del premio trae dentro «¿El doble?» y la ✕ (con el mensaje del premio, salga antes o después)', r)
    # 2. un toque no lo cierra; la ✕ sí; el anuncio da las monedas otra vez y cierra el aviso; los avisos normales siguen igual
    r=json.loads(await ev("""(()=>{ __clr(); const o={}; let A=adOffer(50,'🗝 ¡Cofre abierto! +50 monedas'); A.el.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})); A.el.querySelector('.ta-t').click(); o.sigue=A.el.isConnected;
      A.el.querySelector('.ta-x').click(); o.cierraX=!A.el.isConnected; flashNote('Hola'); o.normal=!ui('toast').hidden && TOAST_MS===10000; return JSON.stringify(o); })()"""))
    r2=json.loads(await ev("""(async()=>{ __clr(); const c0=coins; const A=adOffer(40,'🎯 ¡Misión cumplida! +40 monedas'); A.el.querySelector('.ta-ad').click(); await new Promise(r=>setTimeout(r,60));
      return JSON.stringify({mas:coins-c0, fuera:!A.el.isConnected, msg:ui('toast').textContent}); })()"""))
    ok(r['sigue'] and r['cierraX'] and r['normal'] and r2['mas']==40 and r2['fuera'] and r2['msg'].startswith('¡Premio doble! +40'), '✕ lo cierra (un toque no); con el anuncio te dan otra vez el premio; los avisos normales no cambian', [r,r2])
    # 3. sin anuncios (apagados por un adulto) el aviso sale normal, sin botón
    r=json.loads(await ev("""(()=>{ __clr(); const o=PAR.ads; PAR.ads=false; addCoins(10); flashNote('🍾 La botella traía 20 monedas'); const x=adOffer(20); const res={x:x===null, ad:document.querySelectorAll('.toast-ad').length, toast:!ui('toast').hidden}; PAR.ads=o; return JSON.stringify(res); })()"""))
    ok(r['x'] and r['ad']==0 and r['toast'], '🚫 sin anuncios, el aviso sale normal y sin botón', r)
    # 4. lugares nuevos: misión, cofre de cueva (solo monedas), conchas, barco hundido, botella
    r=json.loads(await ev("""(()=>{ __clr(); const o={}; const Q=qList(); LG.dd.k[Q[0].k]=999; LG.dd.cl[0]=0; qClaim(0); const qb=document.querySelector('#onlineOv .q-row .ad-dbl'); o.mision=!!qb && !qb.hidden && /doble/.test(qb.textContent); onlineClose(); qOpen(); o.sigue=!!document.querySelector('#onlineOv .q-row .ad-dbl'); onlineClose();
      __clr(); WRK.chk=0; try{ localStorage.removeItem(WRK.key); }catch(e){} wrkOpen(); const w=document.querySelector('.toast-ad'); o.barco=w && w.querySelector('.ta-t').textContent; return JSON.stringify(o); })()"""))
    ok(r['mision'] and r['sigue'] and r['barco'] and r['barco'].startswith('⚓'), '🎯 misiones del día (en su renglón, hasta que lo uses) y ⚓ barco hundido también traen «¿El doble?»', r)
    # 5. ventanas de resultados: feria (✕ = Salir, botón en la ventana), y el botón dice «✓ Doblado» al usarlo
    r=json.loads(await ev("""(async()=>{ __clr(); const o={}; let M=null;
      try{ startMini(MINIS[0]); M=player.mg; }catch(e){ o.err=String(e); } if(M){ endMini(M,{title:'¡Bien!',lines:['x'],coins:12}); const B=ui('mgResAd').querySelector('.ad-dbl'); o.btn=!!B && !B.hidden; o.x=!!ui('mgResX');
        const c0=coins; B.click(); await new Promise(r=>setTimeout(r,60)); o.mas=coins-c0; o.hecho=B.disabled && /Doblado/.test(B.textContent); ui('mgResX').click(); o.sale=!player.mg; }
      return JSON.stringify(o); })()"""))
    ok(r.get('btn') and r.get('x') and r.get('mas')==12 and r.get('hecho') and r.get('sale'), '🎪 feria: la ventana trae ✕ y «¿El doble?»; al usarlo dice «✓ Doblado»', r)
    # 6. minijuegos grandes: la ventana ya no se cierra sola ni con un toque; solo con la ✕
    r=json.loads(await ev("""(()=>{ const R=ui('arRes'); R.hidden=false; ui('arResAd').replaceChildren(); adDoubleIn(ui('arResAd'),20); R.dispatchEvent(new MouseEvent('click',{bubbles:true}));
      const o={sigue:!R.hidden, btn:!!ui('arResAd').querySelector('.ad-dbl')}; ui('arResX').click(); o.cierra=R.hidden; return JSON.stringify(o); })()"""))
    ok(r['sigue'] and r['btn'] and r['cierra'], '🏆 minijuegos grandes: la ventana se queda hasta la ✕ y trae «¿El doble?»', r)
    # 7. fútbol: ventana nueva con marcador, monedas, ✕ y «¿El doble?»
    r=json.loads(await ev("""(()=>{ fbResOpen(1,[3,1],80); const ov=document.getElementById('onlineOv'), c=ov.querySelector('.card'); const o={vis:!ov.hidden, t:c.querySelector('h2').textContent, sc:c.querySelector('.fb-res-sc').textContent, btn:!!c.querySelector('.res-ad .ad-dbl')};
      c.querySelector('.fb-res-x').click(); o.cierra=ov.hidden; return JSON.stringify(o); })()"""))
    ok(r['vis'] and 'Ganaste' in r['t'] and '3 – 1' in r['sc'] and r['btn'] and r['cierra'], '⚽ fútbol: ventana de resultados con marcador, ✕ y «¿El doble?»', r)
    # 8. tablas de surf y motos con anuncios (1 por cada 100 monedas, hasta 4); los picos no
    r=json.loads(await ev("""(async()=>{ const o={}; const B=TBL_BOARDS[0]; TBL.own.delete(B.id); o.need=ADS.need(B.p); for(let i=0;i<o.need;i++){ const btn=shopAdMini('t:'+B.id,B.p,()=>{ TBL.own.add(B.id); tblSave(); },()=>{}); btn.click(); await new Promise(r=>setTimeout(r,40)); }
      o.tabla=TBL.own.has(B.id); const D=JSK_D[3]; JSK.own.delete(D.id); o.needM=ADS.need(D.p); o.pico=/ADS|anuncio/.test(String(mineBuyPick)); return JSON.stringify(o); })()"""))
    ok(r['need']==2 and r['tabla'] and r['needM']==4 and not r['pico'], '🏄 tablas (2 a 4 anuncios) y 🚤 motos (4) se consiguen con anuncios; los picos no', r)
    # 9. estrellas fugaces: 15 al día con contador; al llegar a 15 ya no pasan en el espacio
    r=json.loads(await ev("""(()=>{ const o={}; SHW.day={d:evDay(),n:13}; o.m14=shCaughtMsg(shDayAdd()); o.m15=shCaughtMsg(shDayAdd()); o.full=shDayFull(); o.catch=shCatch(); SHW.day.d=evDay()-1; o.nuevoDia=shDayN()===0; SHW.day={d:evDay(),n:15}; return JSON.stringify(o); })()"""))
    ok(r['m14']=='⭐ ¡Atrapaste una estrella fugaz! (14/15 hoy)' and 'vuelve mañana' in r['m15'] and r['full'] and r['catch']==False and r['nuevoDia'], '⭐ estrellas: máximo 15 al día con contador (y se reinicia al día siguiente)', r)
    # 10. estrella-juguete: con tus 15 de hoy, la de la isla se agarra (manos arriba), se lanza y se desvanece al acabar la lluvia
    r=json.loads(await ev("""(()=>{ const o={}; SHW.day={d:evDay(),n:15}; const t=shNow()/1000, idx=Math.floor(t/SH_P); SHW.off+=((idx+1)*SH_P+SH_ISL[0]+SH_FALL+2-t)*1000; try{ localStorage.removeItem('mundoPelucheEstrellas'); }catch(e){} SHW.got=null;
      __run(.3); const Q=SHW.isl[0]; o.toy=!!(Q && Q.toy); if(!o.toy) return JSON.stringify(o); o.beam=Q.beam.visible;
      player.pos.set(Q.tp.x,Q.tp.y-.4,Q.tp.z+.6); player.vel.set(0,0,0); __run(.2); const g=shToyGrabActions(); o.lab=g&&g[0].label; g[0].run(); o.held=SHT.held===Q; __run(.3);
      o.alto=Q.tp.y>player.pos.y+1.2; const ta=toolActions(); o.acts=ta&&ta.map(a=>a&&a.label); const p0=Q.tp.clone(); shToyThrow(.8); __run(1.5); o.lejos=Math.hypot(Q.tp.x-p0.x,Q.tp.z-p0.z); o.suelta=!SHT.held;
      const t2=shNow()/1000, s2=t2-Math.floor(t2/SH_P)*SH_P; SHW.off+=(SH_D-s2+1)*1000; __run(.2); o.gone=!!Q.gone && !Q.G.visible; return JSON.stringify(o); })()"""))
    ok(r.get('toy') and not r.get('beam') and r.get('lab')=='⭐ Agarrar la estrella' and r.get('held') and r.get('alto') and r.get('acts') and r['acts'][0]=='🎯 Lanzar la estrella' and r.get('lejos',0)>3 and r.get('suelta') and r.get('gone'),
       '🌟 estrella-juguete: se agarra con las manos arriba, se lanza lejos y se desvanece cuando termina la lluvia', r)
    # 11. privacidad: «Máximo 30 al día», y en inglés abre la política en inglés
    r=json.loads(await ev("""(()=>{ privacyOpen(); const t=document.querySelector('#onlineOv .card').textContent; onlineClose(); return JSON.stringify({t30:t.includes('Máximo 30 al día'), t10:t.includes('Máximo 10')}); })()"""))
    ok(r['t30'] and not r['t10'], '🔒 privacidad: dice «Máximo 30 al día»', r)
    # 12. en inglés
    r=json.loads(await ev("""(async()=>{ __clr(); I18N.set('en'); adOffer(30,'🌌 ¡Qué bonita aurora! +30 monedas'); await new Promise(r=>setTimeout(r,80)); const a=document.querySelector('.toast-ad'); const o={t:a.querySelector('.ta-t').textContent, b:a.querySelector('.ta-ad').textContent, s:txl(shCaughtMsg(4))};
      window.__fbNoNav=1; privacyOpen(); document.querySelector('#onlineOv .pv-go').click(); o.url=window.__pvLast; I18N.set('es'); __clr(); return JSON.stringify(o); })()"""))
    ok(r['t']=='🌌 What a pretty aurora! +30 coins' and 'Double it?' in r['b'] and r['s']=='⭐ You caught a shooting star! (4/15 today)' and r['url'].endswith('privacidad.html?lang=en'), '🇬🇧 en inglés: avisos, botón y la política en inglés', r)
    ok(not errs, 'sin errores', errs[:3])
    await b.close()
  print('RESUMEN', sum(RES), 'de', len(RES)); sys.exit(0 if all(RES) else 1)
asyncio.run(m())
