import json,numpy as np,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=json.load(open('cerca3.json')); H=json.load(open('huesos_ronda3.json'))
G={'fenec':'de_fenec','liebre':'de_liebre','camello':'cm_cuerpo','lagartija':'de_lagartija','serpiente':'de_serpiente','escorpion':'de_escorpion','tortuga':'de_tortuga','halcon':'de_halcon'}
keys=sys.argv[2].split(',') if len(sys.argv)>2 else list(G)
fig,ax=plt.subplots(len(keys),2,figsize=(10,3.2*len(keys)))
ax=np.atleast_2d(ax)
for i,k in enumerate(keys):
  P=np.array(D[G[k]]['p']).reshape(-1,3); h=H[k]; bl=h['blobs']; nb=len(h['bones'])
  Dm=np.stack([np.linalg.norm(((P-np.array(b[1:4]))@np.array(b[7:16]).reshape(3,3))/np.array(b[4:7]),axis=1) for b in bl],1); S=np.exp(-(Dm-Dm.min(1,keepdims=True))/.1); W=np.zeros((len(P),nb))
  for j,b in enumerate(bl): W[:,b[0]]+=S[:,j]
  if 'cola' in h and 'z' in h['cola']: m=P[:,2]<h['cola']['z']; W[m]=0; W[m,h['cola']['b']]=1
  a=W.argmax(1); cm=plt.cm.tab20(a%20)
  ax[i,0].scatter(P[:,2],P[:,1],c=cm,s=1); ax[i,0].set_aspect('equal'); ax[i,0].set_title(k+' lado')
  ax[i,1].scatter(P[:,0],P[:,2],c=cm,s=1); ax[i,1].set_aspect('equal'); ax[i,1].set_title(k+' arriba')
  for n,x,y,z,p in h['bones']: ax[i,0].plot(z,y,'k+'); ax[i,1].plot(x,z,'k+')
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=70)
