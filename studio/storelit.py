import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'head.py')).read())
# One phone with a plain screenshot, and the store pictures that come out of it, in a studio light.
sky('#cfdcff', .4)
w = wall('#1f4bf0', 2.2)
mid = empty(); fore = empty()
edge = mat('#f6f3ec', .35, 0, .3, .1); steel = mat('#dfe5ef', .16, 1); ink = mat('#11131a', .35, 0, .5, .1); warm = mat('#ffe2ad', .5, emit=16); peach = mat('#ff9a4d', .2, 0, 1, .04)
def card(i, x, y, z, yaw, k=1.0, roll=0):
    e = empty((x, y, z), (0, roll, yaw), k); e.parent = mid
    slab(1.42, 2.5, .07, .1, edge, .02, e); panel(1.38, 2.453, .085, pic_mat(IN + f'kit-{i}.png', .3, .5), e, (0, -.004, 0)); return e
R = 3.3; C = Vector((-.15, -2.35, .28))
for i, a in ((4, -58), (3, -29), (5, 33)):
    t = math.radians(a); card(i, C.x + math.sin(t) * R, C.y + math.cos(t) * R, C.z + abs(a) / 52 * .1, -a * .78, 1.12)
# the phone on a floating stand
st = empty((-.15, -1.75, -1.68)); st.parent = fore
cyl(.98, .2, mat('#2a57ff', .3, 0, .6, .08), (0, 0, 0), parent=st, bevel=.05); cyl(.72, .09, steel, (0, 0, .13), parent=st, bevel=.03)
ph = empty((-.15, -1.75, -.12), (-7, 0, 15), 1.72); ph.parent = fore
device('android-round', '#2a2d33', .8, ph, [(IN + 'loam.png', 68.6, 149.4, 8.6, (0, 0), 1.08, (0, 0, 1, 1))])
# a studio lamp
l = empty((-1.02, -2.1, 1.72), (38, 12, -34)); l.parent = fore
slab(1.0, .72, .3, .06, ink, .03, l); slab(.9, .62, .03, .04, warm, .01, l, (0, -.02, 0)); cyl(.05, .5, steel, (0, .3, -.5), parent=l, bevel=.01)
camera((.9, -14, 1.5), (.22, 0, .04), 72, 6.3, 12.4)
lamp((-5.5, -7, 7.5), (0, 0, 0), 1.3, 1500, '#fff0da')
lamp((7, -4, 3), (0, 0, 0), 3, 420, '#9db8ff', rim=True)
lamp((0, -10, -3), (0, 0, 0), 5, 160, '#dfe8ff')
layers(OUT, {'back': [w], 'mid': [mid], 'fore': [fore]}, only=ONLY, whole=WHOLE, side='left')
