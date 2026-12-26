# PROTOTYPE - NOT FOR PRODUCTION
# Savaşçı kedi: ayakta, konserve kutusu zırhlı. Blender 5.x, arka planda çalışır.
# blender -b -P kedi.py -- <çıktı klasörü> [örnek sayısı] [görünümler]
import bpy, bmesh, math, sys, os
from mathutils import Vector as V, Matrix as M, noise
from math import sin, cos, pi, radians as rad
args = sys.argv[sys.argv.index('--') + 1:]
OUT = args[0]; SAMPLES = int(args[1]) if len(args) > 1 else 96
VIEWS = args[2].split(',') if len(args) > 2 else ['uc_ceyrek', 'on', 'arka', 'oyun']
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def C(h):
    f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return V([f((h >> s & 255) / 255) for s in (16, 8, 0)])
FUR, DARK, CREAM, PINK = C(0x79859A), C(0x434C60), C(0xFFF0DA), C(0xEE8E86)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a))))

# ---------------------------------------------------------------- malzemeler
def mat(name, color=None, rough=.6, metal=0, bump=0, bscale=60, coat=0, sheen=0, attr=False, vary=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']
    p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    p.inputs['Coat Weight'].default_value = coat; p.inputs['Sheen Weight'].default_value = sheen
    if attr:
        a = n.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; l.new(a.outputs['Color'], p.inputs['Base Color'])
    else:
        p.inputs['Base Color'].default_value = (*color, 1)
    if bump or vary:
        tc = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise')
        t.inputs['Scale'].default_value = bscale; t.inputs['Detail'].default_value = 5
        l.new(tc.outputs['Object'], t.inputs['Vector'])
        if bump:
            b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .01
            l.new(t.outputs['Fac'], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal'])
        if vary:
            r = n.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rough - vary; r.inputs['To Max'].default_value = rough + vary
            l.new(t.outputs['Fac'], r.inputs['Value']); l.new(r.outputs['Result'], p.inputs['Roughness'])
    return m
mFUR = mat('post', attr=True, rough=.85, bump=.35, bscale=90, sheen=.25)
mEYE = mat('goz', attr=True, rough=.08, coat=1)
mWHITE = mat('parlama', V((1, 1, 1)), rough=.2)
_p = mWHITE.node_tree.nodes['Principled BSDF']; _p.inputs['Emission Color'].default_value = (1, 1, 1, 1); _p.inputs['Emission Strength'].default_value = .7
mINK = mat('murekkep', C(0x2A2430), rough=.6)
mNOSE = mat('burun', C(0xE9787A), rough=.35, coat=.3)
mTIN = mat('teneke', C(0xC9CED6), rough=.34, metal=1, bump=.12, bscale=9, vary=.14)
mBRASS = mat('pirinc', C(0xF0B040), rough=.28, metal=1, bump=.08, bscale=14, vary=.08)
mTEAL = mat('emaye', C(0x178A84), rough=.25, coat=.6)
mCLOTH = mat('atki', C(0xE2452F), rough=.9, bump=.7, bscale=130, sheen=.3)
mCLOTH2 = mat('kumas', C(0x1C7F7C), rough=.9, bump=.7, bscale=130, sheen=.3)
mLEATH = mat('deri', C(0x8A5230), rough=.6, bump=.4, bscale=45)
mLEATH2 = mat('deri_koyu', C(0x5E351F), rough=.6, bump=.4, bscale=45)
mTHREAD = mat('iplik', C(0xFFE7BE), rough=.9)
mBTN = mat('dugme', C(0xFFC247), rough=.3, coat=.5)

# ---------------------------------------------------------------- yardımcılar
def new(name, bm, mats, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    for m in mats if isinstance(mats, (list, tuple)) else [mats]: me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    if parent: o.parent = parent
    return o
def TRS(p=(0, 0, 0), r=(0, 0, 0), s=(1, 1, 1)):
    from mathutils import Euler
    return M.LocRotScale(V(p), Euler(r), V(s) if hasattr(s, '__len__') else V((s, s, s)))
def ell(bm, p, s, r=(0, 0, 0), sub=4): bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1, matrix=TRS(p, r, s))
def tube(bm, pts, rads, n=8, flat=None):
    for i in range(len(pts) - 1):
        a, b = V(pts[i]), V(pts[i + 1])
        for k in range(n + 1):
            t = k / n; q = rads[i] + (rads[i + 1] - rads[i]) * t
            ell(bm, a.lerp(b, t), (q, q, q), sub=3)
def apply(o, kind, **k):
    bpy.context.view_layer.objects.active = o
    for x in list(bpy.context.selected_objects): x.select_set(False)
    o.select_set(True); m = o.modifiers.new('m', kind)
    for a, b in k.items(): setattr(m, a, b)
    bpy.ops.object.modifier_apply(modifier=m.name)
def blob(name, bm, voxel, mats, parent=None, smooth=8, cut=None):
    o = new(name, bm, mats, parent); apply(o, 'REMESH', mode='VOXEL', voxel_size=voxel)
    if cut: apply(o, 'BOOLEAN', object=cut, operation='DIFFERENCE', solver='EXACT'); bpy.data.objects.remove(cut); apply(o, 'REMESH', mode='VOXEL', voxel_size=voxel)
    apply(o, 'SMOOTH', iterations=smooth, factor=.6)
    for p in o.data.polygons: p.use_smooth = True
    return o
def paint(o, fn):
    me = o.data; a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(me.vertices): a.data[i].color = (*fn(v.co, v.normal), 1)
def lathe(name, prof, mats, parent=None, seg=96, sx=1, sy=1, fn=None, mi=None, mtx=None):
    bm = bmesh.new(); rings = []
    for i, (r, z) in enumerate(prof):
        ring = []
        for j in range(seg):
            a = 2 * pi * j / seg; q = r * (fn(a, i) if fn else 1); ring.append(bm.verts.new((q * cos(a) * sx, q * sin(a) * sy, z)))
        rings.append(ring)
    for i in range(len(rings) - 1):
        for j in range(seg):
            f = bm.faces.new((rings[i][j], rings[i][(j + 1) % seg], rings[i + 1][(j + 1) % seg], rings[i + 1][j]))
            if mi: f.material_index = mi(i)
    for ring, k in ((rings[0], 0), (rings[-1], len(rings) - 2)):
        f = bm.faces.new(ring)
        if mi: f.material_index = mi(k)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if mtx: bm.transform(mtx)
    return new(name, bm, mats, parent)
def rope(name, pts, r, m, parent=None, cyc=False, radii=None):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    s = cu.splines.new('NURBS'); s.points.add(len(pts) - 1); s.order_u = min(4, len(pts)); s.use_endpoint_u = not cyc; s.use_cyclic_u = cyc; s.resolution_u = 12
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = radii[i] if radii else 1
    cu.materials.append(m); o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(name, p, parent=None):
    o = bpy.data.objects.new(name, None); o.empty_display_size = .1; o.location = p; sc.collection.objects.link(o)
    if parent: o.parent = parent
    return o
root = empty('SavasciKedi', (0, 0, 0))

# ---------------------------------------------------------------- KAFA
HZ = 1.50
EAR = {s: (V((s * .34, .03, HZ + .30)), V((s * .575, .06, HZ + .88))) for s in (-1, 1)}
ew = lambda t: .25 * max(0, 1 - t) ** .54 + .026
def earloc(p, s):
    a, b = EAR[s]; d = b - a; L = d.length; d = d / L; t = (p - a).dot(d) / L
    side = V((d.z, 0, -d.x)); return t, (p - a).dot(side)
bm = bmesh.new()
ell(bm, (0, 0, HZ), (.64, .54, .50), sub=5)
for s in (-1, 1):
    ell(bm, (s * .30, -.08, HZ - .17), (.35, .37, .28))                         # yanak
    ell(bm, (s * .085, -.455, HZ - .185), (.125, .10, .088))                    # ağız kenarı
    for i in range(3): ell(bm, (s * (.60 + .015 * i), .02, HZ - .13 - i * .085), (.10, .07, .036), (0, s * (.35 + i * .2), 0), 3)   # yanak tüyü
    a, b = EAR[s]; ang = math.atan2(b.x - a.x, b.z - a.z)
    for k in range(26):
        t = k / 25; ell(bm, a.lerp(b, t), (ew(t), .090 * (1 - t * .5), .05), (0, ang, 0), 3)
ell(bm, (0, -.44, HZ - .27), (.13, .09, .07))
for x, h, r in ((-.07, .60, -.35), (0, .64, 0), (.07, .60, .35)): ell(bm, (x, -.10, HZ + h - .12), (.045, .05, .10), (.45, r, 0), 3)   # perçem
cb = bmesh.new(); a, b = EAR[1]; q = a.lerp(b, .60)                              # sol kulakta savaş çentiği
bmesh.ops.create_cone(cb, segments=3, radius1=.085, radius2=.085, depth=.6, cap_ends=True, matrix=TRS((q.x + .185, .05, q.z - .05), (pi / 2, .5, 0)))
head = blob('kafa', bm, .0105, mFUR, root, 7, new('kes', cb, mFUR))
for v in head.data.vertices:
    s = 1 if v.co.x > 0 else -1; t, u = earloc(v.co, s)
    if .02 < t < .92 and v.normal.y < -.2:
        v.co.y += .050 * (1 - .6 * t) * ss(1, .72, abs(u) / (ew(t) * .80)) * ss(.14, .42, t) * ss(.92, .72, t)
head.data.update(); apply(head, 'SMOOTH', iterations=3, factor=.5)
def cap(p, a, b, r):                                                           # noktanın a-b çizgisine uzaklığı, incelen uç
    a, b = V(a), V(b); q = V((p.x, p.z)); d = b - a; t = max(0, min(1, (q - a).dot(d) / d.dot(d))); return (q - (a + d * t)).length / (r * (1 - .65 * t))
def headcol(p, n):
    x, y, z = p.x, p.y, p.z - HZ; ax = abs(x); c = FUR
    if y < .05:
        for a, b, r in (((0, .30), (0, .47), .034), ((.115, .29), (.15, .44), .030), ((.56, -.04), (.44, -.055), .026), ((.57, -.15), (.45, -.14), .026)):
            c = c.lerp(DARK, ss(1.25, .85, cap(V((ax, 0, z)), a, b, r)))
        blaze = ss(1.12, .92, ax / (.05 + .16 * ss(.22, -.12, z))) * ss(.27, .20, z)
        muz = ss(1.08, .94, math.sqrt((x / .37) ** 2 + ((z + .30) / .20) ** 2))
        c = c.lerp(CREAM, max(blaze, muz) * ss(.02, -.12, y))
    elif z > .1 and ax < .3:
        for k in (.10, .26, .41): c = c.lerp(DARK, ss(.04, .022, abs(y - k)) * ss(.27, .2, ax))
    t, u = earloc(p, 1 if x > 0 else -1)
    if t > .02 and n.y < .1: c = c.lerp(PINK, ss(1, .84, abs(u) / (ew(t) * .80)) * ss(.03, .12, t) * ss(.92, .82, t))
    if t > .78: c = c.lerp(DARK, ss(.80, .90, t))
    return c
paint(head, headcol)
def front(x, z, out=0):
    ok, loc, nor, _ = head.ray_cast(V((x, -3, z)), V((0, 1, 0))); return loc + nor * out
# gözler
EY = {}
for s in (-1, 1):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=160, radius=1, matrix=M.Rotation(pi / 2, 4, 'X'))
    o = new('goz', bm, mEYE, root); mt = TRS((s * .262, -.395, HZ + .055), (0, 0, s * .36), (.200, .125, .232))
    def eyecol(p, n):
        r = math.hypot(p.x, p.z); up = p.z
        if p.y > 0: return C(0x2A2430)
        iris = C(0x9BE36A).lerp(C(0x1F9C78), ss(-.6, .7, up)); c = C(0x2A2430)
        c = c.lerp(iris, ss(.90, .875, r)); pr = math.hypot((p.x + s * .06) / .60, (p.z - .02) / .68); return c.lerp(C(0x15131C), ss(1.02, .97, pr))
    paint(o, eyecol); o.data.transform(mt); EY[s] = mt
    for (x, z, r) in ((-.30, .36, .20), (.24, -.36, .095)):
        y = -math.sqrt(max(0, 1 - x * x - z * z)); bm = bmesh.new(); ell(bm, (0, 0, 0), (r, .05, r * .95), sub=4)
        q = new('parlama', bm, mWHITE, root); q.data.transform(mt @ M.Translation((x, y, z)) @ V((x, y, z)).rotation_difference(V((0, -1, 0))).inverted().to_matrix().to_4x4())
    # kararlı bakış: hafif eğik üst göz kapağı
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=48, radius=1.055)
    nz = V((s * -.30, 0, 1)).normalized() * -1; nz = V((s * .26, .25, 1)).normalized()
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, .60), plane_no=V((s * -.24, .30, 1)).normalized(), clear_inner=True)
    o = new('kapak', bm, mFUR, root); paint(o, lambda p, n: FUR.lerp(DARK, .35)); o.data.transform(mt); apply(o, 'SOLIDIFY', thickness=.022, offset=0); apply(o, 'BEVEL', width=.006, segments=2)
