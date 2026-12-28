# v316 (idea de Roger): todos los animales y criaturas chocan. Los chicos se empujan, los medianos pesan y los grandes te detienen; brincan al tocarlos,
# no te dejan atorado, no se enciman entre ellos y los demás ven tus empujones (presencia «ep»)
import asyncio, os, json, base64, sys
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
async def abre(p, juego=os.environ.get('JUEGO','/home/claude/mundo-peluche.html'), q='low'):
  html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(juego).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
  await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'%s', qDef:1, hints:false, weather:false}));"%q)
  async def route(r):
    if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
    elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
  ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
  await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1")
  return b,pg,ev,errs

RES=[]
def ok(c,t,x=''): RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
TIERRA=r"""(async()=>{ const out={}; const DT=.033, run=n=>{ for(let i=0;i<n;i++){ const t=(clock.elapsedTime+=DT); update(DT,t); petsUpdate(DT,t); try{ uwAnimalsUpdate(DT); }catch(e){ out.uw=e.message; } } };
     const ir=(x,z,n=30)=>{ player.swim=false; player.dive=null; player.pos.set(x,groundAt(x,z,99),z); player.vel.set(0,0,0); run(n); };
     // caminar hacia el animal desde 2 m, 1.6 s a 4 m/s; dice cuánto se movió el animal y cuánto tú
     const choca=(n,pos,o,D)=>{ const a=pos(), b0=CHQ.L.slice(0,CHQ.n).find(b=>b.o===o); const an=a[3]??0; const px=a[0]+Math.sin(an)*2.6, pz=a[1]+Math.cos(an)*2.6; player.pos.set(px,groundAt(px,pz,terrainH(px,pz)+.6),pz); player.vy=0; let min=9, br=0; const X=player.pos.x, Z=player.pos.z, A0=pos(); let ch=false;
       for(let i=0;i<48;i++){ const q=pos(), dx=q[0]-player.pos.x, dz=q[1]-player.pos.z, d=Math.hypot(dx,dz)||1; keys.KeyW=false; const vx=(A0[0]-X), vz=(A0[1]-Z), L=Math.hypot(vx,vz); player.vel.set(vx/L*4,0,vz/L*4); run(1); const w=pos(); min=Math.min(min,Math.hypot(w[0]-player.pos.x,w[1]-player.pos.z)); br=Math.max(br,chqB(o)); if(o.chqM>0) ch=true; }
       const f=pos(); out[n]={w:(CHQ.L.slice(0,CHQ.n).find(b=>b.o===o)||{}).w, animal:+Math.hypot(f[0]-A0[0],f[1]-A0[1]).toFixed(2), tu:+Math.hypot(player.pos.x-X,player.pos.z-Z).toFixed(2), cerca:+min.toFixed(2), brinco:+br.toFixed(2), toco:ch}; };
     try{ for(const k of ['conejo','osito','cerdito','gatito','ovejita','osoGoma','serpiente']){ const c=critters.find(c=>c.kind===k); ir(c.home.x+3,c.home.y); choca(k,()=>[c.pos.x,c.pos.z,1],c); } }catch(e){ out.e1=e.stack.slice(0,300); }
     try{ const T=TELEPORTS.find(t=>/Desierto/.test(t.name)); ir(T.x,T.z); for(const k of ['lagartija','fenec','escorpion','tortuga','serpiente','liebre']){ desAnimalSpawn(k,player.pos.x+3,player.pos.z+3); const A=DESA.list[DESA.list.length-1]; run(2); choca('des '+k,()=>[A.x,A.z,1],A); } }catch(e){ out.e2=e.stack.slice(0,300); }
     try{ const T=TELEPORTS.find(t=>/Bosque/.test(t.name)); ir(T.x,T.z); for(const k of ['venado','conejo','ardilla']){ forAnimalSpawn(k,player.pos.x+3,player.pos.z+3); const A=FORA.list[FORA.list.length-1]; run(2); choca('bos '+k,()=>[A.x,A.z,1],A); } }catch(e){ out.e3=e.stack.slice(0,300); }
     try{ const T=TELEPORTS.find(t=>/Meseta/.test(t.name)); ir(T.x,T.z,60); const A=MF.list[0]; ir(A.x+3,A.z,5); choca('hongo',()=>[A.x,A.z,1],A); }catch(e){ out.e4=e.stack.slice(0,300); }
     try{ const arma=async I=>{ player.pos.set(I.x,20,I.z); for(let i=0;i<200&&!I.done;i++){ run(3); await new Promise(r=>setTimeout(r,5)); } }; await arma(WI); const q=WI2.peng[0]; ir(q.x+2,q.z,40); choca('pinguino',()=>[q.x,q.z,1],q); await arma(JI); for(const t of ['mono','rana']){ const A=JI2.animals.filter(a=>a.t===t).pop(); ir(A.x+2,A.z,40); choca(t,()=>[A.G.position.x,A.G.position.z,1],A); } }catch(e){ out.e5=e.stack.slice(0,300); }
     try{ const g=GULLS.walk[0]; ir(g.x+2,g.z,10); choca('gaviota',()=>[g.px,g.pz,1],g); pets.own.push('pt_perro'); pets.eq='pt_perro'; ir(START.x,START.z,60); const I=myPet.inst; choca('mascota',()=>[I.x,I.z,1],I); }catch(e){ out.e6=e.stack.slice(0,300); }
     out.avisos=chqPresence(); return JSON.stringify(out); })()"""
