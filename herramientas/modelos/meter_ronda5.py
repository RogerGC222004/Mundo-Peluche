# Ronda 5 de animaciones: delfín, ballena, tortuga marina, mantarraya, pulpo, calamar y medusa con articulaciones en la tarjeta de video.
# Cada parte gira desde su base (rotaciones encadenadas de la punta a la raíz) y la piel se estira entre las partes.
# Uso: python3 meter_ronda5.py juego.html   (lo cambia en su lugar)
import sys
F=sys.argv[1]; s=open(F).read()
def rep(a,b,n=1):
  global s
  c=s.count(a); assert c==n, (c,a[:80]); s=s.replace(a,b)

GL=r'''// v313: ronda 5 de animaciones: los animales grandes del mar se mueven con articulaciones en la tarjeta de video.
// Cada aleta, cola o tentáculo gira desde su base (de la puntita hacia la raíz, como huesitos) y la piel se estira entre las partes, sin desprenderse.
// Los ojitos van aparte (se ponen con la compu): por eso la cabeza no se dobla, y lo poquito que se mueve (tortuga y medusa) se copia en UW_EYEHEAD
const UW_GLSL=`uniform float uT;
attribute float aw;
float uwSm(float a,float b,float x){ float t=clamp((x-a)/(b-a),0.0,1.0); return t*t*(3.0-2.0*t); }
vec3 uwR(vec3 p,vec3 c,vec3 ax,float a){ vec3 v=p-c; float s=sin(a), k=cos(a); return c+v*k+cross(ax,v)*s+ax*dot(ax,v)*(1.0-k); }
vec3 uwRN(vec3 n,vec3 ax,float a){ float s=sin(a), k=cos(a); return n*k+cross(ax,n)*s+ax*dot(ax,n)*(1.0-k); }
float uwPh(){
#ifdef USE_INSTANCING
  return instanceMatrix[3][0]*.31+instanceMatrix[3][2]*.17;
#else
  return modelMatrix[3][0]*.31+modelMatrix[3][2]*.17;
#endif
}
#define UWROT(c,ax,a) { float a_=(a); p=uwR(p,c,ax,a_); n=uwRN(n,ax,a_); }
`;
const UW_BEND={
  dolphin:`float w=uT*4.0+ph, sx=q.x<0.0?-1.0:1.0;
    float fl=uwSm(.44,.52,abs(q.x))*uwSm(-.28,-.36,q.y)*uwSm(-.3,-.15,q.z)*uwSm(.5,.38,q.z);
    if(fl>0.0) UWROT(vec3(sx*.46,-.4,q.z),vec3(0.0,0.0,sx),fl*(.2*sin(uT*1.5+ph*1.3)+.07*sin(w)))
    UWROT(vec3(0.0,-.11,-1.05),vec3(1.0,0.0,0.0),uwSm(-.98,-1.12,q.z)*.3*sin(w-2.4))
    UWROT(vec3(0.0,-.1,-.82),vec3(1.0,0.0,0.0),uwSm(-.72,-.92,q.z)*.22*sin(w-1.6))
    UWROT(vec3(0.0,-.07,-.4),vec3(1.0,0.0,0.0),uwSm(-.25,-.55,q.z)*.13*sin(w-.8))
    UWROT(vec3(0.0,.04,.3),vec3(1.0,0.0,0.0),uwSm(.45,.15,q.z)*.06*sin(w))`,
  whale:`float w=uT*1.4+ph, sx=q.x<0.0?-1.0:1.0, f=uwSm(.4,.8,aw);
    if(f>0.0){ float wf=uT*1.1+ph*1.1;
      UWROT(vec3(sx*.6,-.44,q.z),vec3(0.0,0.0,sx),f*uwSm(.55,.68,abs(q.x))*.16*sin(wf-.9))
      UWROT(vec3(sx*.3,-.34,.12),vec3(0.0,sx,0.0),f*.1*cos(wf))
      UWROT(vec3(sx*.3,-.34,q.z),vec3(0.0,0.0,sx),f*.3*sin(wf)) }
    UWROT(vec3(0.0,.03,-1.1),vec3(1.0,0.0,0.0),uwSm(-1.03,-1.17,q.z)*.22*sin(w-2.4))
    UWROT(vec3(0.0,.03,-.85),vec3(1.0,0.0,0.0),uwSm(-.75,-.95,q.z)*.15*sin(w-1.6))
    UWROT(vec3(0.0,.03,-.45),vec3(1.0,0.0,0.0),uwSm(-.3,-.6,q.z)*.09*sin(w-.8))
    UWROT(vec3(0.0,.05,.1),vec3(1.0,0.0,0.0),uwSm(.25,-.05,q.z)*.045*sin(w))`,
  turtle:`float w=uT*1.6+ph, sx=q.x<0.0?-1.0:1.0, fa=uwSm(.8,.95,aw), ba=uwSm(.4,.55,aw)*(1.0-fa);
    if(fa>0.0){
      UWROT(vec3(sx*.9,0.0,q.z),vec3(0.0,0.0,sx),fa*uwSm(.85,.98,abs(q.x))*.25*sin(w-.9))
      UWROT(vec3(sx*.55,0.0,.22),vec3(1.0,0.0,0.0),fa*.28*cos(w))
      UWROT(vec3(sx*.55,0.0,.22),vec3(0.0,sx,0.0),-fa*.3*cos(w))
      UWROT(vec3(sx*.55,0.0,q.z),vec3(0.0,0.0,sx),fa*.5*sin(w)) }
    if(ba>0.0){
      UWROT(vec3(sx*.11,0.0,-.81),vec3(0.0,sx,0.0),ba*.12*sin(w*.5+ph))
      UWROT(vec3(sx*.11,0.0,q.z),vec3(0.0,0.0,sx),ba*.22*sin(w+1.4)) }
    float hd=uwSm(.58,.7,q.z)*uwSm(.25,.17,abs(q.x)), hs=sin(w-.6);
    p.z+=hd*.05*(.5+.5*hs); p.y+=hd*.012*hs;`,
  manta:`float sx=q.x<0.0?-1.0:1.0, ax=abs(q.x), w=uT*2.0+ph+q.z*.9, wt=uT*1.3+ph;
    UWROT(vec3(sx*1.0,0.0,q.z),vec3(0.0,0.0,sx),uwSm(.95,1.08,ax)*.3*sin(w-1.3))
    UWROT(vec3(sx*.75,0.0,q.z),vec3(0.0,0.0,sx),uwSm(.7,.82,ax)*.24*sin(w-.65))
    UWROT(vec3(sx*.45,0.0,q.z),vec3(0.0,0.0,sx),uwSm(.42,.55,ax)*.18*sin(w))
    UWROT(vec3(0.0,0.0,-.95),vec3(0.0,1.0,0.0),uwSm(-.9,-1.0,q.z)*.3*sin(wt-.9))
    UWROT(vec3(0.0,0.0,-.68),vec3(0.0,1.0,0.0),uwSm(-.62,-.74,q.z)*.2*sin(wt))`,
  octo:`float r=length(q.xz), tw=uwSm(.5,.62,r)*max(uwSm(.62,.5,q.y),uwSm(.6,.7,r));
    float cyc=fract((uT+ph*2.0)/14.0), g=uwSm(0.0,.04,cyc)*uwSm(.2,.07,cyc);
    float an=atan(q.z,q.x), at=floor(an/.7853982+.5)*.7853982; tw*=uwSm(.39,.25,abs(an-at));
    if(tw>0.0){ vec2 d=vec2(cos(at),sin(at)); vec3 ax=vec3(-d.y,0.0,d.x); float w=uT*1.8+ph+at*1.7;
      UWROT(vec3(d.x*.72,.08,d.y*.72),ax,tw*uwSm(.66,.78,r)*(.22*sin(w-.9)+.3*g))
      UWROT(vec3(d.x*.56,.08,d.y*.56),ax,tw*(.12*sin(w)-.6*g))
      UWROT(vec3(d.x*.5,.08,d.y*.5),vec3(0.0,1.0,0.0),tw*.12*sin(w*.6+1.0)) }
    float hm=uwSm(.95,1.15,q.y), b=.03*sin(uT*1.3+ph)-.12*g;
    p.xz*=1.0+hm*b; p.y+=hm*(q.y-.95)*(-b*.7);`,
  squid:`float sx=q.x<0.0?-1.0:1.0, cyc=fract((uT+ph)/2.6);
    float g=uwSm(0.0,.1,cyc)*uwSm(.42,.14,cyc), g2=uwSm(.05,.18,cyc)*uwSm(.55,.25,cyc);
    float fin=uwSm(.22,.29,abs(q.x))*uwSm(.42,.52,q.z);
    if(fin>0.0) UWROT(vec3(sx*.23,-.03,q.z),vec3(0.0,0.0,sx),fin*.4*sin(uT*5.0+ph-q.z*9.0))
    p.xy*=1.0-.1*g*uwSm(-.12,.08,q.z);
    float ar=uwSm(-.42,-.6,q.z);
    if(ar>0.0){ float w=uT*2.2+ph; p.xy*=1.0-.35*g2*ar;
      UWROT(vec3(0.0,0.0,-1.0),vec3(0.0,1.0,0.0),uwSm(-.95,-1.05,q.z)*.18*sin(w-1.6))
      UWROT(vec3(0.0,0.0,-.75),vec3(1.0,0.0,0.0),uwSm(-.7,-.8,q.z)*.12*cos(w*.8-.8))
      UWROT(vec3(0.0,0.0,-.5),vec3(0.0,1.0,0.0),ar*.1*sin(w)) }`,
  jelly:`float w=uT*2.6+ph, c=.5+.5*sin(w);
    if(q.y>-.06){ p.xz*=1.0-.14*c*uwSm(.62,0.0,q.y); p.y*=1.0+.06*c; }
    else { float dep=-q.y, a=atan(q.z,q.x); p.xz*=1.0-.14*(.5+.5*sin(w-dep*1.6));
      vec3 ax=vec3(cos(ph*3.0),0.0,sin(ph*3.0)); float ws=uT*1.3+ph;
      UWROT(vec3(0.0,-.75,0.0),ax,uwSm(-.7,-.85,q.y)*.12*sin(ws-1.6))
      UWROT(vec3(0.0,-.35,0.0),ax,uwSm(-.3,-.45,q.y)*.09*sin(ws-.8))
      UWROT(vec3(0.0,-.06,0.0),ax,uwSm(-.06,-.15,q.y)*.06*sin(ws))
      p.x+=sin(uT*1.6+ph+a*3.0+q.y*2.0)*.05*dep; p.z+=cos(uT*1.4+ph+a*2.0+q.y*2.0)*.05*dep; }`
};
function uwAnimMat(mat,k){ const code=UW_BEND[k]; if(!code) return mat;   // un material que se mueve como el animal k (se puede usar en copias o en uno solito)
  mat.onBeforeCompile=sh=>{ sh.uniforms.uT=UW_T;
    sh.vertexShader=UW_GLSL+'void uwBend(inout vec3 p, inout vec3 n, float ph){ vec3 q=p;\n'+code+'\n}\n'+sh.vertexShader
      .replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\n{ vec3 uwQ=position; uwBend(uwQ,objectNormal,uwPh()); }')
      .replace('#include <begin_vertex>','#include <begin_vertex>\n{ vec3 uwN=vec3(0.0,1.0,0.0); uwBend(transformed,uwN,uwPh()); }'); };
  mat.customProgramCacheKey=()=>'uwB'+k; return mat; }
const uwSmJ=(a,b,x)=>{ const t=Math.max(0,Math.min(1,(x-a)/(b-a))); return t*t*(3-2*t); };   // (la misma curvita de la tarjeta de video)
const _uaHM=new THREE.Matrix4();
const UW_EYEHEAD={   // lo que se mueve la cabeza (para que los ojitos la sigan): la tortuga asoma la cabeza y la medusa aprieta la campana
  turtle:(t,ph)=>{ const hs=Math.sin(t*1.6+ph-.6); return _uaHM.makeTranslation(0,.012*hs,.05*(.5+.5*hs)); },
  jelly:(t,ph)=>{ const c=.5+.5*Math.sin(t*2.6+ph), s=1-.14*c*uwSmJ(.62,0,.267); return _uaHM.makeScale(s,1+.06*c,s); } };
'''
rep("(function uwAnimals(){", GL+"(function uwAnimals(){")
rep("function uwBallenaGeo(){","function uwWeldMax(g){ const P=g.attributes.position, A=g.attributes.aw, M=new Map(), key=i=>Math.round(P.getX(i)*500)+','+Math.round(P.getY(i)*500)+','+Math.round(P.getZ(i)*500);   // v313: los puntos repetidos en la orilla de un color (mismo lugar) toman el mismo peso: así la aleta no se despega al moverse\n  for(let i=0;i<P.count;i++){ const k=key(i), v=A.getX(i); if(!(M.get(k)>=v)) M.set(k,v); } for(let i=0;i<P.count;i++) A.setX(i,M.get(key(i))); return g; }\nfunction uwBallenaGeo(){")
rep("aw[i]=R[i]>=2?1:0; g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }","aw[i]=R[i]>=2?1:0; g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); uwWeldMax(g); g.computeBoundingSphere(); return g; }")
rep("aw[i]=R[i]===4?1:R[i]===5?.6:0; g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); g.computeBoundingSphere(); return g; }","aw[i]=R[i]===4?1:R[i]===5?.6:0; g.setAttribute('aw',new THREE.BufferAttribute(aw,1)); uwWeldMax(g); g.computeBoundingSphere(); return g; }")

