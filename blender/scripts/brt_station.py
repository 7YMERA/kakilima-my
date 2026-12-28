"""A BRT stop in the middle of the Federal Highway, with three ways to reach it. An imagined design, in metres.
x runs along the road (KL is +x), z runs across it (+z is the front), y is up. Traffic keeps left, so buses to KL use z < 0.
Each group below becomes one mesh (plus NAME_glass), so src/brt/station.js can show and hide them.
python brt_station.py OUT.glb [OUT.blend]"""
import bpy, bmesh, math, sys
from mathutils import Vector

ROAD, LANE, PAVE, GRASS, WHITE, PATH, BLUE, GREEN, YEL, INK, RED, STEEL, SOIL, SOIL2, WALL, WOOD, TILE = '#39414a', '#1d58b5', '#b8b3a6', '#7fa35c', '#f4f5f5', '#eadfc8', '#0b55c4', '#11875f', '#f5b518', '#1b2127', '#d92332', '#8b98a3', '#7a6248', '#5f4c38', '#e6e2d8', '#b07a4a', '#d8d3c6'
GLASS, GLASSROAD = 'glass', 'glassroad'
bpy.ops.wm.read_factory_settings(use_empty=True)
groups = {}
def lin(h):
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return (*[f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)], 1)
def put(g, bm, c):
    name = g + ('_glass' if c in (GLASS, GLASSROAD) else ''); col = lin('#9fd0ea' if c == GLASS else '#6f8596' if c == GLASSROAD else c)
    d = groups.setdefault(name, ([], [], [])); n = len(d[0]); bm.verts.index_update()
    d[0].extend((v.co.x, -v.co.z, v.co.y) for v in bm.verts)
    for f in bm.faces: d[1].append([n + v.index for v in f.verts]); d[2].append(col)
    bm.free()
def solid(g, pts, faces, c, bevel=0):
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in pts]
    for f in faces: bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2 if bevel > .05 else 1, affect='EDGES', profile=.5)
    put(g, bm, c)
CUBE = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
def box(g, x0, x1, y0, y1, z0, z1, c, bevel=0):
    solid(g, [(x, y, z) for y in (y0, y1) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], CUBE, c, bevel)
def at(g, x, y, z, w, h, d, c, bevel=0): box(g, x - w / 2, x + w / 2, y, y + h, z - d / 2, z + d / 2, c, bevel)
def slope(g, xa, ya, xb, yb, z0, z1, t, c):
    """a slab from (xa, ya) to (xb, yb), t thick"""
    solid(g, [(x, y + o, z) for o in (-t, 0) for x, y, z in ((xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1))], CUBE, c)
def cyl(g, x, y, z, r, h, c, n=14, axis='y'):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=h)
    for v in bm.verts:
        a, b, k = v.co; v.co = (x + a, y + h / 2 + k, z + b) if axis == 'y' else (x + k, y + a, z + b) if axis == 'x' else (x + a, y + b, z + k)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); put(g, bm, c)
def text(g, s, x, y, z, size, c, face='front'):
    """face: front (+z), back (-z), west (-x), east (+x) or up"""
    cu = bpy.data.curves.new(s, 'FONT'); cu.body = s; cu.size = size; cu.align_x = cu.align_y = 'CENTER'; cu.resolution_u = 2; o = bpy.data.objects.new(s, cu); me = o.to_mesh(); bm = bmesh.new(); bm.from_mesh(me)
    for v in bm.verts:
        a, b = v.co.x, v.co.y; v.co = {'front': (x + a, y + b, z), 'back': (x - a, y + b, z), 'west': (x, y + b, z + a), 'east': (x, y + b, z - a), 'up': (x + a, y, z - b)}[face]
    want = Vector({'front': (0, 0, 1), 'back': (0, 0, -1), 'west': (-1, 0, 0), 'east': (1, 0, 0), 'up': (0, 1, 0)}[face]); bm.normal_update()
    for f in bm.faces:
        if f.normal.dot(want) < 0: f.normal_flip()
    put(g, bm, c)
