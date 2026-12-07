# Junta fotos en una hoja numerada: args salida, titulo, lista json [[archivo, rotulo], ...]
import sys, json
from PIL import Image, ImageDraw, ImageFont
out, title, items = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
cols=int(sys.argv[4]) if len(sys.argv)>4 else 6; W=240; H=W+44
rows=(len(items)+cols-1)//cols; img=Image.new('RGB',(cols*W+20, rows*H+64),'#fbf6ea'); d=ImageDraw.Draw(img)
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16); fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
except: F=f=fb=ImageFont.load_default()
d.text((14,16),title,fill='#2d2a26',font=F)
for i,(fn,lab) in enumerate(items):
  x=10+(i%cols)*W; y=56+(i//cols)*H
  try: im=Image.open(fn).convert('RGB').resize((W-12,W-12))
  except Exception: im=Image.new('RGB',(W-12,W-12),'#ddd')
  img.paste(im,(x+6,y)); d.text((x+8,y+W-6),lab,fill='#c0392b',font=fb)
img.save(out,quality=88)
