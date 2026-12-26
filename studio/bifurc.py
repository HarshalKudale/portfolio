import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
A = sys.argv[sys.argv.index('--') + 1:]; OUT = A[0]; Q = '--final' not in A
ONLY = A[A.index('--only') + 1].split(',') if '--only' in A else None
start(1000 if Q else 2000, 800 if Q else 1600, 48 if Q else 320)
IN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'in/')
FONT = '/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf'
for f in ('/usr/share/fonts/TTF/JetBrainsMono-Bold.ttf', '/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Bold.ttf'):
    if os.path.exists(f): FONT = f
sky('#c9efe4', .3)
w = wall('#12594d', 1.75)
lap = empty((.82, 0, .42), (-9, 0, -17))
device('laptop', '#c4c8cc', .75, lap, [(IN + 'bifurc.png', 340, 212.4, 3, (0, 6.5), 1.25, (0, 0, 1, 1))], keys='#17191c')
mint = mat('#5fe3bd', .14, 0, 1, .03); amber = mat('#ff9138', .16, 0, 1, .03); steel = mat('#e3e7ea', .14, 1)
dark = mat('#14201f', .32, 0, .5, .15); white = mat('#f4fffb', .4, emit=.9); live = mat('#5dffb0', .3, emit=9)
R = .15
back = empty()
j = Vector((-1.95, .35, 1.6))
tube([(7, 1.1, 2.5), (4.2, 1.1, 2.42), (1.6, 1.05, 2.3), (-.6, .8, 2.15), j], R, mint, back)

def port(at, rot, name, m, parent):
    e = empty(at, rot); e.parent = parent
    slab(1.18, .62, .62, .15, dark, .05, e, (0, 0, 0))
    text(name, .24, white, e, (.09, -.012, 0), font=FONT)
    ball(.045, live, (-.42, -.03, 0), e, seg=24)
    cyl(.2, .16, steel, (0, .31, .36), (0, 0, 0), e, .03)
    return e
fore = empty(); hub = ball(.33, steel, j, fore)
a = Vector((-2.3, -.35, -.42)); port(a, (6, 0, 16), ':3000', mint, back)
tube([j, (-2.55, .3, 1.15), (-2.58, .0, .55), a + Vector((0, .31, .4))], R * .8, mint, back)
b = Vector((-1.1, -2.2, -1.5)); port(b, (8, 0, 10), ':5173', amber, fore)
tube([j, (-1.6, -.5, 1.05), (-1.62, -1.45, .2), (-1.28, -1.95, -.65), b + Vector((0, .31, .4))], R * .8, amber, fore)
camera((-1.3, -13.5, 1.5), (.12, 0, .1), 74, 7, 13.0)
lamp((-6, -7.5, 7.5), (0, 0, 0), 1.3, 1500, '#fff0dc')
lamp((6.5, -2.5, 4.5), (.5, 0, 0), 2.5, 420, '#a5ffe6', rim=True)
lamp((-5, -8, -3), (0, 0, 0), 5, 130, '#d8f5ee')
layers(OUT, {'back': [w], 'mid': [lap, back, hub], 'fore': [fore]}, only=ONLY, whole='--whole' in A)
