# El caracol de galleta de la Luna de queso, de queso fundido (v315, idea de Roger): el cuerpo es el del caracol mascota (mismas medidas de
# caracol_huesos.json) sin su concha, con una capa derretida en la cabeza, escurrimientos que bajan pegados a la tela, gotas colgando y un charquito en vez
# de faldita. Aparte, el queso de la concha: una capa entre galleta y galleta y otra arriba, escurriendo por las orillas (las galletas las arma el juego).
# No lleva espejo: los escurrimientos son distintos de cada lado. Uso (en una carpeta de trabajo): python3 piel_rcaracol.py ../caracol_huesos.json
# → out/cuerpo.json, out/concha.json, out/huesos_anim.json (y sus .npz para verlos)
import numpy as np,json,sys,base64,os
from scipy.spatial.transform import Rotation as Rot
from skimage.measure import marching_cubes,find_contours
import pyfqmr
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI); os.makedirs('out',exist_ok=True)
from afinar import afinar,juntar_orillas
from orillas import alisar
exec(open(os.path.join(AQUI,'cortes.py')).read())
HB={p['n']:p for p in json.load(open(sys.argv[1]))}; rng=np.random.RandomState(7)
def ell(q,r): k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
def cono(P,A,B,ra,rb): ab=B-A; t=np.clip(((P-A)@ab)/max(ab@ab,1e-12),0,1); return np.linalg.norm(P-(A+t[:,None]*ab),axis=1)-(ra+(rb-ra)*t)
def tubo(pts,rs):
  pts=np.array(pts); lo=pts.min(0)-.12; hi=pts.max(0)+.12
  def f(P):
    out=np.full(len(P),.12); m=((P>lo)&(P<hi)).all(1)
    if m.any(): Q=P[m]; out[m]=np.min([cono(Q,pts[i],pts[i+1],rs[i],rs[i+1]) for i in range(len(pts)-1)],0)
    return out
  return f
def une(PZ):
  def f(P):
    d=PZ[0][0](P)
    for g,k in PZ[1:]: d=smin(d,g(P),k)
    return d
  return f
def grad(f,P,e=1e-3):
  g=np.zeros_like(P)
  for a in range(3): dp=np.zeros(3); dp[a]=e; g[:,a]=(f(P+dp)-f(P-dp))/(2*e)
  return g
def nrm(f,P): g=grad(f,P); return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def proj(f,V,n=3):
  for _ in range(n): d=f(V); g=grad(f,V); V=V-(d/np.maximum((g*g).sum(1),1e-9))[:,None]*g
  return V
def gota(f,p0,largo,r0=.02,r1=.034,cuelga=0.):   # un escurrimiento: baja pegado a la tela de f y acaba en gota gordita (cuelga: cuánto baja ya sin tocarla)
  p=proj(f,np.array([p0],float),6); pts=[p[0]]; L=0
  while L<largo:
    n=nrm(f,p)[0]; t=np.array([0,-1.,0])+n*n[1]; q=np.linalg.norm(t)
    if q<.2: t=np.array([n[0],0,n[2]])+1e-6; q=np.linalg.norm(t)
    if n[1]<-.45: break   # ya va por abajo: de ahí solo cuelga
    p=proj(f,p+t/q*.022,3); L+=.022; pts.append(p[0])
    if p[0][1]<.05: break
  if cuelga: pts+=[pts[-1]-np.array([0,cuelga*k,0]) for k in (.5,1.)]
  m=len(pts); u=np.linspace(0,1,m); rs=r0*(1-.25*np.sin(np.pi*u))+(r1-r0)*np.clip((u-.6)/.4,0,1)**1.5
  return tubo(pts,rs)
