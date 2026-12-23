# v316 ronda 2 (idea de Roger): las criaturas de planetas y lunas se mueven de forma natural: se paran y miran, no se voltean de golpe, el pie que pisa no resbala,
# el paso depende del largo de sus patas, y la piel (con cualquier pieza) se tuerce sin estirarse feo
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
PLANETAS=r"""(async()=>{ const out={}; const DT=1/30, run=n=>{ for(let i=0;i<n;i++){ const t=(clock.elapsedTime+=DT); update(DT,t); } };
  enterSpace('walk',{P:MOON,d:new THREE.Vector3(.3,.9,.2).normalize()}); run(10); exitSpace(true); run(3);
  const Ps=[...planets.values()].filter(P=>P&&!P.home&&!LC_SP[P.key]&&P.R>70&&!P.ast); out.n=Ps.length;
  const st={}; let malos=0;
  for(const P of Ps.slice(0,window.__np||4)){ enterSpace('walk',{P,d:new THREE.Vector3(.3,.8,.5).normalize()}); let q=0; run(20); while(SURF.S&&SURF.S.crCola&&SURF.S.crCola.length&&q++<200) run(2); const S=SURF.S, C=S.critters; const rec=new Map(C.map(c=>[c,{par:0,and:0,gir:0,mxom:0,slip:0,sn:0,dist:0,salto:0,hz:0,f0:c.an?c.an.f:0}]));
    const pie=(c,fx)=>{ // dónde está el pie que pisa (en el mundo) según las mismas cuentas de la tarjeta de video
      const U=c.M.u, A=c.M.an, P1=U.uP.value, Q=U.uQ.value; const f=((P1.x+fx)%1+1)%1; if(f>=Q.y) return null; const p=1-2*f/Q.y, a=p*P1.w, X=(A.k==='uno'?0:(fx?1:-1))*A.rf, Z=0; const x=X*Math.cos(a)+Z*Math.sin(a)+p*P1.y, z=-X*Math.sin(a)+Z*Math.cos(a)+p*P1.z; return [x*c.s,z*c.s,f]; };
    const last=new Map(); for(let i=0;i<30*40;i++){ run(1); for(const c of C){ const r=rec.get(c); if(!r||!c.hq||!c.an||c.jefe&&0) continue; if(c.v<.02) r.par++; else r.and++; r.mxom=Math.max(r.mxom,Math.abs(c.an.om)); if(r.lh){ const d=Math.acos(Math.min(1,Math.max(-1,r.lh.dot(c.hd)))); if(d>.35 && c.dp2 && c.dp2.distanceTo(c.d)*S.R<1) r.salto++; } /* (si reapareció en otro lugar no cuenta) */ (r.lh||(r.lh=new THREE.Vector3())).copy(c.hd);
        if(c.M.an.k==='patas'&&!c.swim||c.M.an.k==='uno'){ const x=new THREE.Vector3().crossVectors(c.d,c.hd); for(const fx of (c.M.an.k==='uno'?[0]:[0,.5])){ const q=pie(c,fx), k=fx?'b':'a', L=last.get(c)||last.set(c,{}).get(c); if(q){ const u=S.nv?c.up.clone():c.d.clone(), hz=new THREE.Vector3(0,0,1).applyQuaternion(c.o.quaternion), hx=x.crossVectors(u,hz), w=c.d.clone().multiplyScalar(S.nv?surfR(S,c.d):S.R).addScaledVector(hx,q[0]).addScaledVector(hz,q[1]); /* v316: en el planeta con su forma de verdad (cubo, huevo…), no en una bola */ if(L[k]&&L[k].f<q[2]&&L[k].key===c.sp.key){ const dv=w.clone().sub(L[k].w), sl=dv.addScaledVector(u,-dv.dot(u)).length(); /* (a lo largo del suelo: que la loma suba bajo su cuerpo no es resbalar) */ if(sl<1){ r.slip+=sl; r.sn++; } } L[k]={w,f:q[2],key:c.sp.key}; } else L[k]=null; } }
        if(c.dp2){ const dd=c.dp2.distanceTo(c.d)*S.R; if(dd<1) r.dist+=dd; else r.sn+=0; } (c.dp2||(c.dp2=new THREE.Vector3())).copy(c.d); } }
    for(const [c,r] of rec){ const k=c.M.an.k+' '+c.sp.shape, o=st[k]||(st[k]={n:0,par:0,and:0,om:0,salto:0,slip:0,dist:0,hz:0}); o.n++; o.par+=r.par; o.and+=r.and; o.om=Math.max(o.om,r.mxom); o.salto+=r.salto; o.slip+=r.slip; o.dist+=r.dist; o.hz+=(c.an.f-r.f0); }
    exitSpace(true); run(3); }
  for(const k in st){ const o=st[k]; st[k]={n:o.n, parada:+(o.par/(o.par+o.and)).toFixed(2), giroMax:+o.om.toFixed(1), volteos:o.salto, resbala:+(o.slip/Math.max(.1,o.dist)).toFixed(3), avanza:+(o.dist/o.n).toFixed(1), pasosSeg:+(o.hz/o.n/40).toFixed(2)}; } out.st=st; return JSON.stringify(out); })()"""
