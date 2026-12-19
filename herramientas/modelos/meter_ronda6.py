# Ronda 6 de animaciones: los animales chiquitos del mar (peces, pez de la lucecita, caballito, cangrejo y pez volador) con articulaciones
# en la tarjeta de video (igual que la ronda 5: uwAnimMat y UW_BEND). Uso: python3 meter_ronda6.py juego.html   (lo cambia en su lugar; va después de meter_ronda5.py)
import sys
F=sys.argv[1]; s=open(F).read()
def rep(a,b,n=1):
  global s
  c=s.count(a); assert c==n, (c,a[:90]); s=s.replace(a,b)

# 1) los movimientos nuevos (se agregan a UW_BEND)
GL=r'''// v313: ronda 6 de animaciones: los animales chiquitos del mar. Los peces doblan el cuerpo de lado hasta la cola (la aleta de la cola va atrasada)
// y reman con las aletitas del pecho; el pez de la lucecita mece su antena; el caballito vibra su aletita y enrolla la colita; el cangrejo da pasitos
// y a ratos abre y cierra las pinzas; el pez volador pliega las alas cuando toca el agua y las abre cuando planea
const UW_SWIM={fish:7, sardine:8, clown:6, lantern:6, angler:3.5, flyfish:12};   // qué tan rápido menea la cola cada pez (la cabeza se mece igual, con la compu)
const uwF=v=>v.toFixed(3);
function uwPezCode(f,z1,z2,z3,a1,a2,a3,fin){   // cuerpo de pez: 3 vértebras de lado (z1, z2 y la de la cola z3) y, si tiene, las aletitas del pecho
  let c=`float w=uT*${uwF(f)}+ph, sx=q.x<0.0?-1.0:1.0;\n`;
  if(fin){ const [x0,x1,za,zb,yt,yc,zc,ff]=fin; c+=`float fn=uwSm(${uwF(x0)},${uwF(x1)},abs(q.x))*uwSm(${uwF(za-.03)},${uwF(za+.02)},q.z)*uwSm(${uwF(zb+.03)},${uwF(zb-.02)},q.z)*uwSm(${uwF(yt+.02)},${uwF(yt-.03)},q.y);
    if(fn>0.0){ UWROT(vec3(sx*${uwF(x0)},${uwF(yc)},${uwF(zc)}),vec3(0.0,sx,0.0),fn*.45*sin(uT*${uwF(ff)}+ph))
      UWROT(vec3(sx*${uwF(x0)},${uwF(yc)},q.z),vec3(0.0,0.0,sx),fn*.22*sin(uT*${uwF(ff)}+ph+1.2)) }\n`; }
  c+=`UWROT(vec3(0.0,0.0,${uwF(z3)}),vec3(0.0,1.0,0.0),uwSm(${uwF(z3+.04)},${uwF(z3-.07)},q.z)*${uwF(a3)}*sin(w-2.1))
    UWROT(vec3(0.0,0.0,${uwF(z2)}),vec3(0.0,1.0,0.0),uwSm(${uwF(z2+.06)},${uwF(z2-.1)},q.z)*${uwF(a2)}*sin(w-1.4))
    UWROT(vec3(0.0,0.0,${uwF(z1)}),vec3(0.0,1.0,0.0),uwSm(${uwF(z1+.08)},${uwF(z1-.1)},q.z)*${uwF(a1)}*sin(w-.7))`;
  return c; }
Object.assign(UW_BEND,{
  fish:uwPezCode(7,.1,-.12,-.32,.08,.2,.35,[.21,.24,-.03,.25,0,-.1,.12,9]),
  sardine:uwPezCode(8,.1,-.15,-.44,.07,.18,.32,null),
  clown:uwPezCode(6,.1,-.1,-.33,.06,.15,.28,[.24,.28,0,.21,.04,-.1,.1,9]),
  lantern:uwPezCode(6,.1,-.15,-.4,.07,.18,.32,[.22,.26,.04,.3,0,-.13,.17,8]),
  angler:uwPezCode(3.5,0,-.25,-.45,.05,.12,.3,[.44,.48,-.17,.12,.04,-.1,-.02,4])+`
    float an=uwSm(2.5,2.9,aw), lp=uwSm(1.5,1.9,aw)*(1.0-an);
    if(an>0.0){ UWROT(vec3(0.0,.6,.42),vec3(1.0,0.0,0.0),an*uwSm(.4,.46,q.z)*.18*sin(uT*1.6+ph-1.0))
      UWROT(vec3(0.0,.44,.12),vec3(1.0,0.0,0.0),an*(.1*sin(uT*1.6+ph)+.05*sin(uT*3.3+ph))) }
    p.y-=lp*max(0.0,q.z+.1)*.045*(.5+.5*sin(uT*1.6+ph));`,
  flyfish:`
#ifdef USE_INSTANCING
    float h=instanceMatrix[3][1]-(${uwF(SEA_Y)});
#else
    float h=1.0;
#endif
    float op=uwSm(.15,.7,h), sx=q.x<0.0?-1.0:1.0, w=uT*12.0+ph, tl=.3*(1.0-op)+.06;
    float wg=uwSm(.16,.24,abs(q.x))*uwSm(-.08,-.02,q.y)*uwSm(-.1,-.03,q.z)*uwSm(.38,.33,q.z);
    if(wg>0.0){ UWROT(vec3(sx*.17,.08,.22),vec3(0.0,sx,0.0),wg*1.1*(1.0-op))
      UWROT(vec3(sx*.17,.08,q.z),vec3(0.0,0.0,sx),-wg*(.25*(1.0-op)+.04*sin(uT*9.0+ph))) }
    UWROT(vec3(0.0,0.0,-.33),vec3(0.0,1.0,0.0),uwSm(-.29,-.4,q.z)*tl*1.4*sin(w-1.6))
    UWROT(vec3(0.0,0.0,-.1),vec3(0.0,1.0,0.0),uwSm(-.02,-.2,q.z)*tl*.6*sin(w-.8))`,
  seahorse:`float fw=uwSm(-.19,-.23,q.z)*uwSm(.29,.35,q.y)*uwSm(.69,.63,q.y), tc=sin(uT*.9+ph);
    if(fw>0.0) UWROT(vec3(0.0,0.0,-.17),vec3(0.0,1.0,0.0),fw*.5*sin(uT*16.0+ph-q.y*12.0))
    UWROT(vec3(0.0,-.1,-.13),vec3(1.0,0.0,0.0),uwSm(-.18,-.26,q.z)*uwSm(.16,.1,q.y)*.3*tc)
    UWROT(vec3(0.0,.14,-.05),vec3(1.0,0.0,0.0),uwSm(.12,.04,q.y)*.12*tc)`,
  crab:`float sx=q.x<0.0?-1.0:1.0, ax=abs(q.x), w=uT*9.0+ph+(sx>0.0?0.0:3.1416);
    float lg=uwSm(.33,.42,ax)*uwSm(.31,.25,q.z)*uwSm(.36,.28,q.y);
    if(lg>0.0){ float b0=uwSm(.02,.07,q.z), b2=uwSm(-.12,-.17,q.z), la=w+mix(mix(2.1,0.0,b0),4.2,b2), zc=mix(mix(-.06,.14,b0),-.25,b2);
      UWROT(vec3(sx*.36,.25,zc),vec3(0.0,sx,0.0),lg*.25*cos(la))
      UWROT(vec3(sx*.36,.25,q.z),vec3(0.0,0.0,sx),lg*.3*max(0.0,sin(la))) }
    float cy=fract((uT+ph*3.0)/5.0), pin=uwSm(0.0,.05,cy)*uwSm(.35,.25,cy)*(.5+.5*sin(uT*14.0));
    float cw=uwSm(.3,.36,ax)*uwSm(.62,.7,q.z)*uwSm(.44,.5,q.y);
    if(cw>0.0) UWROT(vec3(0.0,.47,.64),vec3(1.0,0.0,0.0),-cw*.35*pin)`
});
function uwLure(v,t,ph){   // dónde queda el foquito con la antena meciéndose (lo mismo que hace la tarjeta de video)
  v.set(0,0.355,0.571); const rx=(c1,c2,a)=>{ const dy=v.y-c1, dz=v.z-c2, k=Math.cos(a), s=Math.sin(a); v.y=c1+dy*k-dz*s; v.z=c2+dy*s+dz*k; };
  rx(.6,.42,.18*Math.sin(t*1.6+ph-1)); rx(.44,.12,.1*Math.sin(t*1.6+ph)+.05*Math.sin(t*3.3+ph)); return v; }
function uwPiezaDe(g,i0){   // los puntos que están en la misma pieza que el punto i0 (unidos por triangulitos; los repetidos en el mismo lugar cuentan como uno)
  const P=g.attributes.position, n=P.count, id=new Map(), w=new Int32Array(n), key=i=>Math.round(P.getX(i)*500)+','+Math.round(P.getY(i)*500)+','+Math.round(P.getZ(i)*500);
  for(let i=0;i<n;i++){ const k=key(i); if(!id.has(k)) id.set(k,id.size); w[i]=id.get(k); }
  const par=new Int32Array(id.size).map((_,i)=>i), f=a=>{ while(par[a]!==a){ par[a]=par[par[a]]; a=par[a]; } return a; };
  const I=g.index?g.index.array:null, nt=I?I.length:n; for(let t=0;t<nt;t+=3){ const a=f(w[I?I[t]:t]); par[f(w[I?I[t+1]:t+1])]=a; par[f(w[I?I[t+2]:t+2])]=a; }
  const r=f(w[i0]), out=new Uint8Array(n); for(let i=0;i<n;i++) out[i]=f(w[i])===r?1:0; return out; }
'''
rep("(function uwAnimals(){", GL+"(function uwAnimals(){")

