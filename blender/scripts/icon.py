"""KakiLima's icon: the whole plan on one small tile. The shophouse and its five-foot way, a bus in its own lane, a wheelchair
user on a level sidewalk, a train behind, and clean power. "small" is a close-up of the first three, for browser tabs.
  python blender/scripts/icon.py <city|city-small|full|small|arch|face> <out.png> [size] [samples]      (needs bpy)
The house and the helpers come from the icon family in 7YMERA/halcyon, tools/blender/icons.py, so the owner's four sites match."""
import sys, os, math, random, bpy, bmesh, numpy as np
from mathutils import Vector, Matrix
which, out = sys.argv[1], os.path.abspath(sys.argv[2]); size = int(sys.argv[3]) if len(sys.argv) > 3 else 512; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 48
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def lin(h): h = h.lstrip('#'); return tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))) + (1,)
def mt(name, col, rough=.38, metal=0, coat=.35, emit=0, trans=0, attr=None, ior=1.45, sss=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; b = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); c = lin(col) if isinstance(col, str) else col
    b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12; b.inputs['IOR'].default_value = ior; b.inputs['Transmission Weight'].default_value = trans
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.2, .1, .06)
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    if attr: a = n.new('ShaderNodeVertexColor'); a.layer_name = attr; m.node_tree.links.new(a.outputs['Color'], b.inputs['Base Color'])
    return m
def add(o, m=None, smooth=True):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if smooth: o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    return o
def mesh(name, bm, m, smooth=True): me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return add(o, m, smooth)
def orb(c, r, m, s=(1, 1, 1), rot=None, seg=64):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r); bm.transform(Matrix.Translation(c) @ (rot or Matrix()) @ Matrix.Diagonal((*s, 1))); return mesh('orb', bm, m)
def block(x0, x1, y0, y1, z0, z1, m, bev=.03, seg=4):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bm.transform(Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1))); o = mesh('block', bm, m, False)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = min(bev, .49 * min(x1 - x0, y1 - y0, z1 - z0)); b.segments = seg; add(o)
    return o
def rod(a, b, r, m, r2=None, n=40):
    a, b = Vector(a), Vector(b); d = b - a; bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=d.length); bm.transform(Matrix.Translation((a + b) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()); o = mesh('rod', bm, m); e = o.modifiers.new('b', 'BEVEL'); e.width = min(.02, r * .3); e.segments = 3; e.limit_method = 'ANGLE'; return o
def plate(pts, depth, m, bev=.06, seg=6, y=0):  # an outline in x and z, given thickness
    bm = bmesh.new(); vs = [bm.verts.new((x, y - depth / 2, z)) for x, z in pts]; f = bm.faces.new(vs); g = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, verts=[v for v in g['geom'] if isinstance(v, bmesh.types.BMVert)], vec=(0, depth, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh('plate', bm, m)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'
    return o
def lamp(loc, look, e, col, sz): l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.color = lin(col)[:3]; l.size = sz; o = bpy.data.objects.new('l', l); o.location = loc; o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); return o
def cam(loc, look, lens): c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); o.location = loc; o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); sc.camera = o; return o
def world(col, k=1): w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = w.node_tree.nodes; bg = n.get('Background') or n.new('ShaderNodeBackground'); bg.inputs[0].default_value = lin(col); bg.inputs[1].default_value = k
def backdrop(c, look, dist, stops, wide=60):  # a wall behind everything, facing the camera, with an up and down gradient
    d = (Vector(look) - Vector(c.location)).normalized(); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=.5); o = mesh('wall', bm, None); q = d.to_track_quat('-Z', 'Y'); s = dist * 36 / c.data.lens; o.scale = (s, s, 1); o.rotation_euler = q.to_euler(); o.location = Vector(c.location) + d * dist
    m = bpy.data.materials.new('wall'); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); L = m.node_tree.links; t = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); e = n.new('ShaderNodeEmission'); u = n.new('ShaderNodeOutputMaterial'); L.new(t.outputs['Generated'], sp.inputs[0]); L.new(sp.outputs['Y'], r.inputs[0]); L.new(r.outputs[0], e.inputs[0]); L.new(e.outputs[0], u.inputs[0])
    r.color_ramp.interpolation = 'EASE'
    while len(r.color_ramp.elements) < len(stops): r.color_ramp.elements.new(.5)
    for el, (p, h) in zip(r.color_ramp.elements, stops): el.position = p; el.color = lin(h)
    o.data.materials.append(m); o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False; return o


