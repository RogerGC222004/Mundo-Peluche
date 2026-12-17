# cortar la piel por las orillas de color (split) y quedarse con la mitad derecha (mitad); se usa con exec() dentro de piel_*.py
def split(V,F,f,VAL):
  fv=f(V); VAL[f.__name__]=fv; s=fv>0; out=[]; cache={}; NV=[V]; NW={k:[v] for k,v in VAL.items()}; n=len(V)
  def mid(a,b):
    nonlocal n
    k=(min(a,b),max(a,b))
    if k not in cache:
      t=np.clip(fv[a]/(fv[a]-fv[b]),.06,.94); NV.append((V[a]+(V[b]-V[a])*t)[None])
      for kk,v in VAL.items(): NW[kk].append(np.array([v[a]+(v[b]-v[a])*t]))
      cache[k]=n; n+=1
    return cache[k]
  for tri in F:
    ss=s[tri]
    if ss.all() or (~ss).all(): out.append(tri); continue
    lone=[i for i in range(3) if (ss.sum()==1)==ss[i]][0]; a,b,c=tri[lone],tri[(lone+1)%3],tri[(lone+2)%3]
    p=mid(a,b); q=mid(a,c); out+= [[a,p,q],[p,b,c],[p,c,q]]
  for kk in VAL: VAL[kk]=np.concatenate(NW[kk])
  return np.concatenate(NV),np.array(out)
def mitad(V,F):   # corta por x=0 y se queda con la mitad derecha (los puntos del corte quedan justo en x=0)
  s=V[:,0]>0; out=[]; cache={}; NV=[V]; n=len(V)
  def mid(a,b):
    nonlocal n
    k=(min(a,b),max(a,b))
    if k not in cache:
      t=V[a,0]/(V[a,0]-V[b,0]); p=V[a]+(V[b]-V[a])*t; p[0]=0.; NV.append(p[None]); cache[k]=n; n+=1
    return cache[k]
  for tri in F:
    ss=s[tri]
    if ss.all(): out.append(tri); continue
    if (~ss).all(): continue
    lone=[i for i in range(3) if (ss.sum()==1)==ss[i]][0]; a,b,c=tri[lone],tri[(lone+1)%3],tri[(lone+2)%3]; p=mid(a,b); q=mid(a,c)
    if ss[lone]: out.append([a,p,q])
    else: out+=[[p,b,c],[p,c,q]]
  V2=np.concatenate(NV); F2=np.array(out); u,inv=np.unique(F2,return_inverse=True); return V2[u],inv.reshape(-1,3)