# materiales del mar: los 7 grandes con articulaciones
import re
a=s.index("    turtle:anim(std(),"); b=s.index("\n",a); rep(s[a:b], "    turtle:uwAnimMat(std(),'turtle'),")
a=s.index("    dolphin:anim(std(),"); b=s.index("\n",a); rep(s[a:b], "    dolphin:uwAnimMat(std(),'dolphin'),")
a=s.index("    whale:anim(std(),"); b=s.index("\n",a); rep(s[a:b], "    whale:uwAnimMat(std(),'whale'),")
a=s.index("    manta:anim(std(),"); b=s.index("\n",a); rep(s[a:b], "    manta:uwAnimMat(std(),'manta'),")
a=s.index("    octo:anim(std(),"); b=s.index("\n",a); rep(s[a:b], "    octo:uwAnimMat(std(),'octo'),")
a=s.index("    jelly:anim(glow("); b=s.index("\n",a); rep(s[a:b], "    jelly:uwAnimMat(glow({transparent:true, opacity:.62, depthWrite:false, side:THREE.DoubleSide}),'jelly'),")
a=s.index("    squid:anim(glow("); b=s.index("\n",a); rep(s[a:b], "    squid:uwAnimMat(glow({transparent:true, opacity:.85}),'squid') };")

# pulpo: a ratos se impulsa (brinquito); medusa: sube justo después de apretar la campana (con la misma hora y el mismo tiempito que la tarjeta de video)
rep("  if(e.k==='o'){ o.p.set(e.x, e.y0, e.z);",
    "  if(e.k==='o'){ const ph=e.x*.31+e.z*.17, cy=(((t+ph*2)/14)%1+1)%1; o.p.set(e.x, e.y0+uwSmJ(.02,.08,cy)*uwSmJ(.26,.1,cy)*.5*(e.s||1), e.z);")