OTROS=r"""(async()=>{ const out={}; const DT=.033, run=n=>{ for(let i=0;i<n;i++){ const t=(clock.elapsedTime+=DT); update(DT,t); } };
      const T=TELEPORTS.find(t=>/Bosque/.test(t.name)); player.pos.set(T.x,groundAt(T.x,T.z,99),T.z); run(30); const X=player.pos.x, Z=player.pos.z;
      // tú quieto y un venado camina hacia ti
      forAnimalSpawn('venado',X+3,Z); let A=FORA.list[FORA.list.length-1]; const s0=player.pos.clone(); let mn=9; for(let i=0;i<90;i++){ A.mode=null; A.t=5; A.h=-Math.PI/2; A.v=1.1; player.vel.set(0,0,0); const cc=CALM.venado; CALM.venado=null; run(1); CALM.venado=cc; mn=Math.min(mn,Math.hypot(A.x-player.pos.x,A.z-player.pos.z)); }
      out.quieto=[+mn.toFixed(2),+Math.hypot(player.pos.x-s0.x,player.pos.z-s0.z).toFixed(2)];
      // atorado: tortuga grande encima de ti y una pared (árbol) atrás
      FORA.list.length=0; const w={x:X-1.0,z:Z,r:.95,top:99,walk:false}; DYN_OBS.push(w); player.pos.set(X,s0.y,Z); const tor={kind:'tortuga',x:X+1.05,z:Z,h:Math.PI,v:0,t:9}; const real=chqVida; let libre=-1; const D=chqMide(desAnimalGeo('tortuga')); const L0=CHQ.n; for(let i=0;i<120;i++){ player.vel.set(0,0,0); CHQ.n=0; chqPon(tor,'l',tor.x,terrainH(tor.x,tor.z),tor.z,tor.h,D,1,null); chqJugador(DT); const ox=player.pos.x-w.x, oz=player.pos.z-w.z, d=Math.hypot(ox,oz); if(d<1.37){ player.pos.x=w.x+ox/d*1.37; player.pos.z=w.z+oz/d*1.37; } } out.atorado=[+(player.pos.x-X).toFixed(2),+(tor.x-X).toFixed(2)]; DYN_OBS.pop();
      // no encimarse: con y sin
      const c=critters.filter(c=>!c.follow&&!c.snake&&c.kind!=='pato'&&c.kind!=='osoGoma'); const G=[]; for(const a of c){ const g=c.filter(q=>q.home.distanceTo(a.home)<6); if(g.length>=4 && !G.some(h=>h.some(q=>g.includes(q)))) G.push(g); if(G.length>=6) break; }
      const mide=on=>{ let enc=0, tot=0, m=9; for(const g of G){ const h=g[0].home; for(const q of g){ q.sep=null; q.shy.set(0,0); } for(let i=0;i<400;i++){ g.forEach(q=>{ q.vis=true; q.off=false; q.first=false; const t=(i*.05)+77, P=critterPath(q,t,new THREE.Vector3()); q.pos.set(P.x+(q.sep?q.sep.x:0),0,P.z+(q.sep?q.sep.y:0)); }); if(on){ CHQ.n=0; player.pos.set(h.x,0,h.y); g.forEach(q=>chqPon(q,'c',q.pos.x,0,q.pos.z,0,chqMide(q.body),q.s)); chqEntre(.05); chqRed(.05); } for(let a=0;a<g.length;a++) for(let b=a+1;b<g.length;b++){ const d=Math.hypot(g[a].pos.x-g[b].pos.x,g[a].pos.z-g[b].pos.z); tot++; if(i>20){ m=Math.min(m,d); if(d<.38*(g[a].s+g[b].s)) enc++; } } } } return [enc,tot,+m.toFixed(2)]; };
      out.sin=mide(false); out.con=mide(true); out.grupos=G.length;
      // aviso
      const o=critters[3]; o.shy.set(2,1); CHQ.of.add(o); let pay=null; const mr=mp.room; mp.room={presence:p=>{ pay=p; return Promise.resolve(); }}; chqIds(); try{ sendPresence(true); }catch(e){ out.pe=e.message; } mp.room=mr; out.ep=pay&&pay.ep; out.bytes=mp.presBytes;
      return JSON.stringify(out); })()"""