# burun, ağız, diş, bıyık
bm = bmesh.new(); p = front(0, HZ - .115)
for x, z, r in ((-.026, .010, .034), (.026, .010, .034), (0, .008, .036), (0, -.014, .028)): ell(bm, (x, p.y - .012, p.z + z), (r, .030, r * .8))
nose = blob('burun', bm, .005, mNOSE, root, 14)
pts = lambda s: [front(s * x, HZ + z, .004) for x, z in ((0, -.15), (.004, -.185), (.03, -.222), (.075, -.226), (.118, -.196))]
for s in (-1, 1): rope('agiz', pts(s), .0095, mINK, root)
bm = bmesh.new(); p = front(.062, HZ - .232); bmesh.ops.create_cone(bm, segments=20, radius1=.019, radius2=.003, depth=.055, cap_ends=True, matrix=TRS((p.x, p.y - .006, p.z - .018), (pi, 0, 0)))
new('dis', bm, mWHITE, root)
for s in (-1, 1):
    for z, e, up in ((-.15, .06, 0), (-.215, -.05, 0)):
        a = front(s * .33, HZ + z, -.02); rope('biyik', [a, a + V((s * .17, -.05, e * .7)), a + V((s * .36, .02, e))], .0065, mINK, root, radii=[1, .8, .25])

