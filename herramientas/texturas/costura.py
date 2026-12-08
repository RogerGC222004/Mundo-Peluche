# costura.py entrada salida [recorte_borde_px] [fundido_fraccion] [ejes xy|x|y]  → hace que la imagen se repita sin raya (funde la orilla con el lado opuesto)
import sys
import numpy as np
from PIL import Image
f, out = sys.argv[1], sys.argv[2]
crop = int(sys.argv[3]) if len(sys.argv) > 3 else 0
fr = float(sys.argv[4]) if len(sys.argv) > 4 else .12
ax = sys.argv[5] if len(sys.argv) > 5 else 'xy'
a = np.asarray(Image.open(f).convert('RGB')).astype(float)
if crop: a = a[crop:-crop, crop:-crop]
def fold(a, axis):
    n = a.shape[axis]; B = int(n * fr)
    a = np.moveaxis(a, axis, 0)
    head, body, tail = a[:B], a[B:n-B], a[n-B:]
    w = np.linspace(0, 1, B)[:, None, None]
    mixed = tail * (1 - w) + head * w   # la orilla de abajo/derecha se convierte poco a poco en la de arriba/izquierda
    r = np.concatenate([body, mixed], 0)
    return np.moveaxis(r, 0, axis)
if 'x' in ax: a = fold(a, 1)
if 'y' in ax: a = fold(a, 0)
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(out, quality=95)
b = a
print(out, b.shape, 'LR', abs(b[:, 0] - b[:, -1]).mean().round(1), 'TB', abs(b[0] - b[-1]).mean().round(1))
