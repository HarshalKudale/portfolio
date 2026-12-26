"""Two things on the same wall: "phone", a handset off its hook for the contact section, and "lost", a cable that is not plugged in for the 404 page.
Draws shade and things, like wire.py. loose.py -- <out> phone|lost [--final]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
A = sys.argv[sys.argv.index('--') + 1:]; OUT, WHAT = A[:2]; Q = '--final' not in A
W, H = (11, 6.6) if WHAT == 'phone' else (9, 9)
s = start(*[round(x * (90 if Q else 200)) for x in (W, H)], 48 if Q else 384)
FONT = next((f for f in ('/usr/share/fonts/TTF/JetBrainsMono-Bold.ttf', '/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Bold.ttf', '/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf') if os.path.exists(f)))
sky('#ffffff', .55)
dark = mat('#1a1b1e', .38, 0, .35, .2); steel = mat('#dfe2e5', .16, 1); hole = mat('#060607', .5); white = mat('#f4f4f0', .5, emit=.35)

def coil(path, r, wire, pitch, m):
    """A coiled cord: a thin line wound around a path."""
    P = [Vector(p) for p in path]; pts = []
    def at(t):
        n = len(P) - 1; i = min(int(t * n), n - 1); f = t * n - i
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n)]
        return .5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
    fine = [at(k / 2000) for k in range(2001)]; run = [0]
    for a, b in zip(fine, fine[1:]): run.append(run[-1] + (b - a).length)
    n = int(run[-1] / pitch * 20); up = Vector((0, 1, 0)); j = 0
    for k in range(n + 1):
        d = run[-1] * k / n
        while j < 1999 and run[j + 1] < d: j += 1
        t = (fine[j + 1] - fine[j]).normalized(); u = (up - t * up.dot(t)).normalized(); v = t.cross(u); up = u
        g = math.tau * d / pitch; q = r * min(1, d / (pitch * 1.5) + .15)
        pts.append(fine[j] + (u * math.cos(g) + v * math.sin(g)) * q)
    c = bpy.data.curves.new('coil', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = wire; c.bevel_resolution = 5; c.use_fill_caps = True
    sp = c.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for p, co in zip(sp.points, pts): p.co = (*co, 1)
    sp.use_smooth = True
    o = link(bpy.data.objects.new('coil', c)); c.materials.append(m); return o

if WHAT == 'phone':
    WALL = .75
    red = mat('#e3122f', .2, 0, 1, .04)
    e = empty((-1.2, 0, .55), (0, -17, 0))          # lies at a slant
    roll = empty((0, 0, 0), (-34, 0, 0)); roll.parent = e   # and shows a little of what one speaks into
    # the grip: rounded sections along a shallow arch, wider towards both ends
    n, k, v, f = 60, 40, [], []
    for i in range(n + 1):
        t = -1 + 2 * i / n; x = t * 2.05; z = .62 * (1 - t * t) ** .9 if abs(t) < 1 else 0
        wy = .27 + .2 * abs(t) ** 3; hz = .2 + .06 * abs(t) ** 3
        for a in range(k):
            g = math.tau * a / k; c, q = math.cos(g), math.sin(g)
            v.append((x, wy * math.copysign(abs(c) ** .8, c), z + hz * math.copysign(abs(q) ** .8, q)))
    for i in range(n):
        for a in range(k): f.append((i * k + a, i * k + (a + 1) % k, (i + 1) * k + (a + 1) % k, (i + 1) * k + a))
    f += [list(range(k))[::-1], list(range(n * k, (n + 1) * k))]
    parts = [mesh('grip', v, f)]
    for side in (-1, 1):
        o = cyl(.56, .56, red, (side * 2.0, 0, -.26), (0, side * 9, 0), bevel=.12); parts.append(o)
        o = ball(.5, red, (side * 2.0, 0, .02), scale=(1, 1, .62)); parts.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in parts:
        o.select_set(True); bpy.context.view_layer.objects.active = o
        for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    bpy.ops.object.join(); body = bpy.context.object; body.data.materials.clear(); body.data.materials.append(red)
    r = body.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = .03 if Q else .018; r.use_smooth_shade = True
    q = body.modifiers.new('s', 'SMOOTH'); q.factor = .5; q.iterations = 14 if Q else 40
    body.parent = roll
    for side in (-1, 1):                            # the caps with their holes
        cap = empty((side * 2.0, 0, -.26), (0, side * 9, 0)); cap.parent = roll
        cyl(.53, .1, red, (0, 0, -.31), parent=cap, bevel=.04); cyl(.44, .06, dark, (0, 0, -.345), parent=cap, bevel=.02)
        for rr, c in ((0, 1), (.13, 6), (.26, 12)):
            for a in range(c): cyl(.03, .03, hole, (rr * math.cos(math.tau * a / c), rr * math.sin(math.tau * a / c), -.366), parent=cap, bevel=.004, seg=20)
    bpy.context.view_layer.update()
    a = e.matrix_world @ roll.matrix_local @ Vector((2.62, 0, -.3)); b = e.matrix_world @ roll.matrix_local @ Vector((2.86, 0, -.38))
    tube([a - (b - a), a, b], .085, dark)
    coil([b - (b - a) * .3, b + (b - a) * .8, (3.1, -.1, .5), (3.55, -.2, -.25), (3.0, -.15, -1.0), (2.1, 0, -1.35), (1.9, .1, -2.1), (2.5, .1, -2.9), (3.2, .1, -4.2)], .15, .044, .108, red)
else:
    WALL = .36
    c = '#2454ff'; blue = mat(c, .16, 0, 1, .03); K = 2.1; cx, cz = -1.55, -.5
    d = .24 * K; f = WALL - d; pw, ph = 1.05 * K, 1.0 * K
    slab(pw, ph, d, .13 * K, dark, .05, at=(cx, f, cz))
    for sx in (-1, 1): cyl(.026 * K, .02, steel, (cx + sx * (pw / 2 - .1 * K), f - .004, cz - ph / 2 + .1 * K), (90, 0, 0), bevel=.008, seg=32)
    z = cz - .1 * K
    cyl(.17 * K, .07 * K, steel, (cx, f - .02 * K, z), (90, 0, 0), bevel=.03); cyl(.115 * K, .08 * K, hole, (cx, f - .024 * K, z), (90, 0, 0), bevel=.01)
    cyl(.034 * K, .1 * K, steel, (cx, f - .03 * K, z), (90, 0, 0), bevel=.01)
    ball(.03 * K, mat('#3a3b3f', .3, 0, .6), (cx, f - .004, cz + .37 * K), seg=24)
    text('404', .13 * K, white, at=(cx, f - .003, cz + .225 * K), font=FONT, deep=.001)
    # the plug, hanging loose in front of the wall
    p = empty((.75, -.8, -1.35), (0, -106, -8)); L = lambda r, l, at, m, bv: cyl(r * K, l * K, m, (0, 0, at * K), (0, 0, 0), p, bv)
    L(.112, .2, .5, steel, .02); L(.06, .04, .6, hole, .004); L(.135, .06, .4, dark, .02); L(.128, .32, .22, dark, .035); L(.132, .05, .1, steel, .015); L(.105, .16, -.0, blue, .02)
    bpy.context.view_layer.update(); w0 = p.matrix_world
    tube([w0 @ Vector((0, 0, .0)), w0 @ Vector((0, 0, -.35)), (2.6, -.8, -1.35), (3.05, -.6, -.3), (2.1, -.4, .6), (.95, -.2, 1.25), (.95, -.1, 2.4), (2.1, 0, 2.85), (3.4, 0, 2.3), (6, 0, 2.2)], .082 * K, blue, res=40)

w = wall('#e4e4e1', WALL, .95, False)
lamp((-4.5, -9.5, 7.5), (0, 0, 0), 1.7, 1500, '#fffaf2')
lamp((8, -8, 2), (0, 0, 0), 4, 220, '#eef3ff')
D = 14; d = camera((-1.0, -D, .8), (-1.0, 0, .8), 36 * D / W).data; d.sensor_fit = 'HORIZONTAL'; d.shift_x, d.shift_y = 1.0 / W, -.8 / W
every = [o for o in s.objects if o.type in ('MESH', 'CURVE', 'FONT')]; things = [o for o in every if o != w]
def draw(name, seen, hide=()):
    for o in every: o.visible_camera = o in seen; o.hide_render = o in hide
    s.render.filepath = f'{OUT}-{name}.png'; bpy.ops.render.render(write_still=True); print('>> drew', name, flush=True)
draw('shade', [w]); draw('bare', [w], things); draw('things', things)
