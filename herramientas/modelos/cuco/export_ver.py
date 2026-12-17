# junta las piezas para el visor (out/ver.json)
import pickle,json,base64,numpy as np,sys
P=pickle.load(open('/tmp/cuco/out/piezas.pkl','rb')); K=np.load('/tmp/cuco/out/cuco_piel.npz'); I=json.load(open('/tmp/cuco/out/cuco_info.json'))
atlas=sys.argv[1] if len(sys.argv)>1 else '/tmp/cuco/out/atlas_ia.png'
du=lambda f,mt:'data:'+mt+';base64,'+base64.b64encode(open(f,'rb').read()).decode()
def m(v,n,uv,f,tex,rep=False): return dict(pos=np.round(v,4).ravel().tolist(),nrm=np.round(n,3).ravel().tolist(),uv=np.round(uv,4).ravel().tolist(),idx=f.ravel().tolist(),tex=tex,rep=rep)
out=dict(meshes=[m(P['caparazon']['v'],P['caparazon']['n'],P['caparazon']['uv'],P['caparazon']['f'],du('/tmp/cuco/tex/shell.jpg','image/jpeg')),
  m(P['panza']['v'],P['panza']['n'],P['panza']['uv'],P['panza']['f'],du('/tmp/cuco/tex/is_panza.jpg','image/jpeg')),
  m(K['v'],K['n'],K['uv'],K['f'],du(atlas,'image/png'),True)],ojo=I['ojo'])
json.dump(out,open('/tmp/cuco/out/ver.json','w'))
print('ok',sum(len(x['idx'])//3 for x in out['meshes']),'triángulos')