# 2) los materiales
a=s.index("    fish:anim(std(),WAG), sardine:anim(std(),WAG), clown:anim(std(),WAG), lantern:anim(glow(),WAG),"); b=s.index("\n",a)
rep(s[a:b],"    fish:uwAnimMat(std(),'fish'), sardine:uwAnimMat(std(),'sardine'), clown:uwAnimMat(std(),'clown'), lantern:uwAnimMat(glow(),'lantern'),")
a=s.index("    seahorse:anim(std(),"); b=s.index("\n",a); rep(s[a:b],"    seahorse:uwAnimMat(std(),'seahorse'),")
a=s.index("    crab:anim(std(),"); b=s.index("\n",a); rep(s[a:b],"    crab:uwAnimMat(std(),'crab'),")
a=s.index("    angler:anim(std(),"); b=s.index(", lure:glow(",a); rep(s[a:b],"    angler:uwAnimMat(std(),'angler')")

# 3) la antena del pez de la lucecita es su propia pieza: aw=3 (la pieza del punto más alto)
rep("  for(let i=0;i<n;i++){ const r=s.charCodeAt(n*9+i); if(r===3||r===4) aw[i]=2; }",
    "  for(let i=0;i<n;i++){ const r=s.charCodeAt(n*9+i); if(r===3||r===4) aw[i]=2; }\n"
    "  { const P=g.attributes.position; let top=0; for(let i=1;i<n;i++) if(P.getY(i)>P.getY(top)) top=i; const A=uwPiezaDe(g,top); for(let i=0;i<n;i++) if(A[i]) aw[i]=3; }   // v313: la antena (su pieza) se mece (aw=3)")

