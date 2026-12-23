# Para ver_malla.py y encima6.py: le pone a la piel del dragoncito sus alas (como las arma petDragonAlas en el juego) y así la orilla roja de la hoja,
# que trae las alas, se compara bien. Uso: python3 malla_con_alas.py out/malla.npz out/piel.json out/malla_alas.npz   (las alas quedan con el color 7)
import sys,json,numpy as np,trimesh
from shapely.geometry import Polygon
from scipy.spatial.transform import Rotation as Rot
M=np.load(sys.argv[1]); A=json.load(open(sys.argv[2]))['ala']; sx=A.get('sx',1)
pts=[(0 if x<.01 else x*sx+.05,y) for x,y in A['pts']]   # (igual que en el juego: la raíz se mete un poquito en el cuerpo)
w=trimesh.creation.extrude_polygon(Polygon(pts).buffer(.005).simplify(.002),.022); w.apply_translation([0,0,-.011])
R=Rot.from_euler('y',A['th']).as_matrix()@Rot.from_euler('x',-A.get('lean',0)).as_matrix()
P,F,RR=[M['P']],[M['F']],[M['R']]; n=len(M['P'])
for s in (1,-1):
  V=(w.vertices@R.T+A['raiz'])*[s,1,1]; f=w.faces if s>0 else w.faces[:,::-1]
  P.append(V); F.append(f+n); RR.append(np.full(len(V),7)); n+=len(V)
np.savez(sys.argv[3],P=np.vstack(P),F=np.vstack(F),R=np.concatenate(RR)); print('alas puestas',n)
