"""Izris ovojnice za uvod.
blender -b -t 3 --factory-startup --python-exit-code 1 -P scripts/ovojnica.py -- <izhod.png> <velikost> <vzorci> [uvod|miza|ovojnica]
uvod: celoten prizor; miza: prazna podlaga; ovojnica: sama ovojnica na prosojnem ozadju (razmerje 2 : 1).
Enota je 1 dm, kamera gleda navpično: besedilo na ovojnico zato položi že CSS z enako rotacijo."""
import bpy, sys, math
from mathutils import noise, Vector

out, size, samples, mode = (sys.argv[sys.argv.index('--') + 1:] + ['uvod'])[:4]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def material(name, color, rough, bump=0.0, scale=60, coat=0.0, metal=0.0, mottling=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    coord = n.new('ShaderNodeTexCoord')
    if bump:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 9
        p = n.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = 0.004
        l.new(coord.outputs['Object'], t.inputs['Vector']); l.new(t.outputs['Fac'], p.inputs['Height']); l.new(p.outputs['Normal'], b.inputs['Normal'])
    if mottling:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 2.2; t.inputs['Detail'].default_value = 8
        r = n.new('ShaderNodeValToRGB')
        r.color_ramp.elements[0].position = 0.3; r.color_ramp.elements[1].position = 0.7
        r.color_ramp.elements[0].color = (*[c * (1 - mottling) for c in color], 1); r.color_ramp.elements[1].color = (*color, 1)
        l.new(coord.outputs['Object'], t.inputs['Vector']); l.new(t.outputs['Fac'], r.inputs['Fac']); l.new(r.outputs['Color'], b.inputs['Base Color'])
    return m

def surface(name, nx, ny, point, floor, mat):
    """Mreža z zavihanim robom do tal, da ima papir debelino."""
    verts = [point(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]
    faces = [(a, a + 1, a + nx + 2, a + nx + 1) for j in range(ny) for i in range(nx) for a in [j * (nx + 1) + i]]
    ring = [i for i in range(nx + 1)] + [j * (nx + 1) + nx for j in range(1, ny + 1)] + [ny * (nx + 1) + i for i in range(nx - 1, -1, -1)] + [j * (nx + 1) for j in range(ny - 1, 0, -1)]
    base = len(verts)
    verts += [(verts[r][0], verts[r][1], floor(verts[r][0], verts[r][1])) for r in ring]
    k = len(ring)
    faces += [(ring[i], base + i, base + (i + 1) % k, ring[(i + 1) % k]) for i in range(k)]
    mesh = bpy.data.meshes.new(name); mesh.from_pydata(verts, [], faces); mesh.update()
    for p in mesh.polygons[:nx * ny]: p.use_smooth = True
    o = bpy.data.objects.new(name, mesh); o.data.materials.append(mat); scene.collection.objects.link(o)
    return o

def envelope(name, mat, loc, rot, seed, w=2.2, h=1.1, thick=0.03, flap=False):
    def z(x, y):
        edge = min(w / 2 - abs(x), h / 2 - abs(y))
        rise = 1 - math.exp(-max(edge, 0) / 0.09)
        wave = noise.noise(Vector((x * 1.1 + seed, y * 1.5, seed))) * 0.014
        return 0.006 + (thick + wave) * rise
    parts = [surface(name, 140, 80, lambda u, v: ((u - .5) * w, (v - .5) * h, z((u - .5) * w, (v - .5) * h)), lambda x, y: 0, mat)]
    if flap:
        def p(u, v):
            t = 1 - v                                    # 0 pregib, 1 konica
            half = (w / 2) * (1 - t ** 1.15 * 0.93)
            x, y = (u - .5) * 2 * half, h / 2 - 0.004 - t * h * 0.56
            y += 0.05 * t * (abs(u - .5) * 2) ** 3
            return (x, y, z(x, y) + 0.007 + 0.01 * t)
        parts.append(surface(name + '-zavihek', 100, 50, p, z, mat))
    for o in parts:
        o.location = loc; o.rotation_euler = (0, 0, math.radians(rot))

white = material('papir', (0.90, 0.89, 0.865), 0.88, bump=0.22, scale=95)
cool = material('papir-siv', (0.70, 0.71, 0.71), 0.9, bump=0.25, scale=80)
navy = material('papir-moder', (0.012, 0.024, 0.075), 0.8, bump=0.3, scale=90)
desk = material('miza', (0.50, 0.52, 0.54), 0.62, bump=0.12, scale=26, mottling=0.07)
lacquer = material('lak', (0.006, 0.008, 0.014), 0.22, coat=1.0)
steel = material('jeklo', (0.72, 0.72, 0.73), 0.2, metal=1.0)

if mode != 'ovojnica':
    bpy.ops.mesh.primitive_plane_add(size=14); bpy.context.object.data.materials.append(desk)
if mode == 'ovojnica':
    envelope('glavna', white, (0, 0, 0), 0, 5.7, thick=0.034)
if mode == 'uvod':
    envelope('modra', navy, (-0.34, 0.40, 0.000), 17, 3.1)
    envelope('siva', cool, (0.30, 0.34, 0.040), -13, 8.4, flap=True)
    envelope('glavna', white, (0.0, -0.10, 0.098), 5, 5.7, thick=0.034)

def lathe(name, rings, mat, n=72):
    verts = [(x, r * math.cos(a), r * math.sin(a)) for x, r in rings for a in [2 * math.pi * k / n for k in range(n)]]
    faces = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(rings) - 1) for k in range(n)]
    mesh = bpy.data.meshes.new(name); mesh.from_pydata(verts, [], faces)
    for p in mesh.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, mesh); mesh.materials.append(mat); scene.collection.objects.link(o)
    return o