ESPACIO=r"""(async()=>{ const out={}; const DT=.033, run=n=>{ for(let i=0;i<n;i++){ const t=(clock.elapsedTime+=DT); update(DT,t); } };
     const choca=(n,c)=>{ const S=SP.planet, B0=c.o.position.clone(); c.chqM=0; c.chqN=0; c.chqW=0; const up=SP.pos.clone(); const D=chqDimE(c); const lejos=(D.w+D.l)*.5*c.s+2.2; const d=c.d.clone(), t=new THREE.Vector3().crossVectors(d,c.hd).normalize(); const q=d.clone().addScaledVector(t,lejos/S.R).normalize(); SP.pos.copy(S.c).addScaledVector(q,Math.max(surfR(S,q),S.isSurf?nivelR(S,q):0)); SP.hv=0; SP.vy=0; SOL.t=0; SP.up.copy(q); let mn=99, br=0, toco=false; const c0=c.d.clone(), p0=SP.pos.clone();
       for(let i=0;i<70;i++){ const v=c.o.position.clone().sub(SP.pos), u=SP.up.clone(), alt=-v.dot(u); v.addScaledVector(u,-v.dot(u)); /* v316: de lado según «arriba» */ const L=v.length(); if(!(alt+1.6<D.y0*c.s+.15 || alt>D.h*c.s-.15)) mn=Math.min(mn,L); /* (nadando o cuesta abajo le pasas por debajo; cuesta arriba, por encima: igual que en el juego) */ if(L>.05) SP.vel.copy(v.multiplyScalar(5/L)); run(1); br=Math.max(br,chqB(c)); if(c.chqM>0) toco=true; }
       out[n]={esp:c.sp.shape||c.k, s:+c.s.toFixed(2), alto:+(D.h*c.s).toFixed(2), ancho:+(D.w*c.s).toFixed(2), w:chqPeso(D.w*c.s,(D.h-Math.min(0,D.y0))*c.s), toco, cerca:+mn.toFixed(2), criatura:+(c0.distanceTo(c.d)*S.R).toFixed(2), brinco:+br.toFixed(2)}; };
     try{ enterSpace("walk",{P:MOON,d:new THREE.Vector3(.3,.9,.2).normalize()}); run(20); exitSpace(true); run(3); const Ps=[...planets.values()].filter(P=>P&&!P.home&&!LC_SP[P.key]&&P.R>70&&!P.ast).slice(0,3); for(const P of Ps){ enterSpace('walk',{P,d:new THREE.Vector3(.3,.9,.2).normalize()}); run(40); const S=SP.planet, L=(S.critters||P.critters).slice().sort((a,b)=>a.s-b.s); const pk=[L[0],L[L.length>>1],L[L.length-1]]; pk.forEach((c,i)=>choca(P.key+' '+i,c));
         // dos encimadas se separan
         const a=L[1], b2=L[2]; b2.d.copy(a.d); b2.jefe=null; const q=a.d.clone(); SP.pos.copy(S.c).addScaledVector(new THREE.Vector3().copy(a.d).addScaledVector(a.hd,8/S.R).normalize(),1); SP.pos.copy(pisoEn(S,SP.pos.sub(S.c).normalize(),new THREE.Vector3())); run(1); const d0=a.d.distanceTo(b2.d)*S.R; run(130); out[P.key+' par']=[+d0.toFixed(2),+(a.d.distanceTo(b2.d)*S.R).toFixed(2),+(a.chqR+b2.chqR).toFixed(2)];
         const t0=performance.now(); for(let i=0;i<200;i++) chqEspacio(S,.001); out[P.key+' ms']=[+((performance.now()-t0)/200).toFixed(3),CHQ_E.length];
         exitSpace(true); run(5); } }catch(e){ out.e1=e.stack.slice(0,400); }
     try{ for(const P of [MOON,NEON]){ enterSpace('walk',{P,d:new THREE.Vector3(.3,.9,.2).normalize()}); run(60); const vis=new Set(); for(const c of [...LC.act.values()]){ if(c.k==='pixel'||c.roof||vis.has(c.k)||(c.hide>.3)) continue; vis.add(c.k); choca(P.key+' '+c.k,c); } exitSpace(true); run(5); } }catch(e){ out.e2=e.stack.slice(0,400); }
     return JSON.stringify(out); })()"""
