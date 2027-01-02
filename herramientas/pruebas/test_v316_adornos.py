# v316: los adornos con detalle de los planetas (taller AD). Cada molde está completo por los dos lados del cambio (cerca y lejos con la misma forma), van en rinconcitos sin
# encimarse, sobre el suelo y fuera del agua, en el mismo lugar con cualquier calidad, siempre se ve uno (y solo uno) de los dos dibujos, chocan, te subes, y al salir se sueltan.
import re, asyncio, os, json, re
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
PRE=re.search(r'PRE=r"""(.*?)"""',open('test_v315_solidos.py').read(),re.S).group(1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
MOL=r"""(()=>{ const o={}; for(const t in AD) for(const k in AD[t].m){ const m=adMolde(t,k,1), a=m.G[1], b=m.G[0], P=a.attributes.position.array, N=a.attributes.normal, I=a.index.array; const caja=(P,T=[1e9,1e9,1e9],H=[-1e9,-1e9,-1e9])=>{ for(let i=0;i<P.length;i++){ T[i%3]=Math.min(T[i%3],P[i]); H[i%3]=Math.max(H[i%3],P[i]); } return H.map((v,j)=>v-T[j]); }, A=caja(P), B=caja(b.P);
   let nan=0, mal=0; for(const v of P) if(v!==v) nan++; for(const v of b.P) if(v!==v) nan++; for(let i=0;i<I.length;i+=3){ const [x,y,z]=[I[i]*3,I[i+1]*3,I[i+2]*3], u=[0,1,2].map(j=>P[y+j]-P[x+j]), v=[0,1,2].map(j=>P[z+j]-P[x+j]), c=pzX(u,v), n=[0,1,2].map(j=>[I[i],I[i+1],I[i+2]].reduce((s,q)=>s+N.array[q*4+j],0)); if(c[0]*n[0]+c[1]*n[1]+c[2]*n[2]<-1e-6) mal++; }
   // lo sólido es la forma del dibujo: las orillas del dibujo (hasta 2 m de alto) no se salen de lo sólido, y lo sólido no se sale del dibujo
   let sale=0; if(m.S.length){ const L=adCuerpo(m,1).children.map(q=>{ q.updateMatrixWorld(true); return [solForma(q.geometry,q.scale),new THREE.Matrix4().compose(q.position,q.quaternion,new THREE.Vector3(1,1,1)).invert()]; }), v=new THREE.Vector3(); let n=0, F=P; if(ADV[t+'.'+k]){ const Q=adNuevo(1); Q.cl=m.cl; deUna(adYa(ADV[t+'.'+k](Q))); F=Q.P; }   /* (v321: los detalles sueltos del pie —pasto, migajas, conchitas— no chocan) */ for(let i=0;i<F.length;i+=3){ if(F[i+1]<.05||F[i+1]>2) continue; n++; let d=9; for(const [f,M] of L){ v.set(F[i],F[i+1],F[i+2]).applyMatrix4(M); d=Math.min(d,solDist(f[0],f[1],f[2],f[3],f[4],v.x-f[5],v.y-f[6],v.z-f[7])); } if(d>.4) sale++; } sale=sale/Math.max(1,n); }
   o[t+'.'+k]={cl:m.cl,cerca:I.length/3,lejos:b.I.length/3,nan,mal,alto:+(B[1]/A[1]).toFixed(2),ancho:+(Math.max(B[0],B[2])/Math.max(A[0],A[2])).toFixed(2),sale:+sale.toFixed(3),sol:m.S.length}; } return JSON.stringify(o); })()"""
LUG=r"""(()=>{ const P=('%s'==='neon'?NEON:__tipo('%s')), S=__en(P), o={n:0,cuadros:0,agua:0,aire:0,enc:0,lej:0,k:{}}, L=[]; const d0=SP.pos.clone().sub(S.c).normalize(); for(const n of QT.live) if(n.ads){ o.cuadros++; for(const e of n.ads){ const p=e.p.clone().add(n.solP), d=p.clone().sub(S.c), r=d.length(); d.normalize(); o.n++; o.k[e.k]=(o.k[e.k]||0)+1; const m=surfMalla(S,d), g=m===m?m:surfSR(S,d), a=sobrePiso(S,p,arribaDe(S,d,new THREE.Vector3())); if(g<liquidR(S,d)-.6) o.agua++; if(a>.12 || a<-3.5) o.aire++; L.push([e.k,p,adMolde(S.type,e.k,0).r*e.s,adMolde(S.type,e.k,0).cl,e]); } }
   for(let i=0;i<L.length;i++) for(let j=i+1;j<Math.min(L.length,i+14);j++) if(L[i][3]!=='c'&&L[j][3]!=='c'&&L[i][1].distanceTo(L[j][1])<(L[i][2]+L[j][2])*.9) o.enc++;
   // los de un pedazo fijo del planeta: iguales con cualquier calidad
   o.firma=L.filter(e=>e[1].distanceTo(S.c.clone().addScaledVector(d0,S.R))<P.R*2 && Math.acos(Math.min(1,e[1].clone().sub(S.c).normalize().dot(d0)))*S.R<150).map(e=>(Math.acos(Math.min(1,e[1].clone().sub(S.c).normalize().dot(d0)))*S.R<130?'':'~')+e[0]+Math.round(e[1].clone().sub(S.c).normalize().x*S.R*2)/2+','+Math.round(e[1].clone().sub(S.c).normalize().z*S.R*2)/2+','+e[4].s.toFixed(3)).sort(); return JSON.stringify(o); })()"""
CER=r"""(()=>{ const S=SURF.S, o={}; { let b=null, bd=1e9; for(const n of QT.live) if(n.ads) for(const e of n.ads) if(e.f>1){ const p=e.p.clone().add(n.solP), d=p.distanceTo(SP.pos); if(d<bd){ bd=d; b=p; } } const u=b.clone().sub(S.c).normalize(), a=new THREE.Vector3(1,0,0).addScaledVector(u,-u.x).normalize(); const d=b.addScaledVector(a,9).sub(S.c).normalize(); SP.pos.copy(S.c).addScaledVector(d,surfR(S,d)); } __run(.5); for(let i=0;i<4;i++){ qtSync(camera.position,6000); __run(.1); } ADN.v=-1; adTick(.01); const w=ADN.U.uD.value, c=camera.position; let falta=0, hay=0; const pos=new Set(); for(const q of ADN.im.values()) if(q.im.visible){ const M=q.im.instanceMatrix.array; for(let i=0;i<q.im.count;i++) pos.add(q.m.k+[12,13,14].map((j,x)=>Math.round((M[i*16+j]+q.im.position.getComponent(x))*2)).join()); }
   for(const n of QT.shown) if(n.ads) for(const e of n.ads){ const p=e.p.clone().add(n.solP), d=p.distanceTo(c); if(d>=w*e.f) continue; hay++; const k=e.k+[0,1,2].map(x=>Math.round(p.getComponent(x)*2)).join(); if(!pos.has(k)){ let v=false; for(let a=-1;a<2&&!v;a++) for(let b=-1;b<2&&!v;b++) for(let g=-1;g<2&&!v;g++) v=pos.has(e.k+[a,b,g].map((q,x)=>Math.round(p.getComponent(x)*2)+q).join()); if(!v) falta++; } }
   o.hay=hay; o.falta=falta; o.copias=[...ADN.im.values()].reduce((s,q)=>s+q.im.count,0); o.tri=[...ADN.im.values()].reduce((s,q)=>s+q.im.count*q.im.geometry.index.count/3,0); const t0=performance.now(); for(let i=0;i<50;i++){ ADN.v=-1; adTick(.01); } o.ms=+((performance.now()-t0)/50).toFixed(3);
   // las hojitas y lo chiquito tienen su pieza aparte; lo de lejos y lo de cerca usan la misma cuenta (uD)
   o.lejos=[...QT.shown].filter(n=>n.ads&&n.ads.length).every(n=>n.m.slice(n.nd).some(m=>m.geometry.attributes.aO)); return JSON.stringify(o); })()"""
SUB=r"""(()=>{ const S=SURF.S, o={}; const ve=(k,h)=>{ let b=null, bd=1e9; for(const n of QT.live) if(n.ads&&n.solA) for(const e of n.ads) if(e.k===k){ const p=e.p.clone().add(n.solP), d=p.distanceTo(SP.pos); if(d<bd){ bd=d; b=[p,e]; } } if(!b) return null; const [p,e]=b, u=arribaEn(S,p,new THREE.Vector3()); SP.pos.copy(p).addScaledVector(u,h*e.s); SOL.h=0; __run(.1); for(let i=0;i<4;i++){ qtSync(camera.position,6000); __run(.1); } SP.pos.copy(p).addScaledVector(u,h*e.s); SP.hv=0; SP.vy=0; SP.vel.set(0,0,0); SOL.t=0; stick.x=stick.y=0; __run(2.5); const q=SP.pos.clone().sub(p); return [+(q.dot(u)/e.s).toFixed(2),+q.addScaledVector(u,-q.dot(u)).length().toFixed(2)]; }; for(const [k,h] of %s) o[k]=ve(k,h); return JSON.stringify(o); })()"""
# (v320: si caes en un claro, junto a un lugar o a lo enorme, se prueba en otro lado)
AND=r"""(()=>{ const P0='%s'==='neon'?NEON:__tipo('%s'); let S, L=[]; for(const d of [[.3,.5,.8],[.8,.4,.3],[-.4,.7,.5],[.1,-.6,.8]]){ S=__en(P0,dryNear(P0,new THREE.Vector3(...d).normalize()).clone()); L=__props(S,60); if(L.length>3) break; } const r={n:L.length,pr:0,den:0}; for(const o of L) for(const [a,v,dt] of [[.3,1,.05],[2.4,1,.1]]){ const q=__va(S,o,a,v,dt,3); if(!q) continue; r.pr++; if(q.min<.1) r.den++; } return JSON.stringify(r); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"])
    async def abre(q):
      pg=await b.new_page(viewport={"width":876,"height":393}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda c: errs.append(c.text) if c.type=='warning' and 'adornos' in c.text else None)
      await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'%s', qDef:1, hints:false, weather:false}));"%q)
      async def route(r):
        if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
        elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
        else: await r.abort()
      await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
      ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
      await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1"); await ev(PRE)
      async def j(s): return json.loads(await ev(s))
      return pg,ev,j,errs
    pg,ev,j,errs=await abre('low')
    a=await j(MOL); tipos=sorted({k.split('.')[0] for k in a if not k.startswith('d_')});   # (los d_… son los de adentro de los planetas: aquí solo se revisan sus moldes; sus lugares, en test_secreto_sabores)
    tipos=[t for t in tipos if t in os.environ['TIPOS'].split(',')] if os.environ.get('TIPOS') else tipos   # (TIPOS=pastel,bosque para revisar solo esos)
    ok(all(sum(k.startswith(t+'.') for k in a)>=8 for t in tipos), 'cada planeta nuevo trae 8 adornos distintos o más', {t:sum(k.startswith(t+'.') for k in a) for t in tipos})
    ok(all(v['nan']==0 and v['mal']<=max(6,v['cerca']*.1) for v in a.values()), 'sin caras volteadas ni números rotos', {k:v['mal'] for k,v in a.items() if v['mal']>max(6,v['cerca']*.1)})
    ok(all(v['cerca']<={'g':4800,'m':2500,'c':1200}[v['cl']] and v['lejos']<={'g':1000,'m':600,'c':100}[v['cl']] for v in a.values()), 'el detallado y el sencillo pesan lo previsto', {k:[v['cl'],v['cerca'],v['lejos']] for k,v in a.items() if not(v['cerca']<={'g':4800,'m':2500,'c':1200}[v['cl']] and v['lejos']<={'g':1000,'m':600,'c':100}[v['cl']])})
    ok(all((.12 if v['cl']=='c' else .6)<v['alto']<1.4 and (.3 if v['cl']=='c' else .6)<v['ancho']<1.3 for v in a.values()), 'de lejos tienen la misma forma', {k:[v['alto'],v['ancho']] for k,v in a.items() if not((.12 if v['cl']=='c' else .6)<v['alto']<1.4 and (.3 if v['cl']=='c' else .6)<v['ancho']<1.3)})
    SUAVE={'sandia.mata','tela.alfiletero','tela.estambre','flores.girasol','pantano.sauce','pantano.hongoP','playa.sombrilla','nubes.lluvia','luciernagas.arbolLuz','luciernagas.hongoL','neon.palmeraN'}   # (sus hojas, alfileres, ramitas, toalla… se atraviesan a propósito)
    ok(all(v['sale']<.3 for k,v in a.items() if k not in SUAVE), 'lo sólido es la forma del dibujo', {k:v['sale'] for k,v in a.items() if v['sale']>=.3})
    fir={}
    for t in tipos:
      a=await j(LUG%(t,t)); fir[t]=a.pop('firma'); ok(a['n']>300 and a['agua']<=a['n']*.002 and a['aire']<=a['n']*.0005, t+': sobre el suelo, ninguno en el aire ni en el agua', a); ok(a['enc']<=a['n']*.004, t+': no se enciman', a['enc'])
      c=await j(CER); ok(c['falta']==0 and c['hay']>0 and c['lejos'] and c['ms']<4, t+': todo lo que tienes cerca sale con detalle', c)
      s=await j(SUB%json.dumps({'pastel':[['pastelote',6],['dona',2.5],['macarrones',3]],'bosque':[['tocon',2.5],['tronco',2.5]],'queso':[['rueda',3],['cunaG',4]],'tela':[['cojines',4.5]],'galleta':[['torre',5]]}.get(t,[]))); esp={'pastelote':1.2,'dona':.5,'macarrones':1.3,'tocon':.7,'tronco':.85,'rueda':.9,'cunaG':1.7,'cojines':2,'torre':2}
      ok(all(v and v[0]>esp[k] for k,v in s.items()), t+': te paras encima', s)
      s=await j(AND%(t,t)); ok(s['pr']>3 and s['den']<=s['pr']*.03, t+': caminando no los atraviesas', s)
    g=await ev("(()=>{ exitSpace(true); __run(.3); adTick(.01); return [ADN.im.size,ADN.mol.size,spaceScene.children.filter(c=>c.isInstancedMesh&&c.geometry.attributes.iT).length].join(); })()"); ok(g=='0,0,0','al salir del planeta se sueltan',g)
    ok(not errs,'sin errores',errs[:3]); await pg.close()
    pg,ev,j,errs=await abre('max')
    for t in tipos:   # ('~' = en la orilla del círculo: puede quedar adentro o afuera según dónde se paró el avatar; los de en medio deben estar todos en las dos)
      a=await j(LUG%(t,t)); f=a['firma']; g=fir[t]
      def P(x): k=re.match(r"(~?)([A-Za-z_]+?)(-?[\d.]+),(-?[\d.]+),([\d.]+)$",x); return k and (k[1],k[2],float(k[3]),float(k[4]),k[5])
      F=[P(x) for x in f]; G=[P(x) for x in g]; hay=lambda x,L: any(y[1]==x[1] and y[4]==x[4] and abs(y[2]-x[2])<=1 and abs(y[3]-x[3])<=1 for y in L); fa=[x[1:] for x in F if x[0]!='~' and not hay(x,G)]+[x[1:] for x in G if x[0]!='~' and not hay(x,F)]
      ok(len(f)>5 and len(fa)<=len(f)*.01, t+': los mismos en el mismo lugar con otra calidad', [len(g),len(f),len(fa),fa[:9]])
    ok(not errs,'sin errores (Máxima)',errs[:3]); await b.close()
  print(sum(RES),'de',len(RES))
asyncio.run(m())
