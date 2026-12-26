"""A small whole picture of each scene, for lists: the wall with everything in front of it, cut to the middle."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out/')
SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'projects', '')
SIDES = {'bifurc': 'right', 'postsink': 'right', 'graphwine': 'right', 'gta6-spoiler-shield': 'right', 'nomoreedge': 'right', 'storelit': 'left', 'nervedeck': 'left'}


def card(n):
    back = Image.open(O + n + '-back.png').convert('RGBA')
    w, h = 1000, 800
    x = round(w * .95) if SIDES[n] == 'right' else round(w * .05)
    y = h // 2
    for k in ('mid', 'fore'):
        if os.path.exists(O + f'{n}-{k}.png'):
            back.alpha_composite(Image.open(O + f'{n}-{k}.png').convert('RGBA').resize((w, h), Image.LANCZOS), (x, y))
    back.convert('RGB').crop((x, y, x + w, y + h)).resize((480, 384), Image.LANCZOS).save(SITE + n + '/scene/card.webp', 'WEBP', quality=82, method=6)
    return n, os.path.getsize(SITE + n + '/scene/card.webp')


ask = sys.argv[1:] or list(SIDES)
with ThreadPoolExecutor(4) as p:
    print(list(p.map(card, ask)))
