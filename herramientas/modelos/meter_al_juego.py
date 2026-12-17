# Ejemplo (conejito, v313): mete out/piel.json y out/costura.json al juego. Parte de una copia del juego de antes (aquí /tmp/cj4/bk_bolitas.html)
# y escribe /home/claude/mundo-peluche.html. Para otro animal se cambian los textos que busca y el nombre de la especie.
import json,re
s=open('/tmp/cj4/bk_bolitas.html',encoding='utf-8').read()
D=json.load(open('/tmp/cj4/out/piel.json')); seams=json.load(open('/tmp/cj4/out/costura.json'))
def rep(old,new,count=1):
  global s
  assert s.count(old)==count, (old[:80], s.count(old)); s=s.replace(old,new)
# 1) la tela que se pega desde 3 lados (solo para materiales con FELT_TRI)
rep(r"""sh.vertexShader='#ifdef FELT_VA\nattribute vec3 feltSpk; varying vec3 vFeltSpk;\n#endif\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef FELT_VA\nvFeltSpk=feltSpk;\n#endif');""",
    r"""sh.vertexShader='#ifdef FELT_VA\nattribute vec3 feltSpk; varying vec3 vFeltSpk;\n#endif\n#ifdef FELT_TRI\nvarying vec3 vFtP; varying vec3 vFtN;\n#endif\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef FELT_VA\nvFeltSpk=feltSpk;\n#endif\n#ifdef FELT_TRI\nvFtP=position; vFtN=normal;\n#endif');   // v313: FELT_TRI: la pelusa de la tela se pega a la forma desde 3 lados (para las pieles de una sola pieza)""")
rep(r"""sh.fragmentShader=MP_GLSL_S2L+'uniform float rimK; uniform float feltRM; uniform float feltSat;\n#ifdef FELT_VA""",
    r"""sh.fragmentShader=MP_GLSL_S2L+'uniform float rimK; uniform float feltRM; uniform float feltSat;\n#ifdef FELT_TRI\nvarying vec3 vFtP; varying vec3 vFtN;\n#endif\n#ifdef FELT_VA""")
rep("""      .replace('#include <map_fragment>',`{ vec4 fx=texture2D(map,${MP_MUV});""",
    """      .replace('#include <map_fragment>',`{
        #ifdef FELT_TRI
          vec3 ftw=abs(normalize(vFtN)); ftw*=ftw; ftw*=ftw; ftw/=ftw.x+ftw.y+ftw.z; vec4 fx=texture2D(map,vFtP.zy*1.3)*ftw.x+texture2D(map,vFtP.xz*1.3)*ftw.y+texture2D(map,vFtP.xy*1.3)*ftw.z;
        #else
          vec4 fx=texture2D(map,${MP_MUV});
        #endif""")
