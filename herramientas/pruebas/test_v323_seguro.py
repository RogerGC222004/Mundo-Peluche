# v323: un código de progreso no trae marcas de página, el color de bandera se revisa, avisa si no hay espacio y en silencio la música descansa.
import asyncio, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low')
    await pg.mouse.click(4,4); await ev("audio.unlock(); 1"); await pg.wait_for_timeout(600)
    ok(await ev("!!(audio.raw())"),'el juego abre y el sonido está andando')
    # código con trampa
    await ev("""window.R=null; (async()=>{ const malo='"><img src=x onerror="window.HACK=1">';
      const c=await encodeSave({v:1,e:124,Banderas:JSON.stringify([{n:"La de O'Brien",w:'isla',x:0,y:0,z:0,c:malo}]),Monedas:'50',Jugador:JSON.stringify({name:'<b>x</b>'})});
      window.R=await decodeSave(c); })(); 1""")
    await pg.wait_for_function("__T.ev('!!window.R')")
    r=json.loads(await ev("JSON.stringify(R)"))
    f=json.loads(r['Banderas'])[0]; j=json.loads(r['Jugador'])
    ok(not any(c in f['c']+j['name']+f['n'] for c in '<>"\''),'el código entra sin marcas de página',[f['c'][:30],j['name'],f['n']])
    ok(r['Monedas']=='50' and f['n']=='La de O’Brien' and r['v']==1,'lo normal llega igual')
    async def abre_de_nuevo():
      await pg.reload(timeout=240000); await pg.wait_for_function("window.__T&&window.__LD&&__LD.done",timeout=150000)
      await ev("window.requestAnimationFrame=()=>0; 1"); await pg.mouse.click(4,4); await ev("audio.unlock(); 1"); await pg.wait_for_timeout(600)
    await pg.evaluate("""localStorage.setItem('mundoPelucheBanderas', JSON.stringify([{n:'mala',w:'isla',x:0,y:0,z:0,c:'"><img src=x onerror="window.HACK=1">'},{n:'buena',w:'isla',x:1,y:0,z:1,c:'#4f86c6'}]))""")
    await abre_de_nuevo(); await ev("renderFlagList(); 1"); await pg.wait_for_timeout(500)
    ok(await ev("window.HACK===undefined && flags.length===2 && flags[0].c==='#e5534b' && flags[1].c==='#4f86c6' && !ui('mapFlagList').querySelector('img')"),'una bandera trampa ya guardada queda en color normal')
    # sin espacio
    await ev("startGame(); state='play'; 1")
    await ev("""window.NOTAS=[]; { const t=ui('toast'); new MutationObserver(()=>NOTAS.push(t.textContent)).observe(t,{childList:true,subtree:true,characterData:true}); }
      try{ for(let i=0;i<80;i++) localStorage.setItem('relleno'+i,'x'.repeat(1<<20)); }catch(e){ window.LLENO=e.name; } 1""")
    await pg.wait_for_timeout(1200)
    d=json.loads(await ev("JSON.stringify([window.LLENO, ui('toast').textContent, NOTAS])"))
    ok(d[0] and 'falta espacio' in ' '.join(d[2]+[d[1]]),'sin espacio sale el aviso',d[:2])
    await ev("for(let i=0;i<80;i++) localStorage.removeItem('relleno'+i); 1")
    # silencio
    await ev("window.N=0; { const A=audio.raw().ctx, o=A.createOscillator.bind(A); A.createOscillator=()=>{ N++; return o(); }; } 1")
    async def cuenta(js):
      await ev(js+"; 1"); await pg.wait_for_timeout(1500); await ev("N=0; 1"); await pg.wait_for_timeout(7000); return await ev("N")
    base="settings.muted=false; settings.master=80; settings.music=70; audio.bgQuiet=false"
    con=await cuenta(base); ok(con>0,'con música crea notas',con)
    for nom,js in [('silenciado',base+"; settings.muted=true"),('música en 0',base+"; settings.music=0"),('volumen en 0',base+"; settings.master=0")]:
      n=await cuenta(js); ok(n==0,nom+': no crea notas',n)
    n=await cuenta(base); ok(n>0,'al volver el sonido, la música sigue',n)
    ok(not er,'sin errores',er[:4]); await b.close()
  print(f"{sum(RES)}/{len(RES)}"); raise SystemExit(0 if all(RES) else 1)
asyncio.run(m())
