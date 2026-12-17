# orejitas del gatito: triangulito con la punta redondeada (medido en el mapa de frente), sobre el plano de la oreja del ajuste, con el frente hundido (cucharita)
import numpy as np
OREJA_G=dict(punta=(.285,1.0), base_in=(.11,.88), base_out=(.29,.79), redondo=.02, grosor=.028, hueco=.70, hondo=.9)
def _plano(c,R):
  e1,e2,n=R[:,0],R[:,1],R[:,2]
  if n[2]<0: n=-n; e1=-e1
  return c,e1,e2,n
def _en_plano(xy,c,n):
  x,y=xy; z=c[2]-(n[0]*(x-c[0])+n[1]*(y-c[1]))/n[2]; return np.array([x,y,z])
def _tri2(P2,A,B,C):   # distancia con signo a un triángulo en 2D (negativa adentro)
  def seg(p,a,b):
    pa=p-a; ba=b-a; h=np.clip((pa@ba)/(ba@ba),0,1); return np.linalg.norm(pa-h[:,None]*ba,axis=1)
  d=np.minimum.reduce([seg(P2,A,B),seg(P2,B,C),seg(P2,C,A)])
  def cr(a,b,p): return (b[0]-a[0])*(p[:,1]-a[1])-(b[1]-a[1])*(p[:,0]-a[0])
  s1,s2,s3=cr(A,B,P2),cr(B,C,P2),cr(C,A,P2); inside=((s1>=0)&(s2>=0)&(s3>=0))|((s1<=0)&(s2<=0)&(s3<=0))
  return np.where(inside,-d,d)
def oreja_gatito(c,R,O=OREJA_G,lado=1):
  c,e1,e2,n=_plano(c,R); M=np.diag([lado,1,1])
  V3=[_en_plano(O[k],c,n) for k in ('punta','base_in','base_out')]
  V2=[np.array([(v-c)@e1,(v-c)@e2]) for v in V3]
  la=[np.linalg.norm(V2[(i+1)%3]-V2[(i+2)%3]) for i in range(3)]; inc=sum(la[i]*V2[i] for i in range(3))/sum(la)
  _a,_b=V2[1]-V2[0],V2[2]-V2[0]; area=abs(_a[0]*_b[1]-_a[1]*_b[0])/2; rin=2*area/sum(la)
  def esc(k): return [inc+(v-inc)*k for v in V2]
  T_out=V2; T_in=esc(O['hueco']); th=O['grosor']   # el triángulo del mapa, engordado un poquito (redondo): la puntita queda redondita y llega a donde el mapa dice
  def coords(P):
    Q=(P*[lado,1,1])-c; return np.stack([Q@e1,Q@e2],1),Q@n
  def sdf(P):
    P2,w=coords(P); re=.012; d2=_tri2(P2,*T_out)-O['redondo']+re; dw=np.abs(w)-th+re
    d=np.sqrt(np.maximum(d2,0)**2+np.maximum(dw,0)**2)+np.minimum(np.maximum(d2,dw),0)-re   # orillas de la oreja redonditas (de atrás no se ve como tablita)
    cut2=_tri2(P2,*T_in); cw=np.abs(w-th*1.2)-th*O['hondo']
    cut=np.sqrt(np.maximum(cut2,0)**2+np.maximum(cw,0)**2)+np.minimum(np.maximum(cut2,cw),0)
    k=.012; h=np.maximum(k-np.abs(d+cut),0)/k; return np.maximum(d,-cut)+h*h*k*.25   # la cucharita: el frente hundido
  def adentro(P):   # >0 en el hueco (donde va el rosa)
    P2,w=coords(P); return np.minimum(-_tri2(P2,*esc(O['hueco']*1.05))*30, w*40+.2)
  return sdf,adentro
