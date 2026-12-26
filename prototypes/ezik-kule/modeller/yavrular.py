# PROTOTYPE - NOT FOR PRODUCTION
# Blender içinde, ortak.py'den sonra çalışır: altı yavru kedi tek gövdeyi paylaşır, renk ve desenleri ayrıdır.
# Kafa, gövde, kuyruk ve dört bacak ayrı parçadır (oyunda eklemlerinden oynayacak).
# Eksenler: x sağ, y yukarı, z ön.

CATS = {
    'portakal_kedi': dict(fur=0xee9a3a, dark=0xd06c28, belly=0xf2e2c0, brow=0x7a4229, iris=0xf2c62e, stripes=1, nose_up=.33),
    'tarcin': dict(fur=0xa54a2b, dark=0x4c2f25, belly=0xf0dcb4, brow=0x4e2b22, iris=0xf2c62e, claw=0x1d0f0a, paw=0x4c2f25, tip=0x4c2f25, ear_tip=0x4c2f25),
    'pamuk': dict(fur=0xf6f3ee, dark=0xf6f3ee, belly=0xf6f3ee, brow=0xa89b91, iris=0x86cde0, tuft=1),
    'komur': dict(fur=0x3b3a39, dark=0x3b3a39, belly=0xa29d97, brow=0x262020, iris=0xf6cf1e, whisker=0xb9b4ad, claw=0x100f0f, paw=0x3b3a39, tip=0x3b3a39, grumpy=1),
    'benek': dict(fur=0xdfb070, dark=0x6e4027, belly=0xf2e2c0, brow=0x552f20, iris=0xf2c62e, spots=1),
    'findik': dict(fur=0x633722, dark=0x633722, belly=0xf0dcb4, brow=0x43231a, iris=0xf2c62e, tip=0x633722, fold=1),
}
HC = (0, 1.95, .53)  # kafa merkezi
KAFA = .9  # kafa boyu
KAS = 1.1  # kaş boyu (kafa küçülse de bu oranda büyük kalır)


def head_r(y):
    """Kafanın verilen yükseklikteki genişlik oranı (0-1)."""
    t = (y - HC[1]) / (.90 if y > HC[1] else .82)
    return max(0, 1 - min(1, abs(t)) ** 2.3) ** (1 / 2.1)


def hs(th, y, lift=0):
    k = head_r(y)
    return P(math.sin(th) * (1.0 * k + lift), y, HC[2] + math.cos(th) * (.88 * k + lift))


def shape(x, y, z):
    """Topu kedi kafasına çevirir: köşeleri dolgun, yanakları geniş, tepesi basık; sonra KAFA kadar küçültür."""
    u, w = y - HC[1], z - HC[2]
    r = math.hypot(x, w / .88)
    if r > 1e-6:
        f = 1 + .8 * (((abs(x) / r) ** 2.6 + (abs(w / .88) / r) ** 2.6) ** (-1 / 2.6) - 1)
        x, w = x * f, w * f
    if w > 0:
        w += .05 * math.exp(-(x / .3) ** 2 - ((y - 1.6) / .25) ** 2)
    else:
        w *= .93
    u = u * .92 - .05 * math.exp(-(x / .35) ** 2) * sm(y, 2.5, 2.85)
    x *= 1 + .08 * math.exp(-((y - 1.62) / .32) ** 2) - .07 * sm(y, 2.1, 2.6)
    return x * KAFA, 1.13 + (u + .82 * .92) * KAFA, .45 + (HC[2] + w - .45) * KAFA


def shape_parts(ps):
    bpy.context.view_layer.update()
    for o in ps:
        o.data.transform(o.matrix_basis)
        o.matrix_basis.identity()
        for v in o.data.vertices:
            v.co = P(*shape(v.co.x, v.co.z, -v.co.y))
        o.data.update()


def head_n(th):
    return Vector((math.sin(th), -math.cos(th), 0))


