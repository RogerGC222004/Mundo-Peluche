# v315: los peces de la pesca nuevos: todas las especies tienen su figura y su dibujo (una sola piel, sin números malos, con sus ojitos saltones pegados y sin
# pasarse de triangulitos); el libro muestra su foto (o la silueta con «?»), y no se quedan guardadas las figuras ni las telitas que ya nadie usa.
import asyncio, os, json, base64
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]; FOTOS=os.environ.get('FOTOS')
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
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
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1")
    a=json.loads(await ev("""(()=>{ const o={n:FISH.length, sin:FISH.filter(f=>!PZ_ES[f.n]).map(f=>f.n), sobra:Object.keys(PZ_ES).filter(n=>!FISH.some(f=>f.n===n)), mal:[], pesados:[], ojos:[], dib:0, tam:[9,0]}; const rc=new THREE.Raycaster(), v=new THREE.Vector3();
      for(const f of FISH){ const g=fishMesh(f.id,1), M=[]; g.traverse(q=>{ if(q.isMesh) M.push(q); }); o.dib=Math.max(o.dib,M.length); const P=M[0].geometry.attributes.position; let bad=false, t=0; for(let i=0;i<P.array.length;i++) if(!isFinite(P.array[i])) bad=true; if(bad) o.mal.push(f.n);
        for(const m of M) t+=m.geometry.index?m.geometry.index.count/3:m.geometry.attributes.position.count/3; if(t>7500) o.pesados.push(f.n+' '+t);
        const B=new THREE.Box3().setFromObject(M[0]), z=B.getSize(v), mx=Math.max(z.x,z.y,z.z); o.tam=[Math.min(o.tam[0],mx),Math.max(o.tam[1],mx)];
        const R=pzFig(f.id), E=R.eye, I=M[0].geometry.index; let d=9; for(let i=0;i<P.count;i++) d=Math.min(d,Math.hypot(P.getX(i)-E[0],P.getY(i)-E[1],P.getZ(i)-E[2])); if(d>E[3]*2) o.ojos.push(f.n+' '+d.toFixed(3)); }
      o.mats=PZ.mat.size; return JSON.stringify(o); })()"""))
    ok(a['n']>=110 and not a['sin'] and not a['sobra'], 'v315: cada pez tiene su propia receta (y no sobra ninguna)', [a['n'],a['sin'],a['sobra']])
    ok(not a['mal'] and not a['pesados'] and a['dib']<=4, 'todas las figuras están completas, no pasan de 7,500 triangulitos y se dibujan con 4 piezas o menos', [a['mal'],a['pesados'],a['dib']])
    ok(not a['ojos'], 'los ojitos saltones van pegados a la piel', a['ojos'])
    r=json.loads(await ev("""(()=>{ const out=[], rc=new THREE.Raycaster(); for(const f of FISH){ const R=pzFig(f.id), E=R.eye, r=E[3], m=new THREE.Mesh(R.g,new THREE.MeshBasicMaterial({side:THREE.DoubleSide})); m.updateMatrixWorld(true); const res=[];
      for(const s of [1,-1]){ const c=new THREE.Vector3(s*E[0],E[1],E[2]), d=new THREE.Vector3(s*E[4],E[5],E[6]).normalize(), q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,0,1),d); let tapa=0, aire=0, n=0;
        for(let k=0;k<16;k++) for(const ra of [.45,.85]){ const a=k/16*6.283, o=new THREE.Vector3(Math.cos(a)*r*ra,Math.sin(a)*r*ra,r*1.6).applyQuaternion(q).add(c); rc.set(o,d.clone().negate()); rc.far=r*5; const h=rc.intersectObject(m)[0], al=h?r*1.6-h.distance:-9; n++; if(al>r*.3*Math.sqrt(1-ra*ra)) tapa++; if(ra>.6 && al<-r*.75) aire++; }
        res.push(Math.round(tapa/n*100), Math.round(aire/16*100)); }
      const sep=2*E[0]/(2*r); out.push([f.id,f.n,...res,+sep.toFixed(2),+(E[6]).toFixed(2),+r.toFixed(3)]); } return JSON.stringify(out); })()"""))
    mal=[x[:6] for x in r if max(x[2],x[4])>25 or (max(x[3],x[5])>35 and x[1]!='Tiburón martillo') or x[6]<=0]
    ok(not mal, 'ningún ojito está hundido, flotando ni perdido (el martillo los lleva en las puntas de su cabeza)', mal)
    r=json.loads(await ev("""(()=>{ const out=[], T=new THREE.Triangle(), v=new THREE.Vector3(), q=new THREE.Vector3(), a=new THREE.Vector3(), b=new THREE.Vector3(), c=new THREE.Vector3();
      for(const f of FISH){ const g=pzFig(f.id).g, P=g.attributes.position.array, I=g.index.array, n=P.length/3, id=new Map(), w=new Int32Array(n); for(let i=0;i<n;i++){ const k=[0,1,2].map(j=>Math.round(P[i*3+j]*2000)).join(); if(!id.has(k)) id.set(k,id.size); w[i]=id.get(k); }
        const par=[...Array(id.size).keys()], F=x=>{ while(par[x]!==x){ par[x]=par[par[x]]; x=par[x]; } return x; }; for(let t=0;t<I.length;t+=3){ const x=F(w[I[t]]); par[F(w[I[t+1]])]=x; par[F(w[I[t+2]])]=x; }
        const C=new Map(); for(let i=0;i<n;i++){ const k=F(w[i]); if(!C.has(k)) C.set(k,{v:[],t:[]}); C.get(k).v.push(i); } for(let t=0;t<I.length;t+=3) C.get(F(w[I[t]])).t.push(t); const L=[...C.values()].sort((x,y)=>y.v.length-x.v.length), m=L.length;
        for(const c1 of L){ c1.b=new THREE.Box3(); for(const i of c1.v) c1.b.expandByPoint(v.fromArray(P,i*3)); }
        const D=(A,B)=>{ if(A.b.clone().expandByScalar(.012).intersectsBox(B.b)===false) return 9; let d=9; const [S,G]=A.v.length<B.v.length?[A,B]:[B,A]; for(const i of S.v){ v.fromArray(P,i*3); if(G.b.distanceToPoint(v)>Math.min(d,.03)) continue; for(const t of G.t){ T.set(a.fromArray(P,I[t]*3),b.fromArray(P,I[t+1]*3),c.fromArray(P,I[t+2]*3)); T.closestPointToPoint(v,q); const e=q.distanceTo(v); if(e<d) d=e; } if(d<.004) return d; } if(d<.012) return d;
          const ray=new THREE.Ray(), h=new THREE.Vector3(); for(const [X,Y] of [[A,B],[B,A]]) for(const t of X.t) for(const [e,g2] of [[0,1],[1,2],[2,0]]){ a.fromArray(P,I[t+e]*3); b.fromArray(P,I[t+g2]*3); const l=a.distanceTo(b); if(l<1e-5) continue; const bb=new THREE.Box3().setFromPoints([a,b]); if(!bb.intersectsBox(Y.b)) continue; const o=a.clone(), dd=b.clone().sub(a).divideScalar(l); ray.set(o,dd);
            for(const t2 of Y.t){ if(ray.intersectTriangle(q.fromArray(P,I[t2]*3),c.fromArray(P,I[t2+1]*3),v.fromArray(P,I[t2+2]*3),false,h) && h.distanceTo(o)<=l) return 0; } } return d; };
        const vis=new Set([0]), cola=[0]; while(cola.length){ const x=cola.pop(); for(let y=0;y<m;y++) if(!vis.has(y) && D(L[x],L[y])<.012){ vis.add(y); cola.push(y); } }
        const S=[]; for(let y=0;y<m;y++) if(!vis.has(y)){ const z=L[y].b.getCenter(new THREE.Vector3()), k=L[y].b.getSize(new THREE.Vector3()); S.push([z.x,z.y,z.z,Math.max(k.x,k.y,k.z)].map(e=>+e.toFixed(2))); } if(S.length) out.push([f.id,f.n,m,S.length,S.slice(0,6)]); } return JSON.stringify(out); })()"""))
    ok(not r, 'ninguna pieza queda suelta: aletas, patitas, antenas y picos tocan el cuerpo', r)
    ok(a['tam'][0]>.6 and a['tam'][1]<1.45, 'todos miden parecido (el juego les pone su tamaño)', a['tam'])
    ok(a['mats']<=30, 'solo se guardan las últimas 30 telitas', a['mats'])
    c=json.loads(await ev("""(()=>{ PZ.mat.clear(); PZ.geo.clear(); for(const f of FISH) if(f.id%3) FDEX[f.id]=2; player.pos.set(0,5,0); fishTab='dex'; const T=[...ui('fishTabs').querySelectorAll('button')].map(b=>b.dataset.tab); openFishOv('shop'); fishTab=T.find(t=>/dex|cat/.test(t)); renderFishOv(); return JSON.stringify([T,ui('fishBody').querySelectorAll('.fish-it canvas').length]); })()"""))
    for _ in range(240):
      if await ev("PHQ.length===0"): break
      await pg.wait_for_timeout(500)
    await pg.wait_for_timeout(500)
    d=json.loads(await ev("""(()=>{ const L=[...ui('fishBody').querySelectorAll('.fish-it')], o={n:L.length, vacias:0, sil:0, col:0, geo:PZ.geo.size, mat:PZ.mat.size}; L.forEach((it,i)=>{ const cv=it.querySelector('canvas'), D=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data; let n=0, r=new Set(); for(let k=0;k<D.length;k+=16) if(D[k+3]>200){ n++; r.add((D[k]>>4)+','+(D[k+1]>>4)+','+(D[k+2]>>4)); } if(n<150) o.vacias++; if(it.classList.contains('unk')){ if(r.size<40) o.sil++; } else if(r.size>5) o.col++; }); return JSON.stringify(o); })()"""))
    ok(c[1]==a['n'] and d['vacias']==0, 'el libro de Tortu muestra la foto de todos los peces', [c,d])
    ok(d['sil']==len([i for i in range(a['n']) if i%3==0]), 'los que no has atrapado salen solo como silueta con su «?»', d)
    ok(d['geo']==0 and d['mat']==0, 'al terminar las fotos no se quedan guardadas las figuras ni las telitas', d)
    if FOTOS: await ev("document.getElementById('loader')&&document.getElementById('loader').remove(); 1"); await pg.screenshot(path=FOTOS); print('ms por foto', await ev('PH_MS/PH_N'))
    e=json.loads(await ev("""(()=>{ closeFishOv(false); const b=PIER.buckets[0]; b.items=[2,85]; bucketVisual(b); const k=itFishIc(4); return JSON.stringify([b.slots.length, b.slots.every(s=>s.children[0].material.map), k.includes('data:image')]); })()"""))
    ok(e[0]==2 and e[1] and e[2], 'en el balde y en el inventario también salen los peces nuevos', e)
    ok(not errs, 'sin errores', errs[:3]); print('RESUMEN', sum(RES), 'de', len(RES)); await b.close()
asyncio.run(m())