LUNAS=r"""(async()=>{ const out={}; const DT=1/30, run=n=>{ for(let i=0;i<n;i++){ const t=(clock.elapsedTime+=DT); update(DT,t); } };
 for(const P of [MOON,NEON]){ const st={}; for(let rep=0;rep<3;rep++){ enterSpace('walk',{P,d:new THREE.Vector3(.3+rep*.5,.9,.2-rep).normalize()}); run(30); const S=SURF.S; const R=new Map(), v=new THREE.Vector3(), L={raton:['pata_del_d','pata_tras_d'],gato:['pata_del_d','pata_tras_d'],robot:['pie_d','pie_i']}; const base=SP.pos.clone();
   for(let i=0;i<30*40;i++){ SP.vel.set(0,0,0); LC.still=0; run(1); for(const [id,c] of LC.act){ if(c.k==='pixel') continue; if(c.hide>.5){ const q=R.get(id); if(q) q.f=q.p=null; continue; } let r=R.get(id); if(!r) R.set(id,r={k:c.k+(c.roof?' techo':''),par:0,and:0,om:0,salto:0,slip:0,dist:0,pas:0}); const f=new THREE.Vector3(0,0,1).applyQuaternion(c.o.quaternion); if(r.f){ const a=f.angleTo(r.f); if(a>.4) r.salto++; r.om=Math.max(r.om,a/DT); } r.f=f; const v0=c.v||0; if(v0<.03) r.par++; else r.and++; if(r.p){ const d=r.p.distanceTo(c.o.position); if(d<1){ r.dist+=d; } } r.p=c.o.position.clone();
       const B=c.B.parts.b||(c.B.parts.an&&c.B.parts.an.sk.b); if(B&&L[c.k]&&!(c.hide>0)){ c.o.updateMatrixWorld(true); (r.w||(r.w={})); const an=c.an; L[c.k].forEach((n,j)=>{ const fx=c.k==='robot'?j*.5:c.k==='gato'?(j?.55:0):(j?.5+(an.be<.52?.25:0):0); const fz=((an.f+fx)%1+1)%1; const w=v.set(0,c.k==='robot'?0:-.22,0).applyMatrix4(B[n].matrixWorld).clone(); const q=r.w[n]; if(fz<an.be&&q&&q.f<fz) { const sl=q.w.distanceTo(w); if(sl<1) r.slip+=sl/2; } r.w[n]={f:fz<an.be?fz:9,w}; }); } } }
   for(const r of R.values()){ const o=st[r.k]||(st[r.k]={n:0,par:0,and:0,om:0,salto:0,slip:0,dist:0}); o.n++; for(const k of ['par','and','salto','slip','dist']) o[k]+=r[k]; o.om=Math.max(o.om,r.om); } exitSpace(true); run(5); }
  for(const k in st){ const o=st[k]; out[k]={n:o.n,parada:+(o.par/(o.par+o.and)).toFixed(2),giroMax:+o.om.toFixed(1),volteos:o.salto,resbala:+(o.slip/Math.max(.1,o.dist)).toFixed(2),avanza:+(o.dist/o.n).toFixed(1)}; } }
 return JSON.stringify(out); })()"""
