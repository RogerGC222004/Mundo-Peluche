# v316 (Roger: «cuando caminas por un planeta vas inclinado»): de cerca, la forma del planeta ya no inclina el suelo; desde el espacio se ve igual; al entrar y salir
# de la atmósfera conservas tu altura y el cambio pasa con la pantalla tapada; los lagos quedan nivelados y a tus amigos los ves donde están
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
INI=r"""window.QQ=(()=>{ const V={}; for(let r=1;r<=6;r++) for(let i=-r;i<=r;i++) for(let j=-r;j<=r;j++) for(let k=-r;k<=r;k++){ const q=planetAt(i,j,k); if(q){ const L=V[q.shape]||(V[q.shape]=[]); if(L.length<3) L.push(q); } } return V; })(); window.paso=(n,dt=1/30)=>{ for(let i=0;i<n;i++) update(dt,clock.elapsedTime+=dt); }; 1"""
SUE=r"""(()=>{ const R=rngOf(5), d=new THREE.Vector3(), o={}; const ang=(S,f,h)=>{ const t1=new THREE.Vector3(1,0,0); if(Math.abs(d.x)>.8) t1.set(0,1,0); t1.addScaledVector(d,-t1.dot(d)).normalize(); const t2=new THREE.Vector3().crossVectors(d,t1), p=(x,y)=>f(S,new THREE.Vector3().copy(d).addScaledVector(t1,x/S.R).addScaledVector(t2,y/S.R).normalize()); return Math.atan(Math.hypot(p(h,0)-p(-h,0),p(0,h)-p(0,-h))/(2*h))*57.3; };
 for(const s in QQ){ const A=[], B=[]; for(const P of QQ[s]){ const S=makeSurf(P); for(let i=0;i<150;i++){ d.set(R()-.5,R()-.5,R()-.5).normalize(); const l=liquidR(S,d); if(l>surfSR(S,d)+1) B.push(ang(S,(q,e)=>liquidR(q,e),20)); else A.push(ang(S,surfSR,20)); } } A.sort((a,b)=>a-b); B.sort((a,b)=>a-b); o[s]=[+A[A.length>>1].toFixed(1), B.length?+B[B.length>>1].toFixed(1):0]; } return JSON.stringify(o); })()"""
VIA=r"""(async()=>{ const out=[]; for(const s of ['cubo','cacahuate','estrella','gota']){ const P=QQ[s].find(q=>q.R<30000)||QQ[s][0]; surfPrep(P); if(SP.on) exitSpace(true); setCam('third'); const d=new THREE.Vector3(.55,.6,.58).normalize(), r0=surfR(P,d); enterSpace('fly',{noFade:1,at:P.c.clone().addScaledVector(d,r0+P.atmH+250),dir:d.clone().negate(),speed:200}); const o={s, forma:Math.round(r0-P.R)}; let ant=null, salto=0, visto=0, n=0, ent=0; const cam=new THREE.Vector3();
  const mira=()=>{ const a=SURF.on?altOf(SURF.S,SP.pos):altOf(P,SP.pos); cam.copy(camera.position).sub(SP.pos); if(ant!==null){ salto=Math.max(salto,Math.abs(a-ant)); if(ATM.k<.99) visto=Math.max(visto,Math.abs(SP.pos.clone().sub(P.c).length()-window.rA)); } window.rA=SP.pos.clone().sub(P.c).length(); ant=a; return a; };
  let sur=false; for(;n<900;n++){ touchHold.up=!SURF.on; paso(1); const a=mira(); if(SURF.on&&!sur){ sur=true; ent=Math.round(a); o.camCerca=Math.round(camera.position.distanceTo(SP.pos)); } if(sur&&ATM.ph==='') break; if(n%30===0) await new Promise(r=>setTimeout(r,0)); } o.entra=[sur,ent,Math.round(P.atmH)];
  SP.q.setFromUnitVectors(_y1,SP.pos.clone().sub(P.c).normalize()); let sal=false, vuelve=0; for(let i=0;i<1500;i++){ touchHold.up=true; paso(1); mira(); if(!SURF.on&&!sal){ sal=true; o.sale=Math.round(altOf(P,SP.pos)); } if(sal&&SURF.on) vuelve++; if(sal&&ATM.ph===''&&i%5===0) break; if(i%30===0) await new Promise(r=>setTimeout(r,0)); } touchHold.up=false; o.salto=Math.round(salto); o.visto=Math.round(visto); o.vuelve=vuelve; o.salio=sal; out.push(o); } return JSON.stringify(out); })()"""
