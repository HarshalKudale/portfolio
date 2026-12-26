import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'head.py')).read())
# A letterbox whose front is the inbox. Post rains into the slot on top.
sky('#ffffff', .85)
w = wall('#ffc22b', 2.1)
box = empty((.3, 0, -.5), (-7, 0, -19))
shell = mat('#1d1a17', .34, 0, .5, .2); inner = mat('#050505', .8); rim = mat('#ff7a2f', .3, 0, .7, .1)
BW, BH, BD = 3.75, 2.42, 1.0
slab(BW, BH, BD, .2, shell, .07, box, (0, 0, 0))
panel(BW - .22, BH - .22, .12, screen_mat(IN + 'postsink.png', 1.15), box, (0, -.006, 0), crop=(0, .015, 1, 1))
slab(2.0, .30, .05, .15, rim, .02, box, (0, .5 * BD, BH / 2 + .02), (-90, 0, 0))
slab(1.8, .16, .06, .08, inner, .005, box, (0, .5 * BD, BH / 2 + .028), (-90, 0, 0))
paper = [mat(c, .78, sheen=.2) for c in ('#fffaf0', '#ffe9cf', '#ffffff')]; lines = mat('#d9c7ae', .8); orange = mat('#ff6a2b', .35, 0, .5, .1); ink = mat('#2a241d', .7)
def envelope(at, rot, k=1, p=0, seal=True, parent=None, back=False):
    e = empty(at, rot, k); e.parent = parent
    slab(1.16, .78, .05, .035, paper[p], .014, e)
    if back:                                   # the side with the address
        for i, L in enumerate((.42, .34, .26)): slab(L, .028, .008, .012, ink, .002, e, (-.12 + (L - .42) / 2, -.008, .02 - i * .085))
        slab(.17, .2, .012, .02, orange, .003, e, (.43, -.012, .22))
    else:                                      # the side with the flap
        f = mesh('flap', [(-.56, -.004, .375), (.56, -.004, .375), (.06, -.05, -.045), (-.06, -.05, -.045), (-.56, .0, .375), (.56, .0, .375), (.06, -.03, -.06), (-.06, -.03, -.06)],
                 [(0, 3, 2, 1), (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5)], paper[p])
        f.parent = e; b = f.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 3
        if seal: cyl(.085, .03, orange, (0, -.062, .02), (90, 0, 0), e, .012, 48)
    return e
mid = empty(); fore = empty()
envelope((0, .5 * BD, BH / 2 + .16), (0, 7, 0), 1, 0, parent=box)
for a in [((-.55, .5, 1.95), (12, -24, 14), .95, 1, 0), ((.75, .35, 2.12), (-14, 28, -20), .9, 2, 1), ((1.9, .7, 1.5), (20, 52, 22), .85, 0, 0), ((2.85, .4, 2.05), (-22, -36, -28), .92, 1, 1), ((2.75, .9, .72), (8, 74, 20), .74, 2, 0)]:
    envelope(a[0], a[1], a[2], a[3], back=bool(a[4]), parent=mid)
for a in [((-1.95, -1.4, 1.42), (16, 30, 24), .95, 0, 1), ((2.5, -2.0, -.86), (-18, -34, -24), .92, 2, 0), ((-2.12, -1.9, -.98), (-10, 18, 28), .72, 1, 0)]:
    envelope(a[0], a[1], a[2], a[3], back=bool(a[4]), parent=fore)
camera((-1.0, -13.2, 3.2), (.18, 0, .3), 74, 5.6, 13.2)
lamp((-6, -7, 8), (0, 0, 0), 1.3, 1450, '#ffffff')
lamp((7, -3, 3), (.5, 0, 0), 3, 300, '#fff0b8', rim=True)
lamp((-3, -9, -4), (0, 0, 0), 5, 160, '#fff1d8')
layers(OUT, {'back': [w], 'mid': [box, mid], 'fore': [fore]}, only=ONLY, whole=WHOLE)