ESTIRA=r"""(async(desde,hasta)=>{ const F=Object.keys(CR_FORMA).slice(desde,hasta), P=[['cab',['orejas','caidas','osito','murci','antenas','una','espiral','cuernos','borrego','uno','venado','brote','copete','gorro']],['esp',CR_ESP],['cola',CR_COLA],['bra',CR_BRA.slice(1)],['pie',CR_PIE.slice(1)],['det',['cachetes','melena']],['ojo',['palitos']]], out=[]; let n=0;
 const def=(g,A,u,i,o)=>{ const p=g.attributes.position, M=g.attributes.aM, C=g.attributes.aC, G=g.attributes.aG; let x=p.getX(i), y=p.getY(i), z=p.getZ(i); const t=M.getX(i), w=M.getZ(i); let lw=0; const cx=C.getX(i), cy=C.getY(i), cz=C.getZ(i);
   if(t>.5&&t<1.5){ lw=w; const f=((u.f+M.getY(i)*.1591549)%1+1)%1; let q,l=0; if(f<u.be) q=1-2*f/u.be; else { const h=Math.PI*(f-u.be)/(1-u.be); q=-Math.cos(h); l=Math.sin(h); } const a=q*u.th*w, X=x*Math.cos(a)+z*Math.sin(a), Z=-x*Math.sin(a)+z*Math.cos(a); x=X+q*u.ax*w; z=Z+q*u.az*w; y+=l*u.li*w; }
   else if(t>5.5&&t<6.5){ const a=(.3+u.lag)*w; const qx=x-cx, qz=z-cz; x=cx+qx*Math.cos(a)+qz*Math.sin(a); z=cz-qx*Math.sin(a)+qz*Math.cos(a); } else if(t>4.5&&t<5.5) x+=u.lag*.55*w*Math.abs(y-cy);
   x+=u.sx*G.getW(i); z+=u.sz*G.getW(i); { const a=u.tw*G.getZ(i)*(1-lw), X=x*Math.cos(a)+z*Math.sin(a); z=-x*Math.sin(a)+z*Math.cos(a); x=X; } if(Math.abs(u.ka)>.002){ const za=G.getX(i), dz=G.getY(i), a=u.ka*za, s=Math.sin(a), k=Math.cos(a), X=x*k+dz*s+(1-k)/u.ka; z=z-za-dz+s/u.ka-x*s+dz*k; x=X; } o[0]=x; o[1]=y; o[2]=z; };
 for(const sh of F) for(const [k,L] of P) for(const v of L){ const sp={i:n,key:'es'+(n++),name:'x',shape:sh,mat:'gomita',size:1,main:'#88cc88',acc:'#cc8888',eyes:2,legs:['gusano','medusa','pajaro','fantasma','caracol'].includes(sh)?0:sh==='dino'?4:2,extra:'nada',speed:1,fly:['medusa','pajaro','fantasma'].includes(sh),pz:{[k]:v}}; const X=crLleva(sp); if(X[k]!==v) continue; const Fg=crFig(sp), A=Fg.an, g=Fg.g, I=g.index, p=g.attributes.position; let peor=0, dd=null, mal=0, tot=0; const L1=A.L||.45;
    for(const sg of [1,-1]) for(const f of [.15,.65]){ const u={f,be:.42,th:.35,ax:.1,az:.75*L1,li:.3*L1,lag:-.5*sg,sx:.2*sg,sz:.1,tw:A.m*sg,ka:A.km*sg}, a=[0,0,0], b=[0,0,0]; for(let t=0;t<I.count;t+=3) for(const [q,r] of [[0,1],[1,2]]){ const i=I.getX(t+q), j=I.getX(t+r), l0=Math.hypot(p.getX(i)-p.getX(j),p.getY(i)-p.getY(j),p.getZ(i)-p.getZ(j)); if(l0<.03) continue; def(g,A,u,i,a); def(g,A,u,j,b); const e=Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])/l0; tot++; if(e>2.2) mal++; if(e>peor){ peor=e; dd=[g.attributes.aM.getX(i),+p.getX(i).toFixed(2),+p.getY(i).toFixed(2),+p.getZ(i).toFixed(2)]; } } }
    out.push([sh,k,v,+(100*mal/tot).toFixed(2),+peor.toFixed(2),dd]); crSuelta(sp.key); if(n%20===0) await new Promise(r=>setTimeout(r)); }
 return JSON.stringify(out); })"""
