# 6 vistas rectas (o ángulos del juego) del Cuco nuevo en el visor: python3 ver6.py salida.png [angulos]
import asyncio,sys,json,base64,os
from playwright.async_api import async_playwright
THREE=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
D=open('/tmp/cuco/out/ver.json').read()
OUT=sys.argv[1]; ANG=len(sys.argv)>2
HTML="""<!doctype html><canvas id=c width=480 height=480></canvas><script>%s</script><script>
const D=%s;
const R=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
R.outputEncoding=THREE.sRGBEncoding; R.useLegacyLights=true; THREE.ColorManagement.enabled=false;
const S=new THREE.Scene(); S.background=new THREE.Color('#00ff00'); S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,.95)); const dl=new THREE.DirectionalLight(0xffffff,.85); dl.position.set(3,6,5); S.add(dl);
const G=new THREE.Group(); S.add(G); let pend=0;
for(const m of D.meshes){ const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(m.pos,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(m.nrm,3)); g.setAttribute('uv',new THREE.Float32BufferAttribute(m.uv,2)); g.setIndex(m.idx);
  const t=new THREE.TextureLoader().load(m.tex,()=>{pend--;}); pend++; t.encoding=THREE.sRGBEncoding; if(m.rep) t.wrapS=THREE.RepeatWrapping; t.anisotropy=4;
  G.add(new THREE.Mesh(g,new THREE.MeshStandardMaterial({map:t,roughness:.92,metalness:0}))); }
const O=D.ojo; const eyeM=new THREE.MeshStandardMaterial({color:0x2a1a0e, roughness:.35}), ringM=new THREE.MeshStandardMaterial({color:0xd9c64a, roughness:.6}), shineM=new THREE.MeshBasicMaterial({color:0xffffff});
[-1,1].forEach(sd=>{ const e=new THREE.Group(); e.position.set(sd*O.x,O.y,O.z); e.rotation.y=sd*O.ang*Math.PI/180; e.scale.setScalar(O.r/.42); G.add(e);
  e.add(new THREE.Mesh(new THREE.SphereGeometry(.42,16,12),eyeM)); const ring=new THREE.Mesh(new THREE.TorusGeometry(.33,.07,6,20),ringM); ring.position.z=.27; e.add(ring);
  const sh=new THREE.Mesh(new THREE.SphereGeometry(.1,8,6),shineM); sh.position.set(.12*sd,.15,.38); e.add(sh); });
window.shot=(az,el,fix,dist,pers)=>{ const B=new THREE.Box3().setFromObject(G), C=B.getCenter(new THREE.Vector3()), Z=B.getSize(new THREE.Vector3());
  let R2=Math.max(Z.x,Z.y,Z.z)*.56; if(fix){ R2=fix*.62; C.set(0,fix/2,0); }
  let cam; const dir=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el));
  if(pers){ cam=new THREE.PerspectiveCamera(40,1,.1,400); cam.position.copy(C).addScaledVector(dir,dist); }
  else { cam=new THREE.OrthographicCamera(-R2,R2,R2,-R2,.1,400); cam.position.copy(C).addScaledVector(dir,Math.max(10,R2*5)); }
  if(Math.abs(el)>1) cam.up.set(0,0,1); cam.lookAt(C);
  const L2=new THREE.DirectionalLight(0xffffff,.45); L2.position.copy(cam.position); S.add(L2); R.render(S,cam); S.remove(L2); return R.domElement.toDataURL('image/png'); };
window.ready=()=>pend===0;
</script>""" % (THREE,D)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":480,"height":480}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    open('/tmp/cuco/ver/v.html','w').write(HTML); await pg.goto('file:///tmp/cuco/ver/v.html'); await pg.wait_for_function("window.ready && window.ready()",timeout=60000)
    if ANG: V=[(.6,.3,0,30,1),(2.4,.35,0,30,1),(-.9,.6,0,30,1),(0,.05,0,26,1),(3.14,1.2,0,34,1),(1.2,-.2,0,26,1)]
    else: V=[(0,0,float(os.environ.get('FIX','0')),0,0),(3.14159,0,float(os.environ.get('FIX','0')),0,0),(-1.5708,0,float(os.environ.get('FIX','0')),0,0),(1.5708,0,float(os.environ.get('FIX','0')),0,0),(0,1.5708,float(os.environ.get('FIX','0')),0,0),(0,-1.5708,float(os.environ.get('FIX','0')),0,0)]
    ims=[]
    for az,el,fx,ds,pe in V:
      u=await pg.evaluate("a=>shot(...a)",[az,el,fx,ds,pe]); ims.append(base64.b64decode(u.split(',')[1]))
    print('errs',errs[:3]); await b.close()
    import cv2,numpy as np
    ims=[cv2.imdecode(np.frombuffer(s,np.uint8),1) for s in ims]
    cv2.imwrite(OUT,np.concatenate([np.concatenate(ims[:3],1),np.concatenate(ims[3:],1)],0))
asyncio.run(m())
