# v298 (idea de Roger): criaturas únicas en las lunas. Luna de queso: ratoncito (se esconde en sus hoyos), gusanito de queso (se mete bajo el suelo),
# caracol de galleta (se esconde en su concha). Luna Neón: medusa (te rodea), robotito (te mira y te sigue), gatito (te sigue; algunos en techos) y lucecitas pixel.
# Repartidas por toda la luna, de cualquier tamaño, y no atraviesan edificios ni adornos grandes.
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
    pg.on("console",lambda m: errs.append(m.text) if m.type=='error' or (m.type=='warning' and ('Shader' in m.text or 'WebGLProgram' in m.text)) else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if await fuentes(r): return
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } };
      window.__draw=()=>{ renderer.info.reset(); renderer.render(SP.on?spaceScene:scene,camera); return renderer.info.render.calls; }; return 1; })()""")
    await ev("""(()=>{ window.__go=(P,k)=>{ // te pone a 30 m de una criatura de esa clase y la despierta
        const D=LC.D, S=SURF.S, want=speciesOf(P).findIndex(q=>q.lc===k), pd=SP.pos.clone().sub(S.c).normalize(); let bi=-1, bd=-2;
        for(let i=0;i<D.N;i++){ if(D.kind[i]!==want || D.roof[i]>=0) continue; const d=new THREE.Vector3(D.pos[i*3],D.pos[i*3+1],D.pos[i*3+2]); if(!lcFree2(S,d,1.5)) continue; const c=d.dot(pd); if(c>bd){ bd=c; bi=i; } }
        const h=new THREE.Vector3(D.pos[bi*3],D.pos[bi*3+1],D.pos[bi*3+2]), t=new THREE.Vector3(1,0,0).addScaledVector(h,-h.x).normalize(), q=h.clone().addScaledVector(t,30/S.R).normalize();
        SP.pos.copy(S.c).addScaledVector(q,surfR(S,q)+1); __up(); LC.qT=0; __run(.6); return LC.act.get(bi)||null; };
      window.__up=()=>{ const S=SURF.S, u=SP.pos.clone().sub(S.c).normalize(); SP.up.copy(u); SP.face.addScaledVector(u,-SP.face.dot(u)); if(SP.face.lengthSq()<1e-6) SP.face.set(1,0,0).addScaledVector(u,-u.x); SP.face.normalize(); };   // (en el juego, al caminar)
      window.__near=(c,m)=>{ const S=SURF.S; SP.pos.copy(c.o.position).addScaledVector(c.hd,m); __up(); };
      window.__far=(c,m)=>{ const S=SURF.S, d=c.d.clone().addScaledVector(c.hd,-m/S.R).normalize(); SP.pos.copy(S.c).addScaledVector(d,surfR(S,d)+1); }; return 1; })()""")
    # 1. cada luna tiene sus criaturas propias (las mismas claves de siempre: lo que ya descubriste sigue contando)
    a=json.loads(await ev("""JSON.stringify([speciesOf(MOON).map(q=>[q.key,q.name,q.lc]), speciesOf(NEON).map(q=>[q.key,q.name,q.lc])])"""))
    ok([x[1] for x in a[0]]==['Ratoncito de queso','Gusanito de queso','Caracol de galleta'] and [x[0] for x in a[0]]==['luna#0','luna#1','luna#2'] and [x[1] for x in a[1]]==['Medusa de neón','Robotito de cable','Gatito de neón','Lucecitas pixel'] and a[1][3][0]=='neon#3',
       'Luna de queso: ratoncito, gusanito y caracol; Luna Neón: medusa, robotito, gatito y lucecitas (mismas claves del libro)', a)
    # 2. repartidas por toda la luna (en los 8 pedazos de la esfera) y de varios tamaños cada especie
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; for(const [P,dir] of [[MOON,new THREE.Vector3(.3,.9,.2).normalize()],[NEON,new THREE.Vector3(0,1,0)]]){ enterSpace('walk',{P, d:dir}); __run(1.5); const D=LC.D, n=speciesOf(P).length, r=[];
        for(let k=0;k<n;k++){ let c=0; const oc=new Set(), sz=new Set(); for(let i=0;i<D.N;i++){ if(D.kind[i]!==k) continue; c++; oc.add((D.pos[i*3]>0)+2*(D.pos[i*3+1]>0)+4*(D.pos[i*3+2]>0)); sz.add(LC_SIZES.findIndex(v=>Math.abs(D.size[i]/v-1)<.11)); } r.push([c>800, oc.size, sz.size>=3]); }
        o[P.key]=r; o[P.key+'_act']=[LC.act.size>0, LC.act.size<=lcMax(), (SURF.S.critters||[]).length]; exitSpace(true); __run(.5); } o.free=[LC.S, LC.act.size]; return o; })())"""))
    ok(all(x==[True,8,True] for x in a['luna']+a['neon']) and a['luna_act'][:2]==[True,True] and a['luna_act'][2]==0 and a['neon_act'][:2]==[True,True] and a['free']==[None,0],
       'repartidas por toda la superficie (los 8 pedazos), cada especie de varios tamaños; solo las cercanas tienen cuerpo; al irte se quitan', a)
    # 3. Luna de queso: el ratón corre a un hoyo y se esconde; el gusanito se mete y sale más allá; el caracol se esconde en su concha y sale cuando te alejas
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:MOON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(1.5);
      let c=__go(MOON,'raton'); o.raton=[!!c]; if(c){ o.raton.push(c.holes.length>0, LC.holes.count>0); c.st='walk'; c.hide=0; c.cool=0; __near(c,3); const st=new Set(); let hid=0; for(let i=0;i<120;i++){ __run(.05); st.add(c.st); hid=Math.max(hid,c.hide); } o.raton.push(st.has('run'), hid>=1); }
      c=__go(MOON,'gusano'); o.gusano=[!!c]; if(c){ c.st='walk'; c.hide=0; c.cool=0; const p0=c.o.position.clone(); __near(c,2.5); const st=new Set(); for(let i=0;i<90;i++){ __run(.05); st.add(c.st); } o.gusano.push(st.has('dig') && st.has('under'), c.o.position.distanceTo(p0)>3); }
      c=__go(MOON,'caracol'); o.caracol=[!!c]; if(c){ __near(c,2); __run(1.2); o.caracol.push(c.B.parts.soft.scale.y<.15); __far(c,30); __run(1.5); o.caracol.push(c.B.parts.soft.scale.y>.85); }
      return o; })())"""))
    ok(a['raton']==[True,True,True,True,True] and a['gusano']==[True,True,True] and a['caracol']==[True,True,True], 'Luna de queso: el ratón se esconde en su hoyo, el gusanito se mete y sale más allá, el caracol se esconde en su concha', a)
    # 3b. v315: la piel sigue unida a sus huesitos (si se funde en una pieza fija, la colita del ratoncito y las pancitas del gusanito dejan de moverse)
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; for(const [k,f] of [['raton',P=>[P.tail]],['gusano',P=>[P.head,...P.seg,...P.ant]]]){ const c=__go(MOON,k); if(!c){ o[k]=null; continue; } c.st='walk'; c.hide=0; c.cool=99; __far(c,12); let sk=null; c.B.o.traverse(m=>{ if(m.isSkinnedMesh) sk=m; });
        const L=f(c.B.parts), q0=L.map(b=>b.quaternion.clone()); const mv=()=>L.every((b,i)=>b.quaternion.angleTo(q0[i])>1e-3); for(let q=0;q<12;q++){ c.st='walk'; c.hide=0; __run(.35); if(mv()) break; }   // (a ratos se para: se le da tiempo)
        o[k]=[!!sk && L.every(b=>sk.skeleton.bones.includes(b)), mv()]; } return o; })())"""))
    ok(a['raton']==[True,True] and a['gusano']==[True,True], 'v315: la colita del ratoncito y las pancitas del gusanito mueven su piel', a)
    # 3c. v315: el caracol de queso fundido deja rastro y le caen gotitas; el rastro se seca y la lista no crece sin fin
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}, c=__go(MOON,'caracol'); c.st='walk'; c.hide=0; c.cool=99; __far(c,12); let g=0; __run(6,()=>{ g=Math.max(g,LC.qg.length); }); o.rastro=LC.qr.length; o.gotas=g; o.dibuja=Math.abs(LC.qR.count-LC.qr.length)<=2;   /* (en el último cuadro puede haber caído una manchita que todavía no se dibuja) */
      const v=LC.act; for(const x of v.values()) if(x.k==='caracol'){ x.st='shell'; } __far(c,60); LC.act=new Map(); LC.qT=1e9; __run(9); o.seco=LC.qr.length; LC.act=v; LC.qT=0; return o; })())"""))
    ok(a['rastro']>5 and a['gotas']>0 and a['dibuja'] and a['seco']==0, 'v315: el caracol de queso deja un rastro que se seca y le caen gotitas', a)
    # 4. ninguna atraviesa los adornos grandes (Luna de queso, 40 s caminando)
    a=json.loads(await ev("""JSON.stringify((()=>{ let bad=0, n=0; for(let r=0;r<4;r++){ __run(10); for(const c of LC.act.values()){ if(c.hide>.5) continue; n++; if(lcDecoHit(SURF.S,c.d,0)) bad++; } } const o={bad, n, dc:LC.dc.length/4}; exitSpace(true); __run(.5); return o; })())"""))
    ok(a['bad']==0 and a['n']>0 and a['dc']>0, 'Luna de queso: ninguna criatura queda adentro de un adorno grande', a)
    # 5. Luna Neón: la medusa te rodea, el robotito te mira y te sigue, el gatito te sigue, las lucecitas se dispersan y se juntan; hay gatitos en los techos
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:NEON, d:new THREE.Vector3(0,1,0)}); __run(1.5);
      let c=__go(NEON,'medusa'); o.medusa=[!!c]; if(c){ __near(c,8); const a0=c.d.clone(); let mx=0; for(let i=0;i<120;i++){ __run(.05); mx=Math.max(mx,c.o.position.distanceTo(SP.pos)); } o.medusa.push(c.o.position.distanceTo(SP.pos)<16, c.d.angleTo(a0)*SURF.S.R>2); }
      c=__go(NEON,'robot'); o.robot=[!!c]; if(c){ c.cool=0; __near(c,4); const st=new Set(); for(let i=0;i<60;i++){ __run(.05); st.add(c.st); } o.robot.push(st.has('look') && st.has('follow')); }
      c=__go(NEON,'gato'); o.gato=[!!c]; if(c){ c.cool=0; __near(c,6); const d0=c.o.position.distanceTo(SP.pos); __run(3); o.gato.push(c.st==='follow', c.o.position.distanceTo(SP.pos)<d0); }
      c=__go(NEON,'pixel'); o.pixel=[!!c]; if(c){ c.cool=0; __near(c,3); __run(.8); const s1=c.sp2; __far(c,40); __run(4); o.pixel.push(s1>2.5, c.sp2<1.6); }
      const D=LC.D; let ri=-1; for(let i=0;i<D.N;i++) if(D.roof[i]>=0){ ri=i; break; } const b=NB.L[D.roof[ri]]; SP.pos.copy(b.O).addScaledVector(b.n,b.N*NB_FH+20).addScaledVector(b.e1,25); LC.qT=0; __run(1); const rc=LC.act.get(ri); o.techo=[!!rc, rc?nbLocal(b,rc.o.position,new THREE.Vector3()).y>b.N*NB_FH-.5:false];
      return o; })())"""))
    ok(a['medusa']==[True,True,True] and a['robot']==[True,True] and a['gato']==[True,True,True] and a['pixel']==[True,True,True] and a['techo']==[True,True],
       'Luna Neón: la medusa te rodea, el robotito te mira y te sigue, el gatito te sigue, las lucecitas se dispersan y se juntan; gatitos en los techos', a)
    # 5b. (v298, idea de Roger) las lucecitas brillan y cambian de color; si te quedas quieto cerca se te pegan (aviso, brillas, tus amigos lo ven); al moverte se dispersan
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}, c=__go(NEON,'pixel'); o.c=!!c; if(!c) return o; const col0=c.B.parts.glow.geometry.attributes.color.getX(0); __run(.5); o.color=c.B.parts.glow.geometry.attributes.color.getX(0)!==col0;
      __near(c,5); c.cool=0; const p0=SP.pos.clone(); for(let i=0;i<150;i++){ SP.pos.copy(p0); spacePose(clock.elapsedTime,.05); __run(.05); }   /* (spacePose: tu peluche en su lugar; en el juego lo hace frame()) */ o.n=[c.n, c.B.parts.cube.count]; { const P=c.B.parts, M=new THREE.Matrix4(), pts=[]; for(let j=0;j<c.B.n;j++){ P.cube.getMatrixAt(j,M); pts.push(new THREE.Vector3().setFromMatrixPosition(M)); }
        const ctr=new THREE.Vector3(0,1.05,0), sz=.26*Math.min(c.s,.6); let mn=9; for(let a2=0;a2<pts.length;a2++) for(let b2=a2+1;b2<pts.length;b2++) mn=Math.min(mn,pts[a2].distanceTo(pts[b2]));
        o.cuerpo=[Math.max(...pts.map(q=>q.distanceTo(ctr)))<1.6, Math.min(...pts.map(q=>q.y))>.15, mn>=sz*.95]; }   // (medido sobre tu peluche: pegadas a él, del tobillo para arriba, sin encimarse)
      o.pega=[LC.stuck===c, ui('toast').textContent.includes('lucecitas pixel'), spacePresence().lp===c.n, !!(LC.halo&&LC.halo.visible), c.o.position.distanceTo(SP.pos)<3.5];
      const up=SP.pos.clone().sub(SURF.S.c).normalize(), t=new THREE.Vector3(1,0,0).addScaledVector(up,-up.x).normalize(); for(let i=0;i<10;i++){ SP.pos.addScaledVector(t,.2); __run(.05); } o.suelta=[LC.stuck, c.st, spacePresence().lp, !!(LC.halo&&LC.halo.visible)];
      onPeers({peers:[{peer:'X', presence:{p:[0,0,0], n:'Amigo', id:'~~ami1', sp:[2,SP.pos.x+3,SP.pos.y,SP.pos.z,1,0,0,up.x,up.y,up.z,'neon',0], lp:22}}]}); for(let i=0;i<10;i++){ __run(.05); updateRemotes(.05,clock.elapsedTime); updateSpaceRemotes(.05,clock.elapsedTime); }
      const r=[...mp.remotes.values()].find(r=>uidOf(r)==='~~ami1'), A=r&&LC.ra.get(r); o.amigo=[!!A, !!(A&&A.h.visible), !!(A&&A.B.o.visible), A?A.B.parts.cube.count:0];
      onPeers({peers:[{peer:'X', presence:{p:[0,0,0], n:'Amigo', id:'~~ami1', sp:[2,SP.pos.x+3,SP.pos.y,SP.pos.z,1,0,0,up.x,up.y,up.z,'neon',0], lp:null}}]}); for(let i=0;i<4;i++){ __run(.05); updateSpaceRemotes(.05,clock.elapsedTime); } o.amigoFin=LC.ra.size; onPeers({peers:[]}); __run(.2);
      { let low=9; for(let i=0;i<40;i++){ __run(.1); const S=SURF.S, P=c.B.parts, M=new THREE.Matrix4(); c.B.o.updateMatrixWorld(true); for(let j=0;j<c.B.n;j++){ P.cube.getMatrixAt(j,M); const q=new THREE.Vector3().setFromMatrixPosition(M).applyMatrix4(c.B.o.matrixWorld), d=q.clone().sub(S.c).normalize(); low=Math.min(low,q.distanceTo(S.c)-surfR(S,d)); } } o.suelo=low>0; }   // (libres: nunca bajo el suelo)
      return o; })())"""))
    ok(a['c'] and a['color'] and 15<=a['n'][0]<=25 and a['n'][0]==a['n'][1] and a['cuerpo']==[True,True,True] and a['suelo'] and a['pega']==[True,True,True,True,True] and a['suelta']==[None,'scatter',None,False] and a['amigo']==[True,True,True,22] and a['amigoFin']==0,
       'lucecitas: grupos de 15 a 25, cambian de color, nunca bajo el suelo; quieto cerca se te pegan de verdad (sobre tu peluche o encima de otra) (aviso, brillas, tus amigos lo ven); al moverte se dispersan', a)
    # 6. ninguna atraviesa los edificios (en una ciudad, 60 s)
    a=json.loads(await ev("""JSON.stringify((()=>{ const S=SURF.S; let bad=0, n=0, w=0; for(const C of NB.C.slice(0,3)){ SP.pos.copy(S.c).addScaledVector(C.d,surfR(S,C.d)+1); LC.qT=0; for(let r=0;r<4;r++){ __run(5); for(const c of LC.act.values()){ if(c.roof) continue; n++; if(c.k!=='medusa' && c.k!=='pixel') w++; if(nbBlocked(S,c.d,0)) bad++; } } } return {bad, n, w}; })())"""))
    ok(a['bad']==0 and a['n']>0, 'Luna Neón: ninguna criatura queda adentro de un edificio', a)
    # 7. el libro: dibujito propio y «de diminuta a gigante»; verla de cerca la anota
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}, sp=speciesOf(NEON)[1], cv=document.createElement('canvas'); cv.width=cv.height=128; drawSpecies(cv,sp,true); const px=cv.getContext('2d').getImageData(0,0,128,128).data; let n=0; for(let i=3;i<px.length;i+=4) if(px[i]>0) n++; o.px=n>800;
      speciesSeen.delete(sp.key); const c=__go(NEON,'robot'); if(c){ __near(c,4); __run(.5); } o.seen=speciesSeen.has(sp.key); o.txt=sp.desc+' · de diminuta a gigante'; exitSpace(true); __run(.5); return o; })())"""))
    ok(a['px'] and a['seen'], 'libro: cada criatura tiene su dibujito; al verla de cerca queda anotada', a)
    # 8. en inglés
    a=json.loads(await ev("""JSON.stringify((()=>{ I18N.set('en'); const r=[txl('Ratoncito de queso'), txl('Lucecitas pixel'), txl('Te mira, parpadea y te sigue unos pasos · de diminuta a gigante'), txl('✨ ¡Las lucecitas pixel se te pegaron!')]; I18N.set('es'); return r; })())"""))
    ok(a==['Cheese mouse','Pixel lights','Looks at you, blinks and follows you a few steps · from tiny to giant','✨ The pixel lights stuck to you!'], 'en inglés', a)
    e=[x for x in errs if 'Failed to load resource' not in x and 'GPU stall' not in x]
    ok(not e, 'sin errores', e[:3])
    print('RESUMEN', sum(RES), '/', len(RES))
    # v315: las tres de la Luna Neón mueven su piel (huesitos o tarjeta de video) y el robotito cambia su pantallita al seguirte
    a=json.loads(await ev("""JSON.stringify((()=>{ const o={}; enterSpace('walk',{P:NEON, d:new THREE.Vector3(.3,.9,.2).normalize()}); __run(1.5);
      for(const k of ['robot','gato']){ const c=__go(NEON,k); if(!c){ o[k]=null; continue; } c.st='walk'; c.cool=99; __far(c,12); let sk=null; c.B.o.traverse(m=>{ if(m.isSkinnedMesh) sk=m; }); const B=sk?sk.skeleton.bones:[], q0=B.map(b=>b.quaternion.clone()), p0=B.map(b=>b.position.clone()), mv=()=>B.filter((b,i)=>b.quaternion.angleTo(q0[i])>1e-3 || b.position.distanceTo(p0[i])>1e-3).length>=5; for(let q=0;q<12;q++){ c.st='walk'; __run(.4); if(mv()) break; }   // (a ratos se paran a mirar: se le da tiempo)
        o[k]=[!!sk && sk.parent!==null, mv()]; if(k==='robot'){ const a0=c.B.parts.pan.map; c.st='follow'; c.stT=9; __near(c,5); __run(.8); o.pan=c.B.parts.pan.map===nnPant().am && a0!==nnPant().am; } }
      { const c=__go(NEON,'medusa'), u=c&&c.B.nU, t0=u?u.uT.value:0; __run(.4); o.medusa=!!u && u.uT.value>t0+.2 && c.B.cv===c.v; } __draw(); return o; })())"""))
    ok(a['robot']==[True,True] and a['gato']==[True,True] and a['pan'] and a['medusa'], 'v315: medusa, robotito y gatito de neón se mueven, y al robotito le sale un corazón al seguirte', a)
    await b.close()
asyncio.run(m())