pen = [
    lathe('konica', [(0, .004), (.02, .008), (.03, .014), (.16, .034), (.17, .036)], steel),
    lathe('telo', [(.17, .038), (.30, .046), (.70, .049), (.80, .049)], lacquer),
    lathe('obroc', [(.80, .049), (.801, .053), (.835, .053), (.836, .049)], steel),
    lathe('zgornji', [(.836, .050), (1.10, .049), (1.36, .043), (1.38, .038)], lacquer),
    lathe('gumb', [(1.38, .024), (1.46, .024), (1.475, .018), (1.476, .001)], steel),
]
bpy.ops.mesh.primitive_cube_add(size=1); clip = bpy.context.object
clip.scale = (.46, .026, .008); clip.location = (1.12, 0.0, .062); clip.data.materials.append(steel)
bev = clip.modifiers.new('rob', 'BEVEL'); bev.width = .003; bev.segments = 3
pen.append(clip)
holder = bpy.data.objects.new('pisalo', None); scene.collection.objects.link(holder)
for o in pen: o.parent = holder
if mode != 'uvod':
    for o in pen: o.hide_render = True
holder.location = (0.22, -1.10, 0.053); holder.rotation_euler = (math.radians(-25), 0, math.radians(14))

# Dopoldansko sonce skozi okno: prečke so zunaj kadra in kameri nevidne.
sun = bpy.data.lights.new('sonce', 'SUN'); sun.energy = 5.0; sun.angle = math.radians(1.5); sun.color = (1.0, 0.94, 0.86)
so = bpy.data.objects.new('sonce', sun); scene.collection.objects.link(so)
direction = Vector((0.62, -0.50, -0.60)); so.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
def bar(x, y, w, h):
    bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object
    o.scale = (w, h, 1)
    lift = 4.0; o.location = Vector((x, y, 0)) - direction * (lift / 0.60)
    o.rotation_euler = (0, 0, math.radians(24)); o.visible_camera = False; o.visible_diffuse = False; o.visible_glossy = False
if mode == 'uvod':
    bar(-1.62, 0.9, 0.95, 9)
    bar(0.78, 0.0, 0.17, 9)
    bar(3.05, -1.0, 1.7, 9)

world = bpy.data.worlds.new('nebo'); scene.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.80, 0.88, 1.0, 1); bg.inputs[1].default_value = 0.62

cam = bpy.data.cameras.new('kamera'); cam.type = 'ORTHO'; cam.ortho_scale = 3.0
co = bpy.data.objects.new('kamera', cam); co.location = (0, 0, 9); scene.collection.objects.link(co); scene.camera = co

r = scene.render; r.engine = 'CYCLES'; r.resolution_x = r.resolution_y = int(size); r.filepath = out
if mode != 'uvod': r.resolution_y = r.resolution_x // 2 if mode == 'ovojnica' else r.resolution_x * 3 // 4
if mode == 'ovojnica': cam.ortho_scale = 2.3; r.film_transparent = True
scene.cycles.samples = int(samples); scene.cycles.use_denoising = True; scene.cycles.max_bounces = 5
scene.view_settings.view_transform = 'AgX'; scene.view_settings.look = 'AgX - Medium High Contrast'; scene.view_settings.exposure = 0.42
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'METAL'; prefs.get_devices()
for d in prefs.devices: d.use = d.type == 'METAL'
scene.cycles.device = 'GPU'
bpy.ops.render.render(write_still=True)
