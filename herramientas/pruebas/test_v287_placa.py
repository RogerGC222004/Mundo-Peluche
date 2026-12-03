# v287: la placa encima de cada peluche: la foto de verdad del peluche (su color y su ropa) y su nombre; la tuya con «Ver mi nombre»;
# los de la CPU de los estadios con su placa de cerca (no durante el lanzamiento); la foto también en las tarjetas del béisbol; una foto a la vez.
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
    W=lambda ms: pg.wait_for_timeout(ms)
    await ev("settings.myName=true; profile.name='Roger'; camMode='third'; state='play'; __run(2.5); 1"); await W(400); await ev("__run(.2); 1")
    a=json.loads(await ev("""(()=>{ const o={}; o.me=!!PLATE.me.img; const S=myLabel.spr; o.w=S && S.material.map && S.material.map.image.width; o.sc=S && +S.scale.x.toFixed(2); window.__u0=PLATE.me.url; return JSON.stringify(o); })()"""))
    await ev("profile.color=(profile.color+1)%PLUSH_COLORS.length; recolor(plush,profile.color); __run(2.5); 1"); await W(300)
    a['re']=await ev("PLATE.me.url!==__u0 && !!PLATE.me.url")
    a['one']=await ev("""(()=>{ window.__rs=['Ana','Beto','Caro'].map((n,i)=>{ const r=makeRemote(i+1,n); r.uid='t'+i; r.pos.set(player.pos.x+2+i,player.pos.y,player.pos.z+2); r.target.copy(r.pos); mp.remotes.set('t'+i,r); setLabel(r,n); return r; }); __run(.4); return __rs.filter(r=>r.phUrl).length; })()""")
    await ev("__run(2); 1"); await W(400)
    a.update(json.loads(await ev("""(()=>{ const o={}, rs=__rs; o.all=rs.filter(r=>r.phImg).length; o.rw=rs[0].label.material.map.image.width; o.rsc=+rs[0].label.scale.x.toFixed(2); const n0=rs[0].phUrl; __run(1); o.same=rs[0].phUrl===n0; for(const r of rs){ mp.remotes.delete(r.uid); scene.remove(r.obj); } return JSON.stringify(o); })()""")))
    ok(a['me'] and a['w']==384 and a['sc']>2 and a['re'], 'tu placa (con «Ver mi nombre»): tu foto y tu nombre; si cambias de color, la foto se vuelve a tomar', a)
    ok(a['one']==1 and a['all']==3 and a['rw']==384 and a['rsc']>2 and a['same'], 'los demás: su placa con su foto, de una en una (no se vuelve a tomar si no cambian)', a)
    await ev("""(()=>{ const S=BBS; player.pos.set(S.x,S.h+.3,S.z+9); __run(.5); bbmStart({team:1, d:1, N:3, role:'CC'}); __run(6,()=>BBM.ph==='pa'); __run(.3); return 1; })()"""); await W(400)
    b2=json.loads(await ev("""(()=>{ const o={}; __run(.3); const vis=BBG.ents.filter(e=>e.r.label.visible); o.pa=vis.length; o.names=vis.map(e=>e.r.name).every(n=>BBM_NAMES.includes(n)||n===I18N.t('Ampáyer')); o.w=vis[0] && vis[0].r.label.material.map.image.width;
      __run(4,()=>BBM.ph==='pitch'); __run(.5); o.pitch=BBG.ents.filter(e=>e.r.label.visible).length; o.pic=bbmPicUrl(bbmPl(1,'CC'))===PLATE.me.url; bbmEnd(true); state='play'; return JSON.stringify(o); })()"""))
    ok(b2['pa']>=1 and b2['names'] and b2['w']==384 and b2['pitch']==0, 'los de la CPU del béisbol: su placa con nombre de cerca, y se quitan durante el lanzamiento', b2)
    ok(b2['pic'], 'tu foto de verdad sale en tu tarjeta del béisbol', b2)
    ok(not errs, 'sin errores', errs[:3])
    print('RESUMEN %d bien de %d'%(sum(RES),len(RES))); await b.close()
asyncio.run(m())
