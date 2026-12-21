# Las 6 vistas rectas (fondo verde, marco fijo) de una piel recién hecha, sin meterla al juego: python3 ver_malla.py out/malla.npz out/piel.json salida.png ALTO "#c1,#c2,..."
# (los colores van en el orden de los colores de la piel; ALTO es el alto del animal en las medidas del ajuste, como FIX en fotos_6_vistas.py)
import asyncio, sys, os, json, base64, numpy as np, cv2
from playwright.async_api import async_playwright
M=np.load(sys.argv[1]); D=json.load(open(sys.argv[2])); OUT=sys.argv[3]; FIX=float(sys.argv[4]); COL=sys.argv[5].split(',')
data=json.dumps({'bigotes':D.get('bigotes',[]),'P':M['P'].round(5).ravel().tolist(),'F':M['F'].ravel().tolist(),'R':M['R'].tolist(),'col':COL,'eyes':D['eyes'],'fix':FIX})
REAL=open('/home/claude/trabajo/threerepo/build/three.min.js').read()
HTML="<!doctype html><canvas id=c width=480 height=480></canvas><script>"+REAL+"</script><script>window.D="+data+""";
const r=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true}); r.outputColorSpace=THREE.SRGBColorSpace;
const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(D.P,3)); g.setIndex(D.F); g.computeVertexNormals();
const C=D.col.map(h=>new THREE.Color(h)), cc=new Float32Array(D.R.length*3); D.R.forEach((k,i)=>{ cc[i*3]=C[k].r; cc[i*3+1]=C[k].g; cc[i*3+2]=C[k].b; }); g.setAttribute('color',new THREE.BufferAttribute(cc,3));
const S=new THREE.Scene(); S.background=new THREE.Color('"""+('#ff00ff' if os.environ.get('FONDO')=='magenta' else '#00ff00')+"""'); S.add(new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:1})));
S.add(new THREE.HemisphereLight(0xffffff,0xb8a890,.95)); const dl=new THREE.DirectionalLight(0xffffff,.85); dl.position.set(3,6,5); S.add(dl);
const [ex,ey,ez,er,dx,dy,dz]=D.eyes; for(const s of [1,-1]){ const q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,0,1),new THREE.Vector3(dx*s,dy,dz).normalize());
  const w=new THREE.Mesh(new THREE.SphereGeometry(1,24,16),new THREE.MeshStandardMaterial({color:'#ffffff',roughness:.3})); w.position.set(ex*s,ey,ez); w.quaternion.copy(q); w.scale.set(er,er,er*.3); S.add(w);
  const k=new THREE.Mesh(new THREE.SphereGeometry(1,16,12),new THREE.MeshBasicMaterial({color:'#151515'})); k.position.set(ex*s,ey,ez).add(new THREE.Vector3(0,-er*.25,er*.34).applyQuaternion(q)); k.quaternion.copy(q); k.scale.set(er*.6,er*.6,er*.08); S.add(k); }
for(const b of (D.bigotes||[])) for(const s of [1,-1]){ const c=new THREE.CatmullRomCurve3([new THREE.Vector3(b[0]*s,b[1],b[2]),new THREE.Vector3(b[3]*s,b[4],b[5])]); S.add(new THREE.Mesh(new THREE.TubeGeometry(c,2,.006,5,false),new THREE.MeshStandardMaterial({color:'#f4f0e8',roughness:.8}))); }   // (bigotitos del ratoncito)
window.shot=(az,el)=>{ const R2=D.fix*.62, cam=new THREE.OrthographicCamera(-R2,R2,R2,-R2,.01,50), Ce=new THREE.Vector3(0,D.fix/2,0), dir=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el));
  cam.position.copy(Ce).addScaledVector(dir,10); if(Math.abs(el)>1) cam.up.set(0,0,1); cam.lookAt(Ce); const L2=new THREE.DirectionalLight(0xffffff,.45); L2.position.copy(cam.position); S.add(L2); r.render(S,cam); S.remove(L2); return r.domElement.toDataURL('image/png'); };
</script>"""
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg=await b.new_page(viewport={"width":480,"height":480}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    async def route(r): await r.fulfill(body=HTML.encode(), content_type="text/html; charset=utf-8")
    await pg.route("https://test.local/", route); await pg.goto("https://test.local/"); await pg.wait_for_function("window.shot", timeout=60000)
    ims=[]
    VV=[tuple(map(float,v.split(','))) for v in os.environ['VISTAS'].split(';')] if os.environ.get('VISTAS') else [(0,0),(3.14159,0),(-1.5708,0),(1.5708,0),(0,1.5708),(0,-1.5708)]   # VISTAS="az,el;az,el" para otras (de 3 en 3)
    for az,el in VV:
      u=await pg.evaluate("([a,e])=>shot(a,e)",[az,el]); ims.append(cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1))
    if errs: print('errs',errs[:3])
    await b.close()
  ims+=[np.zeros_like(ims[0])]*((-len(ims))%3); cv2.imwrite(OUT,np.concatenate([np.concatenate(ims[i:i+3],1) for i in range(0,len(ims),3)],0))
asyncio.run(m())