# ---------------------------------------------------------------- GÖVDE
bm = bmesh.new()
ell(bm, (0, .01, .66), (.335, .30, .33)); ell(bm, (0, .0, .90), (.25, .23, .22)); ell(bm, (0, 0, 1.05), (.19, .18, .14))
body = blob('govde', bm, .018, mFUR, root)
paint(body, lambda p, n: FUR.lerp(CREAM, ss(.20, .14, abs(p.x)) * ss(0, -.1, p.y)))
# teneke göğüslük: oluklu konserve kutusu
prof = [(.30, .585), (.372, .585), (.386, .592), (.390, .604), (.386, .616), (.374, .622)]
for i in range(49):
    z = .63 + .27 * i / 48; prof.append((.372 - .030 * ss(.75, .90, z) + .0085 * sin((z - .63) / .27 * 2 * pi * 5), z))
prof += [(.338, .912), (.352, .918), (.357, .930), (.352, .942), (.338, .948), (.30, .972), (.24, .985), (.17, .99)]
dent = lambda a, i: 1 - .035 * math.exp(-((a - 5.45) / .22) ** 2 - ((prof[i][1] - .80) / .06) ** 2)     # küçük bir göçük
lathe('goguslu', prof, mTIN, root, 160, 1, .90, dent)
for a in [2 * pi * k / 14 for k in range(14)]:
    bm = bmesh.new(); ell(bm, (.322 * cos(a), .322 * .9 * sin(a), .962), (.013, .013, .011), sub=3); new('percin', bm, mBRASS, root)
