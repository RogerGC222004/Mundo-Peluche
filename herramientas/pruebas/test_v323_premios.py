# v323: sonidos grabados de monedas, ganar, cofre, compra y pesca: que se preparen, que cada momento toque el suyo y sin el tintineo encima.
import asyncio, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
GRAB=r"""(()=>{ window.LOG=[]; const o=audio.pr; audio.pr=function(i){ const r=o.call(this,i); LOG.push(i); return r; }; return 1; })()"""
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low')
    await pg.mouse.click(4,4); await ev("audio.unlock(); 1"); await pg.wait_for_timeout(600)
    ok(await ev("!!(audio.raw())"),'el juego abre y el sonido está andando')
    ok(await ev("PRM_SND.length")==5,'van los 5')
    await ev("for(let i=0;i<5;i++) audio.pr(i); 1")
    for _ in range(40):
      d=json.loads(await ev("JSON.stringify((audio._pr||[]).map(b=>b&&b.duration?+b.duration.toFixed(2):0))"))
      if len(d)==5 and all(d): break
      await pg.wait_for_timeout(250)
    ok(len(d)==5 and all(.15<x<2 for x in d),'los 5 se preparan',d)
    await ev(GRAB)
    async def suena(js):
      await ev("SNP.mudo=0; SNP.t=0; LOG.length=0; 1")
      try: await ev(js+"; 1")
      except Exception as e: return ['ERROR '+str(e)[:200]]
      await pg.wait_for_timeout(2000); return json.loads(await ev("JSON.stringify(LOG)"))
    async def toca(nom,js,esp):
      L=await suena(js); ok(L==esp,nom,L)
    await toca('monedas: el tintineo nuevo','addCoins(5)',[0])
    await toca('dos seguidas suenan una vez','coinSound(2); coinSound(2)',[0])
    await toca('cofre de la feria: solo la cajita','localStorage.removeItem(CHEST_KEY); openChest()',[2])
    await toca('tesoro del templo','localStorage.clear(); jiChestOpen()',[2])
    await toca('cofre de la mina','mine.chest=""; mchOpen()',[2])
    await toca('compra en la tienda: solo la bolsa','const it=Object.values(SHOP_BY).find(q=>q.slot&&!q.auto&&!q.esp&&!q.pl&&!q.gest&&!q.paint&&!q.lscr&&!wardrobe.own.includes(q.id)); coins=99999; grantItem(it)',[3])
    await toca('pescar: solo el carrete','fishCaught({b:0, sp:0, mesh:new THREE.Object3D()})',[4])
    await toca('fútbol ganado: solo el xilófono','FB.me={team:0}; STAD_FX.score=[3,1]; fbEndResult()',[1])
    await toca('fútbol perdido: el tintineo','FB.me={team:1}; STAD_FX.score=[3,1]; fbEndResult()',[0])
    G="const me=AR.me; const G={gid:'%s', pl:[%s], rk:[%s], tie:0, el:[], h:'', pt:0}; arResult(9,G)"
    await toca('minijuego grande ganado: solo el xilófono',G%('g1',"myUid,'b'","myUid,'b'"),[1])
    await toca('minijuego grande sin ganar: el tintineo',G%('g2',"'b',myUid","'b',myUid"),[0])
    await ev("ui('arRes').hidden=true; 1")
    await toca('un botón no cambia de sonido',"audio.ui()",[])
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
