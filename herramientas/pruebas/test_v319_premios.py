# v319 (Roger, 27 dic): «¿El doble?» en Arcade, Boliche, las 10 estrellas y ventas sueltas (el del Modo fiesta se prueba en test_v307_fiesta); minerales a 2.5 veces y minijuegos grandes al doble
import os,json
AQ=os.path.dirname(os.path.abspath(__file__)); _s=open(os.path.join(AQ,'test_v318_ligero.py')).read(); _s=_s.replace("await pg.wait_for_timeout(2500)","await pg.wait_for_function('window.__LD&&__LD.done',timeout=240000); await pg.wait_for_timeout(1200)"); exec(_s[:_s.index("async def m():")])
FOTOS=os.environ.get('FOTOS')
PRE="startGame(); window.__sh=ADS.show; ADS.show=async()=>window.__si!==false; window.__sl=n=>new Promise(r=>setTimeout(r,n)); 1"
async def m():
  async with async_playwright() as p:
    b,pg,ev,errs=await abre(p,{'quality':'min'}); JA=lambda s: ev("(async()=>{ %s })()"%s)
    # 1) minerales y ventas sueltas
    r=await JA("""const S=Object.fromEntries(ORES.map(o=>[o.id,o.sell])), clr=()=>TOAST_AD.slice().forEach(adToastDrop); clr(); invAdd('mi:diamante',2); invAdd('mi:carbon',1); fishMode='mine'; mineTab='sell'; openFishOv('mine');
      const bt=t=>[...ui('fishBody').querySelectorAll('button')].filter(x=>x.textContent===t); let c=coins; bt('Vender 2')[0].click(); const g=coins-c, T=TOAST_AD.length, tx=TOAST_AD[0]&&TOAST_AD[0].el.textContent; c=coins; TOAST_AD[0].el.querySelector('.ta-ad').click(); await __sl(60); const d=coins-c; clr(); c=coins; bt('Vender 1')[0].click(); const g1=coins-c, T1=TOAST_AD.length; closeFishOv(false); return {S,g,T,tx,d,g1,T1}""")
    ok(r['S']=={'carbon':3,'cobre':5,'hierro':8,'plata':13,'oro':20,'amatista':25,'esmeralda':25,'rubi':30,'diamante':45,'arcoiris':110},'minerales a 2.5 veces',r['S'])
    ok(r['g']==90 and r['T']==1 and '90' in r['tx'] and r['d']==90 and r['g1']==3 and r['T1']==0,'vender suelto ofrece el doble desde 20 monedas; por menos no estorba',r)
    # 2) minijuegos grandes
    r=await JA("""const o={}; for(const [n,pl] of [['8',8],['2',2]]){ const P=[myUid]; for(let i=1;i<pl;i++) P.push('z'+i); const rk=P.slice(); AR.me.awarded=null; const c=coins; arResult(0,{gid:'g'+n,rk,tie:1,pl:P,el:[],h:''}); await __sl(500); o[n]=[coins-c,ui('arResCoins').textContent]; AR.me.awarded=null; const c2=coins; arResult(0,{gid:'h'+n,rk:[...rk.slice(1),myUid],tie:1,pl:P,el:[],h:''}); await __sl(500); o['u'+n]=coins-c2; } ui('arRes').hidden=true; return o""")
    ok(r=={'8':[152,'+152'],'u8':16,'2':[80,'+80'],'u2':40},'minijuegos grandes al doble (8 jugadores: 152 al ganar, 16 al último)',r)
    # 3) boletos: tarjeta del arcade y del boliche
    r=await JA("""const da=bolAparta(0,9); BOL.d=bolHoy(); const h=BOL.h, D={k:'torre',i:0,s:0,n:1,l:0,ok:true,da,bo:9,J:{...AJ.torre},G:{pts:12},f:4}; arcTarjeta(D); const e=ui('arcRes')||document.getElementById('arcRes'), b=e.querySelector('.ad-dbl'), t=b.textContent, sv=!!b.querySelector('.ad-bo'); const n=BOL.n, c=coins; window.__si=false; b.click(); await __sl(40); const no=BOL.n-n; window.__si=true; b.click(); await __sl(40); const si=BOL.n-n; b.click(); await __sl(40); const o={t,sv,no,si,otra:BOL.n-n,mon:coins-c,tope:BOL.h-h,li:b.textContent}; D.da=0; arcTarjeta(D); o.cero=!e.querySelector('.ad-dbl'); D.da=9; arcTarjeta(D); return o""")
    ok('doble' in r['t'] and '9' in r['t'] and r['sv'] and r['no']==0 and r['si']==9 and r['otra']==9 and r['mon']==0 and r['tope']==0 and 'Doblado' in r['li'] and r['cero'],'arcade: el doble de boletos, una vez, sin contar para los 150; si no termina el anuncio, nada',r)
    for w,h in ((780,360),(640,300)):
      await pg.set_viewport_size({'width':w,'height':h}); await pg.wait_for_timeout(200); q=await ev("(()=>{ const c=document.querySelector('#arcRes .card').getBoundingClientRect(); return [c.top,c.bottom,innerHeight].map(Math.round); })()"); ok(q[0]>=0 and q[1]<=q[2],f'la tarjeta cabe en {w}×{h}',q)
      if FOTOS: await pg.screenshot(path=f'{FOTOS}_{w}.png')
    r=await JA("""document.getElementById('arcRes').hidden=true; const e=jugTarjeta({ti:'¡Buen juego!',li:[['Puntos',120]],bo:9,k:902,otra(){}}), n=BOL.n; const b=e.querySelector('.ad-dbl'); b.click(); await __sl(40); const g=BOL.n-n; jugTarjeta({ti:'¡Casi!',li:[],otra(){}}); const ga=!e.querySelector('.ad-dbl'); e.hidden=true; return [g,ga]""")
    ok(r==[9,True],'boliche: igual; en la garra no sale',r)
    # 4) las 10 estrellas: una sola vez
    r=await JA("""TOAST_AD.slice().forEach(adToastDrop); LAB_D.s=511; LAB_D.p=0; const n=BOL.n; labEstrella(9); const a=BOL.n-n, t=TOAST_AD.length; TOAST_AD[0].el.querySelector('.ta-ad').click(); await __sl(40); const d=BOL.n-n; labEstrella(9); return [a,t,d,BOL.n-n,TOAST_AD.length]"""); ok(r==[50,1,100,100,0],'las 10 estrellas: 50 y otros 50 con el anuncio, una vez',r)
    r=await JA("""I18N.set('en'); LAB_D.p=0; labEstrella(9); await __sl(200); const a=TOAST_AD[0].el.innerText; vendeSuelto(45); await __sl(200); const b=TOAST_AD[0].el.innerText; bolDoble(9); await __sl(200); return [a,b,ui('toast').innerText]"""); ok('All 10 stars! +50 tickets' in r[0] and 'You sold it for 45 coins' in r[1] and 'Double reward! +9 tickets' in r[2],'en inglés',r)
    ok(not errs,'sin errores',errs[:4]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