def fill(g, x0, x1, y0, y1, z0, z1, c, holes=()):
    """a box with rectangular holes (x0, x1, z0, z1) through it"""
    hs = [h for h in holes if h[0] < x1 and h[1] > x0 and h[2] < z1 and h[3] > z0]
    xs = sorted({x0, x1, *[min(max(v, x0), x1) for h in hs for v in h[:2]]}); zs = sorted({z0, z1, *[min(max(v, z0), z1) for h in hs for v in h[2:]]})
    for a, b in zip(xs, xs[1:]):
        run = None
        for p, q in [*zip(zs, zs[1:]), (None, None)]:
            open_ = p is not None and not any(h[0] <= (a + b) / 2 <= h[1] and h[2] <= (p + q) / 2 <= h[3] for h in hs)
            if open_: run = (run[0] if run else p, q)
            elif run: box(g, a, b, y0, y1, *run, c); run = None

X0, X1, Z0, Z1 = -64, 70, -52, 47           # the block
PX0, GATE, IX1 = -29, 15, 46                 # platform from, gates at, island to
FLOOR, DECK, TUN = .42, 6.4, -4.3            # bus floor and platform, bridge deck, tunnel floor
A0, A1 = 36.5, 41.5                          # where people cross, whichever way they do it

# ── ground, once solid and once with the tunnel cut out of it ──
tunnel = (A0, A1, -31, 37)
wells = [(28.5, A0, -2.9, .7), (A1, 44.1, -1.4, 1.4), (28.5, A0, 30.2, 34.2), (A1, 44.1, 31, 33.8), (28.5, A0, -31, -28.4), (A1, 44.1, -31, -28.4)]
ramp = (-15.2, A0, 34.2, 37)
def ground(g, holes, deep):
    fill(g, X0, X1, -2.6, -.3, Z0, Z1, SOIL, deep); fill(g, X0, X1, -5.4, -2.6, Z0, Z1, SOIL2, deep); fill(g, X0, X1, -7, -5.4, Z0, Z1, SOIL2)
    surf = lambda a, b, y, c: fill(g, X0, X1, -.3, y, a, b, c, holes)
    for s in (-1, 1):
        S = lambda a, b, y, c: surf(min(s * a, s * b), max(s * a, s * b), y, c)
        S(3, 10.1, .02, LANE); S(10.1, 17.8, 0, ROAD); S(18.2, 21.1, 0, ROAD); S(21.1, 23.5, .14, GRASS); S(23.5, 26.4, .1, GREEN); S(26.4, 30, .14, PATH)
    surf(-3, 3, .1, GRASS)
    surf(30, 38, .14, TILE); surf(38, 45, 0, ROAD); surf(45, Z1, .14, GRASS); surf(Z0, -30, .12, GRASS)
ground('solid', [], [])
CUT = (-16, 47, 37, Z1)
ground('holed', [tunnel, *wells, ramp, CUT], [tunnel, *wells, ramp, CUT])   # the front is cut open, to see in
box('holed', A0, A1, -.3, .02, -21.1, -3, GLASSROAD); box('holed', A0, A1, -.3, .02, 3, 21.1, GLASSROAD)
for z0, z1, c in ((-30, -26.4, PATH), (-26.4, -23.5, GREEN), (-23.5, -21.1, GRASS), (21.1, 23.5, GRASS), (23.5, 26.4, GREEN), (26.4, 30, PATH)): box('holed', A0, A1, -.3, .1 if c == GREEN else .14, z0, z1, GLASSROAD)

# ── painted lines, barriers, kerbs ──
def dash(z, x0=X0 + 1, x1=X1 - 1, step=6, w=2.6, skip=True, g='common'):
    x = x0
    while x + w < x1:
        if not (skip and A0 - 3 < x + w / 2 < A1 + 3): box(g, x, x + w, .02, .035, z - .07, z + .07, WHITE)
        x += step
for s in (-1, 1):
    dash(s * 6.7); dash(s * 14.2); dash(s * 24.95, step=4, w=1.4)
    for a, b in ((X0, A0 - 1), (A1 + 1, X1)): box('common', a, b, 0, .75, s * 10.45 - .2, s * 10.45 + .2, WHITE, .06); box('common', a, b, 0, .75, s * 18 - .2, s * 18 + .2, WHITE, .06)
    for g in ('bridge', 'under'): box(g, A0 - 1, A1 + 1, .02, .75, s * 10.45 - .2, s * 10.45 + .2, WHITE, .06); box(g, A0 - 1, A1 + 1, .02, .75, s * 18 - .2, s * 18 + .2, WHITE, .06)
    for x in (-52, 58): text('common', 'BUS', x, .04, s * 4.9, 2.6, WHITE, 'up')
