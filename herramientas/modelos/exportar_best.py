import sys,os,json,numpy as np
AQUI='/home/claude/mundo-peluche/herramientas/modelos'; f=os.path.join(AQUI,'ajustar_huesos_perrito.py')
src=open(f).read().split("if __name__")[0]; g={'__file__':f}; sys.argv=['x']; exec(src,g)
best=np.load(sys.argv[1] if len(sys.argv)>1 else 'best.npy') if False else np.load(os.environ.get('B','best.npy'))
out=[]
for n,lab,t in g['PARTS']:
  c_,r,e=g['part'](n,t,best); out.append({'n':n,'lab':lab,'t':t,'c':c_.round(4).tolist(),'r':r.round(4).tolist(),'e':e.round(4).tolist()})
json.dump(out,open(os.environ.get('O','huesos.json'),'w'),indent=0); print('score',g['score'](best)[0])
