# PROTOTYPE - NOT FOR PRODUCTION
# Blender içinde çalışır: düşman modellerinin ortak parçaları, sahnesi, dışa aktarımı ve oyun paketi.
# Eksenler modelleme sırasında: x sağ, y yukarı, z ön. P() bunu Blender'a çevirir (ön = -Y).
import bpy, bmesh, math, os, json, base64
import numpy as np
from mathutils import Vector, Matrix, Euler, noise, kdtree

OUT = r"C:\Users\bugra\my-game\prototypes\ezik-kule\modeller"


def lin(h):
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (f((h >> 16 & 255) / 255), f((h >> 8 & 255) / 255), f((h & 255) / 255), 1.0)


def P(x, y, z):
    return Vector((x, -z, y))


def sm(x, a, b):
    t = min(1, max(0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    return [a[i] + (b[i] - a[i]) * t for i in range(4)]


def ang(t):
    return math.atan2(math.sin(t), math.cos(t))


def catmull(pts, n):
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for k in range(n):
            t = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(pts[-1].copy())
    return out


def new_scene(name):
    """Aynı adlı eski deneme sahnesini boşaltıp yeniden kullanır; başka sahnelere dokunmaz."""
    sc = bpy.data.scenes.get(name) or bpy.data.scenes.new(name)
    bpy.context.window.scene = sc
    for o in list(sc.collection.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    return sc


def scene():
    return bpy.context.scene


def mesh_obj(name, bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    scene().collection.objects.link(o)
    return o


def ball(bm, c, r, scale=(1, 1, 1), sub=3, rot=None):
    res = bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    for v in res['verts']:
        q = Vector((v.co.x * scale[0], v.co.y * scale[1], v.co.z * scale[2]))
        if rot is not None:
            q.rotate(rot)
        v.co = q + c


def tube(bm, pts, r0, r1=None, sides=16, caps=True, flat=1.0, steps=10):
    """Kalınlığı değişen boru. flat: ikinci eksende basıklık (1 = yuvarlak)."""
    r1 = r0 if r1 is None else r1
    path = catmull(pts, steps)
    n = len(path)
    rings, nrm = [], None
    for j, p in enumerate(path):
        t = (path[min(j + 1, n - 1)] - path[max(j - 1, 0)]).normalized()
        nrm = t.orthogonal().normalized() if nrm is None else (nrm - t * nrm.dot(t)).normalized()
        bi = t.cross(nrm)
        r = r0 + (r1 - r0) * j / (n - 1)
        rings.append([bm.verts.new(p + nrm * math.cos(2 * math.pi * i / sides) * r + bi * math.sin(2 * math.pi * i / sides) * r * flat) for i in range(sides)])
    for a, b in zip(rings, rings[1:]):
        for i in range(sides):
            bm.faces.new((a[i], a[(i + 1) % sides], b[(i + 1) % sides], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    if caps:
        ball(bm, path[0], r0 * .99)
        ball(bm, path[-1], r1 * .99)


def rbox(bm, c, size, r, rot=None, seg=5):
    """Yuvarlatılmış kutu. c ve size: (x, y yukarı, z ön)."""
    t = bmesh.new()
    bmesh.ops.create_cube(t, size=1)
    for v in t.verts:
        v.co = Vector((v.co.x * size[0], v.co.y * size[2], v.co.z * size[1]))
    bmesh.ops.bevel(t, geom=t.edges[:], offset=min(r, min(size) * .499), segments=seg, profile=.5, affect='EDGES')
    m = bpy.data.meshes.new("t")
    if rot is not None:
        for v in t.verts:
            v.co.rotate(rot)
    for v in t.verts:
        v.co += c
    t.to_mesh(m)
    t.free()
    bm.from_mesh(m)
    bpy.data.meshes.remove(m)


def lathe(bm, prof, center=(0, 0, 0), sides=64, mod=None, rot=None):
    """prof: [(yarıçap, yükseklik)] kapalı uçlu dönel yüzey. mod(açı, y) yarıçap çarpanı."""
    rings = []
    for r, y in prof:
        ring = []
        for i in range(sides):
            a = 2 * math.pi * i / sides
            k = r * (mod(a, y) if mod else 1)
            q = P(math.sin(a) * k, y, math.cos(a) * k)
            if rot is not None:
                q.rotate(rot)
            ring.append(bm.verts.new(q + P(*center)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for i in range(sides):
            bm.faces.new((a[i], a[(i + 1) % sides], b[(i + 1) % sides], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])


def rounded_disc(r, h, b, y0=0, seg=5):
    """Kenarı yuvarlatılmış silindirin dönel profili."""
    p = [(.001, y0)]
    p += [(r - b + b * math.sin(k / seg * math.pi / 2), y0 + b - b * math.cos(k / seg * math.pi / 2)) for k in range(seg + 1)]
    p += [(r - b + b * math.cos(k / seg * math.pi / 2), y0 + h - b + b * math.sin(k / seg * math.pi / 2)) for k in range(seg + 1)]
    return p + [(.001, y0 + h)]


def remesh(o, size, smooth=0):
    """Üst üste binen parçaları tek yüzeyde kaynaştırır ve yumuşatır."""
    m = o.modifiers.new("r", 'REMESH')
    m.mode = 'VOXEL'
    m.voxel_size = size
    m.use_smooth_shade = True
    if smooth:
        s = o.modifiers.new("s", 'SMOOTH')
        s.iterations = smooth
        s.factor = .6
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    mats = list(o.data.materials)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    o.modifiers.clear()
    o.data = me
    if not me.materials:
        for x in mats:
            me.materials.append(x)


def material(name, color, rough=.45, attr=None, bump=0, bscale=28, metal=0, extra=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = color
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    for k, v in (extra or {}).items():
        b.inputs[k].default_value = v
    if attr:
        a = nt.nodes.new('ShaderNodeAttribute')
        a.attribute_name = attr
        nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    if bump:
        tc = nt.nodes.new('ShaderNodeTexCoord')
        no = nt.nodes.new('ShaderNodeTexNoise')
        no.inputs['Scale'].default_value = bscale
        bp = nt.nodes.new('ShaderNodeBump')
        bp.inputs['Strength'].default_value = bump
        bp.inputs['Distance'].default_value = .03
        nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
        nt.links.new(no.outputs['Fac'], bp.inputs['Height'])
        nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def part(name, bm, mat, rs=0, it=0, low=None):
    """low: oyun paketindeki üçgen hedefi."""
    o = mesh_obj(name, bm)
    o.data.materials.append(mat)
    if rs:
        remesh(o, rs, it)
    for p in o.data.polygons:
        p.use_smooth = True
    if low:
        o["low"] = low
    return o


def paint(o, fn):
    """fn(x, y, z) -> doğrusal renk; köşe rengi olarak yazar."""
    me = o.data
    col = me.color_attributes.get("Col") or me.color_attributes.new("Col", 'FLOAT_COLOR', 'POINT')
    for v in me.vertices:
        col.data[v.index].color = fn(v.co.x, v.co.z, -v.co.y)


class Body:
    """Bütün oyuncak düşmanların ortak dönel gövdesi: profil, oluk, yanak, kaş arası kırışık."""

    def __init__(self, prof, grooves=0, depth=.055, cheek=.055, cheek_y=1.6, cheek_a=.62, cheek_w=(.32, .19), frown_y=2.02, frown=.024, face=(1.3, 1.5, 2.15, 2.45), extra=None):
        self.pp = catmull([Vector(p) for p in prof], 12)
        self.__dict__.update(grooves=grooves, depth=depth, cheek=cheek, cheek_y=cheek_y, cheek_a=cheek_a, cheek_w=cheek_w, frown_y=frown_y, frown=frown, face=face, extra=extra)
        self.y0, self.y1 = prof[0][1], prof[-1][1]

    def radius(self, y):
        for a, b in zip(self.pp, self.pp[1:]):
            if y <= b.y:
                return a.x + (b.x - a.x) * min(1, max(0, (y - a.y) / ((b.y - a.y) or 1)))
        return .01

    def groove(self, th, y):
        if not self.grooves:
            return 0
        g = (1 - abs(math.sin((th * self.grooves + math.pi) / 2))) ** 4
        f = self.face
        return g * (1 - (1 - sm(abs(ang(th)), .45, .8)) * sm(y, f[0], f[1]) * (1 - sm(y, f[2], f[3])))

    def r(self, th, y):
        a = ang(th)
        c = self.cheek * math.exp(-((abs(a) - self.cheek_a) / self.cheek_w[0]) ** 2 - ((y - self.cheek_y) / self.cheek_w[1]) ** 2)
        f = self.frown * (math.exp(-((abs(a) - .085) / .05) ** 2) - .6 * math.exp(-(a / .04) ** 2)) * math.exp(-((y - self.frown_y) / .12) ** 2)
        return self.radius(y) * (1 - self.depth * self.groove(th, y)) + c - f + (self.extra(a, y) if self.extra else 0)

    def surf(self, th, y, lift=0):
        r = self.r(th, y) + lift
        return P(math.sin(th) * r, y, math.cos(th) * r)

    def add(self, bm, W=200, H=140):
        rows = [[bm.verts.new(self.surf(i / W * 2 * math.pi, self.y0 + (self.y1 - self.y0) * j / H)) for i in range(W)] for j in range(H + 1)]
        for a, b in zip(rows, rows[1:]):
            for i in range(W):
                bm.faces.new((a[i], a[(i + 1) % W], b[(i + 1) % W], b[i]))
        bm.faces.new(rows[0][::-1])
        bm.faces.new(rows[-1])


def arm(bm, d, sh=(.46, 1.18, 0), k=1.0, dx=0, dy=0, dz=0):
    """Omuzdan aşağı kıvrılan tombul kol ve dört parmaklı el."""
    X = lambda x, y, z: P(d * (x + dx), y + dy, z + dz)
    tube(bm, [P(d * sh[0], sh[1], sh[2]), X(.74, 1.06, .02), X(.91, .85, .08)], .17 * k, .135 * k)
    ball(bm, X(.94, .78, .10), .155 * k, (.95, .85, 1.05))
    for x, z, l in ((-.09, .09, .9), (.01, .15, 1), (.11, .11, .95)):
        tube(bm, [X(.94 + x * .5, .77, .09 + z * .4), X(.97 + x * k, .67, .10 + z), X(.98 + x * 1.15 * k, .76 - .18 * l * k, .09 + z)], .06 * k, .045 * k)
    tube(bm, [X(.89, .81, .15), X(.82, .72, .24), X(.81, .64, .25)], .06 * k, .046 * k)


def leg(bm, d, x=.29, top=.5, k=1.0):
    tube(bm, [P(d * x, top, 0), P(d * (x + .03), .14, .03)], .2 * k, .175 * k)
    ball(bm, P(d * (x + .04), .11, .09), .2 * k, (1, 1.2, .58))
    for q in (-.1, 0, .1):
        ball(bm, P(d * (x + .04) + q * k, .07, .09 + .22 * k - abs(q) * .3), .066 * k, (1, 1.15, .95))


def eye_black(center, th, r=.17, tilt=0, glints=True, sy=1.04):
    n = Vector((math.sin(th), -math.cos(th), 0))
    side = Vector((math.cos(th), math.sin(th), 0))
    bm = bmesh.new()
    ball(bm, Vector(), r, (1, .72, sy), 5)
    e = part("goz", bm, MAT['black'], low=110)
    e.location = center
    e.rotation_euler = (tilt, 0, th)
    if glints:
        for q, x, y in ((.16, -.32, .38), (.07, .3, -.32)):
            bm = bmesh.new()
            ball(bm, Vector(), r * q, (1, .4, 1), 2)
            g = part("parilti", bm, MAT['white'], low=16)
            g.location = center + side * x * r + n * (r * .72 * math.sqrt(1 - x * x - (y / sy) ** 2) + .003) + Vector((0, 0, y * r))
            g.rotation_euler.z = th
    return e


def brow(points, mat, r0=.062, r1=.08, flat=1.0):
    """points içten dışa, yüzey üstünde noktalar."""
    bm = bmesh.new()
    tube(bm, points, r0, r1, flat=flat, caps=False)
    return part("kas", bm, mat, .012, 8, low=90)


def mouth(points, mat, r=.018):
    bm = bmesh.new()
    tube(bm, points, r, r, 10)
    return part("agiz", bm, mat, low=70)


def init_mats():
    global MAT
    MAT = {
        'black': material("goz", lin(0x070707), .06),
        'white': material("parilti", lin(0xffffff), .3, extra={"Emission Color": (1, 1, 1, 1), "Emission Strength": 1}),
        'brow': material("kas", lin(0x5c3a28), .45, bump=.2),
    }
    return MAT


def stage(target=1.55, dist=8.9, az=25, height=2.75):
    """Gri stüdyo fonu, iki yumuşak ışık, görsellerle aynı açıdan bakan kamera."""
    sc = scene()
    a = math.radians(az)
    prof = [(-30, 0), (4, 0)] + [(4 + 6 * math.sin(i / 12 * math.pi / 2), 6 - 6 * math.cos(i / 12 * math.pi / 2)) for i in range(1, 13)] + [(10, 40)]
    V, F = [], []
    for d, z in prof:
        for s in (-40, 40):
            V.append((-math.sin(a) * d + math.cos(a) * s, math.cos(a) * d + math.sin(a) * s, z))
    for i in range(len(prof) - 1):
        F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new("zemin")
    me.from_pydata(V, [], F)
    me.materials.append(material("zemin", lin(0xe4e4e2), .9))
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new("zemin", me)
    o["fon"] = 1
    sc.collection.objects.link(o)
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = lin(0xe4e4e2)
    bg.inputs["Strength"].default_value = .8
    for pos, en, size, col in (((-3.5, -4, 5.5), 210, 3, (1, .96, .9)), ((4, 2, 3.5), 90, 2, (.88, .92, 1))):
        l = bpy.data.lights.new("isik", 'AREA')
        l.energy, l.size, l.color = en, size, col
        q = bpy.data.objects.new("isik", l)
        sc.collection.objects.link(q)
        q.location = pos
        q.rotation_euler = (Vector((0, 0, 1.5)) - q.location).to_track_quat('-Z', 'Y').to_euler()
    cam = bpy.data.cameras.new("kamera")
    cam.lens = 85
    co = bpy.data.objects.new("kamera", cam)
    sc.collection.objects.link(co)
    sc.camera = co
    co.location = Vector((math.sin(a) * dist, -math.cos(a) * dist, height))
    co.rotation_euler = (Vector((0, 0, target)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    sc.render.engine = 'CYCLES'
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = 800
    sc.view_settings.view_transform = 'Standard'


def render(name):
    sc = scene()
    sc.render.filepath = os.path.join(OUT, name + "_render.png")
    bpy.ops.render.render(write_still=True)


def parts():
    return [o for o in scene().collection.objects if o.type == 'MESH' and not o.get("fon") and o.name != "zemin"]


def tri_count(me):
    me.calc_loop_triangles()
    return len(me.loop_triangles)


def refine(o, me, L):
    """Hafif ağda renk sınırından geçen kenarları L boyuna inene dek böler; desenler köşe renginde de net kalır."""
    from mathutils.bvhtree import BVHTree
    hi = o.data
    col = hi.color_attributes["Col"].data
    kd = kdtree.KDTree(len(hi.vertices))
    for v in hi.vertices:
        kd.insert(v.co, v.index)
    kd.balance()
    tree = BVHTree.FromPolygons([v.co for v in hi.vertices], [q.vertices[:] for q in hi.polygons])
    memo = {}

    def at(co):
        k = kd.find(co)[1]
        if k not in memo:
            memo[k] = [max(0, x) ** (1 / 2.2) for x in col[k].color[:3]]
        return memo[k]

    diff = lambda a, b: max(abs(x - y) for x, y in zip(a, b))
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    for _ in range(40):
        cut = []
        for e in bm.edges:
            n = e.calc_length()
            if n > L:
                a, b, c = at(e.verts[0].co), at(e.verts[1].co), at((e.verts[0].co + e.verts[1].co) / 2)
                if max(diff(a, b), diff(a, c), diff(b, c)) > .1:
                    cut.append((n, e))
        if not cut:
            break
        # her üçgen bir turda bir kez, en uzun kenarından bölünür
        used, cut = set(), sorted(cut, key=lambda q: -q[0])
        for n, e in cut:
            fs = list(e.link_faces)
            if any(f in used for f in fs):
                continue
            mid = (e.verts[0].co + e.verts[1].co) / 2
            tips = [next(v for v in f.verts if v not in e.verts) for f in fs]
            used.update(fs)
            v = bmesh.utils.edge_split(e, e.verts[0], .5)[1]
            q = tree.find_nearest(mid)
            v.co = q[0] if q[0] and q[3] < .02 else mid
            for t in tips:
                f = next((f for f in v.link_faces if t in f.verts), None)
                if f:
                    r = bmesh.utils.face_split(f, v, t)
                    used.update((f, r[0]))
    bm.to_mesh(me)
    bm.free()
    return me


def low_mesh(o, target):
    n = tri_count(o.data)
    if n <= target:
        return o.data.copy()
    m = o.modifiers.new("hafif", 'DECIMATE')
    m.ratio = target / n
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    o.modifiers.remove(m)
    return refine(o, me, o["sinir"]) if o.get("sinir") else me


def pack(name, scale, lows=None, default=300, gain=1.0, only=None, skip=(), pivot=(0, 0, 0)):
    """Modeli tek, hafif geometriye indirir; oyundaki HEROD biçiminde (int16, int8, sRGB bayt, uint16) yazar."""
    bpy.context.view_layer.update()
    Ps, Ns, Ks, Is, off = [], [], [], [], 0
    rep = {}
    for o in parts():
        base = o.name.split('.')[0]
        if base in skip or (only and base not in only):
            continue
        target = (lows or {}).get(base) or o.get("low") or default
        hi = o.data
        lo = low_mesh(o, target)
        kd = kdtree.KDTree(len(hi.vertices))
        for v in hi.vertices:
            kd.insert(v.co, v.index)
        kd.balance()
        col = hi.color_attributes.get("Col")
        flat = tuple(o.data.materials[0].diffuse_color) if o.data.materials else (1, 1, 1, 1)
        nm = o.matrix_world.to_3x3().inverted().transposed()
        for v in lo.vertices:
            i = kd.find(v.co)[1]
            q = o.matrix_world @ v.co
            n = (nm @ hi.vertices[i].normal).normalized()
            c = col.data[i].color if col else flat
            Ps += [(q.x - pivot[0]) * scale, (q.z - pivot[1]) * scale, (-q.y - pivot[2]) * scale]
            Ns += [n.x, n.z, -n.y]
            c = [min(1, q * gain) for q in c[:3]]
            Ks += [max(0, min(1, (x * 12.92 if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055))) for x in c[:3]]
        lo.calc_loop_triangles()
        for t in lo.loop_triangles:
            Is += [off + i for i in t.vertices]
        rep[base] = rep.get(base, 0) + len(lo.loop_triangles)
        off += len(lo.vertices)
        bpy.data.meshes.remove(lo)
    assert off < 65536 and max(map(abs, Ps)) < 3.27, (off, max(map(abs, Ps)))
    b = lambda a, t: base64.b64encode(np.array(a).astype(t).tobytes()).decode()
    data = [b(np.round(np.array(Ps) * 10000), '<i2'), b(np.round(np.array(Ns) * 127), 'i1'), b(np.round(np.array(Ks) * 255), 'u1'), b(Is, '<u2')]
    with open(os.path.join(OUT, name + "_paket.json"), "w") as f:
        json.dump(data, f)
    return {"tris": len(Is) // 3, "kb": sum(map(len, data)) // 1024, "parts": rep, "y": [min(Ps[1::3]), max(Ps[1::3])], "x": [min(Ps[0::3]), max(Ps[0::3])]}


def save(name):
    """Her model kendi .blend dosyasına yalnız kendi sahnesiyle yazılır."""
    bpy.data.libraries.write(os.path.join(OUT, name + ".blend"), {scene()}, fake_user=True)


def export_glb(name, k=3):
    """Paylaşılabilir GLB: oyun paketinden k kat ayrıntılı."""
    ps = parts()
    bpy.ops.object.select_all(action='DESELECT')
    for o in ps:
        o.select_set(True)
        n = tri_count(o.data)
        t = (o.get("low") or 300) * k
        if n > t:
            o.modifiers.new("hafif", 'DECIMATE').ratio = t / n
    bpy.context.view_layer.objects.active = ps[0]
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, name + ".glb"), use_selection=True, use_active_scene=True, export_apply=True)
    for o in ps:
        m = o.modifiers.get("hafif")
        if m:
            o.modifiers.remove(m)
    bpy.ops.object.select_all(action='DESELECT')