# pirinç balık arması
bm = bmesh.new(); fy = -.348
ell(bm, (-.025, fy, .775), (.112, .026, .062))
for k in range(9): ell(bm, (.075 + k * .010, fy, .775), (.012, .019, .010 + k * .0075), sub=3)
ell(bm, (-.02, fy, .838), (.045, .016, .022), (0, .2, 0), 3)
o = blob('arma', bm, .006, mBRASS, root, 5)
for v in o.data.vertices: v.co.y += .9 * v.co.x ** 2 * 1.3
bm = bmesh.new(); ell(bm, (-.088, fy - .019, .787), (.012, .008, .012), sub=3); new('arma_goz', bm, mINK, root)
rope('solungac', [(-.055, fy - .024, .81), (-.040, fy - .027, .775), (-.055, fy - .024, .742)], .004, mLEATH2, root)
# kemer ve düğme toka
bp = [(.34, .520), (.392, .520), (.402, .528), (.402, .592), (.392, .600), (.34, .600)]
lathe('kemer', bp, mLEATH2, root, 96, 1, .90)
for k in range(44):
    a = 2 * pi * k / 44
    for z in (.533, .587):
        bm = bmesh.new(); ell(bm, (0, 0, 0), (.0145, .004, .0042), sub=2); o = new('dikis', bm, mTHREAD, root)
        o.location = (.403 * cos(a), .403 * .9 * sin(a), z); o.rotation_euler = (0, 0, math.atan2(cos(a) * .9, -sin(a)))
