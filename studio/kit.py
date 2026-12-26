"""Shared pieces for the project scenes: light, wall, materials, devices, and rendering in depth layers."""
import math, os, sys
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector, Quaternion

# Storelit's device models: the folder packages/render/models/ of github.com/storelit/storelit
MODELS = os.path.join(os.environ.get('STORELIT_MODELS', ''), '')

def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]

def start(w=2000, h=1600, samples=256, view='Khronos PBR Neutral'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    p = bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type = 'OPTIX'
    p.get_devices()
    for d in p.devices: d.use = d.type == 'OPTIX'
    c = s.cycles
    c.device = 'GPU'; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .01
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    try: c.denoising_use_gpu = True
    except Exception: pass
    c.max_bounces = 10; c.sample_clamp_indirect = 8
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.film_transparent = True
    s.view_settings.view_transform = view
    s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'
    s.render.image_settings.color_depth = '16'
    s.render.use_persistent_data = True
    wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True
    wd.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    wd.node_tree.nodes['Background'].inputs[1].default_value = .25
    return s

def sky(hexc, k):
    n = bpy.context.scene.world.node_tree.nodes['Background'].inputs
    n[0].default_value = (*lin(hexc), 1); n[1].default_value = k

def mat(hexc, rough=.5, metal=0, coat=0, coat_rough=.05, emit=0, trans=0, ior=1.45, sss=0, sss_r=(1, .3, .3), sheen=0, name='m', sscale=.1, spec=.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF'].inputs
    b['Base Color'].default_value = (*lin(hexc), 1)
    b['Roughness'].default_value = rough; b['Metallic'].default_value = metal
    b['Coat Weight'].default_value = coat; b['Coat Roughness'].default_value = coat_rough
    b['Transmission Weight'].default_value = trans; b['IOR'].default_value = ior
    b['Subsurface Weight'].default_value = sss; b['Subsurface Radius'].default_value = sss_r; b['Subsurface Scale'].default_value = sscale
    b['Sheen Weight'].default_value = sheen; b['Specular IOR Level'].default_value = spec
    if emit:
        b['Emission Color'].default_value = (*lin(hexc), 1); b['Emission Strength'].default_value = emit
    return m

def grain(m, scale=60, strength=.08, detail=4, dist=.02):
    """A fine unevenness, so that large surfaces read as plaster and not as plain colour."""
    t = m.node_tree; n = t.nodes.new('ShaderNodeTexNoise'); b = t.nodes.new('ShaderNodeBump'); c = t.nodes.new('ShaderNodeTexCoord')
    n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail
    b.inputs['Strength'].default_value = strength; b.inputs['Distance'].default_value = dist
    t.links.new(c.outputs['Object'], n.inputs['Vector']); t.links.new(n.outputs['Fac'], b.inputs['Height'])
    t.links.new(b.outputs['Normal'], t.nodes['Principled BSDF'].inputs['Normal'])
    return m

def screen_mat(path, k=1.0, gloss=.06):
    m = bpy.data.materials.new('screen'); m.use_nodes = True
    t = m.node_tree; b = t.nodes['Principled BSDF']
    i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(path); i.interpolation = 'Cubic'; i.extension = 'EXTEND'
    b.inputs['Base Color'].default_value = (.004, .004, .005, 1); b.inputs['Roughness'].default_value = gloss
    b.inputs['Specular IOR Level'].default_value = .35
    t.links.new(i.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = k
    return m

def pic_mat(path, rough=.35, coat=.4):
    m = bpy.data.materials.new('pic'); m.use_nodes = True
    t = m.node_tree; b = t.nodes['Principled BSDF']
    i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(path); i.interpolation = 'Cubic'; i.extension = 'EXTEND'
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat
    t.links.new(i.outputs['Color'], b.inputs['Base Color'])
    return m

def link(o): bpy.context.scene.collection.objects.link(o); return o

def empty(at=(0, 0, 0), rot=(0, 0, 0), scale=1):
    o = link(bpy.data.objects.new('e', None)); o.location = at; o.rotation_euler = [math.radians(a) for a in rot]; o.scale = (scale,) * 3
    return o

def mesh(name, verts, faces, m=None, smooth=False):
    d = bpy.data.meshes.new(name); d.from_pydata(verts, [], faces); d.update()
    if smooth: d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
    o = link(bpy.data.objects.new(name, d))
    if m: d.materials.append(m)
    return o

def rrect(w, h, r, n=12):
    r = min(r, w / 2, h / 2); out = []
    for cx, cy, a in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for k in range(n + 1):
            t = math.radians(a + 90 * k / n); out.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return out

def slab(w, h, d, r, m, bevel=.02, parent=None, at=(0, 0, 0), rot=(0, 0, 0)):
    """A solid with a rounded outline, facing the camera (-y). Its front is at y = 0 of its own place."""
    pts = rrect(w, h, r)
    c = bpy.data.curves.new('slab', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'
    c.extrude = d / 2 - bevel; c.bevel_depth = bevel; c.bevel_resolution = 5; c.offset = -bevel
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, (x, y) in zip(s.points, pts): p.co = (x, y, 0, 1)
    s.use_cyclic_u = True
    o = link(bpy.data.objects.new('slab', c)); c.materials.append(m)
    o.matrix_world = Matrix.Identity(4)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target='MESH'); o = bpy.context.view_layer.objects.active
    o.data.transform(Matrix.Translation((0, d / 2, 0)) @ Matrix.Rotation(math.pi / 2, 4, 'X'))
    for p in o.data.polygons: p.use_smooth = True
    try: bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
    except Exception: pass
    o.location = at; o.rotation_euler = [math.radians(a) for a in rot]
    if parent: o.parent = parent
    return o

def panel(w, h, r, m, parent=None, at=(0, 0, 0), rot=(0, 0, 0), crop=(0, 0, 1, 1)):
    """A flat picture with round corners, facing -y. `crop` is the part of the picture: left, bottom, right, top."""
    pts = rrect(w, h, r, 16)
    d = bpy.data.meshes.new('panel'); d.from_pydata([(x, 0, y) for x, y in pts], [], [list(range(len(pts)))[::1]]); d.update()
    uv = d.uv_layers.new(name='uv')
    for l in d.loops:
        x, y = pts[l.vertex_index]
        uv.data[l.index].uv = (crop[0] + (x / w + .5) * (crop[2] - crop[0]), crop[1] + (y / h + .5) * (crop[3] - crop[1]))
    d.materials.append(m)
    o = link(bpy.data.objects.new('panel', d)); o.location = at; o.rotation_euler = [math.radians(a) for a in rot]
    if parent: o.parent = parent
    return o

def tube(points, radius, m, parent=None, res=24, taper=None, cyclic=False, kind='BEZIER'):
    c = bpy.data.curves.new('tube', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = radius; c.bevel_resolution = 10; c.resolution_u = res; c.use_fill_caps = True
    if kind == 'BEZIER':
        s = c.splines.new('BEZIER'); s.bezier_points.add(len(points) - 1)
        for p, co in zip(s.bezier_points, points): p.co = co; p.handle_left_type = p.handle_right_type = 'AUTO'
    else:
        s = c.splines.new('NURBS'); s.points.add(len(points) - 1)
        for p, co in zip(s.points, points): p.co = (*co, 1)
        s.order_u = 4; s.use_endpoint_u = True
    s.use_cyclic_u = cyclic
    o = link(bpy.data.objects.new('tube', c)); c.materials.append(m)
    if parent: o.parent = parent
    return o

def ball(r, m, at=(0, 0, 0), parent=None, scale=(1, 1, 1), seg=64):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg // 2, location=at)
    o = bpy.context.object; o.scale = scale; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o

def cyl(r, d, m, at=(0, 0, 0), rot=(0, 0, 0), parent=None, bevel=.02, seg=128):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, vertices=seg, location=at)
    o = bpy.context.object; o.rotation_euler = [math.radians(a) for a in rot]; o.data.materials.append(m)
    b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 5; b.limit_method = 'ANGLE'
    for p in o.data.polygons: p.use_smooth = True
    bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
    if parent: o.parent = parent
    return o

def text(s, size, m, parent=None, at=(0, 0, 0), rot=(90, 0, 0), font=None, deep=.004, align='CENTER'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = deep; c.align_x = align; c.align_y = 'CENTER'
    if font: c.font = bpy.data.fonts.load(font, check_existing=True)
    o = link(bpy.data.objects.new('t', c)); c.materials.append(m); o.location = at; o.rotation_euler = [math.radians(a) for a in rot]
    if parent: o.parent = parent
    return o

def device(name, tone, metal, parent, screens=(), open_=None, keys='#0e0f11', back='#202226'):
    """One of Storelit's devices, in units of 10 cm, its glass at y = 0 facing the camera."""
    looks = {
        'body': mat(tone, .42, metal), 'deep': mat(back, .5, metal), 'back': mat(tone, .5, .15, .2, .4), 'seam': mat(back, .5, .2),
        'ring': mat(tone, .25, .9), 'lens': mat('#07080c', .05, 0, 1), 'coat': mat('#26265a', .12, .6), 'iris': mat('#15161b', .45, .3),
        'flash': mat('#b9b6ae', .35), 'lamp': mat('#e8c37a', .5), 'dark': mat('#0a0a0c', .6), 'chrome': mat('#c2c5ca', .2, 1),
        'front': mat('#050506', .08, 0, .6), 'key': mat(keys, .5), 'print': mat('#d9dadc', .5), 'well': mat('#0b0b0c', .5, .1)}
    if not os.path.exists(MODELS + name + '.glb'): sys.exit(f'No {name}.glb: set STORELIT_MODELS to the models folder of Storelit')
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=MODELS + name + '.glb')
    new = [o for o in bpy.data.objects if o not in before]
    e = empty(scale=.01); e.parent = parent
    out = []
    for o in new:
        o.data.materials.clear(); o.data.materials.append(looks[o.name.split('.')[0]])
        if o.parent is None or o.parent not in new: o.parent = e
        out.append(o)
    for (path, w, h, r, at, k, crop) in screens:
        out.append(panel(w, h, r, screen_mat(path, k), parent=e, at=(at[0], -.35, at[1]), crop=crop))
    return out

def lamp(at, to, size, power, hexc='#ffffff', size_y=None, spread=180, rim=False):
    d = bpy.data.lights.new('l', 'AREA'); d.energy = power; d.color = lin(hexc); d.size = size; d.spread = math.radians(spread)
    if size_y: d.shape = 'RECTANGLE'; d.size_y = size_y
    o = link(bpy.data.objects.new('l', d)); o.location = at
    o.rotation_euler = (Vector(to) - Vector(at)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
    if rim: o['rim'] = 1
    return o

def sun(direction, power, hexc='#ffffff', soft=4):
    d = bpy.data.lights.new('s', 'SUN'); d.energy = power; d.color = lin(hexc); d.angle = math.radians(soft)
    o = link(bpy.data.objects.new('s', d)); o.rotation_euler = Vector(direction).to_track_quat('-Z', 'Y').to_euler()
    return o

def camera(at, to, lens=70, f=None, focus=None, shift=(0, 0)):
    d = bpy.data.cameras.new('c'); d.lens = lens; d.shift_x, d.shift_y = shift; d.clip_end = 5000
    o = link(bpy.data.objects.new('c', d)); o.location = at
    o.rotation_euler = (Vector(to) - Vector(at)).to_track_quat('-Z', 'Y').to_euler()
    if f: d.dof.use_dof = True; d.dof.aperture_fstop = f; d.dof.focus_distance = focus or (Vector(to) - Vector(at)).length
    bpy.context.scene.camera = o
    return o

def wall(hexc, y=2.5, rough=.9, bump=True):
    m = mat(hexc, rough, spec=.2)
    if bump: grain(m, 1.6, .25, 3, .05)
    o = mesh('wall', [(-60, y, -60), (60, y, -60), (60, y, 60), (-60, y, 60)], [(0, 1, 2, 3)], m)
    return o

def tree(o):
    out = [o]
    for c in o.children: out += tree(c)
    return out

def layers(out, groups, only=None, whole=False, wide=(2.0, 2.0), side='right'):
    """Draws each group on its own. The others keep their light and shadows, but the camera does not see them.
    The wall ("back") is drawn `wide` times as large, so that it fills a whole chapter. It reaches 5% past the side of the
    screen that the scene stands at, and all the rest lies towards the words."""
    s = bpy.context.scene; r = s.render; cam = s.camera.data
    seen = {k: [x for o in v for x in tree(o)] for k, v in groups.items()}
    every = [o for o in s.objects if o.type in ('MESH', 'CURVE', 'FONT', 'SURFACE')]
    # Side lamps light the things and leave the wall alone, which is where the words are.
    things = bpy.data.collections.new('things')
    for o in every:
        if not o.name.startswith('wall'): things.objects.link(o)
    for o in s.objects:
        if o.get('rim'): o.light_linking.receiver_collection = things
    size, sensor = (r.resolution_x, r.resolution_y), cam.sensor_width
    for k, objs in ({'whole': every} if whole else seen).items():
        if only and k not in only: continue
        keep = set(objs)
        for o in every: o.visible_camera = o in keep
        big = k in ('back', 'whole')
        cam.sensor_fit = 'HORIZONTAL'
        cam.sensor_width = sensor * wide[0] if big else sensor
        cam.shift_x = (-1 if side == 'right' else 1) * (wide[0] / 2 - .55) / wide[0] if big and wide[0] > 1 else 0
        r.resolution_x, r.resolution_y = (size[0], round(size[1] * wide[1] / wide[0])) if big else size
        r.filepath = f'{out}-{k}.png'
        bpy.ops.render.render(write_still=True)
        print('>> drew', r.filepath, flush=True)
    r.resolution_x, r.resolution_y = size; cam.sensor_width = sensor; cam.shift_x = 0