for x in range(-62, 66, 5):
    for g in ('solid', 'holed'):
        if g == 'solid' or not -18 < x < 47: box(g, x, x + 2, .02, .035, 41.43, 41.57, WHITE)

# ── the platform ──
box('common', PX0, 28.5, .02, FLOOR, -3, 3, TILE, .02)
for s in (-1, 1):
    box('common', PX0, GATE, FLOOR, FLOOR + .02, s * 2.3 - .2, s * 2.3 + .2, YEL)
    box('common', PX0, GATE + 1, FLOOR + .02, FLOOR + .1, s * 2.92 - .06, s * 2.92 + .06, STEEL)
box('common', PX0 + 2, 28, FLOOR, FLOOR + .02, 1.62, 1.92, YEL)     # raised line for a white cane
BAYS, DOORS = (-19, -3), (-4, 0, 4)
holes = sorted((b + d - .85, b + d + .85) for b in BAYS for d in DOORS)
for s in (-1, 1):
    x = PX0
    for a, b in [*holes, (GATE, GATE)]:
        if a - x > .1:
            box('common', x, a, FLOOR + .1, 2.6, s * 2.92 - .03, s * 2.92 + .03, GLASS); n = max(1, round((a - x) / 2.4))
            for i in range(n + 1): at('common', x + (a - x) * i / n, FLOOR, s * 2.92, .1, 2.35, .12, WHITE)
        x = b
    box('common', PX0, GATE, 2.6, 3.0, s * 2.92 - .12, s * 2.92 + .12, BLUE, .03)
    for b in BAYS: text('common', 'KL' if s < 0 else 'Klang', b + 2, 2.8, s * 2.92 + s * .13, .3, WHITE, 'front' if s > 0 else 'back'); text('common', 'To KL' if s < 0 else 'To Klang', b + 2, 2.8, s * 2.92 - s * .13, .3, WHITE, 'back' if s > 0 else 'front')
at('common', PX0, FLOOR, 0, .12, 2.6, 5.8, GLASS)
# roof: two wings leaning in, so the rain runs to a gutter in the middle. The panels feed the lights and gates.
def wing(s, x0, x1, y, t, a, b, ya, yb, c): solid('roof', [(x, yy + o, s * z) for o in (0, t) for x, z, yy in ((x0, a, ya), (x1, a, ya), (x1, b, yb), (x0, b, yb))], CUBE, c)
for s in (-1, 1):
    wing(s, PX0 - 1.5, 26, 0, .16, .15, 4.1, 3.75, 4.75, WHITE); wing(s, PX0 - 1.5, 26, 0, .3, 4.1, 4.3, 4.7, 4.75, BLUE)
    for i in range(13): x = PX0 + .2 + i * 4.1; wing(s, x, x + 3.5, 0, .05, 1.0, 3.6, 3.97 + .16, 4.62 + .17, '#1f3a5f'); wing(s, x + 1.7, x + 1.8, 0, .06, 1.0, 3.6, 3.97 + .165, 4.62 + .175, '#8fb3d6')
box('roof', PX0 - 1.5, 26, 3.55, 3.75, -.25, .25, STEEL)
for i in range(8):
    x = PX0 + 1.5 + i * 7.4
    if not (26 < x): cyl('common', x, FLOOR, 0, .13, 3.2, WHITE); [solid('roof', [(x + dx, y, s * z) for dx in (-.07, .07) for y, z in ((3.3, .05), (3.5, .05), (4.45, 3.4), (4.3, 3.4))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], WHITE) for s in (-1, 1)]
# benches, screens, bins, map
for x in (-24.5, -14.5, -9, 4):
    at('common', x, FLOOR + .42, -.55, 2.2, .07, .45, WOOD, .02); at('common', x, FLOOR + .42, .55, 2.2, .07, .45, WOOD, .02); at('common', x, FLOOR + .5, 0, 2.2, .5, .08, WOOD, .02)
    for d in (-.9, .9): at('common', x + d, FLOOR, 0, .08, .45, 1.2, STEEL)