def house(col='#19b3a3'):
    # a corner shophouse and the covered five-foot way the name comes from
    wall, trim, roof, dark, shut, tile, glow = mt('wall', col, .5), mt('trim', '#fff3dc', .5), mt('roof', '#ff6a3a', .45), mt('dark', '#0d3b3c', .6), mt('shut', '#ffb82e', .42), mt('tile', '#ffd9a0', .5), mt('glow', '#ffcf7a', emit=2.4)
    block(-1.7, 1.7, -.75, 1.6, -.15, 3.15, wall, .05)
    block(-1.69, 1.69, -1.95, -.5, 1.52, 3.14, wall, .05); block(-1.82, 1.82, -2.08, .2, 1.40, 1.62, trim, .05); block(-1.82, 1.82, -2.08, 1.7, 3.05, 3.25, trim, .05)
    for x in (-1.5, 0, 1.5): block(x - .2, x + .2, -1.95, -1.55, -.15, 1.45, trim, .05); block(x - .28, x + .28, -2.03, -1.47, -.15, .08, trim, .04); block(x - .28, x + .28, -2.03, -1.47, 1.2, 1.44, trim, .04)
    block(-1.5, -1.1, -1.95, -1.55, -.15, .02, trim, .03)
    for y in (1.35,): block(-1.72, -1.4, y - .2, y + .2, -.15, 1.45, trim, .05)
    for x in (-.75, .75):  # the shopfronts, lit from inside, under the arcade
        block(x - .56, x + .56, -.80, -.7, -.1, 1.2, glow, .03); block(x - .06, x + .06, -.84, -.7, -.1, 1.2, dark, .02); block(x - .6, x + .6, -.84, -.7, .72, .82, dark, .02)
        block(x - .48, x + .48, -2.02, -1.9, 1.86, 2.86, trim, .04)
        for s in (-1, 1): block(x + s * .22 - .19, x + s * .22 + .19, -2.09, -1.97, 1.95, 2.78, shut, .03); [block(x + s * .22 - .14, x + s * .22 + .14, -2.115, -2.05, 2.03 + i * .145, 2.09 + i * .145, mt('slat', '#e08a12', .5), .01, 2) for i in range(5)]
    for y in (-1.2, .3): block(-1.78, -1.66, y - .42, y + .42, 1.86, 2.86, trim, .04); block(-1.84, -1.72, y - .33, y + .33, 1.95, 2.78, shut, .03)
    # a pitched roof with fat clay ridges
    for s in (-1, 1):
        for i in range(11): x = -1.8 + i * .36; rod((x, -.19 + s * 2.05, 3.2), (x, -.19, 4.28), .19, roof, n=24)
    plate([(-1.9, 3.2), (1.9, 3.2), (1.9, 3.21), (-1.9, 3.21)], 4, roof, 0, y=-.19)
    bm = bmesh.new(); v = [bm.verts.new(q) for x in (-1.86, 1.86) for q in ((x, -2.15, 3.2), (x, 1.78, 3.2), (x, -.19, 4.25))]; bm.faces.new(v[:3]); bm.faces.new(v[3:]); mesh('gable', bm, wall, False); rod((-2.0, -.19, 4.33), (2.0, -.19, 4.33), .16, trim)
    return trim

def moved(build, m):
    """build something, then move and scale all of it together"""
    was = set(sc.objects); r = build()
    for o in set(sc.objects) - was: o.matrix_world = m @ o.matrix_basis
    return r

def wheel(c, r, t, m, n=48):  # a tyre standing up, seen from the front of the tile
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=t, major_segments=n, minor_segments=14, location=c, rotation=(math.pi / 2, 0, 0)); return add(bpy.context.object, m)

