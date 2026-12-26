import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'head.py')).read())
# NerveDeck's icon as a real thing: a knob, five round-the-dial keys and three below. Beside it, the phone as a deck.
sky('#ffd6d6', .32)
w = wall('#b61d36', 1.9)
deck = empty((-.35, 0, .3), (-24, 0, 17))
shell = mat('#23262e', .38, 0, .5, .18); well = mat('#0d0f14', .6); key = mat('#3a404b', .34, 0, .6, .12); lit = mat('#35d6e0', .25, 0, .8, .06, emit=1.5); steel = mat('#eef0f3', .2, 1); mark = mat('#1a1d24', .5)
def decal(name, k=1.0):
    m = bpy.data.materials.new('decal'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear()
    o = N.new('ShaderNodeOutputMaterial'); mx = N.new('ShaderNodeMixShader'); a = N.new('ShaderNodeBsdfTransparent'); e = N.new('ShaderNodeEmission'); i = N.new('ShaderNodeTexImage')
    i.image = bpy.data.images.load(IN + f'i-{name}.png'); e.inputs[1].default_value = k
    t.links.new(i.outputs['Alpha'], mx.inputs[0]); t.links.new(a.outputs[0], mx.inputs[1]); t.links.new(e.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs[0]); return m
slab(3.5, 3.5, .62, .82, shell, .12, deck)
slab(3.16, 3.16, .06, .68, well, .02, deck, (0, -.012, 0))
def wedge(a0, a1, r0, r1, m, lift, name, k=1.0):
    n = 28; r = .07; pts = []
    def arc(rr, s, e, inset): return [(rr * math.cos(t), rr * math.sin(t)) for t in np.linspace(math.radians(s) + inset / rr, math.radians(e) - inset / rr, n)]
    pts = arc(r1, a0, a1, .05) + arc(r0, a0, a1, .05)[::-1]
    c = bpy.data.curves.new('wedge', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = .12; c.bevel_depth = r; c.bevel_resolution = 6; c.offset = -r
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, (x, y) in zip(s.points, pts): p.co = (x, y, 0, 1)
    s.use_cyclic_u = True; o = link(bpy.data.objects.new('wedge', c)); c.materials.append(m); o.parent = deck; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -lift, .18)
    t = math.radians((a0 + a1) / 2); q = (r0 + r1) / 2; panel(.32, .32, .01, decal(name, k), deck, (q * math.cos(t), -lift - .195, .18 + q * math.sin(t)))
for i, (nm) in enumerate(['headphones', 'skip-forward', 'volume-2', 'mic', 'monitor']):
    a = -18 + i * 43.2; on = i == 1
    wedge(a + 2, a + 41.2, .78, 1.42, lit if on else key, .1 if not on else .04, nm, 1.0 if not on else 1.6)
cyl(.66, .1, well, (0, -.06, .18), (90, 0, 0), deck, .02); cyl(.56, .5, steel, (0, -.3, .18), (90, 0, 0), deck, .07); cyl(.47, .02, mat('#f7f8fa', .28, .9), (0, -.56, .18), (90, 0, 0), deck, .006)
slab(.075, .3, .02, .035, mark, .006, deck, (.17, -.585, .35), (0, 45, 0))
for i, nm in enumerate(('skip-back', 'play', 'scissors')):
    x = (i - 1) * .84; slab(.72, .5, .26, .14, key, .06, deck, (x, -.22, -1.13)); panel(.25, .25, .01, decal(nm), deck, (x, -.232, -1.13))
ph = empty((1.42, -1.9, -1.0), (-16, 0, -13)); ph.parent = None
inn = empty((0, 0, 0), (0, 90, 0), 1.45); inn.parent = ph
device('android-round', '#2a2d33', .8, inn, [])
panel(1.496 * 1.45, .688 * 1.45, .08 * 1.45, screen_mat(IN + 'deck-phone.jpg', 1.15), ph, (0, -.006, 0))
camera((.9, -13.5, 2.6), (.02, 0, .02), 80, 6.3, 13)
lamp((-6, -7, 7.5), (0, 0, 0), 1.3, 1500, '#fff6f0')
lamp((7, -3, 4), (0, 0, 0), 2.6, 520, '#ff9fb0', rim=True)
lamp((0, -10, -4), (0, 0, 0), 5, 150, '#ffe3e3')
layers(OUT, {'back': [w], 'mid': [deck], 'fore': [ph]}, only=ONLY, whole=WHOLE, side='left')