rep("  if(e.k==='j'){ const b=Math.sin(t*2.6+e.ph); o.p.set(e.x+Math.sin(t*.07+e.ph)*4, e.y0+Math.sin(t*.25+e.ph)*2.5+b*.15, e.z+Math.cos(t*.09+e.ph)*4);",
    "  if(e.k==='j'){ const x=e.x+Math.sin(t*.07+e.ph)*4, z=e.z+Math.cos(t*.09+e.ph)*4, b=-Math.cos(t*2.6+x*.31+z*.17); o.p.set(x, e.y0+Math.sin(t*.25+e.ph)*2.5+b*.15, z);")

# delfín y ballena cabecean suavecito con cada coletazo; los ojitos siguen la cabeza
rep("        _uaE.set(o.pitch,o.yaw,o.roll); _uaM.compose(o.p,_uaQ.setFromEuler(_uaE),_uaS.set(s,s,s));",
    "        const ph=o.p.x*.31+o.p.z*.17; if(S.k==='dolphin') o.pitch+=.03*Math.sin(t*4+ph+2.6); else if(S.k==='whale') o.pitch+=.015*Math.sin(t*1.4+ph+2.6);   // v313: la cabeza cabecea con cada coletazo\n"
    "        _uaE.set(o.pitch,o.yaw,o.roll); _uaM.compose(o.p,_uaQ.setFromEuler(_uaE),_uaS.set(s,s,s));")
