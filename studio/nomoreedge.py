import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'head.py')).read())
# A link leaves one browser window and is led around into another.
sky('#dcefff', .45)
w = wall('#1d6a9e', 2.2)
frame = mat('#f3f7fa', .34, 0, .5, .12); ink = mat('#12232f', .45); soft = mat('#c9d6df', .55); grey = mat('#8fa3b2', .5, 0, .3, .2); greyd = mat('#6f8393', .5); orange = mat('#ff8f35', .16, 0, 1, .03); steel = mat('#e6eaee', .15, 1); red = mat('#ff5a4d', .4); amber = mat('#ffc23d', .4); green = mat('#3ecf7a', .4); white = mat('#ffffff', .4)
mid = empty(); fore = empty()
def window(at, rot, k, body, bar, on, parent):
    e = empty(at, rot, k); e.parent = parent
    slab(3.0, 2.05, .16, .16, body, .035, e)
    for i, m in enumerate((red, amber, green) if on else (greyd,) * 3): ball(.055, m, (-1.3 + i * .17, -.02, .82), e, seg=32)
    slab(1.9, .2, .03, .1, bar, .008, e, (.22, -.02, .82)); slab(2.76, .02, .01, .008, bar, .001, e, (0, -.006, .63))
    return e
a = window((-1.0, .6, .95), (-6, -4, -24), .92, grey, greyd, False, mid)
slab(1.5, .16, .02, .06, greyd, .004, a, (0, -.02, -.1)); slab(1.0, .1, .02, .04, greyd, .004, a, (0, -.02, -.36))
b = window((.95, -.9, -.72), (-8, 3, -13), 1.22, frame, soft, True, fore)
slab(2.1, .34, .05, .17, white, .012, b, (0, -.03, .06)); slab(1.0, .07, .02, .03, grey, .004, b, (-.32, -.06, .06))
t = bpy.data.curves.new('lens', 'CURVE'); cyl(.075, .03, ink, (.82, -.07, .075), (90, 0, 0), b, .006, 48); cyl(.045, .04, white, (.82, -.075, .075), (90, 0, 0), b, .004, 48); slab(.025, .11, .02, .01, ink, .003, b, (.885, -.07, -.01), (0, -45, 0))
for i in range(4): slab(.42, .42, .06, .12, (orange, mat('#4aa8e0', .4), mat('#7d6bf0', .4), green)[i], .016, b, (-.78 + i * .52, -.03, -.5))
R = .15
tube([(-.6, -.1, 1.02), (.9, -.7, 1.42), (2.35, -1.0, 1.0), (2.62, -1.35, -.05), (2.1, -1.75, -.5)], R, orange, fore)
ball(.24, steel, (-.62, -.1, 1.02), fore)
h = empty((2.1, -1.75, -.5), (0, -132, 14)); h.parent = fore
bpy.ops.mesh.primitive_cone_add(radius1=.36, radius2=.02, depth=.62, vertices=96, location=(0, 0, .2)); c = bpy.context.object; c.data.materials.append(orange); c.parent = h
m = c.modifiers.new('b', 'BEVEL'); m.width = .05; m.segments = 5; m.limit_method = 'ANGLE'
for p in c.data.polygons: p.use_smooth = True
camera((-1.0, -13.4, 1.8), (.35, 0, .12), 70, 6.3, 12.6)
lamp((-6, -7, 8), (0, 0, 0), 1.3, 1500, '#fff6ea')
lamp((7, -3, 3), (0, 0, 0), 3, 420, '#a8dcff', rim=True)
lamp((0, -9, -5), (0, 0, 0), 5, 160, '#e6f4ff')
layers(OUT, {'back': [w], 'mid': [mid], 'fore': [fore]}, only=ONLY, whole=WHOLE)
