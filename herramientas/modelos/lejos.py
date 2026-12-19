# La versión de lejos de los animalitos que son muchos (v313): la misma figura con más o menos 5 veces menos triangulitos.
# Entra: las figuras de cerca sacadas del juego (exportar_cerca.py → cerca.json: puntos, colores y caritas de cada una).
# Se simplifica toda la figura de una vez (los puntos de las orillas de color se juntan); cada carita de lejos toma el color de la de cerca más cercana.
# Sale: lejos.json con, para cada animal, sus puntos (int16), de qué punto de la figura de cerca copia su color, su luz y lo que se mueve
# (src, uint16) y sus caritas (uint16). El juego arma la figura de lejos con aniLejosGeo() y la usa a más de unos 26 m.
# Uso: python3 lejos.py cerca.json lejos.json [proporción, 0.2]
import json, sys, base64, numpy as np, pyfqmr
from scipy.spatial import cKDTree
D=json.load(open(sys.argv[1])); OUT=sys.argv[2]; RAT=float(sys.argv[3]) if len(sys.argv)>3 else .2
MIN_TRI={'tucanAla':200,'pingAla':120}   # (las alitas ya son chiquitas)
res={}
for k,v in D.items():
  P=np.array(v['p'],float).reshape(-1,3); C=np.array(v['c'],float).reshape(-1,3) if v['c'] else np.zeros_like(P); I=np.array(v['i'],int).reshape(-1,3)
  key=np.round(C[I[:,0]]*255).astype(int); keys,grp=np.unique(key,axis=0,return_inverse=True); grp=grp.ravel(); NG=len(keys)
  # 1. todos los puntos repetidos en el mismo lugar (las orillas de color) se juntan: así se simplifica toda la figura de una vez
  q=np.round(P/1e-5).astype(np.int64); _,first,wi=np.unique(q,axis=0,return_index=True,return_inverse=True); wi=wi.ravel()
  Fw=wi[I]; ok=(Fw[:,0]!=Fw[:,1])&(Fw[:,1]!=Fw[:,2])&(Fw[:,0]!=Fw[:,2]); Vw=P[first]
  T=max(int(round(len(I)*RAT)),MIN_TRI.get(k,8))
  S=pyfqmr.Simplify(); S.setMesh(Vw,Fw[ok]); S.simplify_mesh(target_count=T,aggressiveness=7,preserve_border=False,verbose=0); Vo,Fo,_=S.getMesh(); Fo=np.asarray(Fo)
  # 2. cada carita de lejos toma el color de la carita de cerca más cercana; sus puntos copian del punto de cerca más cercano de ese color
  cen=P[I].mean(1); fg=grp[cKDTree(cen).query(Vo[Fo].mean(1))[1]]
  if NG>12: fg[:]=0; vgrp=[np.arange(len(P))]   # (colores pintados con sombritas: copia del punto más cercano, sin separar)
  else: vgrp=[np.unique(I[grp==g]) for g in range(NG)]
  trees=[cKDTree(P[vg]) for vg in vgrp]; mp={}; V=[]; S_=[]; F=np.zeros_like(Fo)
  for fi,(f,g) in enumerate(zip(Fo,fg)):
    for j,vi in enumerate(f):
      kk=(vi,g)
      if kk not in mp: mp[kk]=len(V); V.append(Vo[vi]); S_.append(vgrp[g][trees[g].query(Vo[vi])[1]])
      F[fi,j]=mp[kk]
  V=np.array(V); S_=np.array(S_)
  QS=float(np.abs(V).max())*1.002
  buf=np.round(V/QS*32767).astype('<i2').tobytes()+S_.astype('<u2').tobytes()+F.astype('<u2').tobytes()
  res[k]={'nn':v['n'],'n':len(V),'f':len(F),'q':round(QS,5),'b':base64.b64encode(buf).decode()}
  if v.get('nb'): res[k]['nb']=v['nb']   # (los animalitos de la isla: sus adornos cambian de puntos con la calidad; lo de antes de nb no)
  print('%-9s cerca %5d tri  lejos %5d tri  (%d colores)'%(k,len(I),len(F),NG))
json.dump(res,open(OUT,'w'),separators=(',',':'))
