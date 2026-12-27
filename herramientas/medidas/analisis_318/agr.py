import json,sys,re,collections
q=sys.argv[1]; pat=re.compile(sys.argv[2]); N=int(sys.argv[3]); o=sys.argv[4] if len(sys.argv)>4 else 'tri'
D=json.load(open(f'gen_{q}.json')); K=[k for k in D if pat.search(k)]; A=collections.defaultdict(lambda:[0,0,0,set()]); tot=[0,0]
for k in K:
  for dc,tri,n,key in D[k]['z']['L']:
    s=key.startswith('S '); m=re.search(r'@([^<]*)<?([^<]*)',key); g=re.search(r' g(\d+)',key).group(1); name=('S ' if s else '')+(m.group(0)[:60] if m else key[:40])
    a=A[name]; a[0]+=float(dc); a[1]+=tri; a[2]+=1; a[3].add(g); tot[0]+=float(dc); tot[1]+=tri
n=len(K); print(q,'escenas',n,'promedio dibujos %.0f tri %.0fk'%(tot[0]/n,tot[1]/n))
for k,a in sorted(A.items(),key=lambda x:-x[1][0 if o=='dc' else 1])[:N]: print('%6.1f dc %6.1fk  en %3d  %s g%s'%(a[0]/n,a[1]/n,a[2],k,sorted(a[3],key=int)[-1]))