bt = [(.001, .010), (.055, .010), (.062, .014), (.070, .026), (.080, .029), (.090, .024), (.094, .012), (.090, 0), (.001, 0)]
B = TRS((0, -.362, .560), (pi / 2, 0, 0)); lathe('toka', bt, mBTN, root, 64, mtx=B)
for x in (-1, 1):
    for z in (-1, 1): bm = bmesh.new(); ell(bm, (x * .021, -.3735, .56 + z * .021), (.0095, .004, .0095), sub=3); new('delik', bm, mINK, root)
for d in (1, -1): rope('ip', [(-.021 * d, -.374, .539), (0, -.384, .56), (.021 * d, -.374, .581)], .0055, mCLOTH, root)
# etek: deri ve kumaş parçalar
N = 10
for k in range(N):
    a = -pi / 2 + 2 * pi * k / N; w = .124; h = .215 if k % 2 else .19
    bm = bmesh.new(); g = 14; grid = []
    for i in range(g + 1):
        t = i / g; hw = w * (1 + .10 * t) * (1 if t < .72 else math.sqrt(max(0, 1 - ((t - .72) / .28) ** 2)) * .62 + .38); row = []
        for j in range(g + 1):
            u = (j / g * 2 - 1) * hw; an = a + u / .39; r = .383 + .085 * t + (.007 if k % 2 else 0) + .006 * sin(u * 30 + k) * t
            row.append(bm.verts.new((r * cos(an), r * .9 * sin(an), .535 - h * t)))
        grid.append(row)
    for i in range(g):
        for j in range(g): bm.faces.new((grid[i][j], grid[i][j + 1], grid[i + 1][j + 1], grid[i + 1][j]))
    st = [grid[i][1].co.copy() for i in range(2, g - 3, 2)] + [grid[g - 2][j].co.copy() for j in range(2, g - 1, 2)] + [grid[i][g - 1].co.copy() for i in range(g - 4, 1, -2)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = new('etek', bm, mLEATH if k % 2 else mCLOTH2, root); apply(o, 'SOLIDIFY', thickness=.020, offset=0); apply(o, 'BEVEL', width=.006, segments=2); apply(o, 'SUBSURF', levels=1)
    for q in st:
        bm = bmesh.new(); q = V((q.x * 1.028, q.y * 1.028, q.z)); ell(bm, q, (.0072, .0072, .0072), sub=2); new('dikis', bm, mTHREAD, root)

# atkı
bm = bmesh.new()
for k in range(72):
    a = 2 * pi * k / 72; f = .012 * sin(a * 5) + .008 * sin(a * 9 + 1)
    ell(bm, (.262 * cos(a), .238 * sin(a) - .01, 1.035 + .018 * sin(a + .6) + f), (.075, .075, .050), sub=2)
    ell(bm, (.228 * cos(a), .205 * sin(a) - .01, 1.095 + .014 * sin(a * 2 + 2) - f), (.062, .062, .042), sub=2)
ell(bm, (.13, .235, 1.05), (.075, .065, .065), sub=3)
def tail(p0, d, L, w0, w1, ph):
    for k in range(46):
        t = k / 45; p = V(p0) + V(d) * L * t + V((0, .03 * sin(t * 7 + ph), .045 * sin(t * 6 + ph) - .10 * t * t))
        for j in range(-3, 4): ell(bm, p + V((0, 0, 1)) * (w0 + (w1 - w0) * t) * j / 3 + V((0, .010 * sin(j * 1.7 + t * 5), 0)), (.022, .017, .022), sub=1)
tail((.15, .25, 1.03), V((.80, .55, .06)).normalized(), .54, .040, .085, 0); tail((.13, .27, 1.0), V((.55, .60, -.42)).normalized(), .40, .036, .072, 2)
blob('atki', bm, .0125, mCLOTH, root, 5)

# omuzluklar: gazoz kapağı
cp = [(.001, .062), (.06, .061), (.105, .056), (.128, .046), (.142, .030), (.152, .010), (.162, -.014), (.172, -.034), (.166, -.036), (.152, -.012), (.12, .02), (.001, .03)]
cf = lambda a, i: 1 + (.045 * cos(21 * a) * {4: .15, 5: .45, 6: .8, 7: 1, 8: 1, 9: .6}.get(i, 0))
for s in (-1, 1):
    R = V((0, 0, 1)).rotation_difference(V((s * .72, -.10, .72))).to_matrix().to_4x4(); X = M.Translation((s * .365, -.005, .945)) @ R @ M.Scale(1.05, 4)
    lathe('omuzluk', cp, [mTEAL, mTIN], root, 210, 1, 1, cf, lambda i: 0 if i < 4 else 1, X)
    for (x, y, r) in ((0, -.018, .034), (-.045, .022, .016), (-.017, .045, .017), (.017, .045, .017), (.045, .022, .016)):    # pati damgası
        bm = bmesh.new(); ell(bm, (0, 0, 0), (r, r * .85, .008), sub=3); o = new('damga', bm, mTHREAD, root); o.data.transform(X @ M.Translation((x, y, .0615)) @ M.Identity(4))

# ---------------------------------------------------------------- KOLLAR (omuz ve dirsekten dönebilir)
def paw(bm, z, k=1):
    ell(bm, (0, -.005, z), (.112 * k, .108 * k, .100 * k))
    for x in (-.062, 0, .062): ell(bm, (x * k, -.045, z - .070 * k + abs(x) * .25), (.046 * k, .050 * k, .050 * k), sub=3)
for s in (-1, 1):
    n = 'sag' if s < 0 else 'sol'; sh = empty('omuz_' + n, (s * .315, 0, .885), root); el = empty('dirsek_' + n, (0, 0, -.165), sh)
    bm = bmesh.new(); tube(bm, [(0, 0, 0), (0, 0, -.165)], [.098, .080]); o = blob('ustkol', bm, .013, mFUR, sh, 5); paint(o, lambda p, q: FUR)
    bm = bmesh.new(); tube(bm, [(0, 0, 0), (0, 0, -.15)], [.080, .088]); paw(bm, -.225); o = blob('onkol', bm, .0105, mFUR, el, 5)
    paint(o, lambda p, q: PINK if False else FUR.lerp(CREAM, ss(-.125, -.150, p.z)))
    for x, y, z, a, b in ((0, -.090, -.215, .036, .030), (-.056, -.088, -.283, .019, .020), (0, -.095, -.297, .019, .020), (.056, -.088, -.283, .019, .020)):
        bm = bmesh.new(); ell(bm, (x, y - .006, z), (a, .016, b), sub=3); new('yastik', bm, mNOSE, el)
    for x in (-.062, 0, .062):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, segments=16, radius1=.013, radius2=.002, depth=.05, cap_ends=True, matrix=TRS((x, -.052, -.352 + abs(x) * .3), (pi - .25, 0, 0))); new('tirnak', bm, mWHITE, el)
    lathe('kolluk', [(.080, -.012), (.100, -.012), (.106, -.020), (.104, -.105), (.098, -.112), (.080, -.112)], mLEATH, el, 64)
    for z in (-.036, -.088): rope('kolbag', [(.108 * cos(2 * pi * k / 16), .108 * sin(2 * pi * k / 16), z) for k in range(16)], .0085, mTHREAD, el, True)

