# Rayitas y pancita blanca del gatito, dibujadas a propósito (como tiras de fieltro cosidas): cada rayita es la franja donde un plano corta la piel,
# entre dos puntas que se afinan; las medidas salen del mapa de partes (cuántas hay, a qué altura, de dónde a dónde) y se pegan a la piel con rayos
# Se usa con exec() dentro de piel_gatito.py (necesita sdf, isPart, IX, E, C3, RAD, nrm)
def _hit(o,dv):   # dónde toca la piel un rayo que sale de o hacia dv
  P=np.array([o],float); dv=np.asarray(dv,float); dv=dv/np.linalg.norm(dv)
  for _ in range(500):
    d=sdf(P)[0]
    if d<1e-4: break
    P+=dv*max(d,2e-4)
  return P[0]
def _u(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def tira(P,n,p0,c,A,B,M,W,parte,dobla=0.):
  # franja de medio ancho W alrededor del plano (normal n, por p0); va de la punta A a la punta B pasando por M (ángulo medido alrededor de c)
  # dobla: el plano se inclina poquito conforme avanza (para rayitas que van un poco chuecas)
  n=_u(n); u=np.asarray(M,float)-c; u=_u(u-(u@n)*n); v=np.cross(n,u)
  ang=lambda X:np.arctan2((X-c)@v,(X-c)@u)
  a0=float(ang(np.asarray(A)[None])[0]); a1=float(ang(np.asarray(B)[None])[0])   # t vale -1 en la punta A y 1 en la punta B
  am=(a0+a1)/2; ah=(a1-a0)/2; R=P-c; t=(np.arctan2(R@v,R@u)-am)/ah; ah=abs(ah)
  dist=np.abs((P-p0)@n+dobla*t)
  rr=np.linalg.norm(R-np.outer(R@n,n),axis=1)
  dentro=W*np.clip(1-t**2,0,1)**.35-dist; fuera=-(np.abs(t)-1)*ah*rr-dist   # gordita en medio y con puntitas
  return np.minimum(np.where(np.abs(t)<=1,dentro,fuera),parte)
_cab=E[IX['cabeza']][1]; _CAB=[IX['cabeza'],IX['cachete']]
def _parte(P,nms): return isPart(P,[IX[n] for n in nms])*4
# --- cabeza: 3 rayitas por encima (una en la costura y una de cada lado), de la frente a la nuca
_FR=[(0.,.775,.835,.026),(.083,.80,.875,.022)]   # x, altura donde empieza en la frente, altura donde acaba en la nuca, medio ancho
_FRp=[]
for x,yf,yb,W in _FR:
  A=_hit([x,yf,2.],[0,0,-1]); B=_hit([x,yb,-2.],[0,0,1]); M=_cab+[0,1,0]
  _FRp.append((x,A,B,M,W))
# --- cachetes: 2 rayitas acostadas de cada lado, de detrás del ojito hasta pasando la costura del lado
_CA=[(.62,.39,.085,.024,0.),(.54,.39,.09,.023,.012)]   # altura, z de la punta de adelante, z de la punta de atrás, medio ancho, inclinación
_CAp=[]
for y,zf,zb,W,inc in _CA:
  A=_hit([2.,y,zf],[-1,0,0]); B=_hit([2.,y,zb],[-1,0,0]); _CAp.append((y,A,B,W,inc))
# --- lomo: 3 bandas que cruzan la espalda y bajan por los lados hasta media altura (más anchas en la espalda)
_LO=[(-.012,.37,.027),(-.105,.35,.029),(-.21,.37,.028)]   # z, altura donde acaba en el lado, medio ancho
_LOp=[]
for z,yb,W in _LO:
  B=_hit([2.,yb,z],[-1,0,0]); A=B*[-1,1,1]; top=_hit([0,2.,z],[0,-1,0]); _LOp.append((z,A,B,top,W))
# --- patitas de adelante: 2 rayitas por pata, del frente de la pata hasta su lado de afuera
_pd=E[IX['pata_del']][1]
_PD=[(.193,.015),(.135,.015)]
# --- patitas de atrás: 2 rayitas por pata, del lado de afuera hasta atrás
_pt=(E[IX['anca']][1]+E[IX['pata_tras']][1])/2
_PT=[(.255,.016,.02),(.19,.0155,0.)]   # altura, medio ancho, inclinación (la de arriba baja hacia adentro, como se ve de atrás)
# --- caderas: una rayita curva de cada lado, que baja desde junto a la colita hacia afuera (se ve de atrás)
def trazo3d(P,Qp,W,parte):   # franja de medio ancho W a lo largo de los puntos Qp (sobre la piel), afinada en las puntas
  ln=np.linalg.norm(np.diff(Qp,axis=0),axis=1); cum=np.r_[0,np.cumsum(ln)]; best=np.full(len(P),9.); tt=np.zeros(len(P))
  for i in range(len(Qp)-1):
    a,b=Qp[i],Qp[i+1]; ab=b-a; t=np.clip(((P-a)@ab)/(ln[i]**2),0,1); d=np.linalg.norm(P-(a+t[:,None]*ab),axis=1); m=d<best; best[m]=d[m]; tt[m]=(cum[i]+t[m]*ln[i])/cum[-1]
  return np.minimum(W*np.clip(1-(2*tt-1)**2,0,1)**.35-best,parte)
_AR=[((.05,.505),(.17,.415),.017)]   # de dónde a dónde, vista de atrás (x, altura), y medio ancho
_ARp=[(np.array([_hit([x0+(x1-x0)*f,y0+(y1-y0)*f,-2.],[0,0,1]) for f in np.linspace(0,1,9)]),W) for (x0,y0),(x1,y1),W in _AR]
def fRaya(P):
  ax=np.abs(P[:,0]); Q=P.copy(); Q[:,0]=ax   # igual de los dos lados
  cab=_parte(Q,['cabeza','cachete'])
  sin_hoc=-isPart(Q,[IX['hocico'],IX['oreja']])*20
  out=np.full(len(P),-9.)
  for x,A,B,M,W in _FRp:
    out=np.maximum(out,tira(Q,[1,0,0],[x,0,0],np.array([x,_cab[1],_cab[2]]),A,B,np.array([x,_cab[1]+1,_cab[2]]),W,cab))
  for y,A,B,W,inc in _CAp:
    c=np.array([0,y,_cab[2]]); out=np.maximum(out,tira(Q,[0,1,0],[0,y,0],c,A,B,c+[1,0,0],W,cab,dobla=inc))
  cuerpo=_parte(Q,['pecho','panza','cadera'])
  cuerpo=np.minimum(cuerpo,cola_sdf(Q)*4-.004)
  for z,A,B,top,W in _LOp:
    c=np.array([0,.33,z]); out=np.maximum(out,tira(Q,[0,0,1],[0,0,z],c,A,B,top,W,cuerpo))
  pd=_parte(Q,['pata_del','pie_del'])
  for y,W in _PD:
    c=np.array([_pd[0],y,_pd[2]]); A=c+[0,0,1]; B=c+[np.cos(-.25),0,np.sin(-.25)]
    out=np.maximum(out,tira(Q,[0,1,0],[0,y,0],c,A,B,c+[.7,0,.7],W,pd))
  pt=_parte(Q,['anca','pata_tras','pie_tras'])
  for y,W,inc in _PT:
    c=np.array([_pt[0],y,_pt[2]]); A=c+[np.cos(.3),0,np.sin(.3)]; B=c+[-.6,0,-.8]
    out=np.maximum(out,tira(Q,[0,1,0],[0,y,0],c,A,B,c+[.7,0,-.7],W,pt,dobla=inc))
  for Qp,W in _ARp: out=np.maximum(out,trazo3d(Q,Qp,W,cuerpo))
  out=np.maximum(out,fColaRaya(Q))
  return np.minimum(out,sin_hoc)
# --- colita: anillos por arriba y los lados (por abajo es lisa, como se ve de atrás)
_cs=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C3,axis=0),axis=1))])
_COL=[(.37,.019),(.545,.019),(.72,.018)]   # dónde va cada anillo (fracción del largo de la colita) y su medio ancho
def fColaRaya(P):
  best=np.full(len(P),9.); S=np.zeros(len(P)); Rv=np.zeros_like(P); Tg=np.zeros_like(P)
  for i in range(len(C3)-1):
    a,b=C3[i],C3[i+1]; ab=b-a; L=np.linalg.norm(ab); t=np.clip(((P-a)@ab)/(L*L),0,1); X=a+t[:,None]*ab; d=np.linalg.norm(P-X,axis=1)
    m=d<best; best[m]=d[m]; S[m]=_cs[i]+t[m]*L; Rv[m]=(P-X)[m]; Tg[m]=ab/L
  dors=np.stack([np.zeros(len(P)),-Tg[:,2],Tg[:,1]],1)
  ca=np.einsum('ij,ij->i',Rv,dors)/np.maximum(np.linalg.norm(Rv,axis=1),1e-9)   # 1 arriba (lomo de la colita), -1 abajo
  cub=np.clip((ca+.45)/.75,0,1)   # se afina hacia abajo
  out=np.full(len(P),-9.)
  for f,W in _COL:
    out=np.maximum(out,W*np.sqrt(cub)-np.abs(S-f*_cs[-1]))
  en_cola=.02-cola_sdf(P)*4   # solo sobre la colita
  return np.minimum(out,en_cola)
# --- pancita blanca: óvalo por abajo entre las patitas, que sube poquito por los lados (se junta con el pechito blanco de la foto)
_pz=E[IX['panza']][1]
def fPanza(P):
  N=nrm(P); ax=np.abs(P[:,0])
  cuerpo=_parte(np.c_[ax,P[:,1:]],['pecho','panza','cadera'])
  ov=1-((ax/.13)**2+((P[:,2]-.09)/.23)**2)   # óvalo visto desde abajo (como el blanco de la foto de abajo)
  baja=(-N[:,1]-.15)*.25   # mirando hacia abajo
  return np.minimum.reduce([ov*.08,baja,cuerpo+.01])
