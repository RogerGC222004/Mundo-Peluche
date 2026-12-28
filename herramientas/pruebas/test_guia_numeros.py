# Compara los números de la guía (herramientas/GUIA_DEL_JUEGO.md) con el juego abierto: totales, precios, ventas, límites, claves de la presencia y del código de progreso.
# Si algo sale MAL y el juego está bien, se corrige la guía. Si la guía gana una tabla o renglón nuevo en la sección 1, hay que agregarlo aquí (en CUENTA o en A_OJO).
# GUIA=ruta y JUEGO=ruta revisan otros archivos.
import asyncio, os, re, json
from playwright.async_api import async_playwright
AQUI=os.path.dirname(os.path.abspath(__file__))
def busca(*L): return next((x for x in L if x and os.path.exists(x)), L[-1])
GUIA=busca(os.environ.get('GUIA'), os.path.join(AQUI,'..','GUIA_DEL_JUEGO.md'), '/home/claude/mundo-peluche/herramientas/GUIA_DEL_JUEGO.md')
G=open(GUIA).read(); JU=open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read()
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+JU.replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, '' if c else x, flush=True)
num=lambda t: [int(x.replace(',','')) for x in re.findall(r'\d[\d,]*', t.replace('**',''))]
def parte(t):   # el pedazo de la guía desde ese título hasta el siguiente título
  m=re.search(r'^#{2,3} '+re.escape(t)+r'.*$', G, re.M)
  if not m: ok(False,'la guía tiene la parte «'+t+'»','no la encontré: ¿cambió el título?'); return ''
  f=re.search(r'^#{2,3} ', G[m.end():], re.M); return G[m.start():m.end()+(f.start() if f else 10**9)]
def filas(t): return [[c.strip().replace('**','') for c in l.strip().strip('|').split('|')] for l in t.split('\n') if l.strip().startswith('|') and not re.match(r'^\s*\|[-| ]+\|\s*$', l)]
def compara(t, guia, juego):   # dos diccionarios {nombre: valor}
  mal=['%s: guía %s, juego %s'%(k,guia.get(k,'(no está)'),juego.get(k,'(no está)')) for k in sorted(set(guia)|set(juego)) if guia.get(k)!=juego.get(k)]
  ok(juego and not mal, t+' (%d)'%len(juego), ' · '.join(mal[:12]))
# sección 1: renglón de la guía -> cómo se cuenta en el juego
CUENTA={'Avatares':"SHOP.filter(i=>i.slot==='body').length", 'Artículos en la tienda':"SHOP.length", 'Mascotas':"PETS.length", 'Objetos especiales':"ESP_DEF.length", 'Gestos':"GESTS.length", 'Globos de pintura':"PAINTS.length",
 'Pantallas de carga':"SHOP.filter(i=>i.slot==='lscr').length", 'Cosas del perfil':"SHOP.filter(i=>i.slot==='pl').length", 'Peces':"FISH.length", 'Minerales':"ORES.length", 'Cultivos':"CROPS.length", 'Conchas':"SHL_T.length",
 'Tablas de surf':"TBL_BOARDS.length", 'Motos':"JSK_D.length", 'Picos':"PICKS.length", 'Minijuegos grandes':"AR_SPOTS.length", 'Minijuegos del Modo fiesta':"PF_MG.length", 'Naves espaciales':"SHOP.filter(i=>/^veh_/.test(i.id)).length",
 'Juegos de la feria':"MINIS.length-4", 'Máquinas del arcade':"AR_K.length", 'Lugares de viaje':"TELEPORTS.length", 'Islas flotantes':"Object.keys(FI).length", 'Vecindarios':"BARRIOS.length", 'Piezas de la casita':"Object.keys(DK_).length", 'Piezas de vehículos':"VPARTS_RAW.length",
 'Cuerpos de las criaturas':"Object.keys(CR_FORMA).length", 'Comidas de los planetas':"Object.keys(CMI_BY).length", 'Tipos de lugares en los planetas':"Object.keys(LUG_N).length", 'Criaturas amigas':"AMG_MAX", 'Biomas':"PT_LIST.length+PT_NEW.length", 'Formas de planeta':"new Set([...SHAPES,...SHAPES_NEW]).size", 'Líquidos':"Object.keys(LV_T).length", 'Logros':"LOGROS.length", 'Misiones':"QPOOL.length",
 'Cosas en «Física»':"FREE_PHYS.length", 'Formas de bloque':"FREE_SHAPES.length", 'Sustancias':"SU_T.filter(Boolean).length", 'Estilos visuales':"document.querySelectorAll('#optVStyle button:not([hidden])').length", 'Calidades':"Object.keys(QPR).length", 'Anuncios':"ADS.MAX"}