# ---------------------------------------------------------------- BACAKLAR
for s in (-1, 1):
    hip = empty('kalca_' + ('sag' if s < 0 else 'sol'), (s * .165, 0, .42), root)
    bm = bmesh.new(); tube(bm, [(0, 0, .02), (0, 0, -.27)], [.150, .118]); ell(bm, (0, -.045, -.335), (.135, .175, .090))
    for x in (-.075, 0, .075): ell(bm, (x, -.175 + abs(x) * .35, -.352), (.052, .062, .060), sub=3)
    o = blob('bacak', bm, .013, mFUR, hip, 5)
    for v in o.data.vertices: v.co.z = max(v.co.z, -.418)
    paint(o, lambda p, q: FUR.lerp(CREAM, ss(-.235, -.260, p.z)))
    bm = bmesh.new()                                                            # sargı bezi
    for r in range(4):
        for k in range(48):
            a = 2 * pi * k / 48; ell(bm, (.142 * cos(a), .142 * sin(a) - .004, -.135 - r * .032 + .010 * sin(a + r * 2)), (.026, .026, .025), sub=2)
    blob('sargi', bm, .0075, mTHREAD, hip, 3)

# ---------------------------------------------------------------- KUYRUK
kq = empty('kuyruk_kok', (0, .27, .48), root); bm = bmesh.new()
tp = [(0, 0, 0), (-.10, .16, -.02), (-.28, .25, .06), (-.44, .26, .24), (-.48, .24, .46), (-.40, .22, .64), (-.28, .21, .68)]
import mathutils
sm = mathutils.geometry.interpolate_bezier; P = []
for i in range(len(tp) - 1):
    a, b = V(tp[i]), V(tp[i + 1]); pa = V(tp[max(0, i - 1)]); nb = V(tp[min(len(tp) - 1, i + 2)]); P += sm(a, a + (b - pa) / 6, b - (nb - a) / 6, b, 12)[:-1]
