# v316 (idea de Roger): criaturas aéreas propias de cada planeta: mariposa, abejita, murciélago, dragoncito, globito y semillita que gira (además de la medusa, el pajarito y el fantasmita), con sus alas,
# colas y hélices, de una sola piel; cada una a su altura, unas bajan a descansar con las alas juntas y se van si te acercas
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
M=open('test_v316_marinas.py').read(); CRI=open('test_v315_criaturas.py').read(); SUE=CRI[CRI.index("window.__sueltas="):]; SUE=SUE[:SUE.index("window.__sp=")]
i=M.index('MOD=r"""')+8; MOD=M[i:M.index('"""',i)]   # (las mismas revisiones de las marinas, con los cuerpos y movimientos de las aéreas)
def cam(a,b):   # cambia un pedacito
  global MOD
  assert a in MOD,a; MOD=MOD.replace(a,b)
cam("MRN_PZ","AIR_PZ"); cam("speed:1,fly:false,mar:1,","speed:1,fly:true,vl:1,"); cam("['anguila','caballito','pez','manta']","['mariposa','dragon']"); cam("if(s.mar&&LS.length<420)","if(s.vl&&LS.length<420)")
cam("else if(t===15)","else if(t===16){ let z=p[2]; const a=ph*(.14+Math.sin(W-w*.7))*w, s=Math.sin(a), c=Math.cos(a); q[0]=p[0]*c-p[1]*s; q[1]=p[0]*s+p[1]*c; } else if(t===17){ const a=W, s=Math.sin(a), c=Math.cos(a); q[0]=p[0]*c+p[2]*s; q[2]=-p[0]*s+p[2]*c; } else if(t===4){ q[0]+=Math.sin(W+ph-w*2.2)*.13*w; q[2]+=Math.cos(W+ph-w*2)*.13*w; } else if(t===15)")
cam("if(ro) o.rota" if "if(ro) o.rota" in MOD else "if(ro>3) o.rota","if(ro>3) o.rota")
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
def por(L):
  o={}
  for x in L: k=(x if isinstance(x,str) else x[0]).split(' ')[0]; o.setdefault(k,[0,x]); o[k][0]+=1
  return o
