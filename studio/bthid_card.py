# bt-hid's card for the project lists. A flat Pillow drawing, not a Blender scene: python3 bthid_card.py ../content/projects/bt-hid/scene/card.webp card.png
import sys, math
from PIL import Image, ImageDraw, ImageFilter
S = 4; W, H = 480*S, 384*S
def rr(d, box, r, **k): d.rounded_rectangle([v*S for v in box], r*S, **k)
img = Image.new('RGB', (W, H))
# wall: green with a soft light from the top left, like the other cards
import numpy as np
y, x = np.mgrid[0:H, 0:W] / S
d0 = np.sqrt((x-140)**2 + (y-80)**2) / 520
base = np.array([0x4f, 0x9a, 0x2a]); dark = np.array([0x22, 0x55, 0x0c])
t = np.clip(d0, 0, 1)[..., None]
img = Image.fromarray((base*(1-t) + dark*t).astype('uint8'))
def shadow(shape_fn, off=(10, 18), blur=16, alpha=110):
    m = Image.new('L', (W, H), 0); shape_fn(ImageDraw.Draw(m), off)
    m = m.filter(ImageFilter.GaussianBlur(blur*S))
    sh = Image.new('RGB', (W, H), (12, 40, 4)); img.paste(sh, (0, 0), m.point(lambda v: v*alpha//255))
def layer(draw_fn, angle=0, center=None):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(L))
    if angle: L = L.rotate(angle, resample=Image.BICUBIC, center=[c*S for c in center])
    img.paste(L, (0, 0), L)
    return L
# host tiles on the right: a laptop window, a monitor, a TV
hosts = [((262, 70, 420, 150), False), ((280, 160, 446, 246), True), ((262, 256, 420, 330), False)]
for (box, on) in hosts:
    def sh(d, o, box=box): d.rounded_rectangle([(box[0]+o[0])*S, (box[1]+o[1])*S, (box[2]+o[0])*S, (box[3]+o[1])*S], 14*S, fill=255)
    shadow(sh, (8, 14), 14, 90)
for (box, on) in hosts:
    def tile(d, box=box, on=on):
        x0, y0, x1, y1 = box
        rr(d, box, 14, fill=(246, 244, 236) if on else (214, 221, 208))
        for i, c in enumerate([(255, 95, 80), (255, 196, 64), (70, 205, 120)] if on else [(160, 172, 156)]*3):
            d.ellipse([(x0+14+i*13)*S, (y0+12)*S, (x0+22+i*13)*S, (y0+20)*S], fill=c)
        rr(d, (x0+56, y0+11, x1-16, y0+21), 5, fill=(226, 228, 218) if on else (194, 203, 188))
        rr(d, (x0+14, y0+32, x1-14, y1-12), 8, fill=(30, 38, 28) if on else (184, 194, 178))
        if on:
            # a cursor on the active host
            cx, cy = x0+96, y0+52
            d.polygon([(cx*S, cy*S), ((cx)*S, (cy+20)*S), ((cx+5)*S, (cy+15)*S), ((cx+11)*S, (cy+24)*S), ((cx+15)*S, (cy+22)*S), ((cx+9)*S, (cy+13)*S), ((cx+16)*S, (cy+13)*S)], fill=(246, 244, 236))
            rr(d, (x0+28, y0+44, x0+70, y0+50), 3, fill=(120, 214, 80))
            rr(d, (x0+28, y0+58, x0+62, y0+64), 3, fill=(70, 84, 66))
    layer(tile)
# the link: a thick glowing lime cord from the phone to the active host
pts = [(150, 210), (190, 150), (240, 230), (284, 205)]
def bez(t):
    a, b, c, e = pts
    return tuple((1-t)**3*a[i] + 3*(1-t)**2*t*b[i] + 3*(1-t)*t**2*c[i] + t**3*e[i] for i in range(2))
curve = [bez(i/200) for i in range(201)]
glow = Image.new('L', (W, H), 0); g = ImageDraw.Draw(glow)
g.line([(px*S, py*S) for px, py in curve], fill=255, width=26*S, joint='curve')
glow = glow.filter(ImageFilter.GaussianBlur(10*S))
img.paste(Image.new('RGB', (W, H), (190, 255, 120)), (0, 0), glow.point(lambda v: v*120//255))
def cord(d):
    d.line([(px*S, py*S) for px, py in curve], fill=(150, 236, 90), width=11*S, joint='curve')
    d.line([((px-1.5)*S, (py-2.5)*S) for px, py in curve], fill=(214, 255, 176), width=3*S, joint='curve')
    for px, py in (curve[0], curve[-1]): d.ellipse([(px-9)*S, (py-9)*S, (px+9)*S, (py+9)*S], fill=(150, 236, 90))
layer(cord)
# the phone, leaning a little, in front
PB = (52, 58, 178, 330)
def psh(d, o):
    d.rounded_rectangle([(PB[0]+o[0])*S, (PB[1]+o[1])*S, (PB[2]+o[0])*S, (PB[3]+o[1])*S], 26*S, fill=255)
shadow(psh, (14, 20), 18, 130)
def phone(d):
    x0, y0, x1, y1 = PB
    rr(d, PB, 26, fill=(246, 244, 236))
    rr(d, (x0+9, y0+12, x1-9, y1-12), 18, fill=(24, 30, 22))
    rr(d, (x0+48, y0+20, x1-48, y0+26), 3, fill=(60, 70, 56))
    # touchpad with a finger trail
    rr(d, (x0+20, y0+40, x1-20, y1-66), 12, fill=(44, 54, 40))
    for i in range(9):
        tx, ty = x0+40+i*7, y0+200-i*(95/8)+ (i*(8-i))*1.6
        r = 2+i*0.6
        d.ellipse([(tx-r)*S, (ty-r)*S, (tx+r)*S, (ty+r)*S], fill=(150, 236, 90, 60+i*20))
    d.ellipse([(x0+96-11)*S, (y0+105-11)*S, (x0+96+11)*S, (y0+105+11)*S], fill=(170, 245, 110))
    # two buttons
    rr(d, (x0+20, y1-56, x0+60, y1-26), 8, fill=(70, 84, 66))
    rr(d, (x0+66, y1-56, x1-20, y1-26), 8, fill=(70, 84, 66))
layer(phone, angle=6, center=(115, 194))
out = img.resize((480, 384), Image.LANCZOS)
out.save(sys.argv[1], 'WEBP', quality=88, method=6)
out.save(sys.argv[2])