def hacer(f,lo,hi,h,MID,TRI,campos,nr,saca):   # cubitos → piel ligera con orillas de color limpias
  lo,hi=np.array(lo),np.array(hi); X=[np.arange(lo[a],hi[a]+h,h) for a in range(3)]; G=np.stack(np.meshgrid(*X,indexing='ij'),-1).reshape(-1,3)
  vol=np.concatenate([f(G[i:i+200000]) for i in range(0,len(G),200000)]).reshape([len(x) for x in X]); V,F,_,_=marching_cubes(vol,0,spacing=(h,h,h)); V+=lo
  if np.einsum('ij,ij->i',np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),V[F[:,0]]-V.mean(0)).sum()<0: F=F[:,::-1]
  pj=lambda P,n=3: proj(f,P,n); c0=V.mean(0); S=pyfqmr.Simplify(); S.setMesh(V-c0,F); S.simplify_mesh(target_count=MID,aggressiveness=6,preserve_border=False,verbose=0); V,F,_=S.getMesh(); V=pj(V.astype(float)+c0); F=F.astype(int)
  role=np.zeros(len(F),int)
  if campos:
    V,F=afinar(V,F,campos,pj,1); VAL={}
    for g in campos: V,F=split(V,F,g,VAL)
    role=np.zeros(len(F),int)
    for k,g in enumerate(campos): role[VAL[g.__name__][F].mean(1)>0]=k+1
    V,F,role=juntar_orillas(V,F,role,tol=.0025,lmax=.035)
  ar=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1); Ps=[];Fs=[];Rs=[]
  for ro in range(nr):
    Fr=F[role==ro]
    if not len(Fr): continue
    u,inv=np.unique(Fr,return_inverse=True); S=pyfqmr.Simplify(); S.setMesh(V[u],inv.reshape(-1,3)); S.simplify_mesh(target_count=max(60,int(TRI*ar[role==ro].sum()/ar.sum())),aggressiveness=6,preserve_border=True,verbose=0)
    v,g,_=S.getMesh(); Ps.append(v.astype(float)); Fs.append(g.astype(int)); Rs.append(np.full(len(v),ro))
  pp=alisar(list(zip(Ps,Fs)),pj) if campos else list(zip(Ps,Fs)); Ps=[v for v,_ in pp]; o=np.cumsum([0]+[len(v) for v in Ps[:-1]]); P=pj(np.concatenate(Ps)); NF=np.concatenate([g+k for (_,g),k in zip(pp,o)]); RB=np.concatenate(Rs).astype(np.uint8)
  QS=float(np.abs(P).max())*1.002; Pq=np.round(P/QS*32767)*QS/32767; a=np.linalg.norm(np.cross(Pq[NF[:,1]]-Pq[NF[:,0]],Pq[NF[:,2]]-Pq[NF[:,0]]),axis=1)/2; NF=NF[a>2e-8]; N=nrm(f,P)
  buf=np.round(P/QS*32767).astype('<i2').tobytes()+np.round(N*127).astype('i1').tobytes()+RB.tobytes(); buf+=b'\0'*(len(buf)%2); buf+=NF.astype('<u2').tobytes()
  np.savez(saca+'.npz',P=P,F=NF,R=RB); print(saca,len(P),'puntos',len(NF),'triángulos',np.bincount(RB[NF[:,0]],minlength=nr)); return {'n':len(P),'f':len(NF),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
# ---------- el cuerpo ----------
def elip(n): p=HB[n]; c,r,R=np.array(p['c']),np.array(p['r']),Rot.from_euler('XYZ',p['e']).as_matrix(); return lambda P:ell((P-c)@R,r)
def charco(P):   # el charquito derretido de abajo, con sus lóbulos
  x,z=P[:,0]/.35,(P[:,2]+.09)/.63; th=np.arctan2(x,z); R=1+.085*np.sin(5*th+.7)+.05*np.sin(8*th+2.); return smax((np.hypot(x,z)/R-1)*.36,np.abs(P[:,1]-.01)-.026,.035)
BC=np.array([.182,.94,.505]); BA=np.array([.10,.70,.475]); mx=np.array([-1.,1,1])
palos=[(lambda P,s=s:cono(P,BA*s,BC*s,.036,.03),.035) for s in (np.ones(3),mx)]+[(lambda P,s=s:np.linalg.norm(P-BC*s,axis=1)-.066,.02) for s in (np.ones(3),mx)]
base=une([(elip('cola'),.08),(elip('cuerpo'),.08),(elip('cuello'),.08),(elip('cabeza'),.06)]); cab=elip('cabeza')
CC=np.array(HB['cabeza']['c'])
def orilla(P): th=np.arctan2(P[:,0],P[:,2]-CC[2]); return .655+.022*np.sin(5*th+.4)+.016*np.sin(9*th+1.)
gorro=lambda P:smax(cab(P)-.013,(orilla(P)-P[:,1])*.9,.018)   # la capa derretida de arriba de la cabeza
GOT=[]
for k,a in enumerate(np.linspace(0,2*np.pi,9,endpoint=False)+.35):   # de la capa de la cabeza
  d=np.array([np.sin(a),0,np.cos(a)]); GOT.append(gota(base,CC+d*.2+[0,.09,0],[.12,.2,.09,.24,.13,.26,.1,.17,.22][k],.021,[.03,.036,.028,.037,.031,.037,.028,.033,.036][k]))
for x,cu in ((-.07,.05),(.035,.085),(.11,.03)): GOT.append(gota(base,[x,.42,.66],.06,.02,.031,cu))   # colgando de la barbilla
for s,L in ((1,[.13,.2,.1,.17,.12]),(-1,[.18,.11,.2,.1,.15])):   # de los lados, abajo de las galletas
  for z,l in zip((-.5,-.34,-.17,.0,.14),L): GOT.append(gota(base,[s*.2,.27,z+rng.uniform(-.03,.03)],l,.024,.036))
gotas=lambda P:np.min([g(P) for g in GOT],0)
cuerpo0=une([(base,0),(charco,.05)]+palos)
def cuerpo(P): return smax(smin(smin(cuerpo0(P),gorro(P),.008),gotas(P),.014),-P[:,1],.02)
def fDerretido(P): return cuerpo0(P)-np.minimum(gorro(P),gotas(P))-.004   # la capa y los escurrimientos, más claritos
eb=hacer(cuerpo,[-.46,-.02,-.8],[.46,1.04,.78],.0075,26000,6200,[fDerretido],2,'out/cuerpo')
eb['eyes']=[.182,.945,.566,.068,.05,0,1.]; json.dump(eb,open('out/cuerpo.json','w'))
f4=lambda v:[round(float(x),4) for x in v]; bl=lambda b,n:[b,*f4(HB[n]['c']),*f4(HB[n]['r']),*[round(float(x),5) for x in Rot.from_euler('XYZ',HB[n]['e']).as_matrix().ravel()]]; I=np.eye(3).ravel().tolist()
json.dump({'bones':[['cuerpo',0,.14,-.04,-1],['cabeza',0,.40,.36,0]],'blobs':[bl(0,'cuerpo'),bl(0,'cola'),bl(0,'cuello'),bl(1,'cabeza'),[1,.17,.9,.49,.09,.25,.09,*I],[1,-.17,.9,.49,.09,.25,.09,*I]]},open('out/huesos_anim.json','w'),separators=(',',':'))
# ---------- el queso de la concha (en las medidas de las galletas: .56 de ancho, .11 de alto, una cada .135; la de abajo con su centro en 0) ----------
def onda(P,f): a=np.arctan2(P[:,0],P[:,2]); return .010*np.sin(7*a+f)+.007*np.sin(12*a+2.3*f)
def capa(y,f):   # entre galleta y galleta: se asoma por las orillas
  return lambda P:smax(np.linalg.norm(np.maximum(np.abs(P[:,[0,2]])-.25,0),axis=1)-.045-onda(P,f),np.abs(P[:,1]-y)-.021,.02)
PZ=[(capa(-.062,.5),.01)]+[(capa(.0675+.135*j,1.7+j*2.1),.01) for j in range(3)]
YT=3*.135+.055
def arriba(P): a=np.arctan2(P[:,0]-.02,P[:,2]+.01); R=.195+.035*np.sin(3*a+.5)+.022*np.sin(5*a+1.4); return smax((np.hypot(P[:,0]-.02,P[:,2]+.01)/R-1)*.19,np.abs(P[:,1]-YT)-.03,.045)
PZ.append((arriba,.02)); lado=lambda k,u:[np.array([u,0,.287]),np.array([.287,0,u]),np.array([u,0,-.287]),np.array([-.287,0,u])][k]
for k in range(4):
  for y,us in ((.0675,(-.17,.06)),(.2025,(-.05,.19)),(.3375,(-.2,.1))):   # gotas que escurren de cada capa
    for u in us:
      u=u+rng.uniform(-.04,.04); L=rng.uniform(.05,.115); p=lado(k,u)+[0,y,0]; PZ.append((tubo([p,p-[0,L*.6,0],p-[0,L,0]],[.019,.016,rng.uniform(.021,.028)]),.02))
  for u,L in (((-.06,.2),(.13,.1)),((.05,.26),),((-.12,.13),(.07,.22)),((-.02,.17),))[k]:   # de la de arriba: cruza la galleta y cae por la orilla
    e=lado(k,u); PZ.append((tubo([np.array([e[0]*.45,YT+.008,e[2]*.45]),np.array([e[0]*.93,YT+.006,e[2]*.93]),e*1.02+[0,YT-.03,0],e*1.02+[0,YT-L*.65,0],e*1.02+[0,YT-L,0]],[.034,.031,.027,.022,.033]),.03))
q=une(PZ); json.dump(hacer(q,[-.4,-.14,-.4],[.4,.54,.4],.0065,22000,5200,[],1,'out/concha'),open('out/concha.json','w'))
