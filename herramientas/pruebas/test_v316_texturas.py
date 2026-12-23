# v316: con «Peluche mejorado», los pisos y bloques del Modo libre, las criaturas de piedra/galleta/chocolate/malvavisco y los peces llevan el detalle de las imágenes de IA;
# conservan su color, y al volver a otro estilo quedan exactamente como estaban
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read(); FU=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../fuente/')
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
JS=r"""(async()=>{ const W=ms=>new Promise(r=>setTimeout(r,ms)), px=t=>{ const c=document.createElement('canvas'); c.width=c.height=64; const g=c.getContext('2d',{willReadFrequently:true}); g.drawImage(t.image,0,0,64,64); return g.getImageData(0,0,64,64).data; };
 freeBuildWorld(); const L=[]; for(const k of ['pasto','arena','nieve','dulce','espacio']) L.push(['piso '+k,freeFloorTex(k)]); for(let m=1;m<=5;m++) L.push(['bloque '+m,freeTexMat(m,3).map]); for(const i of [3,20,49,61,90]) L.push(['pez '+FISH[i%FISH.length].n,pzMat(i%FISH.length).map]);
 const V={}; for(let r=1;r<=5;r++) for(let i=-r;i<=r;i++) for(let j=-r;j<=r;j++) for(let k=-r;k<=r;k++){ const q=planetAt(i,j,k); if(q) for(const s of speciesOf(q)) if(['piedra','galleta','chocolate','malvavisco'].includes(s.mat)&&!V[s.mat]) V[s.mat]=s; } for(const k in V) L.push(['criatura '+k,crFig(V[k]).t]);
 const a=L.map(q=>px(q[1])); texIASet(true); await W(9000); const b=L.map(q=>px(q[1])); const nuevo=freeTexMat(1,5).map, nPez=pzMat(12).map; await W(1500); const vivos=[nuevo.userData.texIA>0, TELA_IA.get(nPez).b!==null]; texIASet(false); await W(500); const c=L.map(q=>px(q[1]));
 const o=L.map((q,i)=>{ let d=0, v=0, m=[0,0]; for(let k=0;k<a[i].length;k++){ if(k%4===3) continue; d+=Math.abs(a[i][k]-b[i][k]); v=Math.max(v,Math.abs(a[i][k]-c[i][k])); m[0]+=a[i][k]; m[1]+=b[i][k]; } return [q[0],+(d/12288).toFixed(1),v,+(m[1]/m[0]).toFixed(2)]; }); return JSON.stringify({o,vivos,n:Object.keys(V).length}); })()"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":820,"height":360}, locale='es-MX', has_touch=True, is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'mid', qDef:1, hints:false, weather:false}));")
    async def route(r):
      u=r.request.url; f=FU+u.split('/')[-1].split('?')[0]
      if 'texturas-ia' in u and os.path.exists(f): await r.fulfill(body=open(f,'rb').read(), content_type="application/json")
      elif u.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500); await ev("window.requestAnimationFrame=()=>0; 1")
    r=json.loads(await ev(JS)); o=r['o']
    ok(r['n']==4 and all(q[1]>.8 for q in o),'todos cambian con el estilo',[(q[0],q[1]) for q in o if q[1]<=.8]); ok(all(.88<q[3]<1.12 for q in o),'y conservan su color',[(q[0],q[3]) for q in o if not .88<q[3]<1.12])
    ok(all(q[2]==0 for q in o),'al quitar el estilo quedan igual que antes',[(q[0],q[2]) for q in o if q[2]]); ok(all(r['vivos']),'lo que se arma con el estilo prendido también lo lleva',r['vivos']); ok(not errs,'sin errores',errs[:3])
    print('RESUMEN',sum(RES),'de',len(RES)); await b.close()
asyncio.run(m())