A_OJO=['Boliche, garra y premios (Mundo Peluche)','Estadios','Islas lejanas','Idiomas']   # no hay una lista en el juego para contarlos
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    async def j(s): return json.loads(await pg.evaluate("s=>__T.ev(s)", "JSON.stringify("+s+")"))
    # 1. totales
    g={}; d={}; sin=[]
    for f in filas(parte('1. El juego en números'))[1:]:
      k=max((k for k in CUENTA if f[0].startswith(k)), key=len, default=None)
      if k: g[k]=(num(f[1]) or [None])[0]
      elif not any(f[0].startswith(k) for k in A_OJO): sin.append(f[0])
    for k,e in CUENTA.items(): d[k]=await j(e)
    compara('sección 1: totales', g, d); ok(not sin, 'sección 1: todos los renglones se revisan', 'agrégalos en la prueba (CUENTA o A_OJO): '+', '.join(sin))
    # 2. precios de la tienda, por grupo: [cuántas, precio menor, precio mayor]
    R=await j("(()=>{ const o={}; SHOP.forEach(i=>{ const q=o[i.cat]||(o[i.cat]=[0,1e9,0]); q[0]++; if(i.price){ q[1]=Math.min(q[1],i.price); q[2]=Math.max(q[2],i.price); } }); return o; })()")
    C={'Sudaderas (Frijolito)':'sudaderas','Camisas':'camisas','Suéteres':'sueteres','Gorras':'gorras','Guantes':'guantes','Calcetines':'calcetines','Zapatos':'zapatos','Gafas':'gafas','Colores especiales (neón, etc.)':'colores','Texturas (metálico, oro, brillantina, galaxia…)':'texturas'}
    compara('sección 5: precios de la ropa del Frijolito', {f[0]:num(f[1].replace('–',' '))[:2] for f in filas(parte('Precios'))[1:] if f[0] in C}, {k:R[c][1:] for k,c in C.items()})
    A={}; T=filas(parte('Cuántas cosas hay por avatar')); cat={'Piel / tono':'piel','Ojos / cara':'ojos','Peinado':'pelo','Color de cabello':'color','Cejas':'cejas','Boca':'boca','Mejillas':'mejillas','Orejitas':'orejas','Arriba':'arriba','Abajo':'abajo','Zapatos':'zapatos','Gorros':'gorros','Accesorios':'accesorios'}; J={}
    for f in T[1:]:
      if f[0] in cat:
        for i,(av,le) in enumerate((('Chibi','c'),('Amigurumi','a'),('Cubito','k'))):
          c=le+cat[f[0]]; c='kcara' if c=='kojos' else c; n=num(f[2+i]); A[av+' '+f[0]]=n[0] if n else (A.get('Chibi '+f[0]) if 'igual' in f[2+i] else 0); J[av+' '+f[0]]=(R.get(c) or [0])[0]
    compara('sección 5: cuántas prendas por avatar', A, J)
    PL=await j("(()=>{ const o={}; for(const k of ['fr','ft','st','sk']){ const v=SHOP.filter(i=>i.id.startsWith('pl_'+k+'_')).map(i=>i.price), w=v.filter(Boolean); o[k]=[v.length,Math.min(...w),Math.max(...w)]; } return o; })()"); K={'Marcos':'fr','Letras':'ft','Franjas':'st','Stickers':'sk'}
    compara('sección 6: perfil (cuántos y precios)', {f[0]:[num(f[1])[0]]+num(f[2])[:2] for f in filas(parte('Perfil (antes')) if f[0] in K}, {k:PL[c] for k,c in K.items()})
    sh=await j("Object.fromEntries(SHOP.filter(i=>['gest','esp'].includes(i.slot)).map(i=>[i.slot+':'+(i.name||i.n),i.price]))")
    ge={}
    for f in filas(parte('Gestos (13' if '### Gestos (13' in G else 'Gestos ('))[1:]:
      for n in re.sub(r'\([^)]*\)','',f[0]).split(','): ge[n.strip()]=(num(f[1]) or [0])[0]
    compara('sección 6: precio de cada gesto', ge, {k[5:]:v for k,v in sh.items() if k.startswith('gest:')})
    es={}
    for f in filas(parte('Objetos especiales ('))[1:]: es[f[0]]=0 if 'estrellas' in f[1] else (num(f[1]) or [None])[0]
    compara('sección 7: precio de cada objeto especial', es, {k[4:]:v for k,v in sh.items() if k.startswith('esp:')})
    pe={}
    for f in filas(parte('8. Mascotas'))[1:]:
      v=num(f[0])[0]; est='estrellas' in f[0]
      for n in re.sub(r'\([^)]*\)','',f[1]).split(','): pe[n.strip()]=('⭐%d'%v) if est else v
    compara('sección 8: precio de cada mascota', pe, await j("Object.fromEntries(PETS.map(p=>[p.name,p.star?'⭐'+p.star:PET_BY[p.id].price]))"))
    # 3. lo que se vende y se compra
    ta={}
    for n,v in re.findall(r'([^·()\n]+?) \((\d+)\)', parte('Surf (20 tablas' if '### Surf (20 tablas' in G else 'Surf (').split('\n')[1]):
      for x in re.split(r', | y ', n): ta[x.strip()]=int(v)
    compara('sección 11: precio de cada tabla de surf', ta, await j("Object.fromEntries(TBL_BOARDS.map(b=>[b.n,b.price||b.p]))"))
    mo={}
    for n,v in re.findall(r'([^.()\n]+?) \((\d+)\)', parte('Motos acuáticas (').split('\n')[1]):
      for x in re.split(r', | y ', n): mo[x.strip(' ,')]=int(v)
    mo.pop('',None); compara('sección 11: precio de cada moto acuática', mo, await j("Object.fromEntries(JSK_D.map(b=>[b.n,b.price||b.p]))"))
    compara('sección 11: precio de cada concha', {n.strip():int(v) for f in filas(parte('Conchas ('))[1:] for n,v in re.findall(r'([^,()]+) \((\d+)\)', f[1])}, await j("Object.fromEntries(SHL_T.map(c=>[c[1],c[6]]))"))
    mi=filas(parte('Mina (5'))
    compara('sección 14: precio de cada pico', {'Pico '+f[0][0].lower()+f[0][1:]:(num(f[1]) or [0])[0] for f in mi if f[0].startswith('De ')}, await j("Object.fromEntries(PICKS.map(p=>[p.n,p.price]))"))
    compara('sección 14: piso y venta de cada mineral', {f[0]:[int(f[1]),int(f[2])] for f in mi if len(f)==3 and f[1].isdigit() and f[2].isdigit()}, await j("Object.fromEntries(ORES.map(o=>[o.n,[o.f+1,o.sell]]))"))
    compara('sección 14: semilla, tiempo y venta de cada cultivo', {f[0]:[num(x)[0] for x in f[1:4]] for f in filas(parte('Huerto de Fresita'))[1:]}, await j("Object.fromEntries(CROPS.map(c=>[c.n,[c.seed,c.min,c.sell]]))"))
    pz=await j("[0,1,2].map(s=>{ const L=FISH.filter(f=>f.s===s), p=L.map(f=>f.p), M=L.filter(f=>FISH.indexOf(f)<FISH_SEA_N).length; return [M,L.length-M,Math.min(...p),Math.max(...p)]; })")
    compara('sección 14: peces por tamaño y precio', {f[0]:[num(f[1])[0],num(f[2])[0]]+num(f[3].replace('–',' ')) for f in filas(parte('Pesca')) if f[0] in ('Pequeño','Mediano','Grande')}, dict(zip(('Pequeño','Mediano','Grande'),pz)))
    compara('sección 14: cuánto pagan por lo demás', {n:int(v) for n,v in re.findall(r'(gema de la cueva|cristal mágico|polvo de estrella|cristal lunar|piedras de volcán|fragmentos de meteorito|geoda) \((\d+)\)', next((f[2] for f in filas(parte('Quién compra qué')) if f[0]=='Topo'),''))}, await j("Object.fromEntries([['gema de la cueva','gema'],['cristal mágico','cristal'],['polvo de estrella','polvo'],['cristal lunar','clunar'],['piedras de volcán','volcan'],['fragmentos de meteorito','meteo'],['geoda','geoda']].map(([n,k])=>[n,ITEMS[k].sell]))"))
    # 4. taller, casita y límites
    V=await j("(()=>{ const o={}; VPARTS_RAW.forEach(p=>{ const q=o[p[2]]||(o[p[2]]=[0,1e9,0]); q[0]++; q[1]=Math.min(q[1],p[3]); q[2]=Math.max(q[2],p[3]); }); return o; })()"); K={'Bases':'base','Ruedas':'rueda','Agua':'agua','Aire':'aire','Motor':'motor','Asiento':'asiento','Cuerpo':'cuerpo','Adorno':'adorno','Especial ⚡':'esp','Tema':'tema'}
    compara('sección 15: piezas y precios del taller', {f[0]:[int(f[1])]+num(f[2].replace('–',' ')) for f in filas(parte('Taller de vehículos'))[1:]}, {k:V[c] for k,c in K.items()})
    c1=next((f for f in filas(parte('1. El juego en números')) if f[0].startswith('Piezas de la casita')),['','','']); dk=await j("(()=>{ const o={}; Object.values(DK_).forEach(p=>o[p.cat]=(o[p.cat]||0)+1); return o; })()")
    compara('sección 19: piezas de la casita por pestaña', {k.lower():int(v) for k,v in re.findall(r'(Jardín|Casa|Construir) (\d+)', c1[2])}, {('jardín' if k=='jardin' else k):v for k,v in dk.items()})
    compara('sección 9: cofres (lugares y precio)', {f[0]:num(f[2])[0] for f in filas(parte('Cofres (muebles'))[1:]}, await j("Object.fromEntries(Object.values(DK_).filter(p=>p.chest).map(p=>[p.n,p.price]))"))
    L={re.split(r' de los| \(',f[0])[0]:num(f[1])[0] for f in filas(parte('Límites del día'))[1:]}; E=await j("({ads:ADS.MAX, est:SH_DAYMAX, ev:EV_MAXD, cue:PCV_MAX})")
    compara('sección 4: límites del día', {k:L.get(k) for k in ('Anuncios ▶','Estrellas fugaces','Fragmentos de meteorito','Piedras de volcán','Cofres de cuevas en planetas')}, {'Anuncios ▶':E['ads'],'Estrellas fugaces':E['est'],'Fragmentos de meteorito':E['ev'],'Piedras de volcán':E['ev'],'Cofres de cuevas en planetas':E['cue']})
    # 5. logros y misiones
    compara('sección 22: medallas de cada logro', {re.sub(r' \(.*','',f[0]):num(f[1]) for f in filas(parte('Logros ('))[1:]}, await j("Object.fromEntries(LOGROS.map(l=>[l[1],l[3]]))"))
    mis=[(num(f[1].replace('–',' ')), num(f[2].replace('–',' '))[:2]) for f in filas(parte('Misiones del día'))[1:]]; un=lambda a: a if a[0]!=a[1] else a[:1]
    q=[(un(x[1]),un(x[3])) for x in await j("QPOOL")]; ok([list(x) for x in mis]==[list(x) for x in q], 'sección 22: cuánto pide y da cada misión (%d)'%len(q), 'guía %s · juego %s'%(mis,q))
    # 6. espacio
    s=await j("({isla:HOME.R/500, luna:MOON.R/500, dist:MOON.c.length()/1000, neon:NEON.R/500, nd:NEON.c.length()/1000})"); t=parte('Cohete y vuelo'); t2=parte('Luna Neón (v296'); f1=lambda r,x: int((re.search(r,x) or [0,-1])[1])
    compara('sección 18: tamaños y distancias (km)', {'isla':f1(r'Planeta Isla Peluche\*\* \((\d+) km',t),'luna':f1(r'Luna de queso mide (\d+) km',t),'dist':f1(r'está a (\d+) km de la isla',t),'neon':f1(r'mide (\d+) km de ancho',t2),'nd':f1(r': a (\d+) km \(',t2)}, {k:round(v) for k,v in s.items()})
    # 7. código de progreso y claves de la presencia (que no se pisen)
    l=next((x for x in G.split('\n') if x.startswith('- Lo que viaja en el código')),''); sk=await j("SAVE_KEYS"); lista=[re.split(r'[ (]',x.replace('*','').strip(' .'))[0] for x in l.split(':',1)[-1].split(',')]
    ok(set(lista)==set(sk) and '%d)'%len(sk) in l, 'sección 24: lo que viaja en el código de progreso (%d)'%len(sk), 'diferencias: %s'%sorted(set(lista)^set(sk)))
    i=G.find('| Principal (`sendPresence`)'); tb=[f for f in filas(G[i:G.find('\n\n',i)]) if len(f)>1]; gk=[k for f in tb for k in re.findall(r'\b[a-z]+\b',f[1])]
    NO={'add','className','clone','g','hf','innerHTML','lip','name','position','value','x','y','z'}   # otras cosas del código que también se llaman «pr»
    ck=set(re.findall(r'(?<![\w.])pr\.([A-Za-z]\w*)',JU))-NO
    ok(ck<=set(gk), 'sección 25: están todas las claves que se mandan a los amigos (%d)'%len(ck), 'faltan en la guía: %s (si no son de la presencia, agrégalas a NO en la prueba)'%sorted(ck-set(gk)))
    ya=sorted(set(gk)-ck); ok(not ya, 'sección 25: ninguna clave de la guía sobra', 'ya no se leen: %s'%ya)
    dup=sorted({k for k in gk if gk.count(k)>1}-{'fy'})   # fy: Modo fiesta y Modo libre, nunca a la vez
    ok(not dup, 'sección 25: ninguna clave repetida', 'repetidas: %s'%dup)
    ok(not errs,'sin errores',errs[:3]); print('RESUMEN', sum(RES), 'de', len(RES)); await b.close()
asyncio.run(m())