def rider():
    # facing the bus, about to get on
    dark, steel, shirt, skin, hair, leg = mt('tyre', '#16323a', .5), mt('steel', '#e9f1f4', .25), mt('shirt', '#ffb82e', .5), mt('skin', '#a9653b', .5), mt('hair', '#24140f', .6), mt('leg', '#1d55c4', .5)
    for y in (-.3, .3): wheel((.12, y, .42), .37, .065, dark); wheel((.12, y, .42), .27, .022, steel); rod((.12, y - .03, .42), (.12, y + .03, .42), .07, steel); rod((-.5, y * .8, .12), (-.5, y * .8 + .06, .12), .12, dark)
    red = mt('seat', '#ff3d2e', .35); block(-.34, .36, -.25, .25, .42, .54, red, .04); block(.3, .42, -.25, .25, .45, 1.08, red, .04)
    for y in (-.13, .13): rod((.12, y, .62), (-.4, y, .62), .115, leg); rod((-.4, y, .62), (-.5, y, .2), .095, leg); block(-.74, -.4, y - .09, y + .09, .08, .2, steel, .04)
    orb((.12, 0, .92), .27, shirt, (.82, .95, 1.3)); orb((.08, 0, 1.46), .235, skin); orb((.13, 0, 1.52), .245, hair, (.98, 1.02, .9))
    for y in (-.27, .27): rod((.08, y, 1.08), (-.22, y * 1.1, .76), .075, shirt); orb((-.24, y * 1.1, .74), .085, skin, seg=24)

def bus():
    # nose towards you
    white, blue, red, glass, amber, dark = mt('white', '#ffffff', .3, coat=.6), mt('busblue', '#0b4fc4', .35), mt('busred', '#ff3d2e', .35), mt('glass', '#0c2733', .08, coat=1), mt('amber', '#ffc02e', emit=1.6), mt('tyre2', '#16323a', .5)
    block(-.62, .62, 0, 3.3, .2, 1.9, white, .15, 6); block(-.635, .635, -.015, 3.315, .2, .62, blue, .12, 6); block(-.64, .64, -.02, 3.32, .62, .72, red, .03)
    block(-.5, .5, -.05, .2, .84, 1.5, glass, .07); block(-.42, .42, -.05, .2, 1.58, 1.78, dark, .03); block(-.36, .36, -.075, .1, 1.62, 1.74, amber, .02)
    for i in range(4): block(-.66, -.5, .32 + i * .73, .94 + i * .73, .95, 1.55, glass, .05)
    for x in (-.42, .42): orb((x, -.03, .42), .1, mt('lamp', '#fff3c4', emit=2.5), (1, .5, 1), seg=24)
    for y in (.65, 2.6): rod((-.66, y, .26), (-.4, y, .26), .26, dark); rod((-.68, y, .26), (-.6, y, .26), .13, white)
    block(-.4, .4, .6, 2.7, 1.88, 2.0, mt('ac', '#d9e6ea', .4), .05)

