# Orillas de color limpias con pocos triángulos:
#  afinar(): parte en triangulitos solo donde pasa una orilla de color (así una rayita delgada no se rompe ni se come entre dos puntos)
#  juntar_orillas(): después de cortar los colores, quita puntitos de más a lo largo de cada orilla (la orilla queda como una línea suave
#  de puntos más separados) sin mover nada más; así la piel no se llena de triángulos
import numpy as np
from collections import defaultdict
def afinar(V,F,fs,proj,niveles=2,k=1.0):
  for _ in range(niveles):
    E=np.stack([np.linalg.norm(V[F[:,i]]-V[F[:,(i+1)%3]],axis=1) for i in range(3)],1).max(1); mark=np.zeros(len(F),bool)
    for f in fs:
      a=f(V)[F]; mark|=((a.min(1)<0)&(a.max(1)>0))|(np.abs(a).min(1)<E*k)
    corta=set()
    def ar(t): a,b,c=F[t]; return [(min(a,b),max(a,b)),(min(b,c),max(b,c)),(min(c,a),max(c,a))]
    for t in np.where(mark)[0]: corta.update(ar(t))
    while True:   # un triángulo con 2 o 3 aristas partidas se parte entero (en 4)
      nuevos=[t for t in np.where(~mark)[0] if sum(e in corta for e in ar(t))>=2]
      if not nuevos: break
      for t in nuevos: mark[t]=True; corta.update(ar(t))
    idx={}; NV=[V]
    for e in corta: idx[e]=len(V)+len(idx)
    M=np.array([(V[a]+V[b])/2 for a,b in corta]) if corta else np.zeros((0,3))
    M=proj(M) if len(M) else M
    V2=np.concatenate([V,M[np.argsort([idx[e] for e in corta])]]) if len(M) else V
    out=[]
    for t,(a,b,c) in enumerate(F):
      m=[idx.get((min(u,v),max(u,v))) for u,v in ((a,b),(b,c),(c,a))]
      if mark[t]: ab,bc,ca=m; out+=[[a,ab,ca],[ab,b,bc],[ca,bc,c],[ab,bc,ca]]
      elif m[0] is not None: out+=[[a,m[0],c],[m[0],b,c]]
      elif m[1] is not None: out+=[[a,b,m[1]],[a,m[1],c]]
      elif m[2] is not None: out+=[[a,b,m[2]],[m[2],b,c]]
      else: out.append([a,b,c])
    V,F=V2,np.array(out)
  return V,F
def juntar_orillas(V,F,role,tol=.0012,lmax=.02,vueltas=8):
  F=F.copy(); vivo=np.ones(len(F),bool); vt=defaultdict(set)
  for i,t in enumerate(F):
    for v in t: vt[v].add(i)
  fijo=np.abs(V[:,0])<1e-7   # los puntos del corte del centro no se tocan (ahí se pega el espejo)
  def vecinos(v):
    cnt=defaultdict(list)
    for t in vt[v]:
      for u in F[t]:
        if u!=v: cnt[u].append(t)
    return cnt
  def nrm(t): a,b,c=V[F[t]]; return np.cross(b-a,c-a)
  def intenta(v):
    if fijo[v] or len({role[t] for t in vt[v]})!=2: return False
    cnt=vecinos(v); bo=[u for u,ts in cnt.items() if len(ts)==2 and role[ts[0]]!=role[ts[1]]]
    if len(bo)!=2 or any(len(ts)!=2 for ts in cnt.values()): return False
    a,b=bo; ab=V[b]-V[a]; L=np.linalg.norm(ab)
    if L>lmax or L<1e-9: return False
    t_=np.clip((V[v]-V[a])@ab/(L*L),0,1)
    if np.linalg.norm(V[v]-(V[a]+t_*ab))>tol: return False
    for w in (a,b):
      borra=set(cnt[w]); terceros={x for t in borra for x in F[t] if x not in (v,w)}
      if (set(cnt)&set(vecinos(w)))!=terceros: continue   # no se puede juntar sin enredar la piel
      ok=True; cambios=[]
      for t in vt[v]-borra:
        n0=nrm(t); f2=F[t].copy(); f2[f2==v]=w; a_,b_,c_=V[f2]; n1=np.cross(b_-a_,c_-a_)
        if n1@n0<=.2*np.linalg.norm(n0)*np.linalg.norm(n1) or np.linalg.norm(n1)<1e-10: ok=False; break
        cambios.append((t,f2))
      if not ok: continue
      for t in borra:
        vivo[t]=False
        for x in F[t]: vt[x].discard(t)
      for t,f2 in cambios: F[t]=f2; vt[w].add(t)
      vt[v]=set(); return True
    return False
  quitados=0
  for _ in range(vueltas):
    cand=[v for v in range(len(V)) if vt[v] and len({role[t] for t in vt[v]})==2]
    n0=quitados
    for v in cand:
      if vt[v] and intenta(v): quitados+=1
    if quitados==n0: break
  F=F[vivo]; R=role[vivo]; u,inv=np.unique(F,return_inverse=True)
  print('orillas: quité',quitados,'puntitos')
  return V[u],inv.reshape(-1,3),R