P.append(V(tp[-1]))
for i, p in enumerate(P): r = .070 + .040 * ss(0, .8, i / len(P)); ell(bm, p, (r, r, r), sub=3)
o = blob('kuyruk', bm, .013, mFUR, kq, 6)
def tcol(p, n):
    t = min(range(len(P)), key=lambda i: (P[i] - p).length_squared) / len(P); c = FUR
    for k in (.28, .44, .60): c = c.lerp(DARK, ss(.048, .036, abs(t - k)))
    return c.lerp(CREAM, ss(.76, .79, t))
paint(o, tcol)

# ---------------------------------------------------------------- poz
D = bpy.data.objects
for n in ('sag', 'sol'): D['dirsek_' + n].scale = (1.17,) * 3
D['omuz_sag'].rotation_euler = (rad(-14), rad(66), 0); D['dirsek_sag'].rotation_euler = (rad(-10), rad(82), 0)
D['omuz_sol'].rotation_euler = (rad(8), rad(-40), 0); D['dirsek_sol'].rotation_euler = (rad(-38), rad(8), 0)
D['kalca_sag'].rotation_euler = (0, rad(5), rad(-10)); D['kalca_sol'].rotation_euler = (0, rad(-5), rad(12))

# ---------------------------------------------------------------- ışık, fon, kamera
bm = bmesh.new(); prev = None
for i in range(40):
    t = i / 39; y, z = (-40 + 44 * t / .6, 0) if t < .6 else (4 + 3 * sin((t - .6) / .2 * pi / 2), 3 - 3 * cos((t - .6) / .2 * pi / 2)) if t < .8 else (7, 3 + (t - .8) * 40)
    e = [bm.verts.new((x, y, z)) for x in (-16, 16)]
    if prev: bm.faces.new((prev[0], prev[1], e[1], e[0]))
    prev = e