VID=r"""(async()=>{ const esp=()=>new Promise(r=>setTimeout(r,0)), paso=(n,dt=1/30)=>{ for(let i=0;i<n;i++) update(dt,clock.elapsedTime+=dt); }, o={por:{},bajo:[],saltos:[],posaMar:0,posa:0,n:0,sobreMar:0,doblada:[9,0],planetas:[],arriba:0}, Ps=[]; const falta=new Set(Object.keys(AIR_V)); for(let r=1;r<=6;r++) for(let i=-r;i<=r;i++) for(let j=-r;j<=r;j++) for(let k=-r;k<=r;k++){ const P=planetAt(i,j,k); if(!P||P.ast||P===MOON||P===NEON||P.home||P.R<3000||P.R>40000) continue; const a=[...new Set(crSecas(P).filter(s=>s.fly).map(s=>s.shape))].filter(x=>falta.has(x)); if(a.length>=(Ps.length<2?3:1)&&Ps.length<6){ a.forEach(x=>falta.delete(x)); Ps.push(P); } } o.falta=[...falta];
 for(const P of Ps){ if(SP.on) exitSpace(true); enterSpace('walk',{P,d:new THREE.Vector3(.31,.82,.48).normalize(),noFade:1}); setCam('third'); for(let q=0;q<200&&!(qtReady()&&PREP.e>=2);q++){ paso(2); await esp(); } myRocket.g.visible=false; const S=SURF.S; for(let q=0;q<600&&S.crCola&&S.crCola.length;q++){ paso(1); if(q%5===0) await esp(); } const C=S.critters.filter(c=>c.sp.fly), ant=new Map(); o.planetas.push(P.name+' '+C.length+'/'+S.critters.length); if(S.critters.some(c=>c.sp.mar)) o.mar=1;
  for(let q=0;q<1500;q++){ paso(1); for(const c of S.critters){ if(!c.sp.fly||c.al===undefined){ ant.delete(c); continue; } const sh=c.sp.shape, r=o.por[sh]||(o.por[sh]={al:[99,-99],posa:0,quieta:0,n:0,ale:0}), g=airPiso(S,c.d), z=c.o.position.distanceTo(S.c)-g; r.n++; o.n++; const b=z+c.M.an.pb*c.s; if(b<-.12) o.bajo.push([sh,+b.toFixed(2),c.aPo]); r.al[0]=Math.min(r.al[0],+z.toFixed(1)); r.al[1]=Math.max(r.al[1],+z.toFixed(1)); const mar=nivelR(S,c.d)>surfR(S,c.d); if(mar) o.sobreMar++; if(c.aPo===2){ r.posa++; o.posa++; if(mar) o.posaMar++; if(c.pl>.95&&AIR_V[sh].r&&!AIR_V[sh].ar&&sh!=='semilla') o.doblada[0]=Math.min(o.doblada[0],c.M.u.uQ.value.x); if(c.pl>.95&&AIR_V[sh].ar) o.doblada[1]=Math.max(o.doblada[1],c.M.u.uP.value.y); } else if(!c.aPo&&c.v<.03&&!(c.chqM>0)) r.quieta++;
     const a=ant.get(c); if(a&&a[1]===c.sp&&c.nace>=1){ const e=c.o.position.distanceTo(a[0]); if(e>.45&&a[2]===c.dp2x) o.saltos.push([sh,+e.toFixed(2)]); } ant.set(c,[c.o.position.clone(),c.sp,c.dp2x]); } if(q%40===0) await esp(); }
  const c=S.critters.find(c=>c.aPo===2); if(c&&!o.vuela){ SP.pos.copy(c.o.position).addScaledVector(c.hd,.6); let k=0; for(;k<60&&c.aPo;k++) paso(1); const z0=c.al; paso(45); o.vuela=[c.sp.shape,k,+(c.al-z0).toFixed(2)]; } }
 exitSpace(true); paso(4); o.libera=CRP.fig.size; const cu={}; o.bajo.forEach(b=>cu[b[0]]=(cu[b[0]]||0)+1); o.bajoN=o.bajo.length; o.bajo=o.bajo.slice(0,5); o.bajoP=cu; o.saltosN=o.saltos.length; o.saltos=o.saltos.slice(0,6); return JSON.stringify(o); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":640,"height":300}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.on('console',lambda m:m.type in('warning','error') and any(x in m.text for x in ('marinas','THREE.WebGLProgram','ERROR')) and errs.append(m.text[:300]))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1"); await ev("(()=>{ "+SUE+" return 1; })()")
    a=json.loads(await ev(MOD))
    ok(a['n']>120 and a['reales']>60 and not a['mal'] and not a['pesan'],'los 6 cuerpos que vuelan con todas sus piezas, y los de los planetas de verdad, se arman bien y sin pasarse de triangulitos',[a['n'],a['reales'],a['max'],a['mal'][:3],a['pesan'][:5]])
    ok(not a['ojos'],'todas tienen sus ojitos: ni hundidos, ni flotando, ni encimados',[len(a['ojos']),por(a['ojos'])])
    ok(not a['sueltas'] and not a['raiz'],'ninguna pieza queda suelta y lo durito nace de adentro de la piel',[len(a['sueltas']),por(a['sueltas']),a['raiz'][:4]])
    ok(not a['rota'] and not a['quietas'],'al volar la piel no se rompe, y todas mueven algo',[len(a['rota']),por(a['rota']),a['quietas'][:4]])
    v=json.loads(await ev(VID)); print(json.dumps(v,ensure_ascii=False)); D=v['por']
    ok(len(v['falta'])<=2 and len(D)>=6,'se probaron volando casi todas',[v['falta'],v['planetas']])
    ok(v['bajoN']<=v['n']*.002,'nunca se meten en el suelo ni bajo el agua',[v['bajoN'],v['n'],v['bajo'],v['bajoP']])
    ok(v['sobreMar']>0 and v['posaMar']==0,'cruzan los mares por arriba, y no se posan en ellos',[v['sobreMar'],v['posaMar']])
    ok(v['saltosN']<=2,'no brincan de un lugar a otro',[v['saltosN'],v['saltos']])
    ok(all(d['al'][1]>d['al'][0]+1 for d in D.values()) and max(d['al'][1] for d in D.values())>6,'cada una anda a su altura, y suben y bajan',{k:d['al'] for k,d in D.items()})
    ok(v['posa']>50 and all(D[k]['posa']==0 for k in ('murcielago','dragon','globo','medusa','fantasma') if k in D),'unas bajan a descansar (las grandes y las que flotan, no)',{k:round(d['posa']/d['n'],2) for k,d in D.items()})
    ok((v['doblada'][0]>.9) and (v['doblada'][1]==0 or v['doblada'][1]>1),'posadas, juntan las alas',v['doblada'])
    ok(all(D[k]['quieta']<=D[k]['n']*.08 for k in ('murcielago','dragon','pajaro') if k in D),'las que planean no se quedan quietas en el aire',{k:round(d['quieta']/d['n'],2) for k,d in D.items()})
    ok(v.get('vuela') and v['vuela'][1]<30 and v['vuela'][2]>.4,'si te acercas a una posada, se va volando',v.get('vuela'))
    ok(v['libera']==0 and a['fig']==0,'al salir se sueltan sus figuras',v['libera'])
    ok(not errs,'sin errores',errs[:3]); print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
