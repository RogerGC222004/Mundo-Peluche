# v323 (idea de Roger, 30 dic): LA ENCICLOPEDIA, el libro de la cabina del cohete: las fichas de siempre + tipos de planeta («9 de 28», los que faltan con «?»),
# criaturas por planeta, las 31 formas y favoritos con estrellita que nunca se borran. El libro del mapa («Fichas») sigue igual.
import asyncio, os, json
s=open('test_v320_amigas.py').read(); exec(s[:s.index("async def m():")],globals())
FOTOS=os.environ.get('FOTOS')
async def m():
  async with async_playwright() as p:
    b,pg,ev,er=await abre(p,'low')
    if FOTOS: await pg.set_viewport_size({'width':820,'height':390})
    async def j(q): return json.loads(await ev("JSON.stringify((()=>{"+q+"})())"))
    async def foto(n):
      if FOTOS: await pg.wait_for_timeout(9000); await pg.screenshot(path=FOTOS+'/'+n+'.jpg',type='jpeg',quality=88,timeout=120000)
    await ev(r"""GXT.foto=1; window.BOTS=()=>(SP.on?spaceActions():rocketActions()||[]).map(a=>a&&a.label); window.TOCAB=t=>{ const a=(SP.on?spaceActions():rocketActions()).find(a=>a&&a.label.includes(t)); a.run(); };
      window.vEnc=()=>{ bookSync(); return [bookIsOpen(), ui('bookTitle').textContent, ui('bookTabs').hidden?'':[...ui('bookTabs').children].map(x=>x.textContent).join('|'), ui('bookClose').textContent, ui('bookBack').hidden?'':ui('bookBack').textContent]; };
      window.pTab=k=>{ ui('bookTabs').querySelector('[data-tab="'+k+'"]').click(); }; window.qEnc=s=>[...ui('bookList').querySelectorAll(s)];
      window.abreEnc=()=>{ CBN.p.set(CABN_LIBRO[0]-1,0,CABN_LIBRO[1]-1.1); paso(3); TOCAB('Leer'); paso(3); bookSync(); };
      // lo que ya habías descubierto antes de que existiera la enciclopedia
      X.P=[]; for(const t of ['galleta','chocolate','queso','helado','bosque']){ const P=tipos(t,40).find(P=>speciesOf(P).length>=3); X.P.push(P); visitedPl[P.key]=[.3,.5,.8]; speciesOf(P).slice(0,2).forEach(q=>speciesSeen.add(q.key)); }
      localStorage.removeItem('mundoPelucheEnciclo'); ENC_M.t.clear(); ENC_M.f.clear(); ENC_M.fp.clear(); ENC_M.fc.clear(); player.pos.copy(rkLocal(0,0,16,new THREE.Vector3())); paso(30); poco(6000); 1""")
    # 1. desde la cabina se abre la enciclopedia
    a=await j("player.pos.copy(rkLocal(0,0,RK_LADDER_Z+.9,new THREE.Vector3())); player.vel.set(0,0,0); paso(5); rocketActions()[0].run(); paso(215); cabLevanta(); paso(60); abreEnc(); return vEnc();")
    ok(a==[True,'Enciclopedia','Planetas|Tipos|Criaturas|Formas|Favoritos','Cerrar',''], 'en la cabina se abre la enciclopedia, con sus 5 pestañas', a)
    a=await j("return [qEnc('.book-pl').length, qEnc('.book-pl b').map(x=>x.textContent)[0]];")
    ok(a[0]==6 and a[1]=='Galeia', 'la primera pestaña son las fichas de siempre (Galeia y tus 5 planetas)', a)
    # 2. tipos
    a=await j("pTab('tipos'); return [qEnc('.enc-cnt')[0].textContent, qEnc('.book-pl').length, qEnc('.enc-no').length, qEnc('.enc-no b')[0].textContent, qEnc('.book-pl:not(.enc-no) b').map(x=>x.textContent)];")
    ok(a[0]=='5 de 28 tipos de planeta' and a[1]==28 and a[2]==23 and a[3]=='???' and a[4]==['Galleta','Queso','Helado','Chocolate','Bosque'], 'tipos: «5 de 28», los que faltan con «?»', a)
    await foto('tipos')
    a=await j("qEnc('.book-pl:not(.enc-no)')[0].click(); const o=[vEnc()[4], qEnc('.enc-cnt')[0].textContent, qEnc('.book-pl').length]; qEnc('.book-pl')[0].click(); o.push(vEnc()[1]===X.P[0].name, vEnc()[4]); ui('bookBack').click(); o.push(qEnc('.enc-cnt')[0].textContent); ui('bookBack').click(); o.push(qEnc('.book-pl').length, vEnc()[4]); return o;")
    ok(a==['← Volver','Galleta · 1 planeta',1,True,'← Volver','Galleta · 1 planeta',28,''], 'tocas un tipo, ves tus planetas, abres su ficha y «Volver» regresa paso a paso', a)
    # 3. criaturas por planeta
    a=await j("pTab('crit'); const f=qEnc('.enc-fila'); return [qEnc('.enc-cnt')[0].textContent, f.length, f[0].querySelectorAll('.enc-tira canvas').length, f[0].querySelectorAll('.enc-tira i').length, speciesOf(X.P[4]).length];")
    ok(a[0]=='Has visto 10 criaturas' and a[1]==5 and a[2]==2 and a[3]==a[4]-2, 'criaturas: un renglón por planeta, las vistas con su foto y las demás con «?»', a)
    await pg.wait_for_timeout(9000)
    a=await j("const c=qEnc('.enc-fila')[0].querySelector('.enc-tira canvas'), d=c.getContext('2d').getImageData(0,0,c.width,c.height).data; let n=0; for(let i=3;i<d.length;i+=4) if(d[i]>20) n++; return +(n/(c.width*c.height)).toFixed(2);")
    ok(a>.08, 'las fotos de las criaturas se dibujan', a)
    await foto('criaturas')
    a=await j("qEnc('.enc-fila')[0].click(); const o=[vEnc()[1]===X.P[4].name, ui('bookDetail').querySelectorAll('.enc-st').length, !!ui('bookDetail').querySelector('.enc-fav'), vEnc()[2]]; return o;")
    ok(a==[True,2,True,''], 'en la ficha hay estrellita en el planeta y en cada criatura vista', a)
    await foto('ficha')
    await ev("ui('bookDetail').querySelector('.enc-st').click(); ui('bookDetail').scrollTop=9999; 1"); await foto('ficha2'); await ev("ui('bookDetail').querySelector('.enc-st').click(); 1")
    # 4. formas
    a=await j("ui('bookBack').click(); pTab('formas'); return [qEnc('.enc-cnt')[0].textContent, qEnc('.book-pl').length, qEnc('.enc-no').length, ENC_M.f.size];")
    ok(a[1]==31 and a[2]==31-a[3] and a[3]>=3 and a[0]=='%d de 31 formas de criatura'%a[3], 'formas: 31 casillas, las que faltan con «?»', a)
    await foto('formas')
    a=await j("qEnc('.book-pl:not(.enc-no)')[0].click(); paso(2); return [ui('bookDetail').querySelectorAll('.nueva').length, vEnc()[4]];")
    ok(a==[1,'← Volver'], 'tocas una forma y te lleva a esa criatura', a)
    # 5. favoritos
    a=await j("ui('bookBack').click(); pTab('fav'); return [qEnc('.book-pl').length, qEnc('.book-empty')[0].textContent.startsWith('Toca la estrella')];")
    ok(a==[0,True], 'favoritos vacío explica cómo guardar', a)
    a=await j("pTab('crit'); qEnc('.enc-fila')[0].click(); const d=ui('bookDetail'), f=d.querySelector('.enc-fav'), o={t0:f.textContent}; f.click(); o.t1=f.textContent; d.querySelector('.enc-st').click(); o.on=d.querySelector('.enc-st').getAttribute('aria-pressed'); ui('bookBack').click(); pTab('fav'); o.h=qEnc('.enc-h').map(x=>x.textContent); o.n=qEnc('.book-pl').length; o.g=JSON.parse(localStorage.getItem('mundoPelucheEnciclo')); o.k=[X.P[4].key, speciesOf(X.P[4])[0].key]; return o;")
    ok(a['t0']=='Guardar en favoritos' and a['t1']=='En tus favoritos' and a['on']=='true' and a['h']==['Planetas · 1','Criaturas · 1'] and a['n']==2 and a['g']['fp']==[a['k'][0]] and a['g']['fc']==[a['k'][1]], 'la estrellita guarda planeta y criatura, y salen en Favoritos', a)
    await foto('favoritos')
    # 6. los favoritos nunca se borran; lo encontrado no se olvida
    a=await j("""const fk=X.P[4].key, otro=X.P[0].key, q=ENC_M.fc; ENC_M.fc=new Set(); ENC_M.fc.add(speciesOf(X.P[1])[0].key); ENC_M.fp.clear(); ENC_M.fp.add(fk); const extra=['pan','roca','metal','nubes','hongos','lava','hielo'].flatMap(t=>tipos(t,40)).slice(0,100); for(const P of extra) markVisited(P,D0); const nx=extra.length;
      const o={nx, fp:!!visitedPl[fk], crit:!!visitedPl[X.P[1].key], viejo:!!visitedPl[otro], libres:Object.keys(visitedPl).filter(k=>!encFijos().has(k)).length, total:Object.keys(visitedPl).length, t:ENC_M.t.has('galleta') && ENC_M.t.has('pan')};
      const L=[]; for(let i=0;i<3300;i++) L.push('k'+i+'#0'); const R=encEspecies(L,new Set(['k5#0'])); o.sp=[R.length, R.includes('k5#0'), R.includes('k6#0'), R.includes('k3299#0')]; pTab('tipos'); const g=qEnc('.book-pl:not(.enc-no)').find(b=>b.textContent.startsWith('Galleta')); o.gal=g?g.textContent:''; o.dis=g?g.disabled:null; return o;""")
    ok(a['nx']==100 and a['fp'] and a['crit'] and not a['viejo'] and a['libres']==80 and a['total']==82, 'con más de 80 planetas los favoritos (y el de tu criatura favorita) se quedan', a)
    ok(a['t'] and a['sp']==[3001,True,False,True] and a['gal']=='GalletaYa lo encontraste' and a['dis'], 'lo que ya encontraste no se olvida, y la criatura favorita no se borra', [a['sp'],a['gal']])
    a=await j("""const o={k:SAVE_KEYS.includes('Enciclo')}; const A={Enciclo:JSON.stringify({v:1,t:['pan'],f:[],fp:['1,1,1'],fc:['1,1,1#0']})}, B={Enciclo:JSON.stringify({v:1,t:['roca'],f:['bola'],fp:['2,2,2'],fc:[]}), Especies:JSON.stringify(Array.from({length:3100},(_, i)=>'k'+i+'#0'))};
      const M=mergeSaves(A,B), E=JSON.parse(M.Enciclo); o.u=[E.t.sort(),E.fp.sort(),E.fc]; o.n=JSON.parse(M.Especies).length; return o;""")
    ok(a['k'] and a['u']==[['pan','roca'],['1,1,1','2,2,2'],['1,1,1#0']] and a['n']==3000, 'va en el código de progreso y se juntan los de dos teléfonos', a)
    # 7. cerrar regresa a la cabina; el libro del mapa sigue igual
    a=await j("ui('bookClose').click(); paso(3); const o=[VIEW.book,VIEW.map,CBN.on]; VIEW.book=true; applyHeld(); bookSync(); o.push(vEnc()); qEnc('.book-pl')[1].click(); o.push(ui('bookDetail').querySelectorAll('.enc-st,.enc-fav').length); ui('bookBack').click(); o.push(vEnc()[4]); VIEW.book=false; applyHeld(); bookSync(); return o;")
    ok(a[:3]==[False,False,True], '«Cerrar» te deja en la cabina (antes abría el mapa)', a[:3])
    ok(a[3]==[True,'Libro de planetas','','🗺️ Volver al mapa',''] and a[4]==0 and a[5]=='', 'el libro abierto desde el mapa sigue como antes', a[3:])
    # 8. en inglés
    await ev("I18N.set('en'); abreEnc(); 1"); await pg.wait_for_timeout(600)
    a=await j("const o=[vEnc()]; pTab('tipos'); o.push(qEnc('.enc-cnt')[0].textContent, qEnc('.book-pl:not(.enc-no) b').map(x=>x.textContent).slice(0,3)); pTab('formas'); o.push(qEnc('.book-pl:not(.enc-no) b').map(x=>x.textContent)); pTab('fav'); o.push(qEnc('.enc-h').map(x=>x.textContent)); pTab('crit'); o.push(qEnc('.enc-cnt')[0].textContent); pTab('pl'); I18N.set('es'); return o;")
    ok(a[0][1:4]==['Encyclopedia','Planets|Types|Creatures|Shapes|Favorites','Close'] and a[1].endswith('of 28 planet types') and 'Cookie' in a[2] and a[5].startswith('You have seen'), 'en inglés', a)
    # 9. «Viajar» desde la ficha de la cabina te lleva al planeta sin atorarse
    a=await j("qEnc('.book-pl')[1].click(); const n=vEnc()[1]; ui('bookDetail').querySelector('.book-go').click(); paso(5); bookSync(); for(let k=0;k<900&&ATM.ph==='hold';k++) paso(1,.02); paso(40); return [n, SP.on, SP.mode, CBN.on, bookIsOpen(), plush.parent===spaceScene, plush.visible, SURF.S&&(SURF.S.parent||SURF.S).name];")
    ok(a[1:7]==[True,'walk',False,False,True,True] and a[7]==a[0], '«Viajar» desde la cabina te deja caminando en el planeta', a)
    ok(not er, 'sin errores', er[:3]); await b.close()
  print('RESUMEN %d de %d'%(sum(RES),len(RES)))
asyncio.run(m())
