# v315: las criaturas de los planetas nuevas: las 9 formas con sus adornos, materiales y de 1 a 4 ojitos se arman completas, sin piezas sueltas y con sus ojitos bien puestos;
# hay de 12 a 40 por planeta, las chiquitas van en familia, y al salir se sueltan sus figuras; el libro de planetas muestra su foto.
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
    await ev("""(()=>{ window.__sueltas=g=>{ const T=new THREE.Triangle(), v=new THREE.Vector3(), q=new THREE.Vector3(), a=new THREE.Vector3(), b=new THREE.Vector3(), c=new THREE.Vector3(); const P=g.attributes.position.array, I=g.index.array, n=P.length/3, id=new Map(), w=new Int32Array(n); for(let i=0;i<n;i++){ const k=[0,1,2].map(j=>Math.round(P[i*3+j]*2000)).join(); if(!id.has(k)) id.set(k,id.size); w[i]=id.get(k); }
        const par=[...Array(id.size).keys()], F=x=>{ while(par[x]!==x){ par[x]=par[par[x]]; x=par[x]; } return x; }; for(let t=0;t<I.length;t+=3){ const x=F(w[I[t]]); par[F(w[I[t+1]])]=x; par[F(w[I[t+2]])]=x; }
        const C=new Map(); for(let i=0;i<n;i++){ const k=F(w[i]); if(!C.has(k)) C.set(k,{v:[],t:[]}); C.get(k).v.push(i); } for(let t=0;t<I.length;t+=3) C.get(F(w[I[t]])).t.push(t); const L=[...C.values()].sort((x,y)=>y.v.length-x.v.length), m=L.length;
        for(const c1 of L){ c1.b=new THREE.Box3(); for(const i of c1.v) c1.b.expandByPoint(v.fromArray(P,i*3)); }
        const D=(A,B)=>{ if(A.b.clone().expandByScalar(.012).intersectsBox(B.b)===false) return 9; let d=9; const [S,G]=A.v.length<B.v.length?[A,B]:[B,A]; for(const i of S.v){ v.fromArray(P,i*3); if(G.b.distanceToPoint(v)>Math.min(d,.03)) continue; for(const t of G.t){ T.set(a.fromArray(P,I[t]*3),b.fromArray(P,I[t+1]*3),c.fromArray(P,I[t+2]*3)); T.closestPointToPoint(v,q); const e=q.distanceTo(v); if(e<d) d=e; } if(d<.004) return d; } if(d<.012) return d;
          const ray=new THREE.Ray(), h=new THREE.Vector3(); for(const [X,Y] of [[A,B],[B,A]]) for(const t of X.t) for(const [e,g2] of [[0,1],[1,2],[2,0]]){ a.fromArray(P,I[t+e]*3); b.fromArray(P,I[t+g2]*3); const l=a.distanceTo(b); if(l<1e-5) continue; const bb=new THREE.Box3().setFromPoints([a,b]); if(!bb.intersectsBox(Y.b)) continue; const o=a.clone(), dd=b.clone().sub(a).divideScalar(l); ray.set(o,dd);
            for(const t2 of Y.t){ if(ray.intersectTriangle(q.fromArray(P,I[t2]*3),c.fromArray(P,I[t2+1]*3),v.fromArray(P,I[t2+2]*3),false,h) && h.distanceTo(o)<=l) return 0; } } return d; };
        const vis=new Set([0]), cola=[0]; while(cola.length){ const x=cola.pop(); for(let y=0;y<m;y++) if(!vis.has(y) && D(L[x],L[y])<.012){ vis.add(y); cola.push(y); } }
        const S=[]; for(let y=0;y<m;y++) if(!vis.has(y)){ const z=L[y].b.getCenter(new THREE.Vector3()), k=L[y].b.getSize(new THREE.Vector3()); if(Math.max(k.x,k.y,k.z)>.04) S.push([z.x,z.y,z.z,Math.max(k.x,k.y,k.z)].map(e=>+e.toFixed(2)));   /* (una motita que ni se ve no cuenta) */ } return S; };
      window.__sp=(shape,mat,eyes,legs,extra,k)=>({i:k%10,key:'prueba'+k+shape+mat,name:'x',shape,mat,size:1,main:['#5fae4f','#ff9ec0','#ffffff','#4fc3f7'][k%4],acc:['#ffd166','#c77dff','#ff5d6c'][k%3],eyes,legs,extra,speed:1,fly:shape==='medusa'||shape==='pajaro'}); return 1; })()""")
    a=json.loads(await ev("""(()=>{ const o={n:0, sueltas:[], ojos:[], pesan:[], mal:[], faltan:[]}, EX=['orejas','antenas','cuernos','cola','cresta','nada'], rc=new THREE.Raycaster(); let k=0;
      const LS=[]; for(const mat of ['peluche','piedra','cristal','peludo']) for(const shape of SP_SHAPES) for(const extra of (mat==='peluche'?EX:[EX[k%6]])){ k++; LS.push(__sp(shape,mat,1+k%4,[2,4,6][k%3],extra,k)); }
      const V=[...['caidas','osito','murci','una','espiral','borrego','uno','venado','brote','copete','gorro'].map(q=>({cab:q})),...CR_ESP.map(q=>({esp:q})),...CR_COLA.map(q=>({cola:q})),...CR_BRA.map(q=>({bra:q})),...CR_PIE.map(q=>({pie:q})),...CR_DET.map(q=>({det:q})),{ojo:'palitos'}], SH=[...SP_SHAPES,...CR_NUEVAS]; let nv=0;
      for(const z of V) for(let j=0;j<5;j++){ k++; const sh=SH[(nv++*7+j*3)%SH.length], q=__sp(sh,['peluche','gomita','piedra'][k%3===2&&j===4?2:k%2],1+k%4,['fantasma','caracol','gusano','medusa','pajaro'].includes(sh)?0:sh==='dino'?4:2+2*(k%2),'nada',k); q.pz=z; LS.push(q); }
      for(const z of [{cab:'borrego'},{cab:'uno'},{cab:'venado'},{cab:'cuernos'},{cab:'brote'},{esp:'flores'},{esp:'caparazon'},{esp:'cresta'}]) for(const sh of SH){ k++; const q=__sp(sh,'peluche',1+k%4,['fantasma','caracol','gusano','medusa','pajaro'].includes(sh)?0:sh==='dino'?4:2,'nada',k); q.pz=z; LS.push(q); }
      for(let i=-5;i<5&&LS.length<700;i++) for(let j=-3;j<3;j++) for(let q=-5;q<5;q++){ const P=planetAt(i,j,q); if(P&&!P.home&&!LC_SP[P.key]) for(const s of speciesOf(P)) if(LS.length<700&&!s.mar&&!s.vl) LS.push(s); }   // y cientos de especies de verdad
      o.dist=new Set(LS.slice(200).map(s=>JSON.stringify([s.shape,s.eyes,s.legs,crLleva(s)]))).size; o.reales=LS.length-200;
      for(const sp of LS){ const {shape,mat,extra}=sp, F=crFig(sp), P=F.g.attributes.position; o.n++; const lv=crLleva(sp), id=[shape,mat,extra,sp.eyes,sp.legs,Object.entries(lv).filter(([a,b])=>b&&b!=='normal').map(x=>x.join(':')).join(',')].join(' ');
        for(let i=0;i<P.array.length;i++) if(!isFinite(P.array[i])){ o.mal.push(id); break; }
        const t=F.g.index.count/3; if(t>(mat==='peludo'?8500:7500)) o.pesan.push(id+' '+t); if(F.eye.length!==sp.eyes) o.faltan.push(id+' '+F.eye.length);
        { const g=F.g, I=g.index.array, Q=P.array, M=g.attributes.aM.array, C=g.attributes.aC.array, Z=g.attributes.aZ.array, n=P.count, par=[...Array(n).keys()], f=x=>{ while(par[x]!==x) x=par[x]=par[par[x]]; return x; }; for(let t=0;t<I.length;t+=3){ const x=f(I[t]); par[f(I[t+1])]=x; par[f(I[t+2])]=x; }
          const cu=f(0), hue=new Set(), fuera=new Set(); let rota=0; const tam=new Map(); for(let i=0;i<n;i++) tam.set(f(i),(tam.get(f(i))||0)+1); for(let i=0;i<n;i++){ const t=M[i*3]; if(t>0&&(t<7||t===16)&&M[i*3+2]>.3){ const k=t+'|'+[0,1,2].map(j=>C[i*3+j].toFixed(2)); f(i)===cu?hue.add(k):lv.cab!=='brote'&&tam.get(f(i))>9&&fuera.add(k);   /* (las motitas sueltas de 1 o 2 triángulos no se ven) */ } }
          const mv=i=>{ const t=M[i*3], ph=M[i*3+1], w=M[i*3+2], p=[Q[i*3]-C[i*3],Q[i*3+1]-C[i*3+1],Q[i*3+2]-C[i*3+2]]; let a=0; if(t>.5&&t<2.5) a=(t<1.5?.6:-.5)*Math.sin(1.57+ph)*w; else if(t>4.5&&t<5.5) a=.19*w; const c=Math.cos(a), s2=Math.sin(a); return [p[0]+C[i*3],p[1]*c-p[2]*s2+C[i*3+1],p[1]*s2+p[2]*c+C[i*3+2]]; };
          for(let t=0;t<I.length;t+=3) for(const [x,y] of [[I[t],I[t+1]],[I[t+1],I[t+2]]]){ if(f(x)!==cu) continue; const A=mv(x), B=mv(y), d1=Math.hypot(A[0]-B[0],A[1]-B[1],A[2]-B[2]); const d0=Math.hypot(Q[x*3]-Q[y*3],Q[x*3+1]-Q[y*3+1],Q[x*3+2]-Q[y*3+2]); if(d1>.2+d0*1.1){ rota++; if(!o.dd) o.dd=[id,d0,d1,[x,y].map(q=>[Q[q*3],Q[q*3+1],Q[q*3+2],M[q*3],M[q*3+2],C[q*3],C[q*3+1],C[q*3+2]].map(v=>+v.toFixed(2)))]; } }
          const esp=new Set(crPartes(sp,crAlto(CR_FORMA[shape](sp),lv.pie==='ave'&&sp.legs?.36:0)).filter(l=>l.t>0&&!(l.t===4&&l.c[0]===0)).map(l=>l.t+'|'+l.c.map(v=>v.toFixed(2)))).size, nh=[...hue].filter(h=>!h.startsWith('4|0.00|')&&!(shape==='dino'&&h.startsWith('6|0.00|0.75'))).length;
          if(nh<esp||fuera.size||rota>2) (o.piel||(o.piel=[])).push([id,'huesitos '+nh+' de '+esp,'aparte '+fuera.size,'estirones '+rota]); }
        for(const r of F.raiz) if(!(r[3]<.03)) (o.raiz||(o.raiz=[])).push([id,r.map(v=>+v.toFixed(2))]);
        if(mat!=='peludo'){ const S=__sueltas(F.g); if(S.length) o.sueltas.push([id,S.slice(0,3)]); }
        const m=new THREE.Mesh(F.g,new THREE.MeshBasicMaterial({side:THREE.DoubleSide})); m.updateMatrixWorld(true);
        F.eye.forEach((e,j)=>{ const r=e[3], c=new THREE.Vector3(e[0],e[1],e[2]), d=new THREE.Vector3(e[4],e[5],e[6]), q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,0,1),d); let ta=0, ai=0; for(let h=0;h<12;h++) for(const ra of [.45,.85]){ const an=h/12*6.283, O=new THREE.Vector3(Math.cos(an)*r*ra,Math.sin(an)*r*ra,r*1.6).applyQuaternion(q).add(c); rc.set(O,d.clone().negate()); rc.far=r*5; const H=rc.intersectObject(m)[0], al=H?r*1.6-H.distance:-9; if(al>r*.3*Math.sqrt(1-ra*ra)) ta++; if(ra>.6&&al<-r*.85) ai++; }
          if(ta>5||ai>5) o.ojos.push([id,j,ta,ai]); for(let h=0;h<j;h++){ const f=F.eye[h], D=Math.hypot(f[0]-e[0],f[1]-e[1],f[2]-e[2]); if(D<(f[3]+r)*.9) o.ojos.push([id,j,h,'encimados '+D.toFixed(2)]); } });
        crSuelta(sp.key); } o.fig=CRP.fig.size; return JSON.stringify(o); })()"""))
    ok(a['n']>100 and not a['mal'] and not a['pesan'], 'v315: las 17 formas con las 44 piezas, y cientos de especies de los planetas, se arman bien y sin pasarse de triangulitos', [a['n'],a['dist'],a['reales'],a['mal'],a['pesan']])
    ok(not a['faltan'] and not a['ojos'], 'cada criatura tiene todos sus ojitos: ni hundidos, ni flotando, ni encimados', [a['faltan'],a['ojos']])
    ok(not a.get('piel'), 'una sola piel: brazos, piernas, orejas, antenas, colitas, alas y tentáculos son parte del cuerpo, cada uno con su huesito, y al moverse la piel no se rompe', [a.get('piel'),a.get('dd')])
    ok(not a.get('raiz'), 'los cuernos, el brotecito, las flores, la cresta y el caparazón nacen de adentro de la piel (no solo la rozan)', a.get('raiz'))
    ok(not a['sueltas'], 'ninguna pieza queda suelta (patitas, bracitos, alas, orejas, antenas, cuernos, colitas y crestas)', a['sueltas'])
    ok(a['fig']==0, 'las figuras que ya no se usan se sueltan', a['fig'])
    b2=json.loads(await ev("""(()=>{ window.__run=(sec)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); update(.05,t); } };
      const L=[]; for(let i=-6;i<6&&L.length<400;i++) for(let j=-3;j<3;j++) for(let k=-6;k<6;k++){ const P=planetAt(i,j,k); if(P && !P.home && !LC_SP[P.key]) L.push(P); } window.__L=L; const o={planetas:L.length, min:99, max:0, r:[]};
      const S=L.map(P=>[P,crSecas(P)]), uno=S.find(([P,s])=>s.length===1), dos=S.find(([P,s])=>s.length===9), fam=S.find(([P,s])=>s.length>2&&s.some(q=>q.size<.8&&!q.fly&&q.legs)); o.tot=S.map(([P,s])=>s.length);
      for(const x of [uno,dos,fam]){ const P=x[0]; enterSpace('walk',{P,d:new THREE.Vector3(.3,.8,.5).normalize()}); { let q=0; while((SURF.S.crCola||[]).length&&q++<400) __run(.05); (window.__q||(window.__q=[])).push(q); } const C=SURF.S.critters; let jun=0, nj=0; __run(14); for(const c of C) if(c.jefe){ nj++; if(c.o.position.distanceTo(c.jefe.o.position)<14+5*c.s) jun++; } const n=new Set(C.map(c=>c.sp.key)).size; let mal=0; for(const c of C) if(!isFinite(c.o.position.x)) mal++; o.r.push([x[1].length,C.length,n,nj,jun,mal,CRP.fig.size]); exitSpace(true); __run(.3); o.r[o.r.length-1].push(CRP.fig.size); }
      return JSON.stringify(o); })()"""))
    R=b2['r']
    ok(all(12<=x[1]<=40 and x[2]==x[0] for x in R), 'cada planeta tiene de 12 a 40 criaturas, y salen todas sus especies', b2['r'])
    ok(all(x[4]>=x[3]*.8 for x in R) and any(x[3] for x in R) and not any(x[5] for x in R), 'las chiquitas andan en familia y ninguna se pierde', b2['r'])
    ok(all(x[7]==0 for x in R), 'al salir del planeta se sueltan sus figuras', b2['r'])
    v=json.loads(await ev("""(()=>{ const P=__L.find(P=>crSecas(P).length>=6), o={}; enterSpace('walk',{P,d:new THREE.Vector3(.3,.8,.5).normalize()}); { let q=0; while(SURF.S.crCola.length&&q++<400) __run(.05); } const S=SURF.S, C=S.critters, n0=C.length, foto=()=>C.map(c=>c.sp.key+'|'+c.s.toFixed(2)); const a=foto(), geo0=CRP.fig.size; let ade=0, atr=0, cam=0, faltan=0, tam=new Set(), gr=new Set(), pasos=0, mats=0;
      const up=new THREE.Vector3(), ax=new THREE.Vector3(), v=new THREE.Vector3(), hd=SP.camFwd.clone();
      for(let i=0;i<60;i++){ up.copy(SP.pos).sub(S.c).normalize(); hd.addScaledVector(up,-hd.dot(up)).normalize(); up.addScaledVector(hd,30/S.R).normalize(); SP.pos.copy(S.c).addScaledVector(up,surfR(S,up)); SP.camFwd.copy(hd); const antes=C.map(c=>c.nace); const b=C.map(c=>c.d.clone());
        updateCrittersSpace(S,.05,i*.05); C.forEach((c,k)=>{ if(c.d.angleTo(b[k])*S.R>40){ cam++; if(!c.jefe){ v.copy(c.d).addScaledVector(up,-c.d.dot(up)); v.dot(hd)>0?ade++:atr++; } } }); tam.add(C.map(c=>(c.s/c.sp.size).toFixed(1)).join()); const F=new Map(); C.forEach(c=>{ const J=c.jefe||c; F.set(J,(F.get(J)||0)+1); }); F.forEach(x=>gr.add(x)); faltan=Math.max(faltan,crSecas(P).filter(q=>!C.some(c=>c.sp===q)).length); for(const c of C) if(c.jefe && (c.jefe.jefe || c.jefe.sp!==c.sp)) o.mal=(o.mal||0)+1; }
      let pool=0; S.crLibre&&S.crLibre.forEach(a=>pool+=a.length); const R=C.map(c=>c.s/c.sp.size); o.r={n0,n:C.length,cam,ade,atr,faltan,grupos:[...gr].sort((x,y)=>x-y),tMin:+Math.min(...R).toFixed(2),tMax:+Math.max(...R).toFixed(2),pool,geo:[geo0,CRP.fig.size],mal:o.mal||0,igual:foto().filter((x,i)=>x===a[i]).length,nan:C.filter(c=>!isFinite(c.o.position.x)).length}; exitSpace(true); __run(.3); o.r.fin=CRP.fig.size; return JSON.stringify(o.r); })()"""))
    ok(v['n']==v['n0'] and v['cam']>40 and v['igual']<v['n']*.3 and len(v['grupos'])>=3 and v['tMin']<.8 and v['tMax']>1.05 and not v['mal'] and not v['nan'], 'al caminar lejos, los grupos reaparecen cambiados: otra especie del planeta, otros tamaños y otra cantidad (y siguen siendo las mismas en total)', v)
    ok(v['ade']>v['atr']*.4 and v['atr']>v['ade']*.4, 'más o menos la mitad reaparece adelante de ti', v)
    ok(v['faltan']<=1 and v['geo'][0]==v['geo'][1] and v['pool']<120 and v['fin']==0, 'siempre andan por ahí las especies del planeta, y se reusan los modelos', v)
    await ev("""(()=>{ const P=__L.find(P=>speciesOf(P).length>=5); window.__cv=speciesOf(P).slice(0,4).map((q,i)=>{ const c=document.createElement('canvas'); c.width=c.height=128; document.body.appendChild(c); drawSpecies(c,q,i<2); return c; }); return 1; })()""")
    for _ in range(60):
      if await ev("PHQ.length===0"): break
      await pg.wait_for_timeout(300)
    await pg.wait_for_timeout(400)
    l=json.loads(await ev("""JSON.stringify([__cv.map(c=>{ const D=c.getContext('2d').getImageData(0,0,128,128).data, r=new Set(); let n=0; for(let k=0;k<D.length;k+=4) if(D[k+3]>200){ n++; r.add((D[k]>>4)+','+(D[k+1]>>4)+','+(D[k+2]>>4)); } return [n,r.size]; }), CRP.fig.size])"""))
    ok(all(x[0]>300 for x in l[0]) and min(l[0][0][1],l[0][1][1])>max(l[0][2][1],l[0][3][1]) and l[1]==0, 'el libro de planetas muestra la foto de las que ya viste y la silueta de las que no', l)
    ok(not errs, 'sin errores', errs[:3]); print('RESUMEN', sum(RES), 'de', len(RES)); await b.close()
asyncio.run(m())
