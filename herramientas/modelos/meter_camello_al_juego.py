# Mete el camello nuevo al juego: python3 meter_camello_al_juego.py juego.html out/piel.json
# desCamelMesh arma el cuerpo (con la silla) y las 4 patas (la de adelante y la de atrás, en espejo para el otro lado), cada pata en su cadera
# para que siga caminando igual. La silla queda a la misma altura que antes (DES_SEAT), así tu muñeco va sentado igual.
import sys,json
HTML,PJ=sys.argv[1],sys.argv[2]; D=json.load(open(PJ))
K=round(2.55/D['silla_y'],4)   # lo de arriba de la silla queda en DES_SEAT (2.55), donde se sienta tu muñeco
D['k']=K; E=D.pop('ojos'); D.pop('silla_y')
EYE=[round(E[0]*K,3),round(E[1]*K,3),round(E[2]*K,3),round(E[3]*K,3),round(E[4],2),round(E[5],2),round(E[6],2)]
s=open(HTML).read()
a=s.index('function desCamelMesh(){'); b=s.index('function desCamelAnim(g,ph,amp){')
NEW='''// v313: el camello nuevo (#15 de los animalitos), hecho con la hoja de 6 vistas y el mapa de partes de Roger (herramientas/modelos/piel_camello.py).
// Cuerpo suave con joroba, cuello de una pieza, hocico y pechito claritos, colita con borla, la silla (cojín rojo con lo de arriba amarillo y mantitas azules)
// y 4 patas suaves con su pezuña que se mueven al caminar. Sin boca. La silla queda donde siempre (DES_SEAT)
const CM_PIEL=%s;
const CM_EYE=%s;   // ojitos saltones: lugar, tamaño y hacia dónde miran
function cmPieza(D,COL,c){ const s=atob(D.b), u=new Uint8Array(s.length); for(let i=0;i<s.length;i++) u[i]=s.charCodeAt(i);
  const k=CM_PIEL.k, n=D.n, q=D.q/32767*k, P=new Int16Array(u.buffer,0,n*3), N=new Int8Array(u.buffer,n*6,n*3), R=new Uint8Array(u.buffer,n*9,n), I=Uint16Array.from(new Uint16Array(u.buffer,n*10+(n*10)%%2,D.f*3));
  const C=COL.map(h=>new THREE.Color(h)), pos=new Float32Array(n*3), nor=new Float32Array(n*3), col=new Float32Array(n*3);
  for(let i=0;i<n;i++){ for(let j=0;j<3;j++){ pos[i*3+j]=P[i*3+j]*q-(c?c[j]*k:0); nor[i*3+j]=N[i*3+j]/127; } const cc=C[R[i]]; col[i*3]=cc.r; col[i*3+1]=cc.g; col[i*3+2]=cc.b; }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('color',new THREE.BufferAttribute(col,3)); g.setIndex(new THREE.BufferAttribute(I,1)); return g; }
function desCamelMesh(){ const D=CM_PIEL, k=D.k, T='#d9a86a';
  if(!desCamelMesh.geo){ const tub=D.cuerpo.costura.map(S=>[new THREE.TubeGeometry(new THREE.CatmullRomCurve3(S.map(([x,y,z])=>new THREE.Vector3(x*k,y*k,z*k))),S.length,.0042*k,3,false),0,0,0,1,1,1,0,0,0,'#b98a52']);
    desCamelMesh.geo={body:desMerge([[cmPieza(D.cuerpo,[T,'#efcf9c','#e8c18c','#6a4a2a','#8a5d35','#ff5b5b','#ffd23f','#4fa6e6']),0,0,0,1,1,1,0,0,0,'vc'],...tub]),
      del:desMerge([[cmPieza(D.pata_del,[T,'#b07a48'],D.pata_del.cadera),0,0,0,1,1,1,0,0,0,'vc']]), tras:desMerge([[cmPieza(D.pata_tras,[T,'#b07a48'],D.pata_tras.cadera),0,0,0,1,1,1,0,0,0,'vc']])}; }
  const G=desCamelMesh.geo, g=new THREE.Group(), body=new THREE.Mesh(G.body,DES_FVC); body.castShadow=true; g.add(body); g.userData.body=body; const legs=[];
  for(const [sx,kk] of [[-1,'del'],[1,'del'],[-1,'tras'],[1,'tras']]){ const c=D['pata_'+kk].cadera, p=new THREE.Group(); p.position.set(sx*c[0]*k,c[1]*k,c[2]*k); const l=new THREE.Mesh(G[kk],DES_FVC); l.scale.x=sx; l.castShadow=true; p.add(l); g.add(p); legs.push(p); }   // (las de la izquierda son las de la derecha en espejo)
  g.userData.legs=legs; g.traverse(o=>{ if(o.isMesh){ o.userData.noCol=true; o.userData.noBatch=true; } }); scene.add(g); return g; }
'''%(json.dumps(D,separators=(',',':')),json.dumps(EYE))
s=s[:a]+NEW+s[b:]
_v='// v295c: la pata del camello es lisa (se adelgaza, con la rodilla apenas marcada; antes anillos que parecían bambú) y el cuello es de una sola pieza\n'
if _v in s: s=s.replace(_v,'')   # (ya no aplica: ahora todo el camello es suave)
o="googlyEyes(U.eyes,.15,2.48,1.5,.085,{dir:[.55,.15,1], fit:U.body, key:'camel'});"
assert s.count(o)==1; s=s.replace(o,"googlyEyes(U.eyes,CM_EYE[0],CM_EYE[1],CM_EYE[2],CM_EYE[3],{dir:[CM_EYE[4],CM_EYE[5],CM_EYE[6]], fit:U.body, key:'camel'});")
for a_,b_ in (("Cuco, el venado, el conejo, la ardilla y el búho del bosque y los peluchitos hongo de la meseta son nuevos","Cuco, el venado, el conejo, la ardilla y el búho del bosque, los peluchitos hongo de la meseta y el camello del desierto son nuevos"),
              ("Cuco, the forest deer, rabbit, squirrel and owl and the mesa mushroom plushies are brand new","Cuco, the forest deer, rabbit, squirrel and owl, the mesa mushroom plushies and the desert camel are brand new")):
  s=s.replace(a_,b_)
open(HTML,'w').write(s); print('listo K',K,'ojos',EYE,len(NEW)//1024,'KB')
