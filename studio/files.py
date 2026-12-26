"""Files for the first screen, the handset and the loose cable: the shadows on the page's own colour, and the things. files.py <drawn prefix> <name> <out dir> <width> ..."""
import sys, os
import numpy as np
from PIL import Image
src, name, out, *ws = sys.argv[1:]; ws = [int(x) for x in ws]
PAPER = np.array([0xf2, 0xf2, 0xef]) / 255
rgb = lambda k: np.asarray(Image.open(f'{src}-{k}.png').convert('RGB')).astype(float) / 255
def lin(c): return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def enc(c): return np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 0, None) ** (1 / 2.4) - .055)
ratio = np.clip(lin(rgb('shade')) / np.maximum(lin(rgb('bare')), 1e-4), 0, 1)
aim = enc(lin(PAPER) * ratio)                              # the wall in the page's colour, darkened as the light says
# On the page's own colour, not see-through: a see-through channel is stored almost without loss and is ten times as heavy.
aim = np.where((1 - aim / PAPER).max(-1, keepdims=True) < .004, PAPER, aim) * 255
h, w = aim.shape[:2]; m = round(w * .05); ramp = lambda n: np.clip(np.minimum(np.arange(n), np.arange(n)[::-1]) / m, 0, 1)
soft = (ramp(h)[:, None] * ramp(w)[None])[..., None]; soft = soft * soft * (3 - 2 * soft); aim = PAPER * 255 * (1 - soft) + aim * soft   # ends in the page's colour
grain = np.random.default_rng(1).normal(0, .55, aim.shape[:2])[..., None] * (np.abs(aim - PAPER * 255).max(-1, keepdims=True) > .5)   # no steps in the soft light
shade = Image.fromarray(np.clip(aim + grain + .5, 0, 255).astype(np.uint8))
os.makedirs(out, exist_ok=True)
def save(im, k, w, q, aq):
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f'{out}/{name}-{k}-{w}.webp', 'WEBP', quality=q, alpha_quality=aq, method=6); return os.path.getsize(f'{out}/{name}-{k}-{w}.webp') // 1024
for w in ws: print(name, w, 'KB: shade', save(shade, 'shade', w // 2, 88, 100), 'things', save(Image.open(f'{src}-things.png').convert('RGBA'), 'things', w, 82, 90))
