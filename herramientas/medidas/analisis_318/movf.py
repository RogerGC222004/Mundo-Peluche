import sys; sys.argv=['x']
B=open('/home/claude/trabajo/an/base.py').read(); import re; B=re.sub(r'"width":\s*\d+,\s*"height":\s*\d+','"width":780,"height":360',B); exec(B)
import base64,io
from PIL import Image
async def m():
  async with async_playwright() as p:
    b,pg,ev=await abrir(p,'mid',780,360); fs=[]
    await ev("(()=>{ const c=renderer.domElement; const t=TELEPORTS.find(q=>q.id==='bosque')||TELEPORTS[0]; __lugar(t.x,t.z,t.yHint); __F(40); return 1; })()")
    for per in ('third','first'):
      for mv in ('no','suave','fuerte'):
        s=await ev("""(()=>{ settings.gx=%s; applySettings(); setCam('%s'); __F(20); for(let i=0;i<8;i++){ yaw+=.05; const t=performance.now(); while(performance.now()-t<33); __F(1); } return renderer.domElement.toDataURL('image/jpeg',.9); })()"""%("{}" if mv=='no' else "{mov:'%s'}"%mv,per))
        fs.append(Image.open(io.BytesIO(base64.b64decode(s.split(',')[1]))).convert('RGB'))
    w,h=fs[0].size; print(w,h); o=Image.new('RGB',(w*2,h*3))
    for i,f in enumerate(fs): o.paste(f,((i//3)*w,(i%3)*h))
    o.save('movf.jpg',quality=88); await b.close()
asyncio.run(m())
