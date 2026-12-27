# misma escena, mismo reloj y misma suerte en dos versiones: triángulos, dibujos y diferencia de imagen
import asyncio,json,sys,io,base64
from playwright.async_api import async_playwright
from PIL import Image, ImageChops
import numpy as np
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
Q=sys.argv[1]; A=sys.argv[2].split(':'); B=sys.argv[3].split(':'); LUG=sys.argv[4].split(','); W,H=780,360; SAL=sys.argv[5] if len(sys.argv)>5 else ''
FIJO=r"""{ let s=12345; Math.random=()=>{ s=(s*1664525+1013904223)>>>0; return s/4294967296; }; window.__sem=v=>{ s=v>>>0; }; const D0=new Date(2026,11,26,12,0,0).getTime(), pn=performance.now.bind(performance); let t=0; window.__fijo=false; window.__paso=ms=>{ t+=ms; }; const dn=Date.now.bind(Date); Date.now=()=>window.__fijo?D0+t:dn(); performance.now=()=>window.__fijo?1e6+t:pn(); window.__pn=pn; }"""
async def corre(p,juego,pr,ops):
  html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>[hidden]{display:none!important}</style><script>window.__PR="%s";%s</script>'%(pr,FIJO)+open(juego).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
  b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":W,"height":H},device_scale_factor=1,locale='es-MX',has_touch=True,is_mobile=True); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:errs.append(m.text[:300]) if 'prueba' in m.text else None)
  await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify(%s));"%json.dumps({**({'quality':'min','ultra':True,'draw':80} if Q=='ultra' else {'quality':Q}),'qDef':1,'weather':False,'cons':'nunca','wxMsg':False,'autoRes':False,'fpsCap':'free',**ops}))
  async def r(r):
    u=r.request.url
    if u.startswith("https://test.local"): await r.fulfill(body=html.encode(),content_type="text/html; charset=utf-8")
    elif "three" in u: await r.fulfill(body=REAL,content_type="application/javascript")
    else: await r.abort()
  await pg.route("https://**/*",r); await pg.goto("https://test.local/",timeout=120000); 
  try: await pg.wait_for_function("window.__T",timeout=120000)
  except Exception: print('NO ABRE',errs[:3],await pg.evaluate("(document.getElementById('ldErrTech')||{}).textContent+' '+(document.getElementById('ldStep')||{}).textContent")); raise
  await pg.wait_for_timeout(2500); ev=lambda s: pg.evaluate("s=>__T.ev(s)",s)
  await ev(r"""startGame(); window.requestAnimationFrame=()=>0; freeEnvSky=()=>({p:.455,w:'clear'}); window.__fijo=true; clock.getDelta=()=>{ clock.elapsedTime+=1/30; return 1/30; }; window.__N=n=>{ for(let i=0;i<n;i++){ __paso(33.333); capLast=0; frame(); } };
   window.__foto=()=>{ const g=renderer.getContext(), w=g.drawingBufferWidth, h=g.drawingBufferHeight, u=new Uint8Array(w*h*4); const S=SP.on?spaceScene:scene; __N(1); g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,u); let s=''; for(let i=0;i<u.length;i+=32768) s+=String.fromCharCode.apply(null,u.subarray(i,i+32768)); return [w,h,btoa(s),renderer.info.render.calls,renderer.info.render.triangles]; }; __N(40); 1""")
  out={}
  for l in LUG:
    await ev("(()=>{ __sem(777); const t=TELEPORTS.find(q=>q.id==='%s'); player.pos.set(t.x,groundAt(t.x,t.z,t.yHint||99),t.z); player.vel.set(0,0,0); player.vy=0; player.swim=false; pitch=-.08; yaw=0; clock.elapsedTime=5000; __N(70); })(); 1"%l)
    for q in range(4):
      w,h,d,c,t=await ev("(()=>{ __sem(99+%d); yaw=%d*Math.PI/2+.3; __N(6); return __foto(); })()"%(q,q)); im=Image.frombytes('RGBA',(w,h),base64.b64decode(d)).convert('RGB').transpose(Image.FLIP_TOP_BOTTOM); out[(l,q)]=(im,c,t)
  ms=await ev("(()=>{ const g=renderer.getContext(), u=new Uint8Array(4); window.__fijo=false; let m=1e9; for(let k=0;k<4;k++){ g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,u); const a=__pn(); renderer.render(scene,camera); g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,u); m=Math.min(m,__pn()-a); } return m; })()")
  print('errores',errs[:3]); await b.close(); return out
async def m():
  async with async_playwright() as p:
    import pickle,hashlib,os; kf='/tmp/base_%s.pkl'%hashlib.md5((Q+A[0]+str(sorted(LUG))+str(os.path.getmtime(A[0]))).encode()).hexdigest()
    if os.path.exists(kf): a=pickle.load(open(kf,'rb'))
    else: a=await corre(p,A[0],A[1] if len(A)>1 else '',{}); pickle.dump(a,open(kf,'wb'))
    b=await corre(p,B[0],B[1] if len(B)>1 else '',{}); ta=tb=ca=cb=0; peor=[]
    for l in LUG:
      r=[]
      for q in range(4):
        x,y=a[(l,q)],b[(l,q)]; d=np.abs(np.asarray(x[0]).astype(int)-np.asarray(y[0]).astype(int)).max(2); r.append((x[1],y[1],x[2]//1000,y[2]//1000,round(100*(d>10).mean(),2),int(d.max()))); peor.append(((d>10).mean(),l,q)); ta+=x[2]; tb+=y[2]; ca+=x[1]; cb+=y[1]
      print(l.ljust(10),' '.join('dib %d→%d tri %dk→%dk dif %.2f%%(%d)'%z for z in r),flush=True)
    n=len(LUG)*4; print('PROMEDIO dibujos %.0f → %.0f · triángulos %.0fk → %.0fk (%.0f%%)'%(ca/n,cb/n,ta/n/1000,tb/n/1000,100*(tb/ta-1)))
    if SAL:
      peor.sort(reverse=True)
      for i,(d,l,q) in enumerate(peor[:4]): x,y=a[(l,q)][0],b[(l,q)][0]; z=ImageChops.difference(x,y).point(lambda v:min(255,v*4)); im=Image.new('RGB',(W,H*3)); im.paste(x,(0,0)); im.paste(y,(0,H)); im.paste(z,(0,2*H)); im.save('%s_%d.png'%(SAL,i)); print(i,l,q,round(d*100,2))
asyncio.run(m())