# 2) la piel del conejito en lugar de la costura vieja
a=s.index("  // v313: la costura del centro del conejito"); b=s.index("\n",s.index("  const CJ_SEAM=",a))+1
cs=json.dumps(seams,separators=(',',':'))
code=("  // v313: el conejito es UNA sola piel suave, hecha con el mapa de partes de Roger (cada parte de un color). Por dentro tiene huesitos (bolitas) que se acomodaron hasta coincidir\n"
"  // con cada parte en las 6 vistas. Encima, una sola tela lisa los cubre a todos. Los colores van pintados en la tela (adentro de las orejitas, plantitas, pechito y colita)\n"
"  // y la pelusa de la tela se pega parejita por todo el cuerpo. Los huesitos están guardados en herramientas/modelos para animarlo después\n"
f"  const CJ_PIEL={{n:{D['n']},f:{D['f']},q:{D['q']},eyes:{json.dumps(D['eyes'])},nariz:{json.dumps(D['nariz'])},costura:{cs},b:'{D['b']}'}};\n"
"  const mixHex=(a,b,t)=>'#'+new THREE.Color(a).lerp(new THREE.Color(b),t).getHexString();\n"
"  const cjMat=(()=>{ const m=felt('#ffffff','rgba(0,0,0,.12)'); m.vertexColors=true; m.defines={FELT_TRI:''}; return m; })();\n"
"  const cjBase=(()=>{ const s=atob(CJ_PIEL.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);\n"
"    const n=CJ_PIEL.n, q=CJ_PIEL.q/32767, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=Uint8Array.from(new Uint8Array(u.buffer,n*9,n)), I=Uint16Array.from(new Uint16Array(u.buffer,n*10,CJ_PIEL.f*3));\n"
"    const g=new THREE.BufferGeometry(), pos=new Float32Array(n*3), nor=new Float32Array(n*3); for(let i=0;i<n*3;i++){ pos[i]=P[i]*q; nor[i]=N[i]/127; }\n"
"    g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setIndex(new THREE.BufferAttribute(I,1));\n"
"    const seams=CJ_PIEL.costura.map(P=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map(([z,y])=>new THREE.Vector3(0,y,z))),P.length,.0042,3,false));\n"
"    return {g, R, nose:coneG, seams}; })();\n"
"  const cjCol=(g,col)=>{ const c=g.clone(), n=c.attributes.position.count, a=new Float32Array(n*3); for(let i=0;i<n;i++){ const k=col(i); a[i*3]=k.r; a[i*3+1]=k.g; a[i*3+2]=k.b; } c.setAttribute('color',new THREE.BufferAttribute(a,3)); return c; };\n"
"  const cjGeo=new Map(), cjParts=(A,B)=>{ const key=A+B;\n"
"    if(!cjGeo.has(key)){ const R=cjBase.R, C=[A,B,mixHex(A,'#ffffff',.4),mixHex(A,'#ffffff',.75)].map(h=>new THREE.Color(h)), S=new THREE.Color(shadeHex(A,.86)), Bc=new THREE.Color(B);\n"
"      cjGeo.set(key,[cjCol(cjBase.g,i=>C[R[i]]), cjCol(cjBase.nose,()=>Bc), ...cjBase.seams.map(g=>cjCol(g,()=>S))]); }\n"
"    const [skin,nose,...seams]=cjGeo.get(key), [nx,ny,nz,rx,ry]=CJ_PIEL.nariz;\n"
"    return [[skin,cjMat,0,0,0,1,1,1],[nose,cjMat,nx,ny,nz-.006,rx*.9,ry*1.25,.018,Math.PI,0,0],...seams.map(g=>[g,cjMat,0,0,0,1,1,1])]; };   // la piel, la naricita y la costura comparten la misma tela: 1 solo dibujo por conejito\n")
s=s[:a]+code+s[b:]
# 3) la especie
a=s.index("    // v313: conejito nuevo en 4 patitas"); b=s.index("\n",s.index("    conejo:{hop:1",a))+1
old=s[a:b]; cols=re.search(r"colors:\[\[.*?\]\]\}",old)
if cols is None:
  nxt=s[b:b+400]; cols=re.search(r"colors:\[\[.*?\]\]\}",nxt); extra_end=b+cols.end(); assert nxt[:cols.start()].strip()=="" , nxt[:200]
  b=s.index("\n",extra_end)+1 if s[extra_end:extra_end+2]!=',\n' else extra_end+2
colstr=cols.group(0)
s=s[:a]+("    // v313: conejito nuevo en 4 patitas, de una sola piel suave (mira CJ_PIEL arriba)\n"
         f"    conejo:{{hop:1, speed:1.3, eyes:CJ_PIEL.eyes, build:(A,B)=>cjParts(A,B), {colstr},\n")+s[b:]
# 4) build(): una pieza puede traer su propio material
rep("const m=new THREE.Mesh(typeof sh==='string'?G[sh]:sh, gummy?gummyM(col):feltM(col));","const m=new THREE.Mesh(typeof sh==='string'?G[sh]:sh, gummy?gummyM(col):(typeof col==='object'?col:feltM(col)));")
open('/home/claude/mundo-peluche.html','w',encoding='utf-8').write(s)
print('ok',len(s))
# 5) la novedad del conejito (español e inglés)
s=open('/home/claude/mundo-peluche.html',encoding='utf-8').read()
rep("El conejito de la isla es nuevo: ahora anda en 4 patitas, con cachetitos, una oreja doblada y plantitas rosas.","El conejito de la isla es nuevo: anda en 4 patitas, es suavecito de una sola pieza y tiene una oreja doblada y plantitas rosas.",2)
rep("The island bunny is brand new: it now walks on 4 paws, with little cheeks, one folded ear and pink paw pads.","The island bunny is brand new: it walks on 4 paws, it's soft and made in one smooth piece, with one folded ear and pink paw pads.")
open('/home/claude/mundo-peluche.html','w',encoding='utf-8').write(s)
print('novedad ok')
