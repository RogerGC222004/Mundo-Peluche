# Las gotitas al salpicar ya no gastan un dibujo cuando no hay ninguna en el aire (se esconden). Uso: python3 meter_gotitas.py juego.html
import sys
F=sys.argv[1]; s=open(F).read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep("  m.frustumCulled=false; scene.add(m); for(let i=0;i<N;i++) pos[i*3+1]=-999;\n  return {burst(x,y,z,amp){ const n=Math.round(8+amp*50);",
    "  m.frustumCulled=false; m.visible=false; scene.add(m); for(let i=0;i<N;i++) pos[i*3+1]=-999;   // v313: escondidas mientras no haya ninguna en el aire (no gastan dibujo)\n  return {burst(x,y,z,amp){ m.visible=true; const n=Math.round(8+amp*50);")
rep("      if(any||this.was) g.attributes.position.needsUpdate=true; this.was=any; }}; })();",
    "      if(any||this.was) g.attributes.position.needsUpdate=true; this.was=any; m.visible=any; }}; })();")
open(F,'w').write(s); print('ok')
s=open(F).read()
a="  if(any||this.was) g.attributes.position.needsUpdate=true; this.was=any; m.visible=any; }}; })();"
assert s.count(a)==1; s=s.replace(a,"  if(any||this.was) g.attributes.position.needsUpdate=true; this.was=any; m.visible=any; }, m}; })();")
a="    try{ renderer.compile(scene,camera); }catch(e){} if(cbWk) scene.remove(cbWk);"
assert s.count(a)==1; s=s.replace(a,"    try{ splash.m.visible=true; renderer.compile(scene,camera); splash.m.visible=false; }catch(e){} if(cbWk) scene.remove(cbWk);   // v313: las gotitas (escondidas mientras no salpicas) también se preparan aquí")
open(F,'w').write(s); print('ok precompila')
