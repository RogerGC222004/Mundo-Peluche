# Ejemplo (osito, v313): mete out/piel.json al juego como OS_PIEL y deja las funciones comunes de las pieles (pielBase, pielParts).
# Parte de una copia del juego de antes (aquí /tmp/os/bk_antes.html) y escribe /home/claude/mundo-peluche.html.
import json,re
s=open('/tmp/os/bk_antes.html',encoding='utf-8').read()
D=json.load(open('/tmp/os/out/piel.json'))
def rep(old,new,count=1):
  global s
  assert s.count(old)==count,(old[:90],s.count(old)); s=s.replace(old,new)
# 1) funciones comunes para las pieles de una sola pieza (antes eran solo del conejito)
a=s.index("  const mixHex=(a,b,t)=>"); b=s.index("\n",s.index("return [[skin,cjMat,0,0,0,1,1,1]"))+1
old=s[a:b]; assert 'cjParts' in old and old.count('\n')<20, old.count('\n')
od=json.dumps(D['costura'],separators=(',',':'))
new=("  const mixHex=(a,b,t)=>'#'+new THREE.Color(a).lerp(new THREE.Color(b),t).getHexString();\n"
"  const pielMat=(()=>{ const m=felt('#ffffff','rgba(0,0,0,.12)'); m.vertexColors=true; m.defines={FELT_TRI:''}; return m; })();   // una sola tela para todas las pieles (cada punto trae su color)\n"
"  const pielBase=D=>{ const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);\n"
"    const n=D.n, q=D.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=Uint8Array.from(new Uint8Array(u.buffer,n*9,n)), I=Uint16Array.from(new Uint16Array(u.buffer,n*10,D.f*3));\n"
"    const g=new THREE.BufferGeometry(), pos=new Float32Array(n*3), nor=new Float32Array(n*3); for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; }\n"
"    g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setIndex(new THREE.BufferAttribute(I,1));\n"
"    const seams=D.costura.map(P=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map(([z,y])=>new THREE.Vector3(0,y,z))),P.length,.0042,3,false));\n"
"    return {g, R, seams}; };\n"
"  const pielCol=(g,col)=>{ const c=g.clone(), n=c.attributes.position.count, a=new Float32Array(n*3); for(let i=0;i<n;i++){ const k=col(i); a[i*3]=k.r; a[i*3+1]=k.g; a[i*3+2]=k.b; } c.setAttribute('color',new THREE.BufferAttribute(a,3)); return c; };\n"
"  // la piel (un color por parte), la costura del centro y las piezas extra (naricita) comparten la misma tela: 1 solo dibujo por animalito\n"
"  const pielGeo=new Map(), pielParts=(kind,base,roles,seamHex,extra)=>{ const key=kind+'|'+roles.join()+'|'+seamHex+'|'+extra.map(e=>e[1]).join();\n"
"    if(!pielGeo.has(key)){ const R=base.R, C=roles.map(h=>new THREE.Color(h)), S=new THREE.Color(seamHex);\n"
"      pielGeo.set(key,[pielCol(base.g,i=>C[R[i]]), ...base.seams.map(g=>pielCol(g,()=>S)), ...extra.map(([g,h])=>{ const k=new THREE.Color(h); return pielCol(g,()=>k); })]); }\n"
"    const gs=pielGeo.get(key), nS=base.seams.length;\n"
"    return [[gs[0],pielMat,0,0,0,1,1,1], ...gs.slice(1,1+nS).map(g=>[g,pielMat,0,0,0,1,1,1]), ...extra.map((e,k)=>[gs[1+nS+k],pielMat,...e[2]])]; };\n"
"  const cjBase=pielBase(CJ_PIEL), cjParts=(A,B)=>{ const [nx,ny,nz,rx,ry]=CJ_PIEL.nariz;\n"
"    return pielParts('conejo',cjBase,[A,B,mixHex(A,'#ffffff',.4),mixHex(A,'#ffffff',.75)],shadeHex(A,.86),[[coneG,B,[nx,ny,nz-.006,rx*.9,ry*1.25,.018,Math.PI,0,0]]]); };\n"
"  // v313: el osito también es UNA sola piel suave, hecha con su mapa de partes (cabeza, hocico, orejitas, pancita, bracitos, piernas, pies y colita).\n"
"  // El hocico, la pancita, adentro de las orejitas, las almohaditas de las manos y las plantas van del color clarito. La naricita es oscura\n"
f"  const OS_PIEL={{n:{D['n']},f:{D['f']},q:{D['q']},eyes:{json.dumps(D['eyes'])},nariz:{json.dumps(D['nariz'])},costura:{od},b:'{D['b']}'}};\n"
"  const osBase=pielBase(OS_PIEL), osParts=(A,B)=>{ const [nx,ny,nz,rx,ry]=OS_PIEL.nariz;\n"
"    return pielParts('osito',osBase,[A,B],shadeHex(A,.7),[[sphereG,dark,[nx,ny,nz-.012,rx*1.05,ry*1.15,.032,0,0,0]]]); };\n")
s=s[:a]+new+s[b:]
# 2) la especie
a=s.index("    osito:{speed:1.0,"); b=s.index("colors:[['#a0703f','#e8c99a']",a); b=s.index("\n",b)+1
old=s[a:b]; cols=re.search(r"colors:\[\[.*?\]\]\}",old).group(0)
s=s[:a]+("    // v313: osito nuevo, de una sola piel suave (mira OS_PIEL arriba)\n"
         f"    osito:{{speed:1.0, eyes:OS_PIEL.eyes, build:(A,B)=>osParts(A,B), {cols},\n")+s[b:]
# 3) novedad (español e inglés)
rep("El conejito de la isla es nuevo: anda en 4 patitas, es suavecito de una sola pieza y tiene una oreja doblada y plantitas rosas.",
    "El conejito y el osito de la isla son nuevos: suavecitos y de una sola pieza. El conejito anda en 4 patitas y tiene una oreja doblada.",2)
rep("The island bunny is brand new: it walks on 4 paws, it's soft and made in one smooth piece, with one folded ear and pink paw pads.",
    "The island bunny and teddy bear are brand new: soft and made in one smooth piece. The bunny walks on 4 paws and has one folded ear.")
open('/home/claude/mundo-peluche.html','w',encoding='utf-8').write(s)
print('ok',len(s))
