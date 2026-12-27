src=open('/home/claude/trabajo/an/letr.py').read()
import re,sys
cv=open('/tmp/cv.py').read().replace('if r.request.url.startswith("https://test.local")','if "texturas-ia" in r.request.url: await r.fulfill(path="/home/claude/mundo-peluche/"+r.request.url.split("/")[-1],content_type="application/json")\n    elif r.request.url.startswith("https://test.local")')
open('/tmp/cv_ia.py','w').write(cv)
base=open('/home/claude/trabajo/an/base.py').read().replace('/tmp/cv.py','/tmp/cv_ia.py')
src=src.replace("exec(open('/home/claude/trabajo/an/base.py').read())","exec(base)")
i=src.index("r['clásico']=json"); j=src.index("      R[j]=r;")
src=src[:i]+"""await ev("texIASet(true); 1"); await pg.wait_for_timeout(9000); await ev("(()=>{ let n=0; for(const r of TEX_IA_REG) if(r.vago?r.vago.con:r.ai) n++; window.__ia=[TEX_IA_REG.length,n]; })(); 1"); print(await ev("JSON.stringify(__ia)")); r['ia']=json.loads(await ev("JSON.stringify(__let())")); await ev("I18N.set('en'); 1"); await pg.wait_for_timeout(900); r['ia inglés']=json.loads(await ev("JSON.stringify(__let())")); await ev("I18N.set('es'); texIASet(false); 1"); await pg.wait_for_timeout(500); r['de vuelta a clásico']=json.loads(await ev("JSON.stringify(__let())"))
"""+src[j:]
exec(src)
