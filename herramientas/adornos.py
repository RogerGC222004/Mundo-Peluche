# Para trabajar los adornos con detalle de los planetas (AD en el juego), sin tener que ir a cada planeta.
#   python3 herramientas/adornos.py hoja TIPO salida.jpg [cerca|lejos|solido] [nombre,nombre…]   → una foto de cada adorno del planeta TIPO (solido = con su forma para chocar encima)
#   python3 herramientas/adornos.py tono TIPO                                                    → cuánta luz tiene el de cerca entre la del de lejos (1 = iguales): lo que falte se pone en «lu»
# Necesita three.js en herramientas/pruebas/threerepo/build/three.min.js (ver LEEME.md). JUEGO=/ruta/al/juego.html para usar otro.
import asyncio, base64, json, os, sys
from playwright.async_api import async_playwright
AQUI=os.path.dirname(os.path.abspath(__file__)); JUEGO=os.environ.get('JUEGO',AQUI+'/../fuente/mundo-peluche.html')
REAL=open(os.environ.get('THREE',AQUI+'/pruebas/threerepo/build/three.min.js')).read()
JS=r"""(()=>{ const R=renderer, luz=sc=>{ const s=new THREE.DirectionalLight(0xeef4ff,1.15); s.position.set(.5,.8,.3); sc.add(s,new THREE.HemisphereLight(0xbfd4ff,0x40305a,.55)); };
 const cerca=(m,tc)=>{ const g=m.G[1]; g.setAttribute('iT',new THREE.InstancedBufferAttribute(new Float32Array([...tc,1]),4)); const o=new THREE.InstancedMesh(g,adMat(m),1); o.setMatrixAt(0,new THREE.Matrix4()); o.frustumCulled=false; return o; };
 const lejos=(t,k,tc)=>{ const g=adJunta([{k,s:1,p:new THREE.Vector3(),q:new THREE.Quaternion(),ti:tc}],t); let r; do r=g.next(); while(!r.done); const z=r.value.geometry.attributes.aO; for(let i=0;i<z.count;i++) z.setW(i,1000); r.value.frustumCulled=false; return r.value; };
 const medida=m=>{ const b=new THREE.Box3().setFromBufferAttribute(m.G[1].attributes.position); return [b.getCenter(new THREE.Vector3()),b.getSize(new THREE.Vector3()).length()*.56]; };
 window.__hojaAd=(t,modo,L)=>{ L=L||Object.keys(AD[t].m); const cols=Math.min(5,Math.ceil(Math.sqrt(L.length*1.4))), fil=Math.ceil(L.length/cols), W=1500, H=Math.round(1500/cols*fil), cw=W/cols, ch=H/fil; R.setPixelRatio(1); R.setSize(W,H,false); R.setRenderTarget(null); R.setScissorTest(true); L.forEach((k,i)=>{ const m=adMolde(t,k,1), sc=new THREE.Scene(); sc.background=new THREE.Color('#a9bccf'); luz(sc); const T=m.ex.ti||AD[t].tin, tc=adCol(T[i%T.length]), [c,r]=medida(m), d=r/Math.tan(12*Math.PI/180); sc.add(modo==='lejos'?lejos(t,k,tc):cerca(m,tc)); ADN.U.uD.value=modo==='lejos'?d/2.6:1e6;
   if(modo==='solido'){ const b=adCuerpo(m,1); b.traverse(x=>{ if(x.isMesh) x.material=new THREE.MeshBasicMaterial({color:'#ff00ff',wireframe:true}); }); sc.add(b); } const p=new THREE.Mesh(new THREE.CircleGeometry(r*1.3,40).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({color:new THREE.Color((STY[t]||{}).ground||'#cbbfae').convertSRGBToLinear()})); sc.add(p); const cam=new THREE.PerspectiveCamera(24,cw/ch,.05,300); cam.position.set(c.x+.496*d,c.y+.314*d,c.z+.809*d); cam.lookAt(c); const X=(i%cols)*cw, Y=H-ch*(1+Math.floor(i/cols)); R.setViewport(X,Y,cw,ch); R.setScissor(X,Y,cw,ch); R.render(sc,cam); }); return R.domElement.toDataURL('image/jpeg',.92); };
 window.__tonoAd=t=>{ const o={}, tm=R.toneMapping, rt=new THREE.WebGLRenderTarget(256,256,{type:THREE.FloatType}), buf=new Float32Array(256*256*4); R.toneMapping=THREE.NoToneMapping; for(const k in AD[t].m){ const m=adMolde(t,k,1), sc=new THREE.Scene(), tc=adCol((m.ex.ti||AD[t].tin)[0]), [c,r]=medida(m), d=r/Math.tan(.2), v=[]; luz(sc); const a=cerca(m,tc); for(const q of [a,lejos(t,k,tc)]){ sc.add(q); let S=0, n=0; for(let i=0;i<4;i++){ const an=i*1.57+.4, cm=new THREE.PerspectiveCamera(22.9,1,.05,300); cm.position.set(c.x+Math.sin(an)*d*.97,c.y+d*.25,c.z+Math.cos(an)*d*.97); cm.lookAt(c); ADN.U.uD.value=q===a?1e6:d/3; R.setRenderTarget(rt); R.setClearColor(0,0); R.clear(); R.render(sc,cm); R.readRenderTargetPixels(rt,0,0,256,256,buf); for(let p=0;p<buf.length;p+=4) if(buf[p+3]>.5){ n+=3; for(let j=0;j<3;j++) S+=Math.min(1,buf[p+j]); } } v.push(S/n); sc.remove(q); } o[k]=[+(v[0]/v[1]).toFixed(2),m.ex.lu||1]; } R.toneMapping=tm; return JSON.stringify(o); }; return 1; })()"""
async def m():
  if len(sys.argv)<3 or sys.argv[1] not in('hoja','tono'): return print(open(__file__).read().split('import asyncio')[0])
  async with async_playwright() as p:
    html='<!doctype html><meta charset=utf-8>'+open(JUEGO).read().replace("function frame(){","window.__T={ev(s){return eval(s);}}; function frame(){",1); b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":876,"height":393})
    async def ruta(r):
      if r.request.url.startswith("https://test.local"): await r.fulfill(body=html.encode(), content_type="text/html; charset=utf-8")
      elif "three" in r.request.url: await r.fulfill(body=REAL, content_type="application/javascript")
      else: await r.abort()
    await pg.route("https://**/*", ruta); await pg.goto("https://test.local/", timeout=120000); await pg.wait_for_function("window.__T", timeout=180000); ev=lambda s: pg.evaluate("s=>__T.ev(s)", s); await ev("window.requestAnimationFrame=()=>0; 1"); await ev(JS); t=sys.argv[2]
    if sys.argv[1]=='tono':
      for k,(a,l) in json.loads(await ev("window.__tonoAd('%s')"%t)).items(): print(f'{k:12} {a}   (lu {l})'+('' if .85<a<1.15 else f'   ← poner lu {a*l:.2f}'))
    else:
      L=sys.argv[5].split(',') if len(sys.argv)>5 else None; u=await ev("window.__hojaAd('%s','%s',%s)"%(t,sys.argv[4] if len(sys.argv)>4 else 'cerca',json.dumps(L))); open(sys.argv[3],'wb').write(base64.b64decode(u.split(',')[1])); print('lista',sys.argv[3])
    await b.close()
asyncio.run(m())
