"""Turns the drawn layers into the files the site serves, and says which flat colour each wall ends in."""
import sys, os
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '')
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out/')
def open16(p): return Image.open(p).convert('RGBA')
def save(im, path, q, aq=90): os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path, 'WEBP', quality=q, alpha_quality=aq, method=6, exact=False)
def scene(n):
    d = SITE + f'content/projects/{n}/scene/'
    b = open16(S + n + '-back.png').convert('RGB'); a = np.asarray(b).astype(float)
    # A little noise keeps the soft light on the wall from showing steps.
    r = np.random.default_rng(1); g = np.clip(a + r.normal(0, 1.1, a.shape[:2])[..., None], 0, 255).astype(np.uint8)
    edge = np.concatenate([a[:60].reshape(-1, 3), a[-60:].reshape(-1, 3)]).mean(0)
    b = Image.fromarray(g)
    save(b.resize((1600, 1280), Image.LANCZOS), d + 'back-1600.webp', 92); save(b.resize((800, 640), Image.LANCZOS), d + 'back-800.webp', 92)
    for k in [k for k in ('mid', 'fore') if os.path.exists(S + f'{n}-{k}.png')]:
        i = open16(S + f'{n}-{k}.png'); save(i, d + f'{k}-2000.webp', 84); save(i.resize((1000, 800), Image.LANCZOS), d + f'{k}-1000.webp', 82)
    return n, '#%02x%02x%02x' % tuple(int(x) for x in edge), 'top #%02x%02x%02x' % tuple(int(x) for x in a[:60].mean((0, 1))), 'bottom #%02x%02x%02x' % tuple(int(x) for x in a[-60:].mean((0, 1)))
if __name__ == '__main__':
    ask = sys.argv[1:]
    with ThreadPoolExecutor(6) as p:
        jobs = [p.submit(scene, n) for n in ask]
        for j in jobs: print(j.result())
