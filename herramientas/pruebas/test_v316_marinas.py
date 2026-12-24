# v316 (idea de Roger): criaturas marinas propias de cada planeta: 8 cuerpos hechos para nadar (más la medusa), con sus piezas, de una sola piel; andan en grupos dentro del líquido, algunas saltan
# o se acercan a verte, en la lava se asoman, y solo hay donde hay líquido hondo. Un planeta puede tener de todo o de una sola clase
import asyncio, os, json, re
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
CRI=open('test_v315_criaturas.py').read(); SUE=CRI[CRI.index("window.__sueltas="):]; SUE=SUE[:SUE.index("window.__sp=")]   # (el mismo buscador de piezas sueltas)
RES=[]
def por(L):   # un ejemplo de cada cuerpo
  o={}
  for x in L: k=(x if isinstance(x,str) else x[0]).split(' ')[0]; o.setdefault(k,[0,x]); o[k][0]+=1
  return o
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
MOD=r"""(()=>{ const o={n:0,mal:[],pesan:[],ojos:[],raiz:[],sueltas:[],rota:[],max:0,quietas:[]}, rc=new THREE.Raycaster(), LS=[], MT=['peluche','gomita','galleta','piedra','peludo','chocolate']; let k=0;
 const mk=(shape,z,j)=>{ k++; return {i:k%10,key:'pm'+k,name:'x',shape,mat:MT[k%6],size:1,main:'#5fae4f',acc:'#ffd166',eyes:['anguila','caballito','pez','manta'].includes(shape)?1+k%3:1+k%4,legs:0,extra:'nada',speed:1,fly:false,mar:1,va:j%4,pz:z}; };
 for(const shape in MRN_PZ){ const Z=MRN_PZ[shape]; for(const g of ['lo','co','al','ca']) for(const v of new Set(Z[g])) for(let j=0;j<(shape==='pez'?4:2);j++){ const z={}; for(const q of ['lo','co','al','ca']) z[q]=q===g?v:Z[q][(k*7+j*3+q.charCodeAt(0))%Z[q].length]; if(k%3===0) z.det='lunares'; LS.push(mk(shape,z,j)); } }
 for(let i=-5;i<5;i++) for(let j=-3;j<3;j++) for(let q=-5;q<5;q++){ const P=planetAt(i,j,q); if(P&&!P.home) for(const s of speciesOf(P)) if(s.mar&&LS.length<420) LS.push(s); } o.reales=LS.filter(s=>!s.key.startsWith('pm')).length;
 const mueve=(t,ph,w,p,W)=>{ const q=p.slice(), g=1; if(t===9) q[0]+=Math.sin(W-w*ph)*.27*w; else if(t===10) q[1]+=Math.sin(W-w*ph)*.27*w; else if(t===11){ q[1]+=(Math.sin(W-w*1.3+q[2]*.9)*.5+.06)*w*w; q[0]*=1-.07*w*Math.abs(Math.sin(W-w*1.3)); } else if(t===12){ const a=ph*(Math.sin(W)*.6-.06)*w, s=Math.sin(a), c=Math.cos(a); q[0]=p[0]*c-p[1]*s; q[1]=p[0]*s+p[1]*c; q[2]+=Math.cos(W)*.2*w*Math.abs(q[0]); } else if(t===13){ const a=.36*Math.sin(W-w*1.5)*w; q[0]*=1-a; q[2]*=1-a; q[1]-=a*.42; } else if(t===15){ const a=Math.sin(W)*.42; q[2]-=a*w*w; q[0]*=1-.1*Math.abs(a)*w; q[1]*=1-.1*Math.abs(a)*w; } return q; };
 for(const sp of LS){ const F=crFig(sp), g=F.g, P=g.attributes.position.array, I=g.index.array, M=g.attributes.aM.array, C=g.attributes.aC.array, id=[sp.shape,sp.mat,sp.eyes,sp.va,JSON.stringify(sp.pz||{})].join(' '); o.n++; for(let i=0;i<P.length;i++) if(!isFinite(P[i])){ o.mal.push(id); break; } const t=I.length/3; o.max=Math.max(o.max,t); if(t>(sp.mat==='peludo'?9000:7800)) o.pesan.push(id+' '+t); if(F.eye.length!==sp.eyes) o.ojos.push(id+' tiene '+F.eye.length);
  for(const r of F.raiz) if(!(r[3]<.03)) o.raiz.push([id,r.map(v=>+v.toFixed(2))]); if(sp.mat!=='peludo'){ const S=__sueltas(g); if(S.length) o.sueltas.push([id,S.slice(0,2)]); }
  let mv=0, ro=0; for(const W of [0,1.6,3.2,4.7]){ const at=i=>{ const p=[P[i*3]-C[i*3],P[i*3+1]-C[i*3+1],P[i*3+2]-C[i*3+2]], q=mueve(Math.round(M[i*3]),M[i*3+1],M[i*3+2],p,W); return [q[0]+C[i*3],q[1]+C[i*3+1],q[2]+C[i*3+2]]; }; for(let e=0;e<I.length;e+=3){ const x=I[e], y=I[e+1], A=at(x), B=at(y), d0=Math.hypot(P[x*3]-P[y*3],P[x*3+1]-P[y*3+1],P[x*3+2]-P[y*3+2]), d1=Math.hypot(A[0]-B[0],A[1]-B[1],A[2]-B[2]); if(d1>.16+d0*1.35) ro++; mv=Math.max(mv,Math.hypot(A[0]-P[x*3],A[1]-P[x*3+1],A[2]-P[x*3+2])); } } if(ro>3) o.rota.push([id,ro]); if(mv<.05&&sp.shape!=='medusa') o.quietas.push(id);
  const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({side:THREE.DoubleSide})); m.updateMatrixWorld(true);
  F.eye.forEach((e,j)=>{ const r=e[3], c=new THREE.Vector3(e[0],e[1],e[2]), d=new THREE.Vector3(e[4],e[5],e[6]), q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,0,1),d); let ta=0, ai=0; for(let h=0;h<12;h++) for(const ra of [.45,.85]){ const an=h/12*6.283, O=new THREE.Vector3(Math.cos(an)*r*ra,Math.sin(an)*r*ra,r*1.6).applyQuaternion(q).add(c); rc.set(O,d.clone().negate()); rc.far=r*5; const H=rc.intersectObject(m)[0], al=H?r*1.6-H.distance:-9; if(al>r*.3*Math.sqrt(1-ra*ra)) ta++; if(ra>.6&&al<-r*.95) ai++; } if(ta>5||ai>6) o.ojos.push([id,j,ta,ai]); for(let h=0;h<j;h++){ const f=F.eye[h]; if(Math.hypot(f[0]-e[0],f[1]-e[1],f[2]-e[2])<(f[3]+r)*.88) o.ojos.push([id,j,h,'encimados']); } }); crSuelta(sp.key); }
 o.fig=CRP.fig.size; return JSON.stringify(o); })()"""