for x in (-11.8, 9):
    at('common', x, 2.55, 0, .16, .75, 2.3, INK, .03); at('common', x, 3.3, 0, .06, .5, .06, STEEL)
    for f, d in (('west', -.09), ('east', .09)): text('common', 'KL  2 min', x + d, 3.05, 0, .3, YEL, f); text('common', 'Klang  4 min', x + d, 2.76, 0, .3, YEL, f)
at('common', 7.6, FLOOR, 0, .1, 1.9, 1.5, BLUE, .03)
for i in range(6): cyl('common', 7.54, FLOOR + .45 + i * .24, 0, .05, .03, WHITE, 10, 'x'); cyl('common', 7.66, FLOOR + .45 + i * .24, 0, .05, .03, WHITE, 10, 'x')
for x in (7.53, 7.67): at('common', x, FLOOR + .45, 0, .012, 1.2, .05, YEL)
# ── gates: four normal, one wide ──
for z in (-2.6, -1.75, -.9, -.05, .8): at('common', GATE, FLOOR, z, 1.5, 1.0, .22, WHITE, .05); at('common', GATE + .45, FLOOR + 1.0, z, .34, .05, .18, BLUE)
at('common', GATE, FLOOR, 2.75, 1.5, 1.0, .22, WHITE, .05); at('common', GATE + .45, FLOOR + 1.0, 2.75, .34, .05, .18, BLUE)
at('common', GATE, 2.6, 0, .3, .45, 5.9, BLUE, .04); text('common', 'Tap in here', GATE + .17, 2.82, 0, .32, WHITE, 'east'); text('common', 'Tap out here', GATE - .17, 2.82, 0, .32, WHITE, 'west')
for z in (-2.9, 2.9): at('common', GATE, FLOOR, z, .16, 2.3, .16, WHITE)
# ticket machines and a help desk with a low counter
for x in (19, 20.3): at('common', x, FLOOR, -2.55, .95, 1.85, .6, BLUE, .05); at('common', x, FLOOR + 1.05, -2.23, .6, .45, .04, '#bfe3f5'); at('common', x, FLOOR + .75, -2.23, .3, .12, .05, YEL)
at('common', 23.4, FLOOR, -2.4, 2.4, .75, .8, WOOD, .03); at('common', 23.4, FLOOR + 2.3, -2.4, 2.8, .3, 1.0, YEL, .03); text('common', 'Help', 23.4, FLOOR + 2.45, -1.88, .26, INK); [at('common', 23.4 + d, FLOOR, -2.75, .08, 2.3, .08, WHITE) for d in (-1.3, 1.3)]
# totem
for s in (-1, 1): at('common', 33, .14, s * 28.9, 1.0, 5.2, .3, BLUE, .05); [text('common', 'BRT', 33, 4.7, s * 28.9 + f * .17, .52, WHITE, 'front' if f > 0 else 'back') for f in (-1, 1)]; [at('common', 33, 3.9, s * 28.9 + f * .16, .7, .1, .02, YEL) for f in (-1, 1)]

# ── stairs, escalators, lifts ──
def flight(g, xa, ya, xb, yb, z0, z1, moving=False):
    """from the top (xa, ya) down to (xb, yb)"""
    h, run = ya - yb, abs(xb - xa); n = round(h / .165); d = (xb - xa) / n; lo = lambda x, y: (x, y)
    slope(g, xa, ya - .12, xb, yb - .12 + .1, z0, z1, .28, STEEL if moving else PAVE)
    for i in range(n):
        x, y = xa + d * i, ya - h / n * i; box(g, min(x, x + d), max(x, x + d), y - .2, y, z0 + .08, z1 - .08, INK if moving else TILE)
        if not moving: box(g, min(x + d - .05 * (1 if d > 0 else -1), x + d), max(x + d - .05 * (1 if d > 0 else -1), x + d), y, y + .012, z0 + .08, z1 - .08, YEL)
        elif i % 1 == 0: box(g, min(x + d - .04 * (1 if d > 0 else -1), x + d), max(x + d - .04 * (1 if d > 0 else -1), x + d), y, y + .012, z0 + .1, z1 - .1, YEL)
    for z in (z0, z1):
        solid(g, [(x, y, zz) for x, y in ((xa, ya + .05), (xb, yb + .05), (xb, yb + .92), (xa, ya + .92)) for zz in (z - .025, z + .025)], [(0, 2, 4, 6), (1, 3, 5, 7), (0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6), (6, 7, 1, 0)], GLASS)
        slope(g, xa, ya + .98, xb, yb + .98, z - .05, z + .05, .08, INK if moving else STEEL)
