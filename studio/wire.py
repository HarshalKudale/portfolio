"""The first screen: five thin cords that come in from the right and end in plugs, beside the name. One for each featured
project, in its colour. One unit is one em of the name; x and z are em from the start of its first line.
wire.py -- <out> [--tall] [--final]   Draws shade (what the cords keep from the wall) and things (the cords)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
A = sys.argv[sys.argv.index('--') + 1:]; OUT = A[0]; Q = '--final' not in A; TALL = '--tall' in A
X0, Y0, W, H = (2.6, 1.7, 4.4, 2.4) if TALL else (5.1, -.4, 6.0, 2.5)       # left, top, width and height of the picture, also in .wires
s = start(round(W * (150 if Q else 330)), round(H * (150 if Q else 330)), 48 if Q else 384)
TINT = ['#12a87f', '#2f5bff', '#f5ac00', '#d3142c', '#7a37e0']
ENDS = [(5.98, -.09), (5.5, -.45), (6.22, -.82), (5.72, -1.19), (6.06, -1.55)]      # where each plug points to
BEND = [.05, -.06, .035, .07, -.05]                                                  # and how far its cord strays from a straight line
R, WALL = .031, .13
if TALL: ENDS = [(3.05 + (x - 5.5) * 1.25, z - 2.06) for x, z in ENDS]; R = .038
sky('#ffffff', .7)
w = wall('#e4e4e1', WALL, .95, False)
dark = mat('#1b1c1f', .5, 0, spec=.35); steel = mat('#c9cdd1', .28, 1)
things = []
for c, (x, z), b in zip(TINT, ENDS, BEND):
    m = mat(c, .55, 0, spec=.35)
    k = R / .031; part = lambda r, l, at, m, bv: things.append(cyl(r * k, l * k, m, (x + at * k, 0, z), (0, 90, 0), bevel=bv, seg=64))
    part(.036, .13, .065, steel, .008); part(.058, .035, .135, steel, .008); part(.062, .24, .26, dark, .018); part(.047, .09, .41, dark, .012)
    a = x + .4 * k
    things.append(tube([(a, 0, z), (a + .25, 0, z), (a + .95, .01, z + b), (a + 1.9, 0, z - b * .7), (a + 3.1, .01, z + b * .6), (a + 4.4, 0, z - b * .4), (x + 9, 0, z)], R, m, res=40))

Z = -2 if TALL else 0
lamp((1.5, -9, 6.5 + Z), (6, 0, -.8 + Z), 1.8, 1350, '#fffaf2')
D = 12; c = (X0 + W / 2, -(Y0 + H / 2)); d = camera((c[0], -D, c[1]), (c[0], 0, c[1]), 36 * D / W).data; d.sensor_fit = 'HORIZONTAL'
def draw(name, seen, hide=()):
    for o in (w, *things): o.visible_camera = o in seen; o.hide_render = o in hide
    s.render.filepath = f'{OUT}-{name}.png'; bpy.ops.render.render(write_still=True); print('>> drew', name, flush=True)
draw('shade', [w]); draw('bare', [w], things); draw('things', things)
