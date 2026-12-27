# línea de tiempo del arranque (hilo principal), tal como lo abre un jugador
import asyncio,json,sys,collections
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read(); F=sys.argv[1]; Q=sys.argv[2]; K=float(sys.argv[3]) if len(sys.argv)>3 else 1
html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style>'+open(F).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){ if(!window.__f1) window.__f1=performance.now();",1)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":330,"height":150},device_scale_factor=1,locale='es-MX',has_touch=True,is_mobile=True)
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'%s',qDef:1,weather:false}));"%Q)
    async def route(r):
      u=r.request.url
      if u.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
      elif "three" in u: await r.fulfill(body=REAL,content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*",route); C=await pg.context.new_cdp_session(pg)
    if K>1: await C.send('Emulation.setCPUThrottlingRate',{'rate':K})
    ev=[]; fin=asyncio.Event(); C.on('Tracing.dataCollected',lambda e:ev.extend(e['value'])); C.on('Tracing.tracingComplete',lambda e:fin.set())
    await C.send('Tracing.start',{'transferMode':'ReportEvents','traceConfig':{'includedCategories':['devtools.timeline','v8','disabled-by-default-v8.compile','blink.user_timing','toplevel']}})
    await pg.goto("https://test.local/",timeout=300000,wait_until='commit'); await pg.wait_for_function("window.__f1",timeout=300000); await pg.wait_for_function("(()=>{ const l=document.getElementById('loader'); return !l||l.hidden||getComputedStyle(l).display==='none'||getComputedStyle(l).opacity==='0'; })()",timeout=300000); t=await pg.evaluate("[performance.now(),window.__f1,JSON.stringify(performance.getEntriesByType('navigation')[0].toJSON()).slice(0,900)]"); await C.send('Tracing.end'); await fin.wait()
    print('listo para jugar',round(t[0]),'ms · primer cuadro',round(t[1])); S=collections.Counter(); n=collections.Counter(); hil=collections.Counter()
    for e in ev:
      if e.get('ph')=='X' and e.get('dur',0)>0: hil[(e['pid'],e['tid'],e['name'])]+=e['dur']/1000
    main=max(((k,v) for k,v in hil.items() if k[2]=='EvaluateScript'),key=lambda x:x[1])[0][:2]
    for (a,b2,nm),v in hil.items():
      if (a,b2)==main: S[nm]=v
    print('hilo principal:',' · '.join('%s %d'%x for x in S.most_common(26))); print('otros hilos:',' · '.join('%s %d'%(k[2],v) for k,v in sorted(hil.items(),key=lambda x:-x[1]) if k[:2]!=main and not k[2].startswith('ThreadPool') )[:700])
    L=sorted((e for e in ev if e.get('ph')=='X' and (e['pid'],e['tid'])==main and e.get('dur',0)>120000 and e['name'] not in('RunTask','ThreadControllerImpl::RunTask')),key=lambda e:e['ts']); t0=min(e['ts'] for e in ev if e.get('ts',0)>0 and (e['pid'],e['tid'])==main)
    for e in L[:50]: print('  %6d ms  dura %5d  %s %s'%((e['ts']-t0)/1000,e['dur']/1000,e['name'],json.dumps(e.get('args',{}))[:110]))
    await b.close()
asyncio.run(m())