async def z():
  async with async_playwright() as p:
    b,pg,ev,errs=await abre(p); logs=[]; pg.on('console',lambda m: logs.append(m.text) if m.type=='error' or 'Shader' in m.text or 'WebGLProgram' in m.text else None)
    r=json.loads(await ev(PLANETAS))['st']; P=[k for k in r if k.startswith('patas')]; ok(len(r)>=6 and all(v['volteos']==0 for v in r.values()),'ninguna se voltea de golpe',{k:v['volteos'] for k,v in r.items() if v['volteos']})
    ok(all(.1<v['parada']<.65 for v in r.values()),'a ratos se paran',{k:v['parada'] for k,v in r.items()}); ok(all(r[k]['resbala']<.2 for k in P),'el pie que pisa no resbala',{k:r[k]['resbala'] for k in P}); ok(all(v['avanza']>5 for v in r.values()),'y sí pasean',{k:v['avanza'] for k,v in r.items()})
    v=json.loads(await ev("""(()=>{ const f=(s,v)=>{ const a={f:0,vz:v,vx:0,om:0}; for(let i=0;i<300;i++) crPaso(a,.45,.3,s,1/30); return a.f/10; }; const r={f:0,vz:1,vx:0,om:0}; crPaso(r,.45,.3,1,1/30); const c=[]; for(const x of [.05,.2,.5,.8,.95]){ r.f=x; crPie(r,0); c.push([x<r.be,_crLi]); } const q={f:0,vz:0,vx:0,om:0}; crPaso(q,.45,.3,1,1/30); return JSON.stringify([f(.4,1),f(3,1),c,q.f]); })()""")); ok(v[0]>v[1]*1.6,'patitas cortas, pasos rápidos; patas largas, pasos lentos',v[:2]); ok(all((x[1]==0)==x[0] for x in v[2]) and v[3]==0,'el pie se levanta solo cuando va hacia adelante; si no avanza, no da pasos',v[2:])
    r=json.loads(await ev(LUNAS)); ok(all(v['volteos']==0 for v in r.values()),'lunas: ninguna se voltea de golpe',{k:v['volteos'] for k,v in r.items()}); ok(all(r[k]['resbala']<.2 for k in ['raton','robot','gato'] if k in r) and 'robot' in r,'lunas: pisan bien',{k:v['resbala'] for k,v in r.items()})
    ok(all(v['parada']>.08 for k,v in r.items() if k!='medusa'),'lunas: a ratos se paran',{k:v['parada'] for k,v in r.items()}); ok(not errs and not logs,'sin errores',(errs+logs)[:3]); await b.close()
    b,pg,ev,e2=await abre(p); R=[]
    for i in range(0,17,3): R+=json.loads(await ev(ESTIRA+f'({i},{i+3})'))
    m=[x for x in R if x[3]>1.8]; ok(len(R)>450 and not m,f'{len(R)} combinaciones de cuerpo y pieza se tuercen sin estirarse feo',m[:4]); await b.close(); print(sum(RES),'de',len(RES))
asyncio.run(z())