# 4) la compu: la cabeza de los peces se mece al revés de la cola, el caballito cabecea y el foquito sigue la antena
rep("if(S.k==='dolphin') o.pitch+=.03*Math.sin(t*4+ph+2.6); else if(S.k==='whale') o.pitch+=.015*Math.sin(t*1.4+ph+2.6);",
    "if(S.k==='dolphin') o.pitch+=.03*Math.sin(t*4+ph+2.6); else if(S.k==='whale') o.pitch+=.015*Math.sin(t*1.4+ph+2.6); else if(UW_SWIM[S.k]) o.yaw+=.04*Math.sin(t*UW_SWIM[S.k]+ph+Math.PI); else if(S.k==='seahorse') o.pitch+=.06*Math.sin(t*1.1+ph);")
rep("        if(S.lure){ _uaL.set(0,0.355,0.571).applyMatrix4(_uaM);","        if(S.lure){ uwLure(_uaL,t,ph).applyMatrix4(_uaM);")

# 5) los del tubo de la ola y los peces voladores de la superficie también
rep("  const fm=ghost({vertexColors:!!G.fish, color:0xd4e6f2, opacity:.7});","  const fm=uwAnimMat(ghost({vertexColors:!!G.fish, color:0xd4e6f2, opacity:.7}),'fish');   // v313: con su colita")
rep("mD=am('dolphin'), mW=am('whale'), mT=am('turtle'); texIAMapHook([mat,mD,mW,mT],","mD=am('dolphin'), mW=am('whale'), mT=am('turtle'), mF=am('flyfish'); texIAMapHook([mat,mD,mW,mT,mF],")
rep("ff:mk(G.flyfish||G.fish,SEAL.ff.length),","ff:mk(G.flyfish||G.fish,SEAL.ff.length,G.flyfish?mF:mat),")
open(F,'w').write(s); print('ok')
# 6) el foquito brillaba negro: su material usa los colores de cada punto y la bolita no tenía (se pintan blancos: queda del color del foquito)
s=open(F).read()
a="  G.lure=new THREE.SphereGeometry(0.077,10,8);   // v313: del tamaño del foquito de la hoja"
assert s.count(a)==1
s=s.replace(a,a+"\n  G.lure.setAttribute('color',new THREE.BufferAttribute(new Float32Array(G.lure.attributes.position.count*3).fill(1),3));   // v313: sus puntos blancos (su material usa el color de cada punto: sin esto brillaba negro)")
open(F,'w').write(s); print('ok foquito')