def lift(g, x0, z, lo, hi):
    """shaft from x0 to x0 + 2.4 with the door on its west side. The cabin is a separate group that moves."""
    x1, z0, z1 = x0 + 2.4, z - 1.15, z + 1.15; top = hi + 2.9
    for x in (x0 + .06, x1 - .06):
        for zz in (z0 + .06, z1 - .06): at(g, x, lo, zz, .14, top - lo, .14, WHITE)
    box(g, x0, x1, top, top + .25, z0, z1, BLUE, .04); box(g, x1 - .05, x1, max(lo, .2), top, z0, z1, GLASS)
    for zz in (z0, z1): box(g, x0, x1, max(lo, .2), top, zz - .02, zz + .02, GLASS)
    for y in (lo, hi): box(g, x0 - .04, x0 + .06, y + 2.2, y + 2.55, z0, z1, BLUE); text(g, 'Lift', x0 - .05, y + 2.37, z, .24, WHITE, 'west')
def rail(g, x0, x1, z0, z1, y):
    box(g, x0 - .02, x1 + .02, y + .08, y + 1.05, z0 - .02, z1 + .02, GLASS); box(g, x0 - .05, x1 + .05, y + 1.05, y + 1.14, z0 - .05, z1 + .05, STEEL)

# 1. flyover
box('bridge', 28.5, IX1, .02, FLOOR, -3, 3, TILE, .02)
box('bridge', A0 + .3, A1 - .4, DECK - .55, DECK, -33.6, 37, TILE, .03); [box('bridge', A0 + .1, A0 + .32, DECK - .6, DECK + .12, a, b, BLUE) for a, b in ((-28.2, -3), (.8, 33), (36.6, 37))]
X = A1 - .4
for a, b in ((-29.4, -1.3), (1.3, 33.1), (35.5, 37)): box('bridge', X - .22, X, DECK - .6, DECK + .12, a, b, BLUE); rail('bridge', X - .1, X - .1, a, b, DECK)
for a, b in ((-28.3, -3), (.8, 32.8), (36.7, 37)): rail('bridge', A0 + .4, A0 + .4, a, b, DECK)
rail('bridge', A0 + .4, X - .1, 37, 37, DECK); rail('bridge', A0 + .4, X - .1, -33.6, -33.6, DECK); rail('bridge', A0 + .4, A0 + .4, -33.6, -32.2, DECK)
for z in (-31, -22.3, -10.45, 10.45, 22.3, 36): 
    if abs(z) < 30: cyl('bridge', 39, 0, z, .42, DECK - .5, WHITE, 18); at('bridge', 39, DECK - .95, z, 4, .4, .8, WHITE, .05)
for z in range(-32, 38, 5): [at('bridge', x, DECK, z + .5, .1, 2.75, .1, WHITE) for x in (A0 + .42, X - .12)]
box('roof_bridge', A0 - .3, A1 + .2, DECK + 2.75, DECK + 2.9, -34, 37.6, BLUE, .04); [box('roof_bridge', A0 + .4, X - .1, DECK + 2.9, DECK + 2.96, z, z + 3.4, '#9fd0ea') for z in range(-32, 36, 5)]
R = DECK - FLOOR; flight('bridge', A0 + .3, DECK, 26.4, FLOOR, -2.75, -.95); flight('bridge', A0 + .3, DECK, 26.4, FLOOR, -.65, .55, True); lift('bridge', X, 0, FLOOR, DECK)
flight('bridge', A0 + .3, DECK, 25.9, .14, 32.95, 34.95); flight('bridge', A0 + .3, DECK, 25.9, .14, 35.3, 36.5, True); lift('bridge', X, 34.3, .14, DECK)
flight('bridge', A0 + .3, DECK, 25.9, .14, -30.4, -28.5); flight('bridge', A0 + .3, DECK, 25.9, .14, -32.1, -30.8, True); lift('bridge', X, -30.6, .14, DECK)
for z0, z1 in ((32.6, 36.9), (-32.5, -28.1)): solid('roof_bridge', [(x, y + o, z) for o in (0, .12) for x, y, z in ((A0 - .3, DECK + 2.8, z0), (25.2, 2.95, z0), (25.2, 2.95, z1), (A0 - .3, DECK + 2.8, z1))], CUBE, BLUE); [cyl('bridge', 25.6, .14, z, .08, 2.9, WHITE, 10) for z in (z0 + .2, z1 - .2)]
solid('roof_bridge', [(x, y + o, z) for o in (0, .12) for x, y, z in ((A0 - .3, DECK + 2.8, -3), (26, 3.8, -3), (26, 3.8, .9), (A0 - .3, DECK + 2.8, .9))], CUBE, BLUE)