REP=r"""(()=>{ const o={n:0,cl:[0,0,0],solo:[0,0,0],mix:0,mal:[],igual:0,conMar:0,sinMar:0,tipos:{}}, L=[]; for(let i=-6;i<6;i++) for(let j=-3;j<3;j++) for(let q=-6;q<6;q++){ const P=planetAt(i,j,q); if(P&&!P.home&&!P.ast&&P!==MOON&&P!==NEON) L.push(P); } window.__L=L;
 for(const P of L){ const S=speciesOf(P); if(!S.length) continue; o.n++; const hay=mrnHayMar(P), c=new Set(S.map(s=>s.cl)); hay?o.conMar++:o.sinMar++; for(const s of S){ o.cl[s.cl]++; if(!!s.mar!==(s.cl===2)||!!s.fly!==(s.cl===0)) o.mal.push(['clase',P.key,s.shape]); if(s.mar&&!hay) o.mal.push(['sin mar',P.key]); if(s.mar) o.tipos[s.shape]=(o.tipos[s.shape]||0)+1; if(!CR_FORMA[s.shape]) o.mal.push(['forma',s.shape]); if(!SP_SHAPE_N[s.shape]) o.mal.push(['nombre',s.shape]); } if(S.length>2&&c.size===1) o.solo[[...c][0]]++; if(c.size===3) o.mix++;
  const a=JSON.stringify(S.map(s=>[s.key,s.name,s.shape,s.pz,s.size])); P.species=null; const b=JSON.stringify(speciesOf(P).map(s=>[s.key,s.name,s.shape,s.pz,s.size])); if(a===b) o.igual++; }
 return JSON.stringify(o); })()"""
