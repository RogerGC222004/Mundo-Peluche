# v314: mascotas del grupo A con la figura nueva de su animalito del mundo (conejito, gatito, cerdito, ovejita, patito, pingüino, ranita y búho)
import sys
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/mundo-peluche.html'
s=open(F).read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit('esperaba %d y hay %d: %s' % (n,c,a[:90]))
    s=s.replace(a,b)
NUEVO = r"""// v314: las mascotas que ya tienen su animalito nuevo en el mundo usan esa misma figura (una sola piel suave con huesitos y ojitos saltones),
// con los colores de la mascota. Las de la granja salen de CRIT_MK (como los patitos del picnic); el pingüino, la ranita y el búho, de su piel con huesitos (jiSkin)
const PET_NUEVO={pt_conejo:'conejo', pt_gato:'gatito', pt_cerdito:'cerdito', pt_oveja:'ovejita', pt_pato:'pato', pt_pinguino:'ping', pt_rana:'rana', pt_buho:'buho'};
function petNuevo(P){ const spec=P.spec, kind=PET_NUEVO[spec.id], fig=new THREE.Group(); let N=null;
  try{
    if(kind==='ping'||kind==='rana'||kind==='buho'){
      const J=kind==='ping'?jiSkin(fig,'ping',wiPingGeo(),DES_FVC,[0.188,1.07,0.375,0.105,[0.2,-0.05,0.98]])
        : kind==='rana'?jiSkin(fig,'rana',jiRanaGeo(),DES_FVC,[0.111,0.372,0.146,0.039,[0.38,0.29,0.88]])
        : jiSkin(fig,'buho',forAnimalGeo('buho'),DES_FVC,FORA_EYE.buho);
      if(!J.sk) return false; N={kind, sk:J.sk, fl:[]};
      if(kind==='ping') N.fl=[-1,1].map(e=>{ const f=new THREE.Group(); f.position.set(e*0.399,0.86,0.007); fig.add(f); const w=new THREE.Mesh(wiPingAla(),DES_FVC); w.scale.x=e; f.add(w); return f; }); }
    else { if(!CRIT_MK) return false; const B={conejo:spec.c2, gatito:'#f3c6d0', cerdito:'#f08aa0', ovejita:spec.dark||'#4a4550', pato:spec.beak||'#f39237'}[kind];
      const {g,body:b,eyes:E}=CRIT_MK(kind,spec.c,B), sk=critHuesos(kind,b); if(!sk){ g.parent&&g.parent.remove(g); return false; }
      if(g.parent) g.parent.remove(g); g.visible=true; fig.add(g); const ey=new THREE.Group(); sk.b.cabeza.add(ey); ey.position.setFromMatrixPosition(sk.hInv);
      googlyEyes(ey,E[0],E[1],E[2],E[3],{dir:kind==='pato'?[.35,.1,1]:[0,0,1], key:'pet:'+kind}); N={kind, sk, crit:true, fl:[]}; }
  }catch(e){ console.warn('mascota nueva',e); return false; }
  fig.traverse(o=>{ if(o.isMesh){ o.userData.petShared=true; o.userData.noBatch=true; o.userData.noCol=true; } });   // (sus piezas son las mismas de los animalitos del mundo: no se tiran al cerrar la tienda)
  P.body.add(fig); P.nw=N; return true; }
// cómo se mueve cada una (mv: qué tanto camina, de 0 a 1; hop: qué tan alto va su saltito)
function petNuevoAnim(pet,P,t,dt,mv,hop,inW){ const N=P.nw, S=N.sk, B=S.b, k=inW?0:mv, walk=k>.15;
  if(N.crit){ const c=N.c||(N.c={kind:N.kind, sk:S, ph:[pet.side+1,pet.side*2+2,3.1,4.7]}); c.phase=N.kind==='conejo'?pet.ph*.8/1.15:pet.ph; critAnim(c,t,k);
    if(N.kind==='pato' && !inW){ const s=Math.sin(pet.ph)*k; B.pierna_d.rotation.x=.5*s; B.pierna_i.rotation.x=-.5*s; } return; }   // (en tierra camina; en el agua patalea)
  if(N.kind==='rana'){ jiRanaAnim(N.a||(N.a={sk:S, ph:pet.side*2}),t,Math.min(1,hop/.2)); return; }
  if(N.kind==='ping'){ const q=N.a||(N.a={sk:S, hx:pet.side, hz:1.3}); q.ph=pet.ph; wiPingAnim(q,t,walk,99);
    N.fl.forEach((f,i)=>{ const sd=i?1:-1; f.rotation.set(walk?.25*Math.sin(pet.ph)*sd:0,0,sd*((walk?.12*Math.abs(Math.sin(pet.ph)):0)+(inW?.4+.3*Math.sin(t*6+i):0))); }); return; }   // en el agua rema con las aletas
  if(N.kind==='buho'){ const br=Math.sin((t+pet.side)*2.2), fl=(hop>.05||inW)?Math.sin(t*14)*.35:0; B.cuerpo.scale.set(1,1+.02*br,1+.012*br);
    B.cabeza.rotation.set(0,walk?0:Math.sin(t*.7+pet.side)*.6,0); if(B.ala_d) B.ala_d.rotation.set(0,0,.06+Math.abs(fl)); if(B.ala_i) B.ala_i.rotation.set(0,0,-.06-Math.abs(fl)); if(B.cola) B.cola.rotation.set(.08*Math.sin(t*.7),0,0); } }   // voltea a los lados y aletea al saltar
"""
rep("function buildPet(spec){", NUEVO+"function buildPet(spec){")
rep("  if(spec.k==='quad'){\n    const L=spec.legH||.2, by=L+.2,", "  if(PET_NUEVO[spec.id] && petNuevo(P)){ }   // v314: su animalito nuevo (ver petNuevo)\n  else if(spec.k==='quad'){\n    const L=spec.legH||.2, by=L+.2,")
rep("  for(const g of groups) mergeStatic(g);\n  root.traverse(o=>{ if(o.isMesh){ o.castShadow=o.parent===body||o.parent===P.head; o.receiveShadow=false; } });",
    "  if(!P.nw) for(const g of groups) mergeStatic(g);   // (la figura nueva ya es una sola piel)\n  root.traverse(o=>{ if(o.isMesh){ o.castShadow=P.nw?!!o.isSkinnedMesh:(o.parent===body||o.parent===P.head); o.receiveShadow=false; } });")