AMI=r"""(()=>{ const P=QQ.cubo[0]; if(SP.on) exitSpace(true); enterSpace('walk',{P,d:new THREE.Vector3(.55,.6,.58).normalize(),noFade:1}); setCam('third'); paso(90); const o={}, S=SURF.S, yo=SP.pos.clone(); const m=spacePresence().sp, r0=new THREE.Vector3(m[1],m[2],m[3]); o.manda=+(r0.distanceTo(P.c)-surfBase(P,r0.clone().sub(P.c).normalize())).toFixed(1); o.piso=+(yo.distanceTo(P.c)-surfBase(S,yo.clone().sub(P.c).normalize())).toFixed(1); o.ida=+suAfin(r0.clone(),1).distanceTo(yo).toFixed(2); o.cambio=Math.round(r0.distanceTo(yo));
 const d=yo.clone().sub(P.c).normalize(), up=SP.up; o.arriba=+(up.angleTo(d)*57.3).toFixed(2); // un amigo junto a mí
 const dd=d.clone().addScaledVector(SP.face,6/P.R).normalize(), am=P.c.clone().addScaledVector(dd,surfR(S,dd)), en=suAfin(am.clone(),-1); const r={sp:[2,en.x,en.y,en.z,m[4],m[5],m[6],m[7],m[8],m[9],P.key,0], obj:new THREE.Group(), label:{visible:true}, spPos:null}; const v=suAfin(new THREE.Vector3(en.x,en.y,en.z),1); o.amigo=+v.distanceTo(am).toFixed(2); exitSpace(true); return JSON.stringify(o); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1"); await ev(INI)
    s=json.loads(await ev(SUE)); ok(len(s)>=11 and all(v[0]<13 for v in s.values()),'en todas las formas el suelo queda derecho (grados)',{k:v[0] for k,v in s.items()}); ok(all(v[1]<5 for v in s.values()),'y los lagos, nivelados',{k:v[1] for k,v in s.items()})
    g=await ev("(()=>{ const P=QQ.cubo[0], g=planetGeo(P,40,28).attributes.position; let a=1e9,b=0; for(let i=0;i<g.count;i++){ const r=Math.hypot(g.getX(i),g.getY(i),g.getZ(i)); a=Math.min(a,r); b=Math.max(b,r); } return +(b/a).toFixed(2); })()"); ok(g>1.25,'desde el espacio el cubo sigue siendo cubo',g)
    v=json.loads(await ev(VIA)); ok(all(q['entra'][0] and abs(q['entra'][1]-q['entra'][2])<q['entra'][2]*.35 and q['camCerca']<120 for q in v),'al entrar a la atmósfera conservas tu altura y tu cámara',[(q['s'],q['forma'],q['entra'],q['camCerca']) for q in v])
    ok(all(q['salio'] and q['vuelve']==0 for q in v),'al salir ya no vuelves a entrar solo',[(q['s'],q.get('sale'),q['vuelve']) for q in v]); ok(all(q['visto']<60 for q in v),'el cambio pasa con la pantalla tapada',[(q['s'],q['visto'],q['salto']) for q in v])
    a=json.loads(await ev(AMI)); ok(a['ida']<.5 and a['amigo']<.05 and abs(a['manda']-a['piso'])<1 and a['cambio']>50,'los amigos: se manda la altura del espacio y cada quien la acomoda',a); ok(a['arriba']<.1,'estás derecho',a['arriba']); ok(not errs,'sin errores',errs[:3])
    print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
