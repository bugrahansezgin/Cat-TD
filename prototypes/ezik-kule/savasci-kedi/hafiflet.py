# PROTOTYPE - NOT FOR PRODUCTION
# Savaşçı kediyi oyun için hafifletir ve index.html içindeki HEROD satırına yazar.
# blender -b Savasci_kedi.blend -P hafiflet.py -- <index.html yolu>
import bpy, bmesh, sys, math, json, base64
import numpy as np
from collections import defaultdict
from mathutils import Vector as V, Matrix as M, Euler
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
HTML = sys.argv[sys.argv.index('--') + 1]
D = bpy.data.objects; HZ = 1.50
def C(h):
    f = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return V([f((h >> s & 255) / 255) for s in (16, 8, 0)])
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a))))
COL = {'parlama': 0xFFFFFF, 'murekkep': 0x2A2430, 'burun': 0xE9787A, 'teneke': 0xCBD1DA, 'pirinc': 0xF0B040, 'emaye': 0x178A84, 'atki': 0xE2452F,
       'kumas': 0x1C7F7C, 'deri': 0x8A5230, 'deri_koyu': 0x5E351F, 'iplik': 0xFFE7BE, 'dugme': 0xFFC247}
# parça adı -> üçgen bütçesi (nesne başına)
BUD = dict(kafa=5200, parlama=60, kapak=130, burun=150, agiz=70, dis=24, biyik=30, govde=300, goguslu=2000, percin=20, arma=360, arma_goz=20, solungac=24,
           kemer=200, toka=260, delik=16, ip=36, etek=110, atki=1500, omuzluk=800, damga=30, ustkol=120, onkol=1000, yastik=40, tirnak=14, kolluk=220, kolbag=110,
           bacak=700, sargi=520, kuyruk=900)
HARD = {'goguslu', 'kemer', 'toka', 'etek', 'omuzluk', 'kolluk', 'kapak', 'dis', 'tirnak'}
HEAD = {'kafa', 'goz', 'parlama', 'kapak', 'burun', 'agiz', 'dis', 'biyik'}
PIV = {'body': (0, 0, .42), 'head': (0, 0, 1.12), 'tail': (0, 0, 0), 'up': (0, 0, 0), 'fore': (0, 0, 0), 'leg': (0, 0, 0)}
dg = bpy.context.evaluated_depsgraph_get()

parts = defaultdict(list)                       # grup -> [(konum, normal, renk) köşeli üçgenler]
def tris(bm, colfn, sharp):
    """bmesh'i köşe başına konum, normal ve renkle üçgen listesine çevirir."""
    bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); out = []; lim = math.cos(math.radians(sharp))
    for f in bm.faces:
        if f.calc_area() < 1e-9: continue
        t = []
        for v in f.verts:
            n = V()
            for g in v.link_faces:
                if g.normal.dot(f.normal) >= lim: n += g.normal * g.calc_area()
            n = n.normalized() if n.length > 1e-9 else f.normal.copy()
            t.append((v.co.copy(), n, colfn(v.co, n, f)))
        out.append(t)
    return out

for o in list(bpy.context.scene.objects):
    if o.type not in ('MESH', 'CURVE') or o.name.split('.')[0] == 'fon': continue
    nm = o.name.split('.')[0]; par = o.parent.name if o.parent else ''
    if par == 'SavasciKedi': grp = 'head' if nm in HEAD else 'body'
    elif par == 'kuyruk_kok': grp = 'tail'
    elif par == 'omuz_sag': grp = 'up'
    elif par == 'dirsek_sag': grp = 'fore'
    elif par == 'kalca_sag': grp = 'leg'
    else: continue                               # sol kol ve bacak sağdakiyle aynı, oyunda iki kez kullanılır
    if nm == 'goz': continue                     # gözler aşağıda temiz kenarla yeniden kurulur
    if nm == 'dikis':
        if o.location.length > .01: continue     # kemer dikişleri oyunda görünmeyecek kadar küçük
        q = sum((v.co for v in o.data.vertices), V()) / len(o.data.vertices); bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.0095, matrix=M.Translation(q))
        bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges)
        parts[grp] += tris(bm, lambda p, n, f: C(0xFFE7BE), 180); bm.free(); continue
    src = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); names = [m.name.split('.')[0] for m in src.materials]
    kd = None
    if 'Col' in src.color_attributes:
        a = src.color_attributes['Col'].data; kd = KDTree(len(src.vertices)); cols = [V(x.color[:3]) for x in a]
        for i, v in enumerate(src.vertices): kd.insert(v.co, i)
        kd.balance()
    t = bpy.data.objects.new('gecici', src); bpy.context.scene.collection.objects.link(t); src.calc_loop_triangles()
    n0 = len(src.loop_triangles); mo = t.modifiers.new('d', 'DECIMATE'); mo.ratio = min(1, BUD[nm] / n0); mo.use_collapse_triangulate = True
    bpy.context.view_layer.update(); ev = t.evaluated_get(bpy.context.evaluated_depsgraph_get()); bm = bmesh.new(); bm.from_mesh(ev.to_mesh()); bm.transform(o.matrix_basis)
    inv = o.matrix_basis.inverted()
    if nm == 'govde': bmesh.ops.delete(bm, geom=[f for f in bm.faces if .55 < f.calc_center_median().z < .93], context='FACES')   # zırhın altında kalan kısım
    metal = V((-.45, -.6, .66)).normalized()
    def colfn(p, n, f):
        if kd:
            hits = kd.find_n(inv @ p, 3); w = [1 / (h[2] + 1e-4) for h in hits]; c = sum((cols[h[1]] * k for h, k in zip(hits, w)), V()) / sum(w)
            if nm == 'kafa':                     # kulak pembesi alna taşmasın
                s = 1 if p.x > 0 else -1; a, b = V((s * .34, .03, HZ + .30)), V((s * .575, .06, HZ + .88)); e = b - a; t = (p - a).dot(e) / e.dot(e)
                if (abs(p.x) > .2 and p.z > HZ + .2 or p.z > HZ + .29) and c[0] > c[2] * .85: c = c.lerp(C(0x79859A), ss(.34, .20, t))
            return c
        k = names[f.material_index] if f.material_index < len(names) else names[0]; c = C(COL[k])
        if k in ('teneke', 'pirinc'): d = max(0, n.dot(metal)); c = c * (.68 + .30 * max(0, n.z + .35) + .55 * d ** 6)   # metal parıltısı renge işlenir
        if k == 'emaye': c = c * (.9 + .5 * max(0, n.dot(metal)) ** 8)
        return V([min(1, x) for x in c])
    r = tris(bm, colfn, 40 if nm in HARD else 180); parts[grp] += r; print(nm, n0, '->', len(r)); bm.free(); ev.to_mesh_clear(); bpy.data.objects.remove(t)

