# Los huesitos de los animalitos de la selva y la nieve (v313, ronda 4 de animaciones): python3 pesos_ronda4.py cerca4.json huesos_ronda4.json
# Estas pieles no tenían bolitas de ajuste: cada parte (cabeza, bracitos, piernitas, colita…) se marca por dónde está y se cubre con unas bolitas
# (grupitos de sus puntos); el juego reparte la piel igual que con los demás (la bolita más cercana, y en las uniones entre dos: la piel se estira).
# Tucán: cabeza y cola (sus alas son aparte). Monito: cabeza, bracitos, piernitas y la colita en 2 tramos (para enroscarla). Ranita: cabeza, patas de adelante
# y de atrás. Pingüino: cabeza, patitas y colita (sus aletas son aparte).
import json, sys, os, numpy as np
from scipy.cluster.vq import kmeans2
D=json.load(open(sys.argv[1])); OUT=sys.argv[2]; TAU=.10; I3=np.eye(3); np.random.seed(7)
def geo(k): return np.array(D[k]['p'],float).reshape(-1,3)
def bolitas(Q,n):
  n=max(1,min(n,len(Q)//25)); _,lab=kmeans2(Q,n,minit='++',seed=7) if n>1 else (None,np.zeros(len(Q),int)); out=[]
  for j in range(n):
    q=Q[lab==j]
    if len(q)<4: continue
    c=q.mean(0); r=np.maximum(np.abs(q-c).max(0)*1.05,.025); out.append((c,r))
  return out
def armar(key,gk,partes,piv,par):
  P=geo(gk); names=list(partes); asg=np.zeros(len(P),int)-1
  for i,n in enumerate(names):
    if n=='cuerpo': continue
    m=partes[n][0](P)&(asg<0); asg[m]=i
  asg[asg<0]=0
  blobs=[]
  for i,n in enumerate(names):
    for c,r in bolitas(P[asg==i],partes[n][1]): blobs.append([i,*[round(float(v),4) for v in c],*[round(float(v),4) for v in r],*I3.ravel().tolist()])
  Dm=np.stack([np.linalg.norm((P-np.array(b[1:4]))/np.array(b[4:7]),axis=1) for b in blobs],1); S=np.exp(-(Dm-Dm.min(1,keepdims=True))/TAU); W=np.zeros((len(P),len(names)))
  for j,b in enumerate(blobs): W[:,b[0]]+=S[:,j]
  ok=(W.argmax(1)==asg).mean()
  res[key]={'bones':[[n,*[round(float(v),4) for v in piv[n]],(names.index(par[n]) if par[n] else -1)] for n in names],'blobs':blobs}
  print(key,len(P),'bolitas',len(blobs),'coincide %.1f%%'%(ok*100),{n:int((W.argmax(1)==i).sum()) for i,n in enumerate(names)})
res={}
X,Y,Z=0,1,2
armar('tucan','tucan',{'cuerpo':(None,8),'cabeza':(lambda P:(P[:,Z]>.14)&(P[:,Y]>-.05),6),'cola':(lambda P:P[:,Z]<-.38,3)},
  {'cuerpo':[0,0,0],'cabeza':[0,.18,.14],'cola':[0,0,-.38]},{'cuerpo':None,'cabeza':'cuerpo','cola':'cuerpo'})
armar('mono','mono',{'cuerpo':(None,8),'cabeza':(lambda P:P[:,Y]>.76,8),
  'brazo_d':(lambda P:(P[:,X]>.215)&(P[:,Y]>.2)&(P[:,Y]<.68)&(P[:,Z]>-.2),6),'brazo_i':(lambda P:(P[:,X]<-.215)&(P[:,Y]>.2)&(P[:,Y]<.68)&(P[:,Z]>-.2),6),
  'pierna_d':(lambda P:(P[:,Y]<.17)&(P[:,X]>.02)&(P[:,Z]>-.08),3),'pierna_i':(lambda P:(P[:,Y]<.17)&(P[:,X]<-.02)&(P[:,Z]>-.08),3),
  'cola1':(lambda P:(P[:,Z]<-.24)&(P[:,Z]>-.5)&(P[:,Y]<.6),3),'cola2':(lambda P:(P[:,Z]<=-.5)&(P[:,Y]<.6),4)},
  {'cuerpo':[0,.4,0],'cabeza':[0,.76,0],'brazo_d':[.25,.62,0],'brazo_i':[-.25,.62,0],'pierna_d':[.12,.18,.04],'pierna_i':[-.12,.18,.04],'cola1':[0,.2,-.22],'cola2':[0,.25,-.5]},
  {'cuerpo':None,'cabeza':'cuerpo','brazo_d':'cuerpo','brazo_i':'cuerpo','pierna_d':'cuerpo','pierna_i':'cuerpo','cola1':'cuerpo','cola2':'cola1'})
armar('rana','rana',{'cuerpo':(None,8),'cabeza':(lambda P:(P[:,Z]>.03)&(P[:,Y]>.19),6),
  'pata_tras_d':(lambda P:(P[:,X]>.12)&(P[:,Z]<.04)&(P[:,Y]<.24),3),'pata_tras_i':(lambda P:(P[:,X]<-.12)&(P[:,Z]<.04)&(P[:,Y]<.24),3),
  'pata_del_d':(lambda P:(P[:,X]>.05)&(P[:,Z]>.07)&(P[:,Y]<.13),2),'pata_del_i':(lambda P:(P[:,X]<-.05)&(P[:,Z]>.07)&(P[:,Y]<.13),2)},
  {'cuerpo':[0,.15,0],'cabeza':[0,.19,.03],'pata_tras_d':[.12,.15,-.06],'pata_tras_i':[-.12,.15,-.06],'pata_del_d':[.08,.12,.1],'pata_del_i':[-.08,.12,.1]},
  {'cuerpo':None,'cabeza':'cuerpo','pata_tras_d':'cuerpo','pata_tras_i':'cuerpo','pata_del_d':'cuerpo','pata_del_i':'cuerpo'})
armar('ping','ping',{'cuerpo':(None,8),'cabeza':(lambda P:P[:,Y]>.88,7),'pie_d':(lambda P:(P[:,Y]<.1)&(P[:,X]>.02)&(P[:,Z]>-.15),2),'pie_i':(lambda P:(P[:,Y]<.1)&(P[:,X]<-.02)&(P[:,Z]>-.15),2),
  'cola':(lambda P:(P[:,Z]<-.45)&(P[:,Y]<.38),2)},
  {'cuerpo':[0,.5,0],'cabeza':[0,.88,0],'pie_d':[.16,.1,.1],'pie_i':[-.16,.1,.1],'cola':[0,.28,-.42]},
  {'cuerpo':None,'cabeza':'cuerpo','pie_d':'cuerpo','pie_i':'cuerpo','cola':'cuerpo'})
json.dump(res,open(OUT,'w'),separators=(',',':')); print('bytes',os.path.getsize(OUT))