# 2. a crossing on the street
box('crossing', 28.5, 31.5, .02, FLOOR, -3, 3, TILE); slope('crossing', 31.5, FLOOR, 35.5, .15, -3, 3, .4, TILE); box('crossing', 35.5, 42.5, .02, .15, -3, 3, TILE)
for i in range(3): box('crossing', 34.7 + i * .3, 34.9 + i * .3, .2, .23, -2.6, 2.6, YEL)
for s in (-1, 1):
    a, b = sorted((s * 3, s * 21.1)); box('crossing', A0, A1, .02, .15, a, b, '#a2553f')
    for x, k in ((A0, -1), (A1, 1)): solid('crossing', [(x, .02, a), (x, .02, b), (x, .15, b), (x, .15, a), (x + k * 1.1, .02, a), (x + k * 1.1, .02, b)], [(0, 1, 2, 3), (0, 1, 5, 4), (3, 2, 5, 4), (0, 3, 4), (1, 2, 5)], '#8a4635')
    for i in range(12):
        z = 3.5 + i * 1.5
        if z < 20.8: box('crossing', A0 + .3, A1 - .3, .15, .165, min(s * z, s * (z + .75)), max(s * z, s * (z + .75)), WHITE)
    for k in range(4): box('crossing', A0 + .2, A1 - .2, .14, .17, min(s * (21.3 + k * .3), s * (21.5 + k * .3)), max(s * (21.3 + k * .3), s * (21.5 + k * .3)), YEL)
    box('crossing', A0, A1, .1, .15, *sorted((s * 21.1, s * 26.4)), PATH)
    for x, z in ((A0 - .7, 2.6), (A1 + .7, 21.8), (A0 - .7, 21.8), (A1 + .7, 2.6)):
        cyl('crossing', x, .02, s * z, .07, 3.4, INK, 10); at('crossing', x, 2.45, s * z, .38, 1.0, .38, INK, .04)
    for x, z in ((A0 - 1.8, 21.7),): cyl('crossing', x, .1, s * z, .05, 3, STEEL, 10); cyl('crossing', x, 3, s * z, .5, .06, RED, 24, 'x'); cyl('crossing', x - .035, 3, s * z, .39, .06, WHITE, 24, 'x'); cyl('crossing', x + .035, 3, s * z, .39, .06, WHITE, 24, 'x'); text('crossing', '50', x - .07, 3, s * z, .42, INK, 'west'); text('crossing', '50', x + .07, 3, s * z, .42, INK, 'east')

# 3. underground
fill('under', 28.5, IX1, .02, FLOOR, -3, 3, TILE, wells[:2])
box('under', A0, A1, TUN - .2, TUN, -31, 37, TILE); W = '#f3efe6'
def wallz(x, a, b, y0=TUN, y1=-.3, c=W, t=.12): box('under', x - t / 2, x + t / 2, y0, y1, a, b, c)
for a, b in ((-28.4, -2.9), (.7, 30.2)): wallz(A0 + .06, a, b); wallz(A0 + .13, a, b, TUN + 1.1, TUN + 1.5, YEL, .02)
for a, b in ((-28.4, -1.4), (1.4, 31), (33.8, 37)): wallz(A1 - .06, a, b); wallz(A1 - .13, a, b, TUN + 1.1, TUN + 1.5, BLUE, .02)
for z, c in ((-31, W), (37, GLASS)): box('under', A0, A1, TUN, -.3, z - .06, z + .06, c)
for z in range(-26, 34, 6): 
    for x in (A0 + .3, A1 - .3): box('under', x - .1, x + .1, -.95, -.85, z, z + 3.4, '#fff3c4')
