import json,numpy as np,sys
D=json.load(open('cerca3.json')); H=json.load(open('huesos_ronda3.json'))
G={'fenec':'de_fenec','liebre':'de_liebre','camello':'cm_cuerpo','lagartija':'de_lagartija','serpiente':'de_serpiente','escorpion':'de_escorpion','tortuga':'de_tortuga','halcon':'de_halcon'}
def W_(k):
  P=np.array(D[G[k]]['p']).reshape(-1,3); h=H[k]; bl=h['blobs']; nb=len(h['bones'])
  Dm=np.stack([np.linalg.norm(((P-np.array(b[1:4]))@np.array(b[7:16]).reshape(3,3))/np.array(b[4:7]),axis=1) for b in bl],1); S=np.exp(-(Dm-Dm.min(1,keepdims=True))/.1); W=np.zeros((len(P),nb))
  for j,b in enumerate(bl): W[:,b[0]]+=S[:,j]
  if 'cola' in h and 'z' in h['cola']: m=P[:,2]<h['cola']['z']; W[m]=0; W[m,h['cola']['b']]=1
  return P,W.argmax(1),[b[0] for b in h['bones']]
for k in sys.argv[1].split(','):
  P,a,nm=W_(k)
  for z0,z1 in [(-9,-.3),(-.3,0),(0,.15),(.15,.3),(.3,9)]:
    m=(P[:,2]>z0)&(P[:,2]<=z1)
    if m.sum(): c=np.bincount(a[m],minlength=len(nm)); print(k,'z %.2f..%.2f'%(z0,z1),{nm[i]:int(c[i]) for i in range(len(nm)) if c[i]})
