# Los delfines de un mismo grupito ya no quedan encimados (en el mar y en la superficie): se separan de a pares después de sortear su lugar
# (los números al azar se sacan igual que antes: lo demás del mar queda donde estaba). Uso: python3 meter_delfines.py juego.html
import sys
F=sys.argv[1]; s=open(F).read()
def rep(a,b,n=1):
  global s
  c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
rep("function uwAnimMat(mat,k){",
'''function uwSepara(P,kx,kz,ax,az){   // v313: separa a los de un grupito de a pares hasta que ninguno quede encimado (ax: qué tan lejos de lado, az: de frente)
  for(let it=0;it<60;it++){ let ok=true;
    for(let i=0;i<P.length;i++) for(let j=i+1;j<P.length;j++){ const A=P[i], B=P[j], dx=(B[kx]-A[kx])/ax, dz=(B[kz]-A[kz])/az, d=Math.hypot(dx,dz); if(d>=1) continue;
      ok=false; const ux=d>1e-6?dx/d:1, uz=d>1e-6?dz/d:0, m=(1-d)/2*1.02; A[kx]-=ux*m*ax; A[kz]-=uz*m*az; B[kx]+=ux*m*ax; B[kz]+=uz*m*az; }
    if(ok) break; }
  return P; }
function uwAnimMat(mat,k){''')
# en el mar: ox va de lado y oz de frente (giran con el grupito); un delfín mide ~2.7 x su tamaño de largo y ~1.4 de ancho, y se mece 0.4 de lado
rep("for(let j=0;j<4+Math.floor(rnd()*3);j++) add('dolphin',{...C, ox:(rnd()-.5)*8, oz:(rnd()-.5)*8, oy:0, s:1.25+.3*rnd(), jp:C.jp+j*.7}); }",
    "const PD=[]; for(let j=0;j<4+Math.floor(rnd()*3);j++) PD.push({...C, ox:(rnd()-.5)*8, oz:(rnd()-.5)*8, oy:0, s:1.25+.3*rnd(), jp:C.jp+j*.7}); uwSepara(PD,'ox','oz',3.1,4.7).forEach(e=>add('dolphin',e)); }   // v313: sin encimarse")
# en la superficie: ox y oz no giran con el grupito (van en el mapa): la misma distancia para todos lados
rep("    for(let k=0;k<n;k++) SEAL.dol.push({pod, ox:(R(i*7+k,955)-.5)*9, oz:(R(i*7+k,957)-.5)*9, jp:R(i*7+k,959)*6.28, s:1.2+R(i*7+k,961)*.4}); }",
    "    const PD=[]; for(let k=0;k<n;k++) PD.push({pod, ox:(R(i*7+k,955)-.5)*9, oz:(R(i*7+k,957)-.5)*9, jp:R(i*7+k,959)*6.28, s:1.2+R(i*7+k,961)*.4}); SEAL.dol.push(...uwSepara(PD,'ox','oz',4.5,4.5)); }   // v313: sin encimarse")
open(F,'w').write(s); print('ok')
