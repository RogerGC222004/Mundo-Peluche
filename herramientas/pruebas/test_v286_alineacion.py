# v286: alineación automática: 4º bat el de más poder; 1º a 3º los tres más rápidos de los demás; 5º a 9º por poder (de mayor a menor);
# tus estadísticas cuentan para tu lugar; con amigos el líder manda la alineación.
import asyncio, os, json
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(os.environ.get('JUEGO','/home/claude/mundo-peluche.html')).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
RES=[]
def ok(c,t,x=''):
  RES.append(bool(c)); print(('BIEN ' if c else 'MAL  ')+t, x, flush=True)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":960,"height":440}, locale='es-MX'); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.clear(); window.__autoListo=1; localStorage.setItem('mundoPelucheEcon124','1'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.__T", timeout=180000); await pg.wait_for_timeout(800)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    await ev("startGame(); 1"); await pg.wait_for_timeout(1500)
    await ev("""(()=>{ window.requestAnimationFrame=()=>0; window.__run=(sec,fn)=>{ let t=clock.elapsedTime; for(let i=0;i<Math.round(sec/.05);i++){ clock.elapsedTime=(t+=.05); if(fn && fn(i)===true) return true; update(.05,t); } }; return 1; })()""")
    a=json.loads(await ev("""(()=>{ const o={}, S=BBS; player.pos.set(S.x,S.h+.3,S.z+9); __run(.5);
      const chk=T=>{ const L=T.order, st=r=>bbmStats(T.pl[r]); if(!L || L.length!==9 || new Set(L).size!==9) return false; const p=L.map(r=>st(r).poder), v=L.map(r=>st(r).velocidad);
        const maxP=Math.max(...p); if(p[3]!==maxP) return false; const restV=[0,1,2,4,5,6,7,8].map(i=>v[i]); if(Math.min(v[0],v[1],v[2])<Math.max(...[4,5,6,7,8].map(i=>v[i]))) return false;
        for(let i=4;i<8;i++) if(p[i]<p[i+1]) return false; return true; };
      bbmStart({team:0, d:1, N:3, role:'CC'}); o.ok=BBM.teams.map(chk); o.ord=BBM.teams.map(T=>T.order.join(',')); bbmEnd(true);
      BBST.s.poder=99; bbmStart({team:0, d:1, N:3, role:'JI'}); o.slugger=BBM.teams[0].order.indexOf('JI'); o.batter=(()=>{ BBM.top=false; BBM.teams[0].bat=3; return bbmBatter().role; })(); o.intro=bbmIntroTxt(); bbmEnd(true);
      BBST.s.poder=1; BBST.s.velocidad=99; bbmStart({team:0, d:1, N:3, role:'R'}); o.fast=BBM.teams[0].order.indexOf('R'); BBST.s.poder=50; BBST.s.velocidad=50;
      BBM.net=true; BBN.gid='t'; const pk=bbnPack(); o.or=pk.or; BBM.teams[0].order=null; bbnApply(pk); o.back=BBM.teams[0].order && BBM.teams[0].order.join(',')===pk.or[0].map(i=>BBM_ROLES[i]).join(','); BBM.net=false; bbmEnd(true); return JSON.stringify(o); })()"""))
    ok(a['ok']==[True,True], 'cada equipo: 4º el de más poder, 1º a 3º los más rápidos, 5º a 9º por poder', a['ord'])
    ok(a['slugger']==3 and a['batter']=='JI' and 'bateas 4º' in a['intro'], 'con mucho poder tú bateas de 4º (y te lo dice al empezar)', a)
    ok(0<=a['fast']<=2, 'si eres muy rápido bateas arriba (1º a 3º)', a)
    ok(isinstance(a['or'],list) and len(a['or'])==2 and a['back'], 'con amigos: el líder manda la alineación y los demás la usan', a)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
