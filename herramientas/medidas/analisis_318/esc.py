# escenas: nombre -> (código para llegar, cuadros de espera)
E={}
T=['inicio','pista','aero','parque','feria','ar_plat','ar_papa','ar_bola','ar_carrera','ar_laberinto','ar_carritos','ar_banda','ar_frutas','ar_pinta','ar_perlas','ar_cojines','ar_escondidas','ar_dibujar','ar_numero','ar_pogo','ar_colores','muelle','barco','globos','mirador','cascada','montanas','canon','mina','barrio1','barrio2','barrio3','cohete','invierno','selva','dulce','desierto','meseta','bosque','valle','patitos','mundo','futbol','beisbol']
VA="const t=TELEPORTS.find(q=>q.id==='%s'); __lugar(t.x,t.z,t.yHint)"
for t in T: E['i '+t]=(VA%t,24)
G2={
 'x noche inicio':("freeEnvSky=()=>({p:.0,w:'clear'}); window.__noc=1; "+VA%'inicio',40),
 'x lluvia bosque':("settings.weather=true; freeEnvSky=()=>({p:.455,w:'rain'}); "+VA%'bosque',60),
 'x nieve inicio':("settings.weather=true; freeEnvSky=()=>({p:.455,w:'snow'}); "+VA%'inicio',60),
 'x 1a persona inicio':("settings.weather=false; freeEnvSky=()=>({p:.455,w:'clear'}); setCam('first'); "+VA%'inicio',40),
 'x coche':("setCam('third'); "+VA%'pista'+"; const c=cars[0]; player.pos.set(c.x+3,groundAt(c.x+3,c.z,99),c.z); __F(6); enterCar(0,0,0); __F(80); keys.KeyW=true; __F(60)",40),
 'x surf':("keys.KeyW=false; try{ exitCar(); }catch(e){} __F(30); player.car=null; const [x,z]=pW(5,160); player.pos.set(x,SEA_Y,z); player.swim=true; __F(5); if(!wardrobe.own.length) 0; TBL.eq=0; tblMount(); __F(10); stick.y=-1; __F(30)",30),
 'x bajo el mar':("stick.y=0; try{ stopPlay(); }catch(e){} __F(5); const [x,z]=pW(5,140); player.pos.set(x,SEA_Y-8,z); player.swim=true",40),
 'x volando alto':("player.swim=false; __lugar(START.x,START.z); __F(4); player.pos.y+=90; player.vy=0",2),
 'x casita':(VA%'barrio1'+"; try{ hLoad(); }catch(e){} __F(30)",30),
 'x mapa abierto':(VA%'inicio'+"; __F(10); openMapBtn(); __F(20)",20),
 'x inventario':("closeMap(); __F(4); openInv(); __F(10)",20),
 'x tienda':("try{ closeInv(); }catch(e){} ui('invClose')&&ui('invClose').click(); __F(4); openShop(); __F(20)",20),
 'x opciones':("ui('shopBack')?ui('shopBack').click():0; try{ closeShop(); }catch(e){} __F(4); state='play'; openOptions(); __F(6)",20),
 'x pausa':("optionsEl.hidden=true; show('pause'); __F(4)",20),
 'x menu':("show('menu'); __F(20)",20),
 'x 8 amigos':("show(null); state='play'; startGame(); "+VA%'inicio'+"; __F(10); for(let i=0;i<8;i++){ const r=makeRemote(i%8,'Amigo '+i); const x=START.x+(i%4-1.5)*2, z=START.z-6-Math.floor(i/4)*2; r.pos.set(x,groundAt(x,z,999),z); r.target.copy(r.pos); r.obj.position.copy(r.pos); r.uid='t'+i; mp.remotes.set('t'+i,r); }",40),
}
E.update(G2)
E['z cdj fuera']=("for(let i=0;i<8;i++) try{ removeRemote('t'+i); }catch(e){} __lugar(cdjX(0,195),cdjZ(0,195),0)",40)
E['c sala']=("__cdj(0,95)",90)
for n,u,v in [('Trampolines',-110,106),('Pelotas',110,106),('Arcade',-110,18),('Laberinto',110,18),('Boliche',-110,-58),('Descanso',110,-58),('Hielo',-35,-110),('Baile',35,-110)]: E['c '+n]=("__cdj(%d,%d)"%(u,v),90)
E['c jugando arcade']=("__cdj(-84,51.8); __F(10); arcJuega(2,0); __F(80)",30)
E['f estadio futbol dentro']=("try{ stopMini(); }catch(e){} __F(10); __lugar(STAD.x,STAD.z)",50)
E['f partido futbol']=("fbMatchStart({team:0}); __F(60)",40)
E['f beisbol dentro']=("try{ fbMatchEnd(true); }catch(e){} __F(5); state='play'; player.pos.set(BBS.x,BBS.h+.3,BBS.z+9)",50)
E['f partido beisbol']=("bbmStart({team:0,d:1,N:3,role:'CC'}); __F(80)",40)
E['m piso 1']=("try{ bbmEnd(true); }catch(e){} state='play'; "+VA%'mina'+"; __F(5); caveEnter(); __F(60)",40)
E['z salir mina']=("try{ caveExit(); }catch(e){} "+VA%'inicio',20)
# minijuegos contra la CPU
for a in range(18): E['j mini %d'%a]=("try{ ui('arResClose')&&ui('arResClose').click(); }catch(e){} mgqCpu(%d); CPU.pick.n=2; CPU.pick.d=1; ui('cpuGo').click(); __F(200)"%a,30)
E['z salir minis']=("try{ ui('toMenuBtn').click(); closeMgq(); menuModes(false); }catch(e){} startGame(); __F(10); "+VA%'inicio',30)
# espacio
PT=['algodon','bosque']
E['e fiesta']=("PF.T=10; PF.nb=3; pfStartSolo(); __F(60)",40)
E['z salir fiesta']=("try{ pfExit(true); }catch(e){} try{ pfLeave(true); }catch(e){} state='play'; "+VA%'inicio',20)
E['e volar']=("exitSpace(true); enterSpace('fly')",40)
E['e estacion fuera']=("exitSpace(true); enterSpace('fly',{at:STN.c.clone().add(new THREE.Vector3(0,20,120)),dir:new THREE.Vector3(0,0,-1),noFade:true})",40)
E['e neon lejos']=("const v=new THREE.Vector3(.35,.55,.75).normalize(); exitSpace(true); enterSpace('fly',{at:NEON.c.clone().addScaledVector(v,NEON.R+9000), dir:v.clone().negate(), noFade:true})",40)
E['e neon']=("__pl(NEON)",60)
E['e luna queso']=("__pl(planetByKey('moon')||planetByKey('queso')||planetByKey('luna')||MOON)",60)
E['e estacion dentro']=("exitSpace(true); stnGo()",60)
PLAN="(P=>{ if(!P) throw 'no hay'; __pl(P); })(__tipo('%s'))"
LIB={'l modo libre vacio':("exitSpace(true); freeEnter()",60),'l modo libre':("FREE.play=true; __F(10)",40)}