def icon(small):
    road, line, base2, green = mt('lane', '#1e6bf0', .45), mt('line', '#ffc02e', .45), mt('base2', '#e2553a', .5), mt('verge', '#2fbf5b', .55)
    y1 = 2.5 if small else 5.3; x1 = 2.75
    block(-3.3, x1, -2.75, y1, -.95, -.57, base2, .16); block(-3.3, x1, -2.75, y1, -.55, -.15, mt('walk', '#fff3dc', .5), .16)
    block(-3.18, -1.62, -2.76, y1 - .1, -.3, -.125, road, .05); block(-1.6, -1.42, -2.76, y1 - .1, -.3, -.115, line, .03)
    for y in (-2.55,): [block(-2.95 + i * .36, -2.75 + i * .36, y, y + .34, -.2, -.112, mt('paint', '#ffffff', .5), .01) for i in range(4)]
    trim = moved(house, Matrix.Translation((.85, .55, -.02)) @ Matrix.Scale(.84, 4))
    moved(bus, Matrix.Translation((-2.4, -1.95, -.13)) @ Matrix.Scale(1.06, 4)); moved(rider, Matrix.Translation((.55, -2.02, -.15)) @ Matrix.Scale(1.16 if small else 1.05, 4))
    rod((2.3, -1.5, -.2), (2.3, -1.5, .9), .1, mt('bark', '#7a4326', .7)); [orb(p, r, mt('leaf', h, .55), seg=40) for p, r, h in [((2.3, -1.5, 1.2), .52, '#2fbf5b'), ((2.48, -1.75, .95), .34, '#1fa54c'), ((2.15, -1.72, 1.5), .35, '#5bd873')]]
    if small:
        look = (-.35, -.35, 1.05); loc = (-9.1, -12.4, 8.4); lens = 72
    else:
        # the train, up on its own track, with its nose out past the bus
        conc = mt('conc', '#f1e6d0', .6); block(-3.25, x1, 2.35, 3.35, 1.72, 1.95, conc, .06); [block(x - .17, x + .17, 2.65, 3.05, -.2, 1.75, conc, .06) for x in (-2.8, -.6, 1.6)]
        w, g, r = mt('car', '#ffffff', .25, coat=.7), mt('win', '#0c2733', .08, coat=1), mt('band', '#ff3d2e', .35); block(-3.2, x1 - .1, 2.42, 3.28, 2.0, 3.0, w, .26, 8); block(-3.05, x1 - .12, 2.4, 3.3, 2.12, 2.27, r, .04); block(-3.24, -2.7, 2.54, 3.16, 2.45, 2.86, g, .12); [block(-2.5 + i * .62, -2.05 + i * .62, 2.395, 2.6, 2.45, 2.84, g, .05) for i in range(8)]
        # clean power: a cooling tower, waisted, and what comes out of it is water
        TX, TY = -1.35, 4.35; bm = bmesh.new(); S_, K = 72, 28; rings = []
        for i in range(K + 1): t = i / K; rr = .74 * math.sqrt(1 + ((t - .74) / .42) ** 2 * .62); rings.append([bm.verts.new((TX + math.cos(2 * math.pi * j / S_) * rr, TY + math.sin(2 * math.pi * j / S_) * rr, -.2 + t * 4.7)) for j in range(S_)])
        for i in range(K):
            for j in range(S_): bm.faces.new((rings[i][j], rings[i][(j + 1) % S_], rings[i + 1][(j + 1) % S_], rings[i + 1][j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); mesh('tower', bm, mt('tower', '#e6efe9', .6, coat=.1)); puff = mt('puff', '#ffffff', .9, coat=0); [orb(p, r, puff, seg=40) for p, r in [((TX - .1, TY, 4.62), .6), ((TX + .5, TY, 4.95), .56), ((TX + 1.12, TY, 5.12), .42), ((TX + 1.62, TY, 5.28), .26)]]
        # an atom on the side of it, so nobody takes it for a chimney
        d = Vector((-.6, -.8, 0)); gold = mt('gold', '#ffb400', .4, emit=.25); at = Vector((TX, TY, 3.62)) + d * .86; q = (d + Vector((0, 0, .12))).to_track_quat('Z', 'Y').to_matrix().to_4x4()
        for k in range(3):
            bpy.ops.mesh.primitive_torus_add(major_radius=.46, minor_radius=.042, major_segments=64, minor_segments=12); o = add(bpy.context.object, gold); o.matrix_world = Matrix.Translation(at) @ q @ Matrix.Rotation(math.radians(60 * k), 4, 'Z') @ Matrix.Diagonal((1, .38, 1, 1))
        orb(at, .11, gold, seg=24)
        look = (-.3, .9, 1.55); loc = (-9.6, -12.6, 10.2); lens = 61
    c = cam(loc, look, lens); backdrop(c, look, 40, [(0, '#0b4a5c'), (.45, '#1f8f98'), (1, '#8fe0cf')])
    lamp((-8, -9, 11), (0, 0, 1), 2350, '#ffe0b2', 4); lamp((8, 1, 8), (0, 0, 1.5), 1500, '#7fd8ff', 4); lamp((.85, -.5, .9), (.85, -.5, 0), 30, '#ffb45a', 1.4); world('#a9dcdc', .5)

def tower(TX, TY, k=1, face=(-.6, -.8, 0)):
    M = Matrix.Translation((TX, TY, 0)) @ Matrix.Scale(k, 4)
    def make():
        bm = bmesh.new(); S_, K = 72, 28; rings = []
        for i in range(K + 1): t = i / K; rr = .74 * math.sqrt(1 + ((t - .74) / .42) ** 2 * .62); rings.append([bm.verts.new((math.cos(2 * math.pi * j / S_) * rr, math.sin(2 * math.pi * j / S_) * rr, -.2 + t * 4.7)) for j in range(S_)])
        for i in range(K):
            for j in range(S_): bm.faces.new((rings[i][j], rings[i][(j + 1) % S_], rings[i + 1][(j + 1) % S_], rings[i + 1][j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); mesh('tower', bm, mt('tower', '#e6efe9', .6, coat=.1)); puff = mt('puff', '#ffffff', .9, coat=0)
        for p, r_ in [((-.1, 0, 4.62), .6), ((.5, 0, 4.95), .56), ((1.12, 0, 5.12), .42)]: orb(p, r_, puff, seg=40)
        d = Vector(face); gold = mt('gold', '#ffb400', .4, emit=.25); at = Vector((0, 0, 3.62)) + d * .86; q = (d + Vector((0, 0, .12))).to_track_quat('Z', 'Y').to_matrix().to_4x4()
        for a in range(3):
            bpy.ops.mesh.primitive_torus_add(major_radius=.46, minor_radius=.05, major_segments=64, minor_segments=12); o = add(bpy.context.object, gold); o.matrix_world = Matrix.Translation(at) @ q @ Matrix.Rotation(math.radians(60 * a), 4, 'Z') @ Matrix.Diagonal((1, .38, 1, 1)); o.matrix_basis = o.matrix_world.copy()
        orb(at, .12, gold, seg=24)
    moved(make, M)

def train(x0, x1, y, z):  # along x, windows towards you
    conc = mt('conc', '#f1e6d0', .6); block(x0, x1, y, y + 1, z - .28, z - .05, conc, .06)
    w, g, r_ = mt('car', '#ffffff', .25, coat=.7), mt('win', '#0c2733', .08, coat=1), mt('band', '#ff3d2e', .35); block(x0, x1, y + .07, y + .93, z, z + 1, w, .2, 8); block(x0, x1, y + .05, y + .9, z + .12, z + .27, r_, .04)
    for i in range(int((x1 - x0) / .62)): block(x0 + .1 + i * .62, x0 + .55 + i * .62, y + .045, y + .3, z + .45, z + .84, g, .05)
    return conc

def tree(x, y, k=1):
    rod((x, y, -.2), (x, y, .9 * k), .1 * k, mt('bark', '#7a4326', .7)); [orb((x + a * k, y + b * k, c * k), r_ * k, mt('leaf', h, .55), seg=40) for a, b, c, r_, h in [(0, 0, 1.2, .52, '#2fbf5b'), (.18, -.25, .95, .34, '#1fa54c'), (-.15, -.22, 1.5, .35, '#5bd873')]]

def city(small=False):
    # looking down on a neighbourhood that runs off every edge
    walk, road, bike, line, white = mt('walk', '#f3dcb4', .6, coat=0), mt('lane', '#1e6bf0', .45), mt('bike', '#1fa877', .5), mt('line', '#ffc02e', .45), mt('paint', '#ffffff', .5)
    block(-14, 14, -14, 16, -.5, -.15, walk, 0); block(-3.35, -1.55, -14, 16, -.3, -.12, road, 0); block(-1.55, -1.4, -14, 16, -.3, -.1, line, .02); block(-4.6, -3.5, -14, 16, -.3, -.12, bike, 0); block(-3.5, -3.35, -14, 16, -.3, -.1, white, .02)
    for i in range(5): block(-3.25 + i * .34, -3.05 + i * .34, -3.6, -2.7, -.2, -.108, white, .01)
    for i, (x, y, c) in enumerate([(.75, .75, '#19b3a3'), (.75, 3.95, '#ff8f7a'), (4.2, .75, '#ffd166'), (4.2, 3.95, '#4aa8ff'), (4.2, -2.6, '#ff8f7a'), (-6.7, 1.2, '#ffd166'), (-6.7, 4.4, '#19b3a3'), (.75, 7.2, '#ffd166'), (-6.7, 7.6, '#ff8f7a')]): moved(lambda: house(c), Matrix.Translation((x, y, -.02)) @ Matrix.Scale(.84, 4))
    moved(bus, Matrix.Translation((-2.45, -2.3, -.13)) @ Matrix.Scale(1.2, 4)); moved(rider, Matrix.Translation((.3, -2.15, -.15)) @ Matrix.Scale(1.3, 4)); tree(2.2, -1.7, 1.1); tree(-.6, -4.4, 1.1); tree(-5.4, -.9, 1.2)
    c = cam((-9.6, -12.6, 13.0), (-.95, -.75, .95) if small else (-.95, -.35, .7), 122 if small else 80); lamp((-8, -9, 12), (0, 0, 0), 1900, '#ffe0b2', 4); lamp((8, 1, 9), (0, 0, 0), 1100, '#7fd8ff', 4); world('#a9dcdc', .55)

def arch():
    # standing in the five-foot way, looking out: the shophouse arch is the edge of the icon
    wall, trim = mt('wall', '#12a493', .5), mt('trim', '#fff3dc', .5)
    def ring(w, top, y, d, m, big):  # a slab with an arched hole
        n = 40; hole = [(w * math.cos(math.pi * i / n), top + w * .8 * math.sin(math.pi * i / n)) for i in range(n + 1)]; pts = [(big, -.6), (w, -.6)] + hole + [(-w, -.6), (-big, -.6), (-big, 7), (big, 7)]
        return plate(pts, d, m, .05, 4, y)
    ring(2.32, 2.62, -3.3, .5, wall, 5);
    n = 48; pts = [(2.32, -.6)] + [(2.32 * math.cos(math.pi * i / n), 2.62 + 2.32 * .8 * math.sin(math.pi * i / n)) for i in range(n + 1)] + [(-2.32, -.6)]
    cu = bpy.data.curves.new('rim', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .13; cu.bevel_resolution = 6; sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for q, (x, z) in zip(sp.points, pts): q.co = (x, -3.55, z, 1)
    sp.use_smooth = True; o = bpy.data.objects.new('rim', cu); cu.materials.append(trim); sc.collection.objects.link(o)
    tiles = [mt('t1', '#ff7a4d', .4), mt('t2', '#fff0d2', .4)]
    for i in range(-5, 6):
        for j in range(4): block(i * .8 - .4, i * .8 + .4, -3.9 + j * .8, -3.1 + j * .8, -.3, -.15, tiles[(i + j) % 2], .015, 2)
    block(-9, 9, -.7, -.55, -.3, -.1, mt('line', '#ffc02e', .45), .02); block(-9, 9, -.55, 2.4, -.4, -.14, mt('lane', '#1e6bf0', .45), 0); block(-14, 14, 2.4, 20, -.4, -.12, mt('grass', '#5bd873', .6), 0)
    moved(rider, Matrix.Translation((-.62, -1.75, -.15)) @ Matrix.Diagonal((-1.32, 1.32, 1.32, 1))); moved(bus, Matrix.Translation((2.75, .55, -.13)) @ Matrix.Rotation(math.radians(90), 4, 'Z') @ Matrix.Scale(1.3, 4) @ Matrix.Diagonal((1, 1.15, 1, 1)))
    c0 = train(-7, 7, 3.2, 3.15); [block(x - .2, x + .2, 3.4, 4, -.2, 2.95, c0, .05) for x in (-2.2, 2.2)]; tower(.75, 11, 1.62, (0, -1, 0)); tree(-2.1, 2.9, 1.5)
    for x, h in ((-3.6, '#ff8f7a'), (0, '#ffd166'), (3.6, '#ff8f7a')): moved(lambda: house(h), Matrix.Translation((x, 6.6, -.02)) @ Matrix.Scale(.98, 4))
    look = (0, 0, 2.0); c = cam((0, -13.5, 2.75), look, 71); backdrop(c, look, 40, [(0, '#8fe0cf'), (.5, '#a9ead9'), (1, '#28a3c9')])
    lamp((-6, -11, 9), (0, 0, 1.5), 1700, '#ffe6c4', 4); lamp((5, -1, 9), (0, 1, 1), 1200, '#fff0d8', 4); lamp((-5, 2, 8), (0, 7, 4), 900, '#ffe0b2', 4); world('#a9dcdc', .7)

def face():
    # the bus itself, close enough to touch, with the street behind it
    white, blue, red, glass, dark, amber = mt('white', '#ffffff', .3, coat=.6), mt('busblue', '#0b4fc4', .35), mt('busred', '#ff3d2e', .35), mt('glass', '#0f3542', .08, coat=1), mt('dark', '#0b1f29', .5), mt('amber', '#ffc02e', emit=1.4)
    block(-2, 2, 0, 6, -.3, 4, white, .5, 10); block(-2.03, 2.03, -.04, 6, -.3, .95, blue, .3, 8); block(-2.05, 2.05, -.06, 6, .95, 1.15, red, .06)
    block(-1.7, 1.7, -.08, .3, 1.35, 2.85, glass, .16, 6); block(-1.45, 1.45, -.08, .3, 3.05, 3.7, dark, .1)
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = 'KAKI LIMA'; cu.size = .5; cu.extrude = .01; cu.offset = .012; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; o = bpy.data.objects.new('txt', cu); o.location = (0, -.1, 3.375); o.rotation_euler = (math.pi / 2, 0, 0); cu.materials.append(amber); sc.collection.objects.link(o)
    lampm = mt('lamp', '#fff3c4', emit=2)
    for x in (-1.5, 1.5): orb((x, -.08, .45), .27, lampm, (1, .5, 1)); block(x * 1.5 - .16, x * 1.5 + .16, -.35, -.1, 1.9, 2.7, dark, .1); rod((x * 1.3, -.05, 2.75), (x * 1.5, -.22, 2.6), .05, dark)
    # who is on board: the driver on the right-hand side, and two passengers
    for x, z, k, sh, sk, ha in [(-1.0, 2.0, 1.15, '#ffffff', '#8d5230', '#1d55c4'), (.25, 1.95, .92, '#ff6a3a', '#c98a5b', '#24140f'), (1.08, 1.95, .92, '#ffb82e', '#6f3d22', '#12a493')]:
        orb((x, -.06, z - .52 * k), .4 * k, mt('sh', sh, .5), (1, .3, .75)); orb((x, -.1, z), .3 * k, mt('sk', sk, .5), (1, .35, 1)); orb((x, -.07, z + .1 * k), .315 * k, mt('ha', ha, .5), (1, .33, .85))
        orb((x, -.17, z - .03 * k), .25 * k, mt('sk', sk, .5), (1, .3, .9)); [orb((x + s * .09 * k, -.25, z + .01), .035 * k, mt('eye', '#1a0f0a', .3), (1, .5, 1.2), seg=16) for s in (-1, 1)]
    # the wheelchair sign, on every bus
    w = mt('sign', '#ffffff', .4); Y = -.1; bpy.ops.mesh.primitive_torus_add(major_radius=.27, minor_radius=.055, location=(-.04, Y, .3), rotation=(math.pi / 2, 0, 0)); add(bpy.context.object, w); orb((-.1, Y, .79), .1, w, (1, .5, 1), seg=24)
    for a, b in [((-.09, .66), (-.05, .36)), ((-.05, .36), (.24, .36)), ((.24, .36), (.36, .08)), ((-.08, .54), (.16, .54))]: rod((a[0], Y, a[1]), (b[0], Y, b[1]), .055, w); orb((b[0], Y, b[1]), .055, w, seg=16)
    moved(lambda: house('#ff8f7a'), Matrix.Translation((-3.9, 3.4, -.3)) @ Matrix.Scale(1.35, 4)); moved(lambda: house('#ffd166'), Matrix.Translation((4.2, 5, -.3)) @ Matrix.Scale(1.35, 4)); tree(2.95, .8, 1.7); block(-14, 14, -8, 14, -.6, -.3, mt('lane', '#1e6bf0', .45), 0)
    c0 = train(-9, 9, 9, 4.75); tower(.75, 13, 1.95, (0, -1, 0))
    look = (.1, 0, 2.4); c = cam((-2.6, -13.5, 3.1), look, 80); backdrop(c, look, 40, [(0, '#8fe0cf'), (.5, '#8fe0cf'), (1, '#1f8f98')])
    lamp((-7, -10, 9), (0, 0, 1.5), 2300, '#ffe6c4', 4); lamp((7, -1, 10), (0, 3, 2), 1800, '#9fe0ff', 4); world('#a9dcdc', .6)

{'full': lambda: icon(False), 'small': lambda: icon(True), 'city': city, 'city-small': lambda: city(True), 'arch': arch, 'face': face}[which]()
sc.render.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6; sc.render.threads_mode = 'FIXED'; sc.render.threads = max(1, (os.cpu_count() or 2) // 2); sc.render.resolution_x = sc.render.resolution_y = size; sc.render.resolution_percentage = 100; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = out; bpy.ops.render.render(write_still=True)
