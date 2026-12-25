# ¿Dos versiones del juego se MUEVEN igual? Las corre con el mismo reloj y la misma suerte (Date.now, performance.now y Math.random controlados), da la vuelta por la isla
# y compara dónde está, cómo gira y si se ve cada cosa. Uso: python3 igual.py ANTES.html DESPUES.html [ultra|min|low|high] [lugares]
import sys,json,asyncio,os
from playwright.async_api import async_playwright
AQUI=os.path.dirname(os.path.abspath(__file__)); T3=os.environ.get('THREE','/home/claude/trabajo/threerepo/build/three.min.js')
REAL=open(T3).read(); A,B=sys.argv[1:3]; MODO=sys.argv[3] if len(sys.argv)>3 else 'ultra'; LUG=sys.argv[4].split(',') if len(sys.argv)>4 else None
OP={'ultra':{'quality':'min','ultra':True,'shadows':False,'draw':30},'min':{'quality':'min'},'low':{'quality':'low'},'high':{'quality':'high'}}[MODO]; OP={**dict(qDef=1,hints=False,weather=False,autoRes=False,fpsCap='free'),**OP}
RELOJ=r"""{ let s=12345; Math.random=()=>{ s=(s*1664525+1013904223)>>>0; return s/4294967296; }; window.__semilla=v=>{ s=v>>>0; };
  const T={d:1766600000000,p:5000}; Date.now=()=>T.d; performance.now=()=>T.p; window.__avanza=ms=>{ T.d+=ms; T.p+=ms; };
  const real=window.requestAnimationFrame.bind(window); window.__cua=null; window.requestAnimationFrame=f=>{ if(f.name==='frame'){ window.__cua=f; return 1; } return real(()=>f(performance.now())); }; }"""
PRE=r"""window.__F=n=>{ for(let i=0;i<n;i++){ __avanza(50); capLast=0; frame(); } }; clock.getDelta=function(){ const d=.05; this.elapsedTime+=d; return d; };
window.__dump=()=>{ scene.updateMatrixWorld(true); const mar=new Set(); for(const c of UWP.cells) for(const m of c.ms) mar.add(m); const out=[]; const go=(o,ruta,ver)=>{ if(mar.has(o)||o===UWP.g||(o.userData&&o.userData.batchShared)) return; const e=o.matrixWorld.elements; ver=ver&&o.visible; let h=0; for(let i=0;i<12;i++) h+=e[i]*(i+1);
   if(!(o.isMesh&&o.userData.noBatch&&!o.matrixAutoUpdate&&o.parent===scene&&!o.userData.ic)) out.push([ruta,o.type[0]+(o.isInstancedMesh?'I':''),ver?1:0,+e[12].toFixed(2),+e[13].toFixed(2),+e[14].toFixed(2),+h.toFixed(2),o.isInstancedMesh?o.count:-1]); let k=0; for(const c of o.children) go(c,ruta+'/'+(k++),ver); }; let k=0; for(const c of scene.children){ if(mar.has(c)||c===UWP.g||(c.isMesh&&c.userData.noBatch&&!c.matrixAutoUpdate&&!c.userData.ic)) continue; go(c,String(k++),true); } return JSON.stringify(out); }; 1"""
ACC={ 'pista':"cars[0].doorMask=1; cars[1].x+=3; cars[1].v=6; cars[1].sim=true; 1", 'aero':"aircraft[0].stairs=1; aircraft[0].door=1; 1", 'muelle':"SH.v=3; 1", 'inicio':"for(const c of critters.slice(0,6)) c.t0=(c.t0||0); 1" }
async def corre(p,juego):
  html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(juego).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":330,"height":150},device_scale_factor=1,locale='es-MX',has_touch=True,is_mobile=True)
  pg.on("pageerror",lambda e:print('ERR',str(e)[:300])); await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps(OP)); await pg.add_init_script(RELOJ)
  async def route(r):
    if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
    elif "three" in r.request.url: await r.fulfill(body=REAL,content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*",route); await pg.goto("https://test.local/",timeout=180000); await pg.wait_for_function("window.__T",timeout=240000)
  ev=lambda s: pg.evaluate("s=>__T.ev(s)",s); await pg.wait_for_function("!document.getElementById('loader')",timeout=240000); await pg.wait_for_timeout(1500)
  await ev(PRE); await ev("__semilla(777); startGame(); __F(60); 1"); T=json.loads(await ev("JSON.stringify(TELEPORTS.map(t=>[t.id,t.x,t.z,t.yHint||0]))")); R={}
  for id,x,z,yh in T:
    if LUG and id not in LUG: continue
    await ev("(()=>{ __semilla(99); player.pos.set(%f,groundAt(%f,%f,%f||99),%f); player.vel.set(0,0,0); player.vy=0; player.swim=false; yaw=0; __F(8); return 1; })()"%(x,x,z,yh,z)); await ev(ACC.get(id,"1"))
    await ev("__F(25); yaw=1.6; __F(25); yaw=3.1; keys.KeyW=true; __F(30); keys.KeyW=false; __F(6); 1"); R[id]=(json.loads(await ev("__dump()")),json.loads(await ev("__F(20); __dump()")))
  await b.close(); return R
async def m():
  async with async_playwright() as p:
    a=await corre(p,A); b=await corre(p,B); mal=0
    mov=lambda P:{x[0]:x for x,y in zip(*P) if x[0]==y[0] and (max(abs(x[k]-y[k]) for k in (3,4,5))>.02 or abs(x[6]-y[6])>.05)}
    for id in a:
      MA,MB=mov(a[id]),mov(b[id]); Q=[MA[k] for k in MA if k not in MB]; G={}; [G.setdefault(q[0].split('/')[0],[]).append(q) for q in Q]
      print('  ',id,'se mueven antes',len(MA),'después',len(MB),'se quedaron quietas',len(Q),'('+', '.join('%s×%d en %d,%d'%(k,len(v),v[0][3],v[0][5]) for k,v in G.items())+')')
      X,Y=a[id][0],b[id][0]; D=[(x,y) for x,y in zip(X,Y) if x[1:3]!=y[1:3] or max(abs(x[k]-y[k]) for k in (3,4,5))>.05 or abs(x[6]-y[6])>.5 or x[7]!=y[7]]
      V=[d for d in D if d[0][2] or d[1][2]]; print(id,'cosas',len(X),len(Y),'distintas',len(D),'de las que se ven',len(V),[str(q) for q in V[:3]] if V else ''); mal+=len(V)
    print('IGUAL' if not mal else 'DISTINTAS %d'%mal)
asyncio.run(m())
