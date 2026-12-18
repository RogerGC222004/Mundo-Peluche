# Mete el peluchito hongo nuevo al juego: python3 meter_hongo_al_juego.py juego.html out/piel.json
# mfPiel arma las 3 piezas (cuerpo con un bracito, sombrero blanco que el juego pinta de color, puntitos y laminitas, y el bracito que saluda)
# y MFK guarda dónde van los ojitos, el hombro del bracito y cuánto baja el sombrero al esconderse.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=round(.94/D['k_alto'],4)   # el alto (con sombrero) queda como el del peluchito de antes
D['k']=K
E=D['ojos']; A=D['hombro']
MFK={'e':[round(E[0]*K,3),round(E[1]*K,3),round(E[2]*K,3),round(E[3]*K,3),round(E[4],3),round(E[5],3)],'a':[round(A[0]*K,3),round(A[1]*K,3),round(A[2]*K,3),round(A[3],3)],'d':round(.55*D['laminas_y']*K,3),'w':1.3}
for k in ('ojos','hombro','laminas_y','k_alto'): D.pop(k)
s=open(HTML).read()
a=s.index('function mfInit(){')
NEW='''// v313: el peluchito hongo nuevo (#14 de los animalitos), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_hongo.py).
// Son 3 piezas suaves porque el juego las mueve aparte: el cuerpo (huevo crema con patitas, cachetitos rosas y un bracito), el sombrero
// (blanco, el juego lo pinta del color de cada hongo, con costuras en cruz) con sus puntitos y laminitas crema, y el bracito que saluda
const HG_PIEL=%s;
const MFK=%s;   // ojitos (lugar, tamaño y hacia dónde miran), hombro del bracito (lugar y ángulo), cuánto baja el sombrero al esconderse y cuánto sube el bracito al saludar
function mfPieza(D,COL,dy,sel){ const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const k=HG_PIEL.k, n=D.n, q=D.q/32767*k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I0=new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3);
  const C=COL.map(h=>new THREE.Color(h)), pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3), I=[];
  for(let i=0;i<n;i++){ pos[i*3]=P[i*3]*q; pos[i*3+1]=P[i*3+1]*q+dy*k; pos[i*3+2]=P[i*3+2]*q; for(let j=0;j<3;j++) nor[i*3+j]=N[i*3+j]/127; const c=C[R[i]]; col[i*3]=c.r; col[i*3+1]=c.g; col[i*3+2]=c.b; }
  for(let t=0;t<D.f;t++){ if(!sel || sel(R[I0[t*3]])) I.push(I0[t*3],I0[t*3+1],I0[t*3+2]); }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(I); return g; }
function mfTubos(L,col){ const k=HG_PIEL.k; return L.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([x,y,z])=>new THREE.Vector3(x*k,y*k,z*k))),Math.max(3,S.length/3|0),.0042*k,3,false),0,0,0,1,1,1,0,0,0,col]); }
function mfPiel(){ const D=HG_PIEL, k=D.k, H=MFK.a, arm=mfPieza(D.brazo,['#fff3e2'],-D.brazo.y0);
  const body=desMerge([[mfPieza(D.cuerpo,['#fff3e2','#ffa6bd'],0),0,0,0,1,1,1,0,0,0,'vc'],[arm,-H[0],H[1],H[2],1,1,1,0,0,-H[3],'vc'],...mfTubos(D.cuerpo.costura,'#e6d6c0')]);
  const COL=['#ffffff','#fffaf2','#f3dcc8'];
  const cap=desMerge([[mfPieza(D.sombrero,COL,0,r=>r===0),0,0,0,1,1,1,0,0,0,'vc'],...mfTubos(D.sombrero.costura,'#d6cec6')]);   // (el sombrero va blanco: el juego le pone el color de cada hongo)
  const spots=desMerge([[mfPieza(D.sombrero,COL,0,r=>r>0),0,0,0,1,1,1,0,0,0,'vc']]);   // puntitos y laminitas (no cambian de color)
  return {body, cap, spots, arm:desMerge([[arm,0,0,0,1,1,1,0,0,0,'vc']])}; }
'''%(json.dumps(D,separators=(',',':')),json.dumps(MFK,separators=(',',':')))
s=s[:a]+NEW+s[a:]
def rp(o,n,cnt=1):
  global s; assert s.count(o)==cnt,(o[:80],s.count(o)); s=s.replace(o,n)
c0=s.index("  const body=desMerge([[sph,0,.36,0,.25,.36,.23"); e0="const arm=desMerge([[sph,0,-.11,0,.065,.14,.065,0,0,0,'#fff3e2']]);"; c1=s.index(e0,c0)+len(e0)
s=s[:c0]+"  const HG=mfPiel(), body=HG.body, cap=HG.cap, arm=HG.arm;   // v313: las piezas nuevas (antes eran bolitas)"+s[c1:]
rp("spots:mk(desMerge(sp),MES_GMAT)","spots:mk(HG.spots,MES_GMAT)")
rp("MF.I.body.setMatrixAt(idx,_mfM);\n    _mfM.copy(_mfB).multiply(_mfT.makeTranslation(0,-.33*A.hide,0))","MF.I.body.setMatrixAt(idx,_mfM);\n    _mfM.copy(_mfB).multiply(_mfT.makeTranslation(0,-MFK.d*A.hide,0))")
rp("ang=.35+wk*(2.2+.45*Math.sin(performance.now()/90)); _mfM.copy(_mfB).multiply(_mfT.makeTranslation(.25,.47*hy,0))","ang=MFK.a[3]+wk*(MFK.w+.4*Math.sin(performance.now()/90)); _mfM.copy(_mfB).multiply(_mfT.makeTranslation(MFK.a[0],MFK.a[1]*hy,MFK.a[2]))")   # (el bracito sube hasta poquito arriba del hombro: si sube más se mete al sombrero)
rp("const e=A.e[k], sd=k?1:-1, r=.068*s, j=idx*2+k;","const e=A.e[k], sd=k?1:-1, r=MFK.e[3]*s, j=idx*2+k;")
rp("_mfV.set(sd*.088,.45*hy,.2).applyMatrix4(_mfB); _mfE.set(-.12,A.h+sd*.3,wad);","_mfV.set(sd*MFK.e[0],MFK.e[1]*hy,MFK.e[2]).applyMatrix4(_mfB); _mfE.set(MFK.e[5],A.h+sd*MFK.e[4],wad);")
for a_,b_ in (("Cuco y el venado, el conejo, la ardilla y el búho del bosque son nuevos","Cuco, el venado, el conejo, la ardilla y el búho del bosque y los peluchitos hongo de la meseta son nuevos"),
              ("Cuco and the forest deer, rabbit, squirrel and owl are brand new","Cuco, the forest deer, rabbit, squirrel and owl and the mesa mushroom plushies are brand new")):
  s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'MFK',MFK,len(NEW)//1024,'KB')