box('under', 38.85, 39.15, TUN, TUN + .02, -28, 36, YEL)
for z0, z1, zs, ze in ((-2.9, .7, (-2.75, -.95), (-.65, .55)), (30.2, 33.8, (30.4, 32.2), (32.5, 33.65)), (-31, -28.4, (-29.9, -28.55), (-30.85, -30.05))):
    y = FLOOR if abs(z0) < 5 else .14
    for z in (z0, z1): box('under', 28.5, A0, TUN, y - .02, z - .05, z + .05, GLASS if z == 33.8 else W)
    box('under', 28.42, 28.5, TUN, y - .02, z0, z1, W); box('under', 28.5, A0, TUN - .2, TUN - .05, z0, z1, PAVE)
    flight('under', 28.6, y, A0, TUN, *zs); flight('under', 28.6, y, A0, TUN, *ze, True); rail('under', 28.6, A0, z0, z0, y); rail('under', 28.6, A0, z1, z1, y); rail('under', A0, A0, z0, z1, y)
for z in (0, 32.4, -29.7):
    y = FLOOR if not z else .14; lift('under', A1, z, TUN, y); box('under', A1, 44.1, TUN - .2, TUN, z - 1.4, z + 1.4, TILE); box('under', 44.04, 44.1, TUN, y - .02, z - 1.4, z + 1.4, W); [box('under', A1, 44.1, TUN, y - .02, z + s * 1.37 - .03, z + s * 1.37 + .03, W) for s in (-1, 1)]
slope('under', A0, TUN, -15.2, .14, 34.25, 36.95, .25, TILE)
for z in (34.2, 37): solid('under', [(x, y, z + o) for o in (-.05, .05) for x, y in ((A0, TUN), (A0, .1), (-15.2, .1))], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], GLASS); rail('under', -15.2, A0, z, z, .14); slope('under', A0, TUN + .95, -15.2, 1.09, z + (.14 if z < 35 else -.2), z + (.2 if z < 35 else -.14), .07, STEEL)
# little roofs over the holes, so rain stays out
for z0, z1 in ((30, 34), (-31.3, -28.1)): box('roof_under', 27.6, 44.4, 2.95, 3.1, z0, z1, BLUE, .04); [cyl('under', x, .14, z, .08, 2.85, WHITE, 10) for x in (28, 37) for z in (z0 + .1, z1 - .1)]
box('roof_under', 26, 44.4, 3.75, 3.9, -3, 1.6, BLUE, .04); [cyl('under', x, FLOOR, z, .08, 3.35, WHITE, 10) for x in (28.1, 37) for z in (-2.95,)]

# ── the front: feeder bus stop and bicycles, on the right so the ramp has room ──
box('roof', 48.5, 67, 2.85, 3.0, 36, 38.1, BLUE, .04); [cyl('common', x, .14, 37.7, .08, 2.75, WHITE, 10) for x in (49.1, 54.9, 60.7, 66.4)]
for x in (55, 60): at('common', x, .55, 37.4, 2.4, .07, .45, WOOD, .02); [at('common', x + d, .14, 37.4, .07, .42, .4, STEEL) for d in (-1, 1)]
at('common', 63.5, .14, 37.6, .1, 2.1, 1.0, BLUE, .03); text('common', 'Bus', 63.56, 1.9, 37.6, .3, WHITE, 'east'); text('common', 'Bus', 63.44, 1.9, 37.6, .3, WHITE, 'west')
box('roof', 50.5, 66.5, 2.6, 2.72, 30.6, 33, GREEN, .04)
for i in range(6): cyl('common', 50.9 + i * 3.04, .14, 30.8, .06, 2.5, WHITE, 8)
for i in range(14): x = 51.2 + i * 1.12; [at('common', x, .14, z, .05, .8, .05, STEEL) for z in (31.3, 32.1)]; at('common', x, .92, 31.7, .05, .05, .85, STEEL)
for x in (-30, -45): at('common', x, .14, 34, 4, .5, 1.6, WALL, .06); at('common', x, .6, 34, 3.6, .1, 1.2, '#4c8f55')

