# Alisa las orillas entre colores: la línea donde se juntan dos colores se endereza (sus puntitos siguen una curva suave) sin agregar triángulos.
# Ambos lados del corte comparten los mismos puntos, así que se mueven juntos y no se abre ningún hueco.
import numpy as np
from collections import defaultdict
def alisar(partes,proj,vueltas=10,lam=.5,mu=-.53):
  # partes: lista de (V, F) de cada color (F con índices de su propio V). proj: pega puntos a la piel
  key=lambda p:(round(p[0],6),round(p[1],6),round(p[2],6))
  # puntos que salen en más de un color = orilla
  cuenta=defaultdict(set)
  for k,(V,F) in enumerate(partes):
    for p in V: cuenta[key(p)].add(k)
  orilla={q for q,s in cuenta.items() if len(s)>1}
  # vecinos a lo largo de la orilla: aristas del borde de cada pedazo (las que usa un solo triángulo)
  vec=defaultdict(set)
  for V,F in partes:
    ar=defaultdict(int)
    for a,b,c in F:
      for u,v in ((a,b),(b,c),(c,a)): ar[(min(u,v),max(u,v))]+=1
    for (u,v),n in ar.items():
      if n==1:
        ku,kv=key(V[u]),key(V[v])
        if ku in orilla and kv in orilla: vec[ku].add(kv); vec[kv].add(ku)
  libres=[q for q in orilla if len(vec[q])==2]   # donde se juntan 3 colores (o la orilla se corta) el punto se queda quieto
  pos={q:np.array(q,float) for q in orilla}
  for it in range(vueltas):
    for f in (lam,mu):   # paso que suaviza y paso que devuelve el tamaño (así las rayitas no se encogen)
      nuevo={}
      for q in libres:
        a,b=vec[q]; m=(pos[a]+pos[b])/2; nuevo[q]=pos[q]+f*(m-pos[q])
      pos.update(nuevo)
    if libres:
      Q=np.array([pos[q] for q in libres]); Q=proj(Q,2)
      for q,p in zip(libres,Q): pos[q]=p
  out=[]
  for V,F in partes:
    V2=V.copy()
    for i,p in enumerate(V):
      k=key(p)
      if k in pos: V2[i]=pos[k]
    out.append((V2,F))
  print('orillas alisadas:',len(libres),'puntos')
  return out