# gözler: keskin çerçeve, yeşil iris, gözbebeği
for s in (-1, 1):
    mt = M.LocRotScale(V((s * .262, -.395, HZ + .055)), Euler((0, 0, s * .36)), V((.200, .125, .232))); nmt = mt.inverted().transposed().to_3x3()
    def disc(rings, cx, cz, rx, rz, lift, col, seg=30):
        def pt(r, k):
            a = 2 * math.pi * k / seg; x = cx + rx * r * math.cos(a); z = cz + rz * r * math.sin(a); y = -math.sqrt(max(0, 1 - x * x - z * z)); return V((x, y, z)) * lift
        for (r0, r1, band) in rings:
            for k in range(seg):
                q = [pt(r0, k), pt(r1, k), pt(r1, k + 1), pt(r0, k + 1)]
                for tr in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                    if (tr[1] - tr[0]).cross(tr[2] - tr[0]).length < 1e-8: continue
                    if (tr[1] - tr[0]).cross(tr[2] - tr[0]).dot(tr[0]) < 0: tr = (tr[0], tr[2], tr[1])
                    parts['head'].append([(mt @ p, (nmt @ p).normalized(), col(p, band)) for p in tr])
    iris = lambda p, b: C(0x2A2430) if b else C(0x9BE36A).lerp(C(0x1F9C78), ss(-.6, .7, p.z))
    disc([(0, .45, 0), (.45, .72, 0), (.72, .885, 0), (.885, .96, 1), (.96, 1, 1)], 0, 0, 1, 1, 1, iris)
    disc([(0, .5, 0), (.5, 1, 0)], -s * .06, .02, .60, .68, 1.03, lambda p, b: C(0x15131C))

# köşe gölgesi: girintiler koyulaşır, zırh ve atkı gövdeden ayrılır
rng = np.random.default_rng(3); dirs = rng.normal(size=(56, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]; dirs = [V(d) for d in dirs]
def bvh(gs):
    vs, fs = [], []
    for g in gs:
        for t in parts[g]: fs.append((len(vs), len(vs) + 1, len(vs) + 2)); vs += [c[0] for c in t]
    return BVHTree.FromPolygons(vs, fs)
occ = {'body': bvh(['body', 'head']), 'tail': bvh(['tail']), 'up': bvh(['up']), 'fore': bvh(['fore']), 'leg': bvh(['leg'])}; occ['head'] = occ['body']
def ao(tree, p, n):
    h = w = 0
    for d in dirs:
        k = d.dot(n)
        if k < .08: continue
        w += k; r = tree.ray_cast(p + n * .006, d, .32)
        if r[0] is not None: h += k * (1 - r[3] / .32)
    return 1 - .62 * h / w if w else 1

out = {}; total = 0
for g, ts in parts.items():
    idx, P, N, K, I = {}, [], [], [], []; cache = {}; pv = V(PIV[g])
    for t in ts:
        tri = []
        for p, n, c in t:
            key = (*(round(x * 5000) for x in p), *(round(x * 12) for x in n), *(round(x * 60) for x in c))
            if key not in idx:
                ck = key[:6]
                if ck not in cache: cache[ck] = ao(occ[g], p, n)
                q = p - pv; idx[key] = len(P); P.append((q.x, q.z, -q.y)); N.append((n.x, n.z, -n.y)); a = cache[ck]
                K.append([(x * 12.92 if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055) for x in (max(0, min(1, y * a)) for y in c)])
            tri.append(idx[key])
        if len(set(tri)) == 3: I += tri
    b = lambda a, t: base64.b64encode(a.astype(t).tobytes()).decode(); assert len(P) < 65536
    out[g] = [b(np.round(np.array(P) * 10000), '<i2'), b(np.round(np.array(N) * 127), 'i1'), b(np.round(np.array(K) * 255), 'u1'), b(np.array(I), '<u2')]
    total += len(I) // 3 * (2 if g in ('up', 'fore', 'leg') else 1); print(g, len(P), 'köşe', len(I) // 3, 'üçgen')
line = 'const HEROD=' + json.dumps(out, separators=(',', ':')) + ';'
L = open(HTML, encoding='utf-8', newline='').read().split('\n'); L = [x for x in L if not x.startswith('const HEROD=')]
k = next(i for i, x in enumerate(L) if x.startswith('const CATD=')); L.insert(k + 1, line)
open(HTML, 'w', encoding='utf-8', newline='').write('\n'.join(L)); print('BITTI toplam üçgen', total, 'veri KB', len(line) // 1024)
