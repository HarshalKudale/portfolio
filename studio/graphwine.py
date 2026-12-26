import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'head.py')).read())
# A call graph that hangs like a bunch of grapes. One path is lit: an entry point down to what it touches.
sky('#cbb8ff', .32); random.seed(4)
w = wall('#43207a', 2.4)
grape = [mat(c, .16, 0, 1, .05, sss=.35, sss_r=(1, .25, .7), sscale=.35) for c in ('#5a1c7e', '#7a2a9a', '#431463')]
gold = mat('#ffb547', .2, 0, 1, .04, emit=.42, sss=.3, sss_r=(1, .5, .15), sscale=.3); stem = mat('#c9b7ea', .3, .2, .5, .1); lit = mat('#ffc873', .3, emit=1.5); leafm = mat('#5fae4e', .45, 0, .35, .2, sss=.2, sss_r=(.4, 1, .2)); wood = mat('#6d4a37', .7)
mid = empty((.25, 0, .1)); fore = empty((.25, 0, .1))
P = []
rows = [(1.45, 5, 1.55), (.8, 6, 1.75), (.12, 6, 1.6), (-.55, 5, 1.2), (-1.18, 3, .72), (-1.75, 1, .05)]
for q, (z, n, r) in enumerate(rows):
    for i in range(n):
        a = 2 * math.pi * (i / n) + q * .55 + .3; P.append(Vector((math.cos(a) * r * 1.12 + random.uniform(-.1, .1), math.sin(a) * r * .75 + random.uniform(-.1, .1), z + random.uniform(-.13, .13))))
front = sorted(range(len(P)), key=lambda i: P[i].y)
def near(i, k): return sorted((j for j in range(len(P)) if j != i), key=lambda j: (P[i] - P[j]).length)[:k]
def pick(x, z, ymax=-.2): return min((i for i in range(len(P)) if P[i].y < ymax), key=lambda i: (P[i].x - x) ** 2 + (P[i].z - z) ** 2)
path = [pick(-1.1, 1.5, .4), pick(-.2, .75), pick(.75, .1), pick(-1.0, -.35), pick(.35, -1.2, .6)]
links = {tuple(sorted((i, j))) for i in range(len(P)) for j in near(i, 3)}
hot = [tuple(sorted(p)) for p in ((path[0], path[1]), (path[1], path[2]), (path[1], path[3]), (path[3], path[4]))]
for i, j in links - set(hot): tube([P[i], P[j]], .028, stem, mid, 2, kind='NURBS') if False else tube([P[i], (P[i] + P[j]) / 2 + Vector((0, 0, -.03)), P[j]], .026, stem, mid, 8)
for i, j in hot: tube([P[i], (P[i] + P[j]) / 2 + Vector((0, -.06, 0)), P[j]], .05, lit, mid, 8)
for i, p in enumerate(P):
    r = random.uniform(.27, .37) if i not in path else .36
    ball(r, gold if i in path else grape[i % 3], p, mid, (1, 1, 1.06))
tube([(0, 0, 1.7), (.06, .05, 2.1), (.45, .1, 2.45), (1.4, .2, 2.6), (3, .25, 2.52), (7, .3, 2.75)], .09, wood, mid)
tube([(0, 0, 1.75), (P[0] + P[1]) / 2, P[0]], .035, stem, mid)
def leaf(at, rot, k):
    pts = []
    for d, r in ((90, 1), (72, .62), (52, .8), (34, .9), (18, .58), (-2, .72), (-24, .78), (-44, .5), (-62, .5), (-80, .3)): pts.append((r * math.cos(math.radians(d)), r * math.sin(math.radians(d))))
    pts = pts + [(0, -.12)] + [(-x, y) for x, y in pts[::-1]][:-1]
    n = len(pts); rings = 7; v = [(0, 0, 0)]; f = []
    dense = []
    for a in range(n):
        p0, p1 = pts[a], pts[(a + 1) % n]
        for t in range(6): dense.append((p0[0] + (p1[0] - p0[0]) * t / 6, p0[1] + (p1[1] - p0[1]) * t / 6))
    n = len(dense)
    for q in range(1, rings + 1):
        for x, y in dense: s = q / rings; v.append((x * s, -.10 * math.cos(6 * math.atan2(y, x)) * s * s + .22 * (x * s) ** 2 + .1 * (y * s) ** 2, y * s))
    for i in range(n): f.append((0, 1 + i, 1 + (i + 1) % n))
    for q in range(rings - 1):
        for i in range(n): a = 1 + q * n + i; b = 1 + q * n + (i + 1) % n; f.append((a, a + n, b + n, b))
    o = mesh('leaf', v, f, leafm, True); o.location = at; o.rotation_euler = [math.radians(x) for x in rot]; o.scale = (k,) * 3; o.parent = mid
    m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .025; u = o.modifiers.new('u', 'SUBSURF'); u.levels = u.render_levels = 1
leaf((1.5, -.2, 2.2), (-18, 34, -16), .86); leaf((-.42, .1, 2.2), (-14, -40, 20), .68)
tag = mat('#17102b', .3, 0, .5, .12); white = mat('#fff6e6', .4, emit=.95); hotw = mat('#ffc873', .4, emit=1.1)
def label(s, i, dx, dz, m=white, dy=-.75):
    e = empty(P[i] + Vector((dx, dy, dz)), (0, 0, -4)); e.parent = fore; W = .135 * len(s) + .3
    slab(W, .36, .07, .12, tag, .02, e); text(s, .2, m, e, (0, -.008, -.005), font=FONT)
label('POST /orders', path[0], -.55, .5, hotw); label('place()', path[1], .1, .42); label('charge()', path[2], .3, -.52); label('save()', path[3], -.6, -.42); label('emit()', path[4], .55, -.42)
camera((-1.0, -14, 1.2), (.02, 0, .4), 73, 6.3, 13.2)
lamp((-6, -7, 7.5), (0, 0, 0), 1.4, 1700, '#fff0e0')
lamp((6, -5, 4), (0, 0, 0), 3, 620, '#c79bff', rim=True)
lamp((0, -10, -4), (0, 0, 0), 5, 170, '#e6dcff')
layers(OUT, {'back': [w], 'mid': [mid], 'fore': [fore]}, only=ONLY, whole=WHOLE)
