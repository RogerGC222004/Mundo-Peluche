# hoja de peces: python3 hoja.py juego salida.png "lista de ids JS" columnas [az] [el]
import asyncio,sys,base64,os
from playwright.async_api import async_playwright
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+open(sys.argv[1]).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1)
IDS=sys.argv[3]; C=int(sys.argv[4]); az=float(sys.argv[5]) if len(sys.argv)>5 else 1.05; el=float(sys.argv[6]) if len(sys.argv)>6 else .22; PX=int(os.environ.get('PX','230'))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":400,"height":300}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.add_init_script("localStorage.setItem('mundoPelucheOpciones', JSON.stringify({quality:'low', qDef:1, hints:false, weather:false}));")
    async def route(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", route); await pg.goto("https://test.local/")
    try: await pg.wait_for_function("window.__T", timeout=120000)
    except Exception as e: print('errs',errs[:4]); return
    await pg.wait_for_function("(()=>{const l=document.getElementById('loader'); return !l || l.hidden || getComputedStyle(l).display==='none';})()", polling=250, timeout=180000)
    ev=lambda s: pg.evaluate("s=>__T.ev(s)", s)
    u=await ev("""(()=>{ window.requestAnimationFrame=()=>0; const ids=%s, C=%d, R=Math.ceil(ids.length/C), S=new THREE.Scene(); S.background=new THREE.Color('#dfe9f2').convertSRGBToLinear(); S.add(new THREE.HemisphereLight(0xffffff,0xd8d0c8,1.05)); const d=new THREE.DirectionalLight(0xffffff,.75); d.position.set(2,4,5); S.add(d); let tri=0,mx=0,out=[];
      ids.forEach((e,i)=>{ const [shape,mat,main,acc,eyes,legs,extra,pz]=e, sp={i:i%%10,key:'zz'+i+shape+mat,name:'x',shape,mat,size:1,main,acc,eyes,legs,extra,pz,speed:1,fly:['medusa','pajaro','fantasma'].includes(shape)}; const M=crModelo(sp), f=M.b, w=new THREE.Group(), v=new THREE.Group(); let t=0; f.traverse(o=>{ if(o.isMesh) t+=o.geometry.index.count/3; }); tri+=t; if(t>6000) out.push(shape+' '+mat+' '+t); M.u.uW.value=(i&1)?1.57:4.71; M.u.uT.value=i*.7;
        f.rotation.y=%f+(e[8]||0); const B=new THREE.Box3().setFromObject(f), z=B.getSize(new THREE.Vector3()), c=B.getCenter(new THREE.Vector3()), k=1.05/Math.max(z.x,z.y,z.z*.9); f.position.sub(c); v.add(f); v.scale.setScalar(k); v.rotation.x=%f; w.add(v); w.position.set((i%%C)*1.25,-Math.floor(i/C)*1.15,0); S.add(w); });
      const W=C*1.25, H=R*1.15, cam=new THREE.OrthographicCamera(-W/2,W/2,H/2,-H/2,.1,50); cam.position.set(W/2-.625,-H/2+.525,10); renderer.setRenderTarget(null); renderer.setPixelRatio(1); renderer.setSize(C*%d,Math.round(C*%d*H/W),false); renderer.render(S,cam); { const T0=performance.now(); let n=0; for(const [shape,mat,main,acc,eyes,legs,extra,pz] of ids){ crFig({i:n,key:"tt"+n++,shape,mat,main,acc,eyes,legs,extra,pz,size:1}); } out.push("ms por especie "+((performance.now()-T0)/n).toFixed(1)); } return {u:renderer.domElement.toDataURL('image/png'), tri:tri/ids.length, out}; })()""" % (IDS,C,az,el,PX,PX))
    print('errs',errs[:3],'media',round(u['tri']),u['out']); await b.close(); open(sys.argv[2],'wb').write(base64.b64decode(u['u'].split(',')[1]))
asyncio.run(m())