VID=r"""(async()=>{ const o={}, esp=()=>new Promise(r=>setTimeout(r,0)), paso=(n,dt=1/30)=>{ for(let i=0;i<n;i++) update(dt,clock.elapsedTime+=dt); }, V={}; wardrobe.own.push('es_goggles'); let sp0=0; const _ls=lvSuena; for(const P of __L) if(P.R>5000&&P.R<40000&&speciesOf(P).filter(s=>s.mar).length>=2) (V[P.type]||(V[P.type]=[])).push(P);
 for(const t of ['oceano','metal','queso','lava']){ let P=null,h=null; for(const p of V[t]||[]){ const S=makeSurf(p), R=rngOf(5), d=new THREE.Vector3(); let bz=1e9; for(let i=0;i<3000;i++){ d.set(R()-.5,R()-.5,R()-.5).normalize(); const q=liquidR(S,d)-surfSR(S,d); if(q>11&&Math.abs(q-16)<bz){ bz=Math.abs(q-16); h=d.clone(); P=p; } } if(P&&bz<6) break; P=null; } if(!P){ o[t]=null; continue; } const r=o[t]={};
  if(SP.on) exitSpace(true); enterSpace('walk',{P,d:h,noFade:1}); setCam('third'); for(let q=0;q<200&&!(qtReady()&&PREP.e>=2);q++){ paso(2); await esp(); } myRocket.g.visible=false; const S=SURF.S; SP.pos.copy(S.c).addScaledVector(h,liquidR(S,h)+1.5); SP.hv=0; SP.vy=0; SP.wy=1e9; SP.vel.set(0,0,0); for(let q=0;q<60;q++){ qtSync(SP.pos,40); paso(1); await esp(); } paso(40);
  for(let q=0;q<900&&((MRN.cola&&MRN.cola.length)||MRN.gen||q<60);q++){ paso(1); if(q%5===0) await esp(); } r.secas=(S.critters||[]).filter(c=>c.sp.mar).length;
  // arriba: se asoman y brincan
  let air=0, asoma=0; for(let q=0;q<900;q++){ paso(1); for(const c of MRN.L){ if(c.air) air++; if(c.o.visible) asoma++; } if(q%30===0) await esp(); } r.arriba=[air,asoma];
  if(t!=='lava'){ touchHold.down=true; for(let q=0;q<1500&&!(LV.top-SP.wy>=7);q++){ paso(1); if(q%20===0) await esp(); } r.hondo=+(LV.top-SP.wy).toFixed(1); }
  let mal=0,n=0,nan=0,cerca=0,cur=0,ve=0,enc=0,ne=0, mov=0, P0=new Map(MRN.L.map(c=>[c,c.p.clone()])), giro=0, ant=new Map(); for(let q=0;q<900;q++){ if(t!=='lava') touchHold.down=!(LV.top-SP.wy>=7); paso(1); for(const c of MRN.L){ const a=ant.get(c); if(a&&c.o.visible&&c.g.on) giro=Math.max(giro,a.angleTo(c.o.quaternion)); c.o.visible?ant.set(c,c.o.quaternion.clone()):ant.delete(c); } if(q%10===0){ for(const g of MRN.G){ if(!g.on) continue; if(g.cu>0) cur++; for(const c of g.C){ const z=c.p.distanceTo(S.c), w=mrnHueco(S,c.p); n++; if(!isFinite(c.p.x)) nan++; if(!c.air&&(!w||z>w[1]+.4||z<w[0]-.2)) mal++; if(c.o.visible) ve++; if(c.p.distanceTo(SP.pos)<.3+c.M.an.rr*c.s*.5) cerca++; } } } if(q%30===0) await esp(); } touchHold.down=false;
  r.n=[MRN.L.length,MRN.G.length,n,mal,nan]; r.cur=cur; r.ve=ve; r.cerca=cerca; r.giro=+giro.toFixed(2); r.sp=new Set(MRN.L.map(c=>c.sp.key)).size+'/'+mrnLista(P).length; r.vistas=mrnLista(P).filter(s=>speciesSeen.has(s.key)).length;
  { let t0=performance.now(); for(let i=0;i<300;i++) mrnTick(S,1/30); r.ms=+((performance.now()-t0)/300).toFixed(2); }
  { const c=MRN.L.find(c=>c.g.on&&c.s*c.M.an.rr<.7&&!c.air); if(c&&t!=='lava'){ const D=c.p.clone(); c.p.copy(SP.pos).addScaledVector(SP.up,.8).addScaledVector(SP.camFwd,.15); c.g.c.copy(c.p); for(let i=0;i<30;i++) mrnTick(S,1/30); r.aparta=+c.p.distanceTo(SP.pos.clone().addScaledVector(SP.up,.8)).toFixed(2)+' / '+(.55+c.M.an.rr*c.s).toFixed(2); r.apartaOk=c.p.distanceTo(SP.pos.clone().addScaledVector(SP.up,.8))>(.5+c.M.an.rr*c.s)*.9; } else r.apartaOk=true; } }
 exitSpace(true); paso(5); o.libera=[MRN.L.length,MRN.G.length,MRN.lib.size,spaceScene.children.filter(c=>c.userData&&c.userData.mrn).length,CRP.fig.size]; o.err=window.__mrE||0; return JSON.stringify(o); })()"""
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
    ok(a['n']>150 and a['reales']>60 and not a['mal'] and not a['pesan'],'los 9 cuerpos marinos con todas sus piezas, y las de los planetas de verdad, se arman bien y sin pasarse de triangulitos',[a['n'],a['reales'],a['max'],a['mal'][:3],a['pesan'][:5]])
    ok(not a['ojos'],'todas tienen sus ojitos: ni hundidos, ni flotando, ni encimados',[len(a['ojos']),por(a['ojos'])])
    ok(not a['sueltas'] and not a['raiz'],'ninguna pieza queda suelta y lo durito nace de adentro de la piel',[len(a['sueltas']),por(a['sueltas']),a['raiz'][:4]])
    ok(not a['rota'] and not a['quietas'],'al nadar la piel no se rompe, y todas mueven algo',[len(a['rota']),por(a['rota']),a['quietas'][:4]])
    ok(a['fig']==0,'las figuras que ya no se usan se sueltan',a['fig'])
    d=json.loads(await ev(REP)); T=sum(d['cl'])
    ok(not d['mal'] and d['igual']==d['n'],'cada especie es aérea, terrestre o marina (marinas solo donde hay líquido hondo), y siempre son las mismas',[d['n'],d['mal'][:4],d['igual']])
    ok(d['cl'][2]>T*.08 and len(d['tipos'])==9 and min(d['solo'])>0 and d['mix']>5,'hay planetas con de todo, y otros con una sola clase',d)
    v=json.loads(await ev(VID)); print(json.dumps(v,ensure_ascii=False)); D=[v[t] for t in ('oceano','metal','queso','lava') if v.get(t)]
    ok(len(D)==4 and all(q['n'][0]>=5 and q['n'][3]<=q['n'][2]*.02 and not q['n'][4] for q in D),'andan siempre dentro del líquido: ni en tierra, ni enterradas, ni volando',[q['n'] for q in D])
    ok(all(q['secas']==0 for q in D),'las marinas nunca salen caminando en tierra',[q['secas'] for q in D])
    ok(all(q['arriba'][1]>0 for q in D) and any(q['arriba'][0]>0 for q in D),'desde la superficie se ven asomarse, y algunas brincan',[q['arriba'] for q in D])
    ok(v['lava']['arriba'][1]>200,'en la lava nadan asomadas',v['lava']['arriba'])
    ok(any(q['cur']>0 for q in D) and all(q['ve']>0 for q in D),'algunas se acercan curiosas y se ven al bucear',[(q['cur'],q['ve']) for q in D])
    ok(all(q['apartaOk'] for q in D) and all(q['cerca']<=q['n'][2]*.02 for q in D),'no te atraviesan: se hacen a un lado',[(q.get('aparta'),q['cerca']) for q in D])
    ok(all(q['giro']<.5 for q in D),'no dan brincos ni vueltas de golpe',[q['giro'] for q in D])
    ok(sum(q['vistas'] for q in D)>=3,'al verlas de cerca se anotan en el libro',[(q['vistas'],q['sp']) for q in D])
    ok(v['libera'][:3]==[0,0,0] and v['libera'][4]==0 and not v['err'],'al salir se suelta todo',v['libera'])
    print('ms por cuadro',[q['ms'] for q in D])
    ok(not errs,'sin errores',errs[:3]); print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