# ── the bus: 12 m, electric, three doors on each side. It points to +x and its floor is level with the platform ──
def side(s):
    z = s * 1.24; edge = [-5.95, *[v for d in DOORS for v in (d - .72, d + .72)], 5.95]
    for a, b in zip(edge[::2], edge[1::2]):
        box('bus', a, b, .22, 1.2, z - .04, z + .04, WHITE); box('bus', a, b, 1.05, 1.2, z - .05, z + .05, BLUE); box('bus', a, b, 1.2, 2.55, z - .02, z + .02, GLASS)
        for x in (a + .04, b - .04): box('bus', x - .04, x + .04, 1.2, 2.55, z - .04, z + .04, INK)
    box('bus', -5.95, 5.95, 2.5, 3.0, z - .05, z + .05, BLUE)
for s in (-1, 1): side(s)
box('bus', -5.95, 5.95, .2, FLOOR, -1.24, 1.24, '#6c7884'); box('bus', -5.95, 5.95, 2.95, 3.12, -1.27, 1.27, WHITE, .05); box('bus', -4.5, 3, 3.12, 3.36, -.9, .9, '#dfe5ea', .08)
box('bus', 5.9, 6.0, .22, 1.15, -1.27, 1.27, BLUE, .03); box('bus', 5.94, 5.98, 1.15, 2.5, -1.2, 1.2, GLASS); box('bus', 5.88, 6.02, 2.5, 3.0, -1.27, 1.27, INK, .03); box('bus', -6.0, -5.9, .22, 3.0, -1.27, 1.27, BLUE, .03); box('bus', -6.02, -5.98, 1.4, 2.4, -1.0, 1.0, INK)
text('bus', 'BRT', 6.03, 2.75, 0, .36, YEL, 'east')
for z in (-.85, .85): box('bus', 6.0, 6.03, .7, .9, z - .22, z + .22, '#fff3c4'); box('bus', -6.03, -6.0, .8, 1.05, z - .15, z + .15, RED)
for x in (-4 + 1.75, 4 - 1.75):
    for z in (-1.12, 1.12): cyl('bus', x + (.35 if x > 0 else -.35), .46, z, .46, .3, INK, 20, 'z')
for x in (-2.7, -1.9, 1.3, 2.1, 2.7):
    for z in (-.95, -.5, .5, .95): at('bus', x, FLOOR + .38, z, .42, .1, .4, BLUE, .02); at('bus', x - .2, FLOOR + .45, z, .08, .6, .4, BLUE, .02); at('bus', x - .2, FLOOR + 1.02, z, .09, .14, .3, YEL)
for x in (-5.2, -3.1, -.85, .85, 3.1, 4.9):
    for z in (-.3, .3): cyl('bus', x, FLOOR, z, .025, 2.5, YEL, 8)
for z in (-.3, .3): cyl('bus', -.1, 2.42 - 5.2, z, .02, 10.4, YEL, 8, 'x') if False else box('bus', -5.2, 4.9, 2.4, 2.44, z - .02, z + .02, YEL)
at('bus', 5.2, FLOOR, -.5, .1, 1.1, 1.3, '#c9d3da'); at('bus', 5.75, FLOOR, 0, .2, .75, 2.3, INK); [at('bus', -5.3, FLOOR + .38, z, .42, .1, .4, YEL, .02) for z in (-.95, -.5, 0, .5, .95)]

# ── export ──
mat = {}
for k, a in (('solid', 1), ('glass', .3)):
    m = mat[k] = bpy.data.materials.new(k); m.use_nodes = True; n = m.node_tree; c = n.nodes.new('ShaderNodeVertexColor'); c.layer_name = 'Col'; b = n.nodes['Principled BSDF']; n.links.new(c.outputs['Color'], b.inputs['Base Color']); b.inputs['Alpha'].default_value = a; b.inputs['Roughness'].default_value = .85
tris = 0
for name, (v, f, c) in groups.items():
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.materials.append(mat['glass' if name.endswith('_glass') else 'solid'])
    col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); i = 0
    for p, k in zip(f, c):
        for _ in p: col.data[i].color = k; i += 1
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); t = sum(len(p) - 2 for p in f); tris += t; print(name, t)
print('triangles', tris)
bpy.ops.export_scene.gltf(filepath=sys.argv[1], export_format='GLB', export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_animations=False)
if len(sys.argv) > 2: bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2], compress=True)