fon = new('fon', bm, mat('fon', C(0xF0B774), rough=.9))
def light(n, p, t, e, s, c):
    l = bpy.data.lights.new(n, 'AREA'); l.energy = e; l.size = s; l.color = c; o = bpy.data.objects.new(n, l); sc.collection.objects.link(o)
    o.location = p; o.rotation_euler = (V(t) - V(p)).to_track_quat('-Z', 'Y').to_euler()
light('ana', (-3.2, -4.2, 4.6), (0, 0, 1.1), 330, 2.2, (1, .93, .83)); light('dolgu', (4, -3.2, 2.2), (0, 0, 1.1), 90, 3.5, (.72, .88, 1)); light('kenar', (2.6, 3.4, 3.6), (0, 0, 1.3), 300, 1.6, (1, .80, .62)); light('kenar2', (-3.2, 2.6, 2.4), (0, 0, 1.2), 120, 1.6, (.6, .92, 1))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.95, .88, .8, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35
cam = bpy.data.objects.new('kamera', bpy.data.cameras.new('k')); sc.collection.objects.link(cam); sc.camera = cam
sc.render.engine = 'CYCLES'; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type == 'OPTIX'
    sc.cycles.device = 'GPU'
except Exception as e: print('GPU yok:', e)
def look(p, t, lens): cam.location = p; cam.rotation_euler = (V(t) - V(p)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
VW = {'uc_ceyrek': ((-2.7, -6.2, 2.1), (.02, 0, 1.16), 78), 'on': ((0, -6.8, 1.75), (0, 0, 1.16), 78), 'arka': ((3.6, 5.6, 2.3), (0, 0, 1.14), 78), 'oyun': ((0, -5.2, 6.6), (0, 0, .95), 78), 'yuz': ((-1.0, -4.2, 1.75), (0, 0, 1.45), 105)}
look(*VW['uc_ceyrek']); sc.render.resolution_x = 900; sc.render.resolution_y = 1050
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'Savasci_kedi.blend'))
for v in VIEWS:
    look(*VW[v]); sc.render.filepath = os.path.join(OUT, v + '.png'); bpy.ops.render.render(write_still=True)
print('BITTI', sum(len(o.data.polygons) for o in sc.objects if o.type == 'MESH'))
