# v318 (reporte de Roger): entrar y salir de Mundo Peluche sin tirones ni brincos de luz: el sol se apaga y cambia de lugar a media puerta, el edificio no se hace sombra adentro, cada lugar se manda por piezas antes de abrir su puerta, y el piso de colores de afuera se pisa.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); errs=[]; pg=await b.new_page(viewport={"width":760,"height":350}, locale='es-MX', has_touch=True, is_mobile=True); pg.on("pageerror",lambda e:errs.append(str(e))); pg.on('console',lambda c:errs.append(c.text) if c.type=='warning' and 'poco a poco' in c.text else None)
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'media', qDef:1, hints:false, weather:false, shadows:true}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(2500)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""window.requestAnimationFrame=f=>{ if(f!==frame) setTimeout(f,5); return 1; }; window.__n=async n=>{ for(let i=0;i<n;i++){ const t=clock.elapsedTime+=.033; update(.033,t); await new Promise(r=>setTimeout(r,1)); } }; window.__va=(u,v,y)=>{ player.pg&&stopPlay(); player.pos.set(cdjX(u,v),CDJ.y+(y||0),cdjZ(u,v)); player.vel.set(0,0,0); player.vy=0; }; window.__L=()=>[cdjU(player.pos.x,player.pos.z),cdjV(player.pos.x,player.pos.z),player.pos.y-CDJ.y]; window.__go=async(n,a,f)=>{ for(let i=0;i<n;i++){ stick.y=-1; yaw=a+CDJ.ry; await __n(1); if(f&&f()) break; } stick.y=0; }; cdjPide('F',true); 1""")
    J=lambda s: ev("(async()=>{ "+s+" })()")
    await ev("window.__D=()=>{ renderer.info.reset(); const R=()=>renderer.render(scene,camera); cdjSoloRender(R); return [renderer.info.render.calls,Math.round(renderer.info.render.triangles/1000)]; }; window.__ca=async(u,v,a,b,c,d,e,f)=>{ __va(u,v,0); await __n(12); camera.position.set(cdjX(a,b),CDJ.y+c,cdjZ(a,b)); camera.lookAt(cdjX(d,e),CDJ.y+f,cdjZ(d,e)); camera.updateMatrixWorld(); cdjTick(.001,clock.elapsedTime); }; 1")
    await ev("""window.G9={b:0,m:0,L:[]}; { const g=renderer.getContext(), o=g.bufferData.bind(g); g.bufferData=(...a)=>{ const n=(a[1]&&a[1].byteLength)||0; G9.b+=n; if(n>2e5) G9.L.push(a[1]); return o(...a); }; }
      window.__lum=()=>{ const g=renderer.getContext(), w=g.drawingBufferWidth, h=g.drawingBufferHeight, p=new Uint8Array(w*h*4); g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,p); let s=0,n=0; for(let i=0;i<p.length;i+=404){ s+=p[i]*.3+p[i+1]*.59+p[i+2]*.11; n++; } return s/n; };
      window.__pinta=()=>{ G9.b=0; G9.L=[]; stadSoloTick(); const R=()=>renderer.render(scene,camera); CDJ.solo?cdjSoloRender(R):R(); return [Math.round(G9.b/1024),__lum()]; };
      window.__quien=()=>G9.L.map(a=>{ let q=''; scene.traverse(o=>{ const g=o.geometry; if(!g) return; for(const k in g.attributes) if(g.attributes[k].array===a) q=o.type+' '+(o.name||'')+' '+k+' '+(o.material&&o.material.type)+' '+(o.userData.cdj?'cdj':''); if(o.instanceMatrix&&o.instanceMatrix.array===a) q='copias '+o.count; }); return q||('?'+a.length+(a.constructor.name)); });
      window.__cam=async(P)=>{ const R=[]; for(const [U,V] of P) for(let k=0;k<500;k++){ const p=__L(), du=U-p[0], dv=V-p[1]; if(Math.hypot(du,dv)<.7) break; let d=Math.atan2(-du,-dv)+CDJ.ry-yaw; d=Math.atan2(Math.sin(d),Math.cos(d)); yaw+=Math.max(-.09,Math.min(.09,d)); stick.y=-1; await __n(1); updateSky(.033); if(POCO.q.length) conTurno(pocoMin(false),pocoMax(false),pocoTick); const po=G9.b, s0=sun.position.clone().sub(sun.target.position).normalize(), [kb,l]=__pinta(); R.push({v:p[1],k:CDJ.k,f:!!(CDJ.V&&CDJ.V.F),vis:CDJ.vis,kb,q:kb>300?__quien():0,l,s:sun.intensity,h:hemi.intensity,d:s0,y:p[2],u:p[0]}); } stick.y=0; return R; }; 1""")
    for hora,p in (('día',.2),('noche',.75)):
      r=json.loads(await J("const fe0=freeEnvSky; freeEnvSky=()=>({p:%s,w:Object.keys(WEATHERS)[0]}); __va(0,176,0); yaw=CDJ.ry; await __n(40); updateSky(.03); for(let i=0;i<600 && POCO.q.length;i++) conTurno(4,8,pocoTick); __pinta(); const R=await __cam([[0,146],[13,137],[13,128],[0,122],[0,106],[-40,106],[-60,106],[-74,106],[-58,106],[0,106],[0,122],[13,130],[13,137],[0,146],[0,174]]); freeEnvSky=fe0; const o={n:R.length,sol:0,gir:0,cie:0,luz:0,kb:0,q:[],pies:1e9,adentro:R.some(x=>x.k===1),salon:R.some(x=>/T/.test(x.vis))}; for(let i=1;i<R.length;i++){ const a=R[i-1], b=R[i]; o.sol=Math.max(o.sol,Math.abs(a.s-b.s)); o.cie=Math.max(o.cie,Math.abs(a.h-b.h)); if(a.d.angleTo(b.d)>.05) o.gir=Math.max(o.gir,a.s,b.s); if(a.f!==b.f) o.luz=Math.max(o.luz,Math.abs(a.l-b.l)); if(b.kb>o.kb){ o.kb=b.kb; } if(b.kb>300) o.q.push([b.v.toFixed(1),b.vis,b.kb,b.q]); if(b.v>149.8 && b.v<167) o.pies=Math.min(o.pies,b.y); } for(const k in o) if(typeof o[k]==='number') o[k]=+o[k].toFixed(3); return JSON.stringify(o);"%p))
      ok(r['adentro'] and r['salon'] and r['sol']<.08 and r['cie']<.08,hora+': el sol y la luz cambian poco a poco (nunca de golpe)',r)
      ok(r['gir']<.08,hora+': el sol cambia de lugar solo cuando está apagado',r['gir'])
      ok(r['luz']<5,hora+': al dejar de dibujarse el edificio no brinca la luz',r['luz'])
      ok(r['kb']<450,hora+': ninguna puerta manda todo de golpe',[r['kb'],r['q']])
      ok(r['pies']>-.02,hora+': los pies van sobre el piso de colores',r['pies'])
    r=json.loads(await J("const g=(u,v)=>groundAt(cdjX(u,v),cdjZ(u,v),CDJ.y+.4)-CDJ.y, a=[]; let mx=0; for(const [p,q] of [[[0,172],[0,140]],[[-11,164],[0,164]],[[10,171],[3,164]]]){ let y0=null; for(let i=0;i<=200;i++){ const y=g(p[0]+(q[0]-p[0])*i/200,p[1]+(q[1]-p[1])*i/200); if(y0!==null) mx=Math.max(mx,Math.abs(y-y0)/(Math.hypot(q[0]-p[0],q[1]-p[1])/200)); y0=y; } } return JSON.stringify([+mx.toFixed(2),+g(0,160).toFixed(2),+g(6,166).toFixed(2)]);")); ok(r[0]<.5 and r[1]==.05 and r[2]==.05,'el piso de colores se sube suave por el frente, los lados y las esquinas',r)
    ok(not errs and not await ev("window.__cjE||''"),'sin errores',errs[:3]); await b.close(); print(sum(RES),'/',len(RES))
asyncio.run(m())
