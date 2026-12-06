# v293: el aviso de «versión distinta» entre amigos de una sala.
# Antes: las cosas tiradas al piso (drPresence) mandaban «gv» y pisaban «gv: GAME_VERSION», así que nunca llegaba la versión.
# Ana juega la versión de hoy y Beto una «291» (de mentira). Cada uno debe saber la versión del otro y ver el aviso,
# también después de que alguien tira algo al piso y otro lo recoge (regalos siguen funcionando).
import asyncio, re
from playwright.async_api import async_playwright
REAL=open('threerepo/build/three.min.js').read()
SRC=open('/home/claude/mundo-peluche.html').read()
GV=re.search(r"GAME_VERSION='(\d+)'", SRC).group(1)
def mk(s): return ('<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+s.replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)).encode()
HTML_NEW=mk(SRC); HTML_OLD=mk(SRC.replace("GAME_VERSION='%s'"%GV, "GAME_VERSION='291'",1))
BUS = open('test_v215_amigos.py').read().split('BUS = """')[1].split('"""')[0]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); ctx=await b.new_context(viewport={"width":560,"height":320})
    await ctx.add_init_script("localStorage.setItem('mundoPelucheEnLinea','{\"on\":true,\"tip\":true}'); localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'min', qDef:1, hints:false, weather:false})); localStorage.setItem('mundoPelucheEcon124','1');")
    async def route(r):
      u=r.request.url
      if u.startswith("https://test.local"): await r.fulfill(body=HTML_OLD if 'viejo' in u else HTML_NEW, content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await ctx.route("https://**/*", route)
    async def open_game(name, path):
      pg=await ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); await pg.add_init_script(BUS)
      await pg.goto("https://test.local/"+path); await pg.wait_for_function("window.__T", timeout=180000)
      await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=120000)
      await pg.evaluate("n=>__T.ev(`profile.name=${JSON.stringify(n)}; window.requestAnimationFrame=()=>0; window.__notes=[]; const _fn=flashNote; flashNote=function(t){ window.__notes.push(String(t)); return _fn.apply(this,arguments); }; window.__S=(k)=>{ let t=clock.elapsedTime; for(let i=0;i<k;i++){ clock.elapsedTime=(t+=.05); update(.05,t); updateRemotes(.05,t); } sendPresence(true); }; 1`)", name)
      return pg, errs
    A,ea=await open_game('Ana',''); B,eb=await open_game('Beto','viejo')
    ev=lambda P,s: asyncio.wait_for(P.evaluate("s=>__T.ev(s)", s), 300)
    ok=lambda c,t: print(('BIEN ' if c else 'MAL  ')+t, flush=True)
    async def sync(n=10):
      for i in range(n):
        await ev(A,"__S(2); 1"); await A.wait_for_timeout(40); await ev(B,"__S(2); 1"); await B.wait_for_timeout(40)
    r=[await ev(A,"GAME_VERSION"), await ev(B,"GAME_VERSION")]
    ok(r==[GV,'291'], '0 Ana juega la %s y Beto la 291 %s'%(GV,r))
    await ev(A,"joinRoom('VERSION',false); 1"); await A.wait_for_timeout(800); await ev(B,"joinRoom('VERSION',false); 1"); await B.wait_for_timeout(800)
    for P,dx in ((A,0),(B,3)): await ev(P,"player.pos.set(START.x+%d,START.top+.05,START.z+8); player.vel.set(0,0,0); 1"%dx)
    await sync(6)
    ra=await ev(A,"[mp.remotes.size, [...mp.remotes.values()].map(r=>[r.name, r.gv])]"); rb=await ev(B,"[...mp.remotes.values()].map(r=>[r.name, r.gv])")
    ok(ra[0]==1 and ra[1]==[['Beto','291']], '1 Ana sabe que Beto tiene la 291 %s'%ra)
    ok(rb==[['Ana',GV]], '2 Beto sabe que Ana tiene la %s %s'%(GV,rb))
    na=await ev(A,"__notes.filter(t=>/versi/.test(t))"); nb=await ev(B,"__notes.filter(t=>/versi/.test(t))")
    ok(len(na)==1 and 'Beto' in na[0] and '291' in na[0], '3 a Ana le sale el aviso una vez (Beto tiene una versión vieja) %s'%na)
    ok(len(nb)==1 and 'Ana' in nb[0] and GV in nb[0] and 'nueva' in nb[0], '4 a Beto le sale el aviso una vez (Ana tiene una más nueva) %s'%nb)
    # 5. Ana tira algo al piso y Beto lo recoge: el regalo llega y la versión no se pierde ni se repite el aviso
    await ev(A,"invAdd('fr:coco',3); const i=INV.findIndex(S=>S && S.k==='fr:coco'); invDrop(i,3); 1"); await sync(6)
    await ev(B,"(()=>{ INV.fill(null); INV[0]={k:'map',n:1}; invChanged(); const r=[...mp.remotes.values()][0]; const d=(r.drops||[]).find(d=>d.k==='fr:coco'); if(d){ player.pos.set(d.x,d.y+.05,d.z); player.vel.set(0,0,0); } return 1; })()")
    await sync(12)
    r=await ev(B,"[invCount('fr:coco'), DR.claim, [...mp.remotes.values()].map(r=>[r.gv,(r.drops||[]).map(d=>d.k)])]")
    ra=await ev(A,"[DR.mine.map(d=>d.k), [...mp.remotes.values()].map(r=>r.gv)]")
    ok(r[0]==3 and r[1] is None and r[2]==[[GV,[]]] and ra==[[],['291']], '5 Beto recoge los 3 cocos de Ana y los dos siguen sabiendo la versión del otro B=%s A=%s'%(r,ra))
    na=await ev(A,"__notes.filter(t=>/versi/.test(t)).length"); nb=await ev(B,"__notes.filter(t=>/versi/.test(t)).length")
    ok(na==1 and nb==1, '6 el aviso no se repite al tirar y recoger cosas (Ana %d, Beto %d)'%(na,nb))
    ok(not ea and not eb, '7 sin errores en la página %s %s'%(ea[:2],eb[:2]))
    await b.close()
asyncio.run(m())
