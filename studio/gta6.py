import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'head.py')).read())
# A thick shield of frosted glass in front of pages: what is behind it cannot be read.
sky('#ffeadb', .95)
w = wall('#e8671a', 2.1)
paper = mat('#fff6ea', .5, 0, .3, .2); line = mat('#d9c5b0', .6); dark = mat('#2a1c14', .5); steel = mat('#eef0f2', .16, 1); rose = mat('#f0507a', .45, 0, .4, .1); teal = mat('#29a59b', .45, 0, .4, .1); sun_ = mat('#ffc24a', .45, 0, .4, .1); night = mat('#3a2460', .45, 0, .4, .1)
mid = empty(); fore = empty()
def page(at, rot, k, tone, high):
    e = empty(at, rot, k); e.parent = mid
    slab(2.3, 2.9, .09, .13, paper, .025, e)
    slab(2.02, 1.2, .03, .07, tone, .008, e, (0, -.02, .68)); cyl(.3, .02, sun_, (high, -.032, .72), (90, 0, 0), e, .004, 64)
    slab(2.02, .3, .02, .03, dark, .004, e, (0, -.04, .23)) if False else None
    slab(1.7, .15, .02, .05, dark, .004, e, (-.16, -.014, -.14))
    for i, L in enumerate((2.0, 1.86, 1.94, 1.2)): slab(L, .075, .014, .03, line, .003, e, ((L - 2.0) / 2, -.01, -.42 - i * .2))
    return e
page((-1.45, .5, .42), (-4, -9, -22), 1, rose, -.45); page((.2, .1, .1), (-5, 3, -14), 1.06, night, .4); page((1.95, .45, .3), (-4, 10, -6), .98, teal, .1)
def outline(k):
    pts = []
    for t in np.linspace(0, 1, 24): pts.append((-1.25 + 1.25 * t, 1.18 + .27 * t ** 1.6))
    for t in np.linspace(0, 1, 24)[1:]: pts.append((1.25 * t, 1.45 - .27 * (1 - (1 - t) ** 1.6)))
    for t in np.linspace(0, 1, 40)[1:]: pts.append((1.25 * math.cos(t * math.pi / 2) ** .72, 1.18 - 2.75 * t ** 1.18 if t < 1 else -1.57))
    for t in np.linspace(1, 0, 40)[1:-1]: pts.append((-1.25 * math.cos(t * math.pi / 2) ** .72, 1.18 - 2.75 * t ** 1.18))
    return [(x * k, y * k) for x, y in pts]
def plate(pts, d, bevel, m, parent, at):
    c = bpy.data.curves.new('plate', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = d / 2; c.bevel_depth = bevel; c.bevel_resolution = 6; c.offset = -bevel
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, (x, y) in zip(s.points, pts): p.co = (x, y, 0, 1)
    s.use_cyclic_u = True; c.materials.append(m); o = link(bpy.data.objects.new('plate', c)); o.rotation_euler = (math.pi / 2, 0, 0); o.location = at; o.parent = parent; return o
sh = empty((.12, -1.75, -.28), (-7, 0, 15), 1.12); sh.parent = fore
glass = mat('#ffd9b8', .34, 0, 1, .04, trans=1, ior=1.3)
plate(outline(1.0), .16, .07, glass, sh, (0, 0, 0))
rim = bpy.data.curves.new('rim', 'CURVE'); rim.dimensions = '3D'; rim.bevel_depth = .085; rim.bevel_resolution = 8; s = rim.splines.new('POLY'); P = outline(1.0); s.points.add(len(P) - 1)
for p, (x, y) in zip(s.points, P): p.co = (x, 0, y, 1)
s.use_cyclic_u = True; rim.materials.append(steel); r = link(bpy.data.objects.new('rim', rim)); r.parent = sh
# an eye, crossed out
white = mat('#ffffff', .35, 0, .6, .1)
tube([(-.55, -.2, .05), (-.28, -.2, .29), (0, -.2, .37), (.28, -.2, .29), (.55, -.2, .05), (.28, -.2, -.19), (0, -.2, -.27), (-.28, -.2, -.19)], .05, white, sh, cyclic=True)
ball(.15, white, (0, -.2, .05), sh, (1, .5, 1)); tube([(-.5, -.27, -.42), (.5, -.27, .52)], .055, white, sh)
camera((-1.0, -13.4, 1.6), (.12, 0, .05), 72, 7, 12.4)
lamp((-6, -7, 8), (0, 0, 0), 1.3, 1450, '#ffffff')
lamp((7, -3, 3), (0, 0, 0), 3, 380, '#ffd2a8', rim=True)
lamp((0, -9, -5), (0, 0, 0), 5, 160, '#fff0e0')
# The frosted glass has to see the pages, so the shield is drawn together with them.
layers(OUT, {'back': [w], 'mid': [mid, fore]}, only=ONLY, whole=WHOLE)
