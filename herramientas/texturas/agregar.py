# agregar.py clave archivo tamaño [recorte x0,y0,x1,y1] [calidad]  → mete la imagen (jpg) en texturas-ia.json (el del juego y el del repo)
import sys, json, io, base64
from PIL import Image
k, f, size = sys.argv[1], sys.argv[2], sys.argv[3]
crop = [int(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 and sys.argv[4]!='-' else None
q = int(sys.argv[5]) if len(sys.argv)>5 else 86
im = Image.open(f).convert('RGB')
if crop: im = im.crop(tuple(crop))
w, h = [int(v) for v in size.split('x')]
im = im.resize((w, h), Image.LANCZOS)
b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True)
u = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
for p in ['/home/claude/texturas-ia.json', '/home/claude/mundo-peluche/fuente/texturas-ia.json']:
    d = json.load(open(p)); d['tex'][k] = u; json.dump(d, open(p, 'w'), separators=(',', ':'))
im.save(f'/home/claude/trabajo/texturas/ronda5/{k}_juego.jpg', quality=90)
print(k, w, h, len(u)//1024, 'KB')