a=s.index("        const ES=UWA.eyeSpec[S.k]; if(ES && !(far"); b=s.index("\n",a); L=s[a:b]
L2=L.replace("_uaQ.setFromEuler(_uaE); for(const E of ES){","_uaQ.setFromEuler(_uaE); const HF=UW_EYEHEAD[S.k], EM=HF?_uaMH.multiplyMatrices(_uaM,HF(t,ph)):_uaM; for(const E of ES){",1)
assert L2.count("_uaM,E.W")==1 and L2.count("_uaM,E.D")==1
L2=L2.replace("_uaM,E.W","EM,E.W").replace("_uaM,E.D","EM,E.D")
rep(L,L2)
rep("_uaM2.premultiply(_uaM); eP.setMatrixAt(","_uaM2.premultiply(EM); eP.setMatrixAt(")
rep("const _uaM2=new THREE.Matrix4(), _uaQ2=","const _uaMH=new THREE.Matrix4(), _uaM2=new THREE.Matrix4(), _uaQ2=")

# los de la superficie (delfines, ballenas y tortugas que se ven desde arriba), la ballena junto a la tienda y los delfines del tubo de la ola: también se mueven
rep("  const mat=new THREE.MeshStandardMaterial({vertexColors:true, roughness:.85}); texIAMapHook([mat],UWA.piel||(UWA.piel=texIAOwnMap('mar_piel')));",
    "  const mat=new THREE.MeshStandardMaterial({vertexColors:true, roughness:.85}), am=k=>uwAnimMat(new THREE.MeshStandardMaterial({vertexColors:true, roughness:.85}),k), mD=am('dolphin'), mW=am('whale'), mT=am('turtle'); texIAMapHook([mat,mD,mW,mT],UWA.piel||(UWA.piel=texIAOwnMap('mar_piel')));   // (v313: los grandes con sus articulaciones, ver uwAnimMat)")
rep("  SEAL.I={dol:mk(G.dolphin,SEAL.dol.length), wha:mk(G.whale,SEAL.wha.length), tur:mk(G.turtle,SEAL.tur.length),",
    "  SEAL.I={dol:mk(G.dolphin,SEAL.dol.length,mD), wha:mk(G.whale,SEAL.wha.length,mW), tur:mk(G.turtle,SEAL.tur.length,mT),")
rep("  const m=new THREE.MeshStandardMaterial({vertexColors:true, roughness:.75});\n  WHL.L=",
    "  const m=uwAnimMat(new THREE.MeshStandardMaterial({vertexColors:true, roughness:.75}),'whale');   // v313: con sus articulaciones (cola y aletas)\n  WHL.L=")
rep("  const dm=ghost({vertexColors:!!G.dolphin, color:G.dolphin?0xb4d2e6:0x7f97ab});",
    "  const dm=uwAnimMat(ghost({vertexColors:!!G.dolphin, color:G.dolphin?0xb4d2e6:0x7f97ab}),'dolphin');   // v313: con su coletazo")
open(F,'w').write(s); print('ok')