rep("  P.body.position.y=hop + (pet.v<.3?Math.sin(t*2.4)*.012:0);\n", "  P.body.position.y=hop + (pet.v<.3?Math.sin(t*2.4)*.012:0);\n  if(P.nw) petNuevoAnim(pet,P,t,dt,mv,hop,inW);   // v314: la figura nueva se mueve con sus huesitos\n")
rep("  if(want!==STP.id){ if(STP.inst){ studio.remove(STP.inst.root); STP.inst.root.traverse(o=>{ if(o.isMesh) o.geometry.dispose(); }); STP.inst=null; }",
    "  if(want!==STP.id){ if(STP.inst){ const R0=STP.inst.root; studio.remove(R0); R0.traverse(o=>{ if(o.isMesh && !o.userData.petShared) o.geometry.dispose(); }); GOOGLY.list=GOOGLY.list.filter(e=>{ let q=e.g; while(q && q!==R0) q=q.parent; return q!==R0; }); STP.inst=null; }   // (v314: sin tirar las piezas compartidas ni dejar sus ojitos en la lista)")
rep("  P.ears.forEach((e,i)=>e.rotation.x=Math.sin(t*3+i)*.1);\n}", "  P.ears.forEach((e,i)=>e.rotation.x=Math.sin(t*3+i)*.1);\n  if(P.nw) petNuevoAnim(P.nw.st||(P.nw.st={ph:0, side:1}),P,t,1/60,0,P.body.position.y,false);   // v314: quieta, mirando a los lados\n}")
open(F,'w').write(s); print('listo')
# (también al soltar una mascota del mundo)
s=open(F).read(); a="erse(o=>{ if(o.isMesh && o.geometry) o.geometry.dispose(); }); }"
i=s.index("function petDispose"); j=s.index(a,i)
s=s[:j]+"erse(o=>{ if(o.isMesh && o.geometry && !o.userData.petShared) o.geometry.dispose(); }); }   // (v314: las piezas compartidas con los animalitos del mundo no se tiran)"+s[j+len(a):]
open(F,'w').write(s); print('listo 2')
