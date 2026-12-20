# v314 (2): la causa real de los ojitos que se esconden a ~2 m. Correr después de meter_ojitos.py
import sys
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/mundo-peluche.html'
s=open(F).read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit('esperaba %d y hay %d: %s' % (n,c,a[:90]))
    s=s.replace(a,b)
# 1) el escondite de piezas chiquitas (v305) ya no toca los ojitos
rep("if(o.isMesh && r<AREA_SM_R){ o._smR=r; sm.push(o); }", "if(o.isMesh && r<AREA_SM_R && !o.userData.googly){ o._smR=r; sm.push(o); }")
rep("if(o.isMesh && r<AREA_SM_R){ o._smR=r; S.sm.push(o); }", "if(o.isMesh && r<AREA_SM_R && !o.userData.googly){ o._smR=r; S.sm.push(o); }")
rep("const AREA_SM_R=3, AREA_SM_K={min:.016, low:.012, mid:.01, high:.009, max:.008};   // v305:",
    "// v314: los ojitos (userData.googly) no entran aquí: el blanco y la bolita negra eran piezas chiquitas y se escondían a 2 a 4 m\nconst AREA_SM_R=3, AREA_SM_K={min:.016, low:.012, mid:.01, high:.009, max:.008};   // v305:")
# 2) sus piezas de siempre quedan apagadas mientras se dibujan todos juntos (otra parte del juego las podía volver a prender)
rep("const main=q===scene; if(e.own!==!main){ e.own=!main;", "const main=q===scene; if(e.own!==!main || (main && e.w.visible)){ e.own=!main;")
# 3) «siempre delante» solo con pasitos de profundidad (sin la parte por inclinación, que de lado podía asomar el ojo de atrás por la cabeza)
rep("""// v314: los ojitos van siempre delante de la piel, y la bolita negra delante de lo blanco (sin esto, en teléfonos con poca precisión
// para la profundidad la piel o lo blanco se dibujaban encima y los ojitos o la bolita desaparecían a unos metros)
function eyeFront(m,k){ m.polygonOffset=true; m.polygonOffsetFactor=-k; m.polygonOffsetUnits=-2*k; return m; }""",
"""// v314: los ojitos van siempre delante de la piel, y la bolita negra delante de lo blanco, cuando quedan casi pegados (de muy lejos)
// Solo con pasitos de la profundidad: con la parte por inclinación, de lado se asomaba la orilla del ojo de atrás por la cabeza
function eyeFront(m,k){ m.polygonOffset=true; m.polygonOffsetFactor=0; m.polygonOffsetUnits=-2*k; return m; }""")
open(F,'w').write(s); print('listo')
# 4) la lista de «copias en cero» (v220) apagaba su capa entre cuadros: como aquí la cuenta se pone al dibujar, se vuelve a prender
s=open(F).read()
a="for(const k of ['w','p','d']){ const im=I[k]; if(!im) continue; im.count=n; im.visible=n>0; if(n) im.instanceMatrix.needsUpdate=true; } }"
b="for(const k of ['w','p','d']){ const im=I[k]; if(!im) continue; im.count=n; im.visible=n>0; if(n){ im.instanceMatrix.needsUpdate=true; if(!(im.layers.mask&1)) im.layers.enable(0); } } }   // (la lista de copias en cero, v220, la apaga si la vio vacía)"
if s.count(a)!=1: sys.exit('no encontré el final de googlyDraw')
s=s.replace(a,b); open(F,'w').write(s); print('listo 4')