async def z():
  async with async_playwright() as p:
    b,pg,ev,errs=await abre(p); r=json.loads(await ev(TIERRA)); K=[k for k in r if isinstance(r[k],dict)]
    ok(len(K)==22 and not [k for k in r if k[0]=='e' and len(k)==2],'los 22 animales de tierra se probaron',[k for k in r if k not in K])
    ok(all(r[k]['cerca']>(.25 if k=='mascota' else .4) for k in K),'a ninguno lo atraviesas',{k:r[k]['cerca'] for k in K if r[k]['cerca']<=.4})
    ok(all(r[k]['w']==0 for k in ['conejo','osito','cerdito','gatito','ovejita','osoGoma','rana']) and r['hongo']['w']<=1 and r['bos venado']['w']==1 and r['pinguino']['w']==1 and r['des tortuga']['w']==2,'tres pesos según su tamaño')
    ok(r['des tortuga']['animal']<.5 and r['osito']['animal']>.8,'la tortuga te detiene y al osito lo empujas',[r['des tortuga'],r['osito']]); ok(r['osito']['brinco']>.2,'brinquito al tocarlo'); await b.close()
    b,pg,ev,e2=await abre(p); r=json.loads(await ev(OTROS)); ok(r['quieto'][1]<.05 and r['quieto'][0]>.7,'si estás quieto, el que se para es el animal',r['quieto']); ok(r['atorado'][1]-r['atorado'][0]>1,'no te deja atorado contra una pared',r['atorado'])
    ok(r['con'][0]<r['sin'][0]*.25,'los grupos ya no se enciman',[r['sin'],r['con']]); ok(r['ep'] and len(r['ep'])==3 and r['ep'][1:]==[10,5] and r['bytes']<3500,'el empujón viaja a los demás',[r['ep'],r['bytes']]); await b.close()
    b,pg,ev,e3=await abre(p); r=json.loads(await ev(ESPACIO)); K=[k for k in r if isinstance(r[k],dict) and r[k]['esp'] and 'gusano' not in k and 'raton' not in k]; ok('e1' not in r and 'e2' not in r and len(K)>=10,'planetas y lunas',[r.get('e1'),r.get('e2')]); ok(all(r[k]['cerca']>.35 for k in K),'no atraviesas a las criaturas',{k:r[k] for k in K if r[k]['cerca']<=.35})
    ok(all(v[1]>v[2]*.85 for k,v in r.items() if k.endswith(' par')),'dos criaturas encimadas se separan',{k:v for k,v in r.items() if k.endswith(' par')}); ok(not errs+e2+e3,'sin errores',(errs+e2+e3)[:3]); await b.close()
    print(sum(RES),'de',len(RES))
asyncio.run(z())