EB, ET, EV = Vector((.63, 2.44)), Vector((.90, 3.11)), Vector((.72, -.69))
FA, FB, FC = Vector((.62, 2.97)), Vector((1.03, 2.72)), Vector((.90, 2.58))  # kıvrık kulak: sırt çizgisi ve sarkan uç


def ear_w(s):
    return .445 * max(0, 1 - max(0, s) ** 1.9) ** .68


def flap_pts(n=12):
    """Kıvrık kulağın öne sarkan üçgen ucu."""
    out = []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            a, b = i / n, j / n
            c = max(0, 1 - a - b)
            q = FA * a + FB * b + FC * c
            out.append(P(q.x, q.y, HC[2] - .13 + .17 * c ** .7))
    return out


def ear(bm, d, fold=False):
    n = Vector((d * .34, -.94, 0))
    v = Vector((EV.x * d, 0, EV.y))
    rings, S = [], 40
    for j in range(S + 1):
        s = -.12 + 1.12 * j / S
        q = EB + (ET - EB) * s
        w, t = ear_w(s) + .02, .17 * (1 - max(0, s)) + .085
        ring = []
        for i in range(36):
            k = P(d * q.x, q.y, HC[2] - .22) + v * math.cos(2 * math.pi * i / 36) * w + n * math.sin(2 * math.pi * i / 36) * t
            if fold:
                k.z = min(k.z, FA.y + (FB.y - FA.y) * (d * k.x - FA.x) / (FB.x - FA.x))
            ring.append(bm.verts.new(k))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for i in range(36):
            bm.faces.new((a[i], a[(i + 1) % 36], b[(i + 1) % 36], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    if fold:
        for q in flap_pts():
            ball(bm, q, .066, sub=2)
        tube(bm, [P(FA.x, FA.y - .02, HC[2] - .2), P((FA.x + FB.x) / 2, (FA.y + FB.y) / 2 - .01, HC[2] - .19), P(FB.x, FB.y - .02, HC[2] - .2)], .095)


def ear_inner(d, x, y, z, fold):
    """Kulak içi: 0 dış, 1 pembe (yalnız renk)."""
    if y < 2.2 or z < HC[2] - .24:
        return 0
    u, q = ET - EB, Vector((d * x, y)) - EB
    det = u.x * EV.y - u.y * EV.x
    s, t = (q.x * EV.y - q.y * EV.x) / det, (u.x * q.y - u.y * q.x) / det
    if s < -.35 or s > .86:
        return 0
    rho = math.hypot(x, (z - HC[2]) / .88) / max(.05, head_r(y))
    k = sm(rho, 1.03, 1.07) * sm(ear_w(s) - .085 - abs(t - .012), 0, .035) * (1 - sm(s, .78, .84)) * sm(z, HC[2] - .22, HC[2] - .17)
    if fold and k:
        k *= 1 - sm(y, FA.y + (FB.y - FA.y) * (d * x - FA.x) / (FB.x - FA.x) - .14, FA.y + (FB.y - FA.y) * (d * x - FA.x) / (FB.x - FA.x) - .11)
        p = P(d * x, y, z)
        k *= sm(min((p - f).length for f in FLAP), .085, .10)
    return k


FLAP = flap_pts()


def decal(bm, cx, cy, rx, up, down, lift, clip=None):
    """Yüze yapışık, keskin kenarlı yassı parça (ağız, dil)."""
    def z(x, y):
        k = head_r(y)
        return HC[2] + .88 * math.sqrt(max(0, k * k - x * x))
    R, A = 8, 48
    rows = []
    for r in range(R + 1):
        row = []
        for i in range(A):
            a = 2 * math.pi * i / A
            x, y = cx + rx * r / R * math.cos(a), cy + (up if math.sin(a) > 0 else down) * r / R * math.sin(a)
            if clip:
                e = math.hypot(x / clip[0], (y - clip[1]) / clip[2])
                if y < clip[1] and e > 1:
                    x, y = x / e, clip[1] + (y - clip[1]) / e
            row.append(bm.verts.new(P(x, y, z(x, y) + lift)))
        rows.append(row)
    rows.append([bm.verts.new(v.co + Vector((0, .05, 0))) for v in rows[-1]])
    for a, b in zip(rows[1:], rows[2:]):
        for i in range(A):
            bm.faces.new((a[i], a[(i + 1) % A], b[(i + 1) % A], b[i]))
    bm.faces.new(rows[1])
    bm.faces.new(rows[-1][::-1])
    for v in rows[0]:
        bm.verts.remove(v)


def cat_head(c, m):
    once = set(parts())
    fold, grumpy = c.get('fold'), c.get('grumpy')
    fur, dark, belly = lin(c['fur']), lin(c['dark']), lin(c['belly'])
    bm = bmesh.new()
    W, H = 160, 100
    rows = [[bm.verts.new(hs(2 * math.pi * i / W, HC[1] - .82 * math.cos(math.pi * j / H) if j < H / 2 else HC[1] - .90 * math.cos(math.pi * j / H), .002)) for i in range(W)] for j in range(H + 1)]
    for a, b in zip(rows, rows[1:]):
        for i in range(W):
            bm.faces.new((a[i], a[(i + 1) % W], b[(i + 1) % W], b[i]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    for d in (-1, 1):
        ear(bm, d, fold and d > 0)
    if c.get('tuft'):
        for a, b, e, r in (((.10, 2.74, .42), (-.06, 2.90, .62), (-.24, 2.80, .80), .10), ((.12, 2.74, .5), (.06, 2.84, .78), (-.06, 2.66, 1.0), .10), ((.14, 2.76, .3), (.10, 2.96, .36), (-.02, 3.06, .46), .085), ((.16, 2.74, .62), (.17, 2.78, .82), (.14, 2.64, .98), .075)):
            tube(bm, [P(*a), P(*b), P(*e)], r * .7, r)
    o = part("kafa", bm, m['fur'], .018, 5, low=2800)
    old = [(v.co.x, v.co.z, -v.co.y) for v in o.data.vertices]
    col = o.data.color_attributes.new("Col", 'FLOAT_COLOR', 'POINT')
    pink, blush = lin(0xf0958c), lin(0xf3a79c)
    for v, (x, y, z) in zip(o.data.vertices, old):
        zz = z - HC[2]
        th = math.atan2(x, zz / .88)
        a = abs(th)
        q = [k * (1 + .05 * noise.noise(P(x, y, z) * 3)) for k in fur]
        ear_z = y > 2.3 and abs(x) > .36 and math.hypot(x, zz / .88) > 1.03 * head_r(y)
        if c.get('ear_tip') and ear_z:
            q = mix(q, lin(c['ear_tip']), sm(y + .25 * (abs(x) - .8), 2.76, 2.79))
        if c.get('stripes') or c.get('spots'):
            for cx, y0, w0 in ((0, 2.36, .098), (-.25, 2.46, .075), (.25, 2.46, .075)):
                w = w0 * math.sqrt(min(1, max(0, (y - y0) / .24)))
                q = mix(q, dark, sm(w - abs(x - cx * (1 + .25 * (2.8 - y))), -.011, .011)) if y > y0 and not ear_z else q
            for yc, h in ((1.97, .078),) if c.get('stripes') else ():
                t = (a - 1.02) / 1.1
                if 0 < t < 1:
                    q = mix(q, dark, sm(h * math.sqrt(math.sin(math.pi * t ** .8)) - abs(y - yc - .10 * (t - .5)), -.011, .011))
        if c.get('spots'):
            q = mix(q, dark, 1 - sm(math.hypot((x - .50) / .41, (y - 1.93) / .43), .985, 1.015)) if zz > 0 and not ear_z else q
        # açık renkli ağız çevresi
        top = 1.645 + .035 * sm(a, .45, .8) + c.get('nose_up', .19) * (math.exp(-(a / .17) ** 2) if c.get('nose_up') else math.exp(-(a / .21) ** 4)) + .03 * math.exp(-(a / .35) ** 2) - 3.0 * max(0, a - .92) ** 2
        top += .008 * noise.noise(Vector((th * 26, y * 4, 0)))
        soft = .05 * math.exp(-(a / .25) ** 2) if c.get('nose_up') else 0
        if a < 1.5:
            q = mix(q, belly, 1 - sm(y, top - .008 - soft, top + .008 + soft))
        b = math.hypot((a - .72) / .165, (y - 1.51) / .11)
        if zz > 0:
            q = mix(q, blush, .92 * (1 - sm(b, .94, 1.06)))
        # kulak içi
        d = 1 if x > 0 else -1
        k = ear_inner(d, x, y, z, fold and d > 0)
        if k:
            q = mix(q, pink, k)
        col.data[v.index].color = (*q[:3], 1)
    # yüz parçaları
    for d in (-1, 1):
        th = d * .50
        n, side = head_n(th), Vector((math.cos(th), math.sin(th), 0))
        p = hs(th, 1.90)
        for nm, r, sy, dep, off, mat, low in (("goz_cerceve", .238, 1.12, .05, 0, m['rim'], 260), ("goz_renk", .218, 1.12, .10, -.004, m['iris'], 260), ("goz_bebek", .178, 1.13, .062, .046, m['black'], 260)):
            bm = bmesh.new()
            ball(bm, Vector(), 1, (r, dep, r * sy), 5)
            e = part(nm, bm, mat, low=low)
            e.location = p + n * off + (side * (-d * .018) if nm == "goz_bebek" else Vector())
            e.rotation_euler.z = th
        for gx, gy, gr in ((.045, .085, .036),):
            bm = bmesh.new()
            ball(bm, Vector(), gr, (1, .4, 1.05), 3)
            g = part("parilti", bm, m['white'], low=40)
            g.location = p + side * gx + Vector((0, 0, gy)) + n * (.046 + .062 * math.sqrt(1 - ((gx + d * .018) / .178) ** 2 - (gy / .201) ** 2) - .002)
            g.rotation_euler.z = th
        if grumpy:
            pts = [hs(d * t, y, .012) for t, y in ((.25, 2.215), (.34, 2.25), (.45, 2.31))]
        else:
            pts = [hs(d * t, y, .012) for t, y in ((.35, 2.335), (.42, 2.352), (.49, 2.345), (.55, 2.318))]
        k, mid = KAS / KAFA, sum(pts, Vector()) / len(pts)
        pts = [mid + (q - mid) * k for q in pts]
        bm = bmesh.new()
        tube(bm, pts, .036 * k, .036 * k, 14)
        part("kas", bm, m['brow'], .008, 4, low=90)
    bm = bmesh.new()
    for d in (-1, 1):
        for y, dy in ((1.74, .07), (1.62, .0), (1.50, -.07)):
            tube(bm, [hs(d * .98, y, -.03), hs(d * 1.2, y + dy * .45, .035), hs(d * 1.44, y + dy, .16)], .042, .020, 6, caps=False, steps=3)
    part("biyik", bm, m['whisker'], low=480)
    bm = bmesh.new()
    zf = HC[2] + .935
    for x in (-.05, .05):
        ball(bm, P(x, 1.705, zf), .062, (1.05, .8, .74))
    ball(bm, P(0, 1.70, zf + .005), .06, (1, .8, .75))
    ball(bm, P(0, 1.66, zf + .005), .05, (1, .75, .9))
    part("burun", bm, m['nose'], .009, 14, low=150)
    bm = bmesh.new()
    for d in (-1, 1):
        ball(bm, P(d * .118, 1.585, HC[2] + .795), .165, (1, .85, .86), 4)
    part("agiz_ustu", bm, m['muzzle'], .012, 5, low=300)
    if grumpy:
        bm = bmesh.new()
        zf = lambda x: HC[2] + .885 - 1.0 * x * x
        tube(bm, [P(-.12, 1.44, zf(.12) - .02), P(-.05, 1.485, zf(.05) + .005), P(0, 1.525, zf(0)), P(.05, 1.485, zf(.05) + .005), P(.12, 1.44, zf(.12) - .02)], .012, sides=10)
        part("agiz", bm, m['line'], low=90)
    else:
        bm = bmesh.new()
        decal(bm, 0, 1.50, .152, .03, .185, .006)
        part("agiz", bm, m['maw'], low=200)
        bm = bmesh.new()
        decal(bm, 0, 1.345, .105, .062, .05, .012, (.140, 1.50, .172))
        part("dil", bm, m['tongue'], low=160)
    shape_parts([q for q in parts() if q not in once])
    return o


def cat_body(c, m):
    fur, dark, belly = lin(c['fur']), lin(c['dark']), lin(c['belly'])
    bm = bmesh.new()
    e = 2.5
    f = lambda v: math.copysign(abs(v) ** (2 / e), v)
    W, H = 120, 80
    rows = []
    for j in range(H + 1):
        p = -math.pi / 2 + math.pi * j / H
        rows.append([bm.verts.new(P(f(math.cos(p)) * f(math.sin(2 * math.pi * i / W)) * (.60 + .02 * math.sin(p)), .89 + f(math.sin(p)) * .48, f(math.cos(p)) * f(math.cos(2 * math.pi * i / W)) * .88)) for i in range(W)])
    for a, b in zip(rows, rows[1:]):
        for i in range(W):
            bm.faces.new((a[i], a[(i + 1) % W], b[(i + 1) % W], b[i]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    ball(bm, P(0, .95, .52), .42, (1.05, .98, 1.05), 4)
    for d in (-1, 1):
        ball(bm, P(d * .32, .68, -.52), .34, (.93, .98, 1.12), 4)
        ball(bm, P(d * .30, .80, .47), .30, (.95, .85, 1.2), 4)
    o = part("govde", bm, m['fur'], .02, 14, low=1100)

    def fn(x, y, z):
        q = [k * (1 + .05 * noise.noise(P(x, y, z) * 3)) for k in fur]
        if c.get('stripes'):
            for zc in (-.12, -.47):
                w = .088 * math.sqrt(min(1, max(0, (y - .86) / .30)))
                q = mix(q, dark, sm(w - abs(z - zc), -.011, .011)) if y > .86 else q
        if c.get('spots'):
            for px, py, pz, r in ((.10, 1.36, -.28, .20), (.56, 1.12, -.12, .165), (.56, .98, -.66, .18), (-.52, 1.15, -.30, .19), (-.50, .92, -.74, .16), (-.16, 1.34, -.70, .15)):
                q = mix(q, dark, 1 - sm(math.dist((x, y * .82, z), (px, py * .82, pz)), r - .008, r + .008))
        zig = .012 * math.sin(y * 21)
        chest = sm(z - .10 * sm(.95 - y, 0, .4) + .2 * sm(.40 - abs(x), 0, .15) - .74 + zig, -.01, .01) * sm(.42 - abs(x) + zig, -.01, .01)
        under = (1 - sm(abs(x), .33, .36) * sm(-z, .05, .2)) * (1 - sm(y + .01 * noise.noise(P(x, 0, z) * 14), .525, .545))
        return (*mix(q, belly, max(chest, under))[:3], 1)
    paint(o, fn)
    return o


TAIL = [(0, 1.10, -.72), (0, 1.16, -.95), (0, 1.32, -1.13), (0, 1.55, -1.19), (.01, 1.75, -1.21), (.02, 1.88, -1.27)]


def cat_tail(c, m):
    fur, dark, belly = lin(c['fur']), lin(c['dark']), lin(c['belly'])
    bm = bmesh.new()
    tube(bm, [P(*q) for q in TAIL], .145, .165, 32)
    o = part("kuyruk", bm, m['fur'], .018, 5, low=420)
    path = catmull([P(*q) for q in TAIL], 12)
    L = len(path) - 1

    def fn(x, y, z):
        p = P(x, y, z)
        t = min(range(L + 1), key=lambda i: (path[i] - p).length_squared)
        i = min(max(t, 1), L - 1)
        ax = (path[i + 1] - path[i - 1]).normalized()
        t = (t + (p - path[t]).dot(ax) / (path[i + 1] - path[i]).length) / L
        q = list(fur)
        a = math.atan2(x, z + 1.2)
        if c.get('stripes'):
            q = mix(q, dark, sm(t, .40, .415) * (1 - sm(t, .565, .58)))
        if c.get('spots'):
            q = mix(q, dark, 1 - sm(math.dist((x, y, z), (.12, 1.44, -1.07)), .115, .13))
        zig = .022 * math.sin(a * 5)
        return (*mix(q, lin(c.get('tip', c['belly'])), sm(t + zig, .735, .755))[:3], 1)
    paint(o, fn)


SINIR = .05  # renk sınırındaki en uzun üçgen kenarı
LEGS = {"on": (.35, .46), "arka": (.37, -.60)}


def cat_leg(c, m, kind, d):
    x0, z0 = LEGS[kind]
    fur, dark = lin(c['fur']), lin(c['dark'])
    paw = lin(c.get('paw', c['belly']))
    bm = bmesh.new()
    top = .78 if kind == "on" else .62
    tube(bm, [P(d * x0, top, z0 + (.03 if kind == "on" else .02)), P(d * x0, .42, z0 + (.01 if kind == "on" else -.05)), P(d * x0, .16, z0)], .205, .185, 28)
    ball(bm, P(d * x0, .125, z0 + .06), .215, (1.02, 1.16, .60), 4)
    for q in (-.15, -.052, .052, .15):
        ball(bm, P(d * x0 + q, .12, z0 + .20 - q * q * 2.6), .088, (.86, 1.05, 1.12), 3)
    o = part("bacak_%s_%s" % (kind, "sag" if d > 0 else "sol"), bm, m['fur'], .014, 4, low=420)
    for v in o.data.vertices:
        v.co.z = max(v.co.z, .004)

    def fn(x, y, z):
        q = list(fur)
        if kind == "on" and c.get('stripes'):
            a = math.atan2(d * x - x0, z - z0)
            t = (a - .1) / 2.4
            if 0 < t < 1:
                q = mix(q, dark, sm(.078 * math.sqrt(math.sin(math.pi * t ** .7)) - abs(y - .44 - .03 * t), -.011, .011))
        if c.get('spots') and kind == "on":
            q = mix(q, dark, 1 - sm(math.dist((d * x, y * .75, z), (x0 + .20, .46 * .75, z0 + .04)), .10, .115))
        return (*mix(paw, q, sm(y + .012 * noise.noise(P(x, y, z) * 16), .265, .30))[:3], 1)
    paint(o, fn)
    # parmak aralarında üç koyu çizgi: pençe derinliği
    bpy.context.view_layer.update()
    bm = bmesh.new()
    for q in (-.1, 0, .1):
        pts = []
        for a in (-32, -8, 16, 40, 66):
            a = math.radians(a)
            hit, co, n, _ = o.ray_cast(P(d * x0 + q, .105, z0 + .175), P(0, math.sin(a), math.cos(a)))
            if hit:
                pts.append(co)
        tube(bm, pts, .017, .010, 5, caps=False, steps=1)
    part("pati_cizgi_%s_%s" % (kind, "sag" if d > 0 else "sol"), bm, m['claw'], low=200)


def yavru(ad):
    c = CATS[ad]
    new_scene(ad)
    m = init_mats()
    pc = lin(c.get('paw', c['belly']))
    claw = lin(c['claw']) if 'claw' in c else (*[k * f for k, f in zip(pc[:3], (.34, .26, .22))], 1)
    m.update(claw=material("pati_cizgi", claw, .6), whisker=material("biyik", lin(c.get('whisker', c['brow'])), .5), fur=material("tuy", lin(c['fur']), .52, "Col", .07), rim=material("goz_cerceve", lin(0x2a1c17), .3), iris=material("goz_renk", lin(c['iris']), .3),
             brow=material("kas", lin(c['brow']), .5), nose=material("burun", lin(0xea8580), .38), tongue=material("dil", lin(0xe37a72), .45), muzzle=material("agiz_ustu", lin(c['belly']), .52, bump=.05), maw=material("agiz_ic", lin(0x5e1d18), .5), line=material("agiz", lin(0x2a1c17), .5))
    cat_head(c, m)
    cat_body(c, m)
    cat_tail(c, m)
    for kind in LEGS:
        for d in (-1, 1):
            cat_leg(c, m, kind, d)
    for o in parts():
        if o.name.split(".")[0].split("_")[0] in ("kafa", "govde", "kuyruk", "bacak"):
            o["sinir"] = SINIR
    stage(1.55, 9.6, 27, 2.35)


# ---------- oyun paketi ----------
OYUN_SIRA = ['portakal_kedi', 'pamuk', 'komur', 'benek', 'findik', 'tarcin']  # index.html'deki KIT sırası
OYUN_BOY, OYUN_SINIR = .68, .07
OYUN_LOW = dict(kafa=1700, govde=620, kuyruk=240, bacak_on_sag=240, bacak_arka_sag=240, goz_cerceve=140, goz_renk=140, goz_bebek=140, parilti=24, kas=60,
                burun=90, agiz_ustu=180, agiz=90, dil=60, biyik=300, pati_cizgi_on_sag=110, pati_cizgi_arka_sag=110)
EKLEM = {  # parça: (parça adları, eklem noktası). Sol bacaklar sağın aynasıdır
    'head': (('kafa', 'goz_cerceve', 'goz_renk', 'goz_bebek', 'parilti', 'kas', 'burun', 'agiz_ustu', 'agiz', 'dil', 'biyik'), (0, 1.35, .40)),
    'body': (('govde',), (0, 0, 0)),
    'tail': (('kuyruk',), (0, 1.12, -.76)),
    'fl': (('bacak_on_sag', 'pati_cizgi_on_sag'), (.35, .70, .46)),
    'bl': (('bacak_arka_sag', 'pati_cizgi_arka_sag'), (.37, .56, -.60)),
}


def oyun_paketi():
    """Altı yavruyu hafifletir, eklemlerinden ayırır ve yavrular_oyun.json dosyasına yazar."""
    out, rep = [], {}
    tmp = os.path.join(OUT, "_eklem_paket.json")
    for ad in OYUN_SIRA:
        yavru(ad)
        for o in parts():
            if o.get("sinir"):
                o["sinir"] = OYUN_SINIR
        d, n = {}, 0
        for k, (only, piv) in EKLEM.items():
            r = pack("_eklem", OYUN_BOY, lows=OYUN_LOW, gain=1.05, only=only, pivot=piv)
            with open(tmp) as f:
                d[k] = json.load(f)
            n += r['tris'] * (2 if k in ('fl', 'bl') else 1)
        out.append(d)
        rep[ad] = [n, sum(len(q) for v in d.values() for q in v) // 1024]
    os.remove(tmp)
    with open(os.path.join(OUT, "yavrular_oyun.json"), "w") as f:
        json.dump(out, f, separators=(',', ':'))
    return rep
