# PROTOTYPE - NOT FOR PRODUCTION
# ortak.py ve dusmanlar.py'den sonra Blender'da çalışır: 6-30. bölümlerin yeni yaratıkları.
# Çizim: yaratiklar_cizim.jpg. Ölçüler doğrudan oyun ölçüsüdür (paketlerken ölçek 1): y yukarı, z ön.
PI2 = 2 * math.pi


def ray(o, x, y, back=False):
    """Önden (veya arkadan) bakınca o noktadaki yüzey: konum, normal."""
    s = -1 if back else 1
    ok, p, n, _ = o.ray_cast(Vector((x, -6 * s, y)), Vector((0, s, 0)))
    assert ok, (o.name, x, y)
    return p, n


def yuz(o, y, x, r, my=None, mw=.2, bm_=None, mm=None, sink=.34, bk=1.0, bd=0):
    """Kızgın yüz: iki parlak göz, kalın kaşlar, sarkık ağız."""
    for d in (-1, 1):
        p, n = ray(o, d * x, y)
        eye_black(p - n * r * sink, math.atan2(n.x, -n.y), r)
        pts = []
        for u, v in ((-.95, .72), (-.45, .98), (.15, 1.3), (.75, 1.55), (1.15, 1.6)):
            q, m = ray(o, d * (x + u * r), y + (v + bd) * r)
            pts.append(q + m * r * .12)
        bm = bmesh.new()
        tube(bm, pts, r * .3 * bk, r * .38 * bk, steps=4)
        part("kas", bm, bm_ or MAT['brow'], low=80)
    if my is not None:
        bm = bmesh.new()
        pts = []
        for t in (-1, -.6, -.2, .2, .6, 1):
            q, m = ray(o, t * mw, my - t * t * mw * .55)
            pts.append(q + m * .004)
        tube(bm, pts, .022 + mw * .03, sides=10, steps=4)
        part("agiz", bm, mm or MAT['black'], low=70)


def boya(o, base, light=None, dark=None, y0=0, y1=2, leke=.22):
    """Tek renk yüzeye oyuncak derinliği: altı koyu, üstü açık, hafif lekeli."""
    b = lin(base)
    l, k = lin(light) if light else mix(b, (1, 1, 1, 1), .22), lin(dark) if dark else mix(b, (0, 0, 0, 1), .3)

    def f(x, y, z):
        t = (y - y0) / (y1 - y0)
        c = mix(k, b, sm(t, 0, .4))
        c = mix(c, l, .6 * sm(t, .55, 1))
        n = noise.noise(P(x, y, z) * 4)
        return mix(c, k if n < 0 else l, min(1, abs(n)) * leke)
    paint(o, f)
    return f


def mt(name, h, rough=.4, **k):
    return material(name, lin(h), rough, **k)


def koy(name, fn, mat, low, rs=0, it=0):
    bm = bmesh.new()
    fn(bm)
    return part(name, bm, mat, rs, it, low)


def ayak(bm, x, r, z=.1, y=0):
    for d in (-1, 1):
        ball(bm, P(d * x, y + r * .72, z), r, (1, 1.35, .8))


def balon():
    new_scene("Balon"); m = init_mats()
    prof = [(.01, .93), (.10, .95), (.17, 1.03), (.30, 1.17), (.47, 1.36), (.62, 1.60), (.68, 1.83), (.655, 2.08), (.56, 2.29), (.38, 2.45), (.18, 2.52), (.01, 2.54)]
    b = Body(prof, cheek=.03, cheek_y=1.62, cheek_a=.7, frown=.015, frown_y=1.98)
    bm = bmesh.new(); b.add(bm, 96, 70)
    o = part("balon", bm, mt("balon", 0xe8476a, .2, attr="Col"), low=900)
    f = boya(o, 0xe8476a, 0xff8aa2, 0xb82a4c, .95, 2.5, .08)
    # çizimdeki gibi sol üstte parlak leke
    def pr(x, y, z):
        c = f(x, y, z)
        q = math.hypot((x + .30) / .15, (y - 2.24) / .11)
        q2 = math.hypot((x + .46) / .05, (y - 2.02) / .055)
        return mix(c, lin(0xffd9e2), .85 * (1 - sm(min(q, q2), .8, 1.1)) * (1 if z > 0 else 0))
    paint(o, pr); o["sinir"] = .05
    yuz(o, 1.80, .25, .125, 1.52, .13, mt("kas", 0x8d1f3c), mt("agiz", 0x6a1230))
    koy("dugum", lambda q: (ball(q, P(0, .93, 0), .085, (1, 1, .8)), lathe(q, [(.01, .88), (.06, .9), (.13, .80), (.165, .74), (.15, .725), (.01, .78)], sides=28, mod=lambda a, y: 1 + .08 * math.cos(a * 7))), mt("dugum", 0xc22f52, .3), 200)
    koy("ip", lambda q: tube(q, [P(0, .78, 0), P(.05, .62, .02), P(-.04, .48, .03), P(.03, .34, .02), P(.0, .28, 0)], .026, sides=8, steps=6), mt("ip", 0xc99a62, .8), 90)
    koy("halka", lambda q: tube(q, [P(math.sin(a) * .105, .17 + math.cos(a) * .105, 0) for a in np.linspace(0, PI2, 25)], .032, sides=10, caps=False, steps=1), mt("halka", 0xffc24d, .3), 160)
    stage(1.35, 7)


def yaprak5(cy, R, w, mat, n=6, drop=.08, low=60):
    for i in range(n):
        a = i / n * PI2 + .25
        leaf(P(math.sin(a) * .04, cy, math.cos(a) * .04), P(math.sin(a) * R, cy - drop, math.cos(a) * R), w, P(math.sin(a) * .15, 1, math.cos(a) * .15), mat)["low"] = low


def domates():
    new_scene("Domates"); m = init_mats()
    b = Body([(.01, .22), (.34, .23), (.58, .33), (.74, .55), (.79, .82), (.74, 1.08), (.60, 1.28), (.38, 1.39), (.18, 1.38), (.01, 1.34)], grooves=6, depth=.06, cheek=.05, cheek_y=.70, cheek_a=.7, cheek_w=(.3, .16), frown=.02, frown_y=1.02, face=(.45, .6, 1.12, 1.25))
    bm = bmesh.new(); b.add(bm, 120, 80)
    o = part("domates", bm, mt("domates", 0xe0382c, .3, attr="Col"), low=1100)
    boya(o, 0xe0382c, 0xf4624a, 0xa81f1c, .22, 1.4, .15)
    yuz(o, .92, .27, .135, .62, .16, mt("kas", 0x6e1512), mt("agiz", 0x4a0e0c))
    g = mt("yaprak", 0x4a9a3f, .45)
    yaprak5(1.40, .47, .14, g)
    koy("sap", lambda q: (tube(q, [P(0, 1.36, 0), P(.02, 1.52, 0), P(.09, 1.65, .02)], .06, .075, steps=5)), g, 70)
    for d in (-1, 1):
        koy("kol", lambda q: (tube(q, [P(d * .70, .92, .05), P(d * .86, .80, .10), P(d * .90, .60, .16)], .115, .14, steps=5), ball(q, P(d * .81, .60, .26), .06)), mt("kol", 0x57a848, .45), 170, .018, 5)
    koy("ayak", lambda q: ayak(q, .30, .2), mt("ayak", 0x6d4a22, .6), 220)
    stage(.9, 6)


def tencere():
    new_scene("Tencere"); m = init_mats()
    blue = mt("emaye", 0x3f7fc4, .22, attr="Col")
    o = koy("govde", lambda q: lathe(q, [(.01, .28), (.50, .28), (.64, .32), (.71, .42), (.745, .60), (.76, .90), (.77, 1.20), (.765, 1.27), (.01, 1.27)], sides=72), blue, 620, .022, 3)
    boya(o, 0x3f7fc4, 0x74aee6, 0x285a94, .28, 1.3, .1)
    st = mt("celik", 0xc3cfda, .25)
    koy("agiz_halka", lambda q: torus(q, (0, 1.29, 0), .775, .062, 10, 40), st, 340)
    lid = koy("kapak", lambda q: lathe(q, [(.01, 1.30), (.72, 1.30), (.735, 1.345), (.69, 1.42), (.56, 1.54), (.37, 1.63), (.18, 1.675), (.01, 1.68)], sides=56), mt("kapak", 0xb4c4d4, .2, attr="Col"), 330)
    boya(lid, 0xb4c4d4, 0xf0f6fb, 0x8498ac, 1.28, 1.68, .05)
    bl = mt("siyah", 0x2a2a33, .35)
    koy("topuz", lambda q: lathe(q, [(.01, 1.64), (.08, 1.66), (.075, 1.74), (.16, 1.79), (.18, 1.85), (.14, 1.91), (.01, 1.92)], sides=28), bl, 200)
    for d in (-1, 1):
        koy("kulp", lambda q: tube(q, [P(d * .72, 1.09, -.21), P(d * .95, 1.12, -.19), P(d * 1.03, 1.13, 0), P(d * .95, 1.12, .19), P(d * .72, 1.09, .21)], .075, steps=5, sides=12), bl, 200)
    yuz(o, .86, .25, .135, .56, .15, mt("kas", 0x1f3d6b), mt("agiz", 0x14264a))
    koy("ayak", lambda q: (ayak(q, .33, .17, .22), ball(q, P(0, .13, -.4), .17, (1, 1, .8))), mt("ayak", 0x2f64a0, .35), 260)
    stage(1.0, 6.4)


def ari():
    new_scene("Ari"); m = init_mats()
    cy = 1.5
    def body(q):
        ball(q, P(0, cy, .16), .47, (1, 1.05, .95), 5)
        ball(q, P(0, cy, -.22), .47, (.97, 1.25, .95), 5)
    o = koy("ari", body, mt("ari", 0xffc531, .6, attr="Col"), 900, .02, 10)
    def stripes(x, y, z):
        c = mix(lin(0xf2a81c), lin(0xffd04a), sm(y, 1.1, 1.8))
        k = 0
        for z0, w in ((-.02, .085), (-.33, .085), (-.70, .12)):
            zz = z + .10 * (y - cy) ** 2
            k = max(k, 1 - sm(abs(zz - z0), w - .015, w + .015))
        return mix(c, lin(0x3b2418), k)
    paint(o, stripes); o["sinir"] = .06
    dk = mt("koyu", 0x3b2418, .5)
    yuz(o, 1.56, .19, .115, 1.33, .1, mt("kas", 0x5a3413), dk)
    koy("igne", lambda q: tube(q, [P(0, 1.47, -.74), P(0, 1.46, -.85), P(0, 1.45, -.98)], .085, .012, steps=4), dk, 80)
    for d in (-1, 1):
        koy("anten", lambda q: (tube(q, [P(d * .13, 1.92, .34), P(d * .18, 2.08, .42), P(d * .28, 2.16, .52)], .032, steps=4, sides=8), ball(q, P(d * .29, 2.17, .54), .075)), dk, 100)
        def wing(q, L=.56, W=.29, a=(.18, 1.90, -.06), rot=(0, d * -.62, d * .28)):
            r = Euler(rot)
            v = Vector((d * L * .95, 0, 0)); v.rotate(r)
            ball(q, P(d * a[0], a[1], a[2]) + v, 1, (L, W, .045), 3, r)
        w = koy("kanat", wing, mt("kanat", 0xe6f4fb, .15, attr="Col"), 90)
        paint(w, lambda x, y, z: mix(lin(0xbfdff0), lin(0xf4fbff), sm(abs(x), .3, .95)))
        w2 = koy("kanat2", lambda q: wing(q, .36, .2, (.16, 1.86, -.34), (0, d * -.4, d * -.35)), mt("kanat2", 0xd4ebf7, .15), 70)
    koy("ayak", lambda q: [ball(q, P(d * .2, 1.03, z), .085, (1, 1, 1.25)) for d in (-1, 1) for z in (.18, -.18)], dk, 120)
    stage(1.6, 6)


def kabuk():
    new_scene("Kabuk"); m = init_mats()
    C = (0, .98, -.2); R = .80
    bm = bmesh.new()
    ball(bm, Vector(), 1, (1, 1, 1), 6)
    def spiral(y, z):
        """Sarmalın oluğu: 1 oluk, 0 sırt."""
        r, a = math.hypot(y, z), math.atan2(y, z)
        if r < .05: return 0, r
        t = (math.log(max(r, .02) / .98) / math.log(.40)) - a / PI2
        t -= math.floor(t)
        return max(0, 1 - min(t, 1 - t) / .16), r
    for v in bm.verts:
        x, y, z = v.co.x, v.co.z, -v.co.y
        g, r = spiral(y, z)
        side = abs(x)
        bx = .50 * math.copysign(side ** .75, x) * (1 + .22 * (1 - r))
        bx *= 1 - .20 * g ** 1.5 * sm(side, .15, .5)
        v.co = P(C[0] + bx, C[1] + y * R, C[2] + z * R)
    o = part("kabuk", bm, mt("kabuk", 0xd07a34, .3, attr="Col"), low=1700)
    def col(x, y, z):
        yy, zz = (y - C[1]) / R, (z - C[2]) / R
        g, r = spiral(yy, zz)
        k = sm(abs(x), .12, .28)
        c = mix(lin(0xc56a28), lin(0xf0a552), sm(y, .4, 1.7))
        st = .5 + .5 * math.sin(math.atan2(yy, zz) * 14)
        c = mix(c, lin(0xb4581f), .35 * sm(st, .75, .95) * (1 - g))
        return mix(c, lin(0x7a3a14), min(1, g * 1.1) * k)
    paint(o, col); o["sinir"] = .07
    stage(.9, 6, az=65)


def sumuk():
    new_scene("Sumuk"); m = init_mats()
    def body(q):
        tube(q, [P(0, .16, -1.0), P(0, .20, -.5), P(0, .24, .1), P(0, .26, .6)], .12, .36, steps=6)
        tube(q, [P(0, .30, .45), P(0, .55, .80), P(0, .90, .88)], .36, .30, steps=6)
        for d in (-1, 1):
            tube(q, [P(d * .14, 1.02, .88), P(d * .19, 1.26, .92), P(d * .24, 1.42, .95)], .075, .065, steps=5)
            ball(q, P(d * .25, 1.50, .95), .16)
    o = koy("sumuk", body, mt("sumuk", 0xf0d6a6, .4, attr="Col"), 1100, .022, 6)
    for v in o.data.vertices:
        v.co.z = max(.015, v.co.z)
    boya(o, 0xf0d2a0, 0xfff0d0, 0xc99a64, 0, 1.5, .12)
    for d in (-1, 1):
        eye_black(P(d * .26, 1.51, 1.045), d * .1, .115)
        koy("kas", lambda q: tube(q, [P(d * .14, 1.60, 1.10), P(d * .26, 1.67, 1.09), P(d * .39, 1.72, 1.03)], .038, .045, steps=4), mt("kas", 0x8a5a30), 70)
    pts = []
    for t in (-1, -.5, 0, .5, 1):
        p, n = ray(o, t * .12, .84 - t * t * .06); pts.append(p + n * .004)
    koy("agiz", lambda q: tube(q, pts, .022, sides=8, steps=4), mt("agiz", 0x5a3418), 50)
    for d in (-1, 1):
        p, n = ray(o, d * .19, .86)
        koy("yanak", lambda q: ball(q, p - n * .035, .06, (1, .8, .7)), mt("yanak", 0xf0a888, .5), 30)
    stage(.8, 6)


def kostebek():
    new_scene("Kostebek"); m = init_mats()
    def body(q):
        ball(q, P(0, .62, -.02), .60, (1, .95, 1.05), 4)
        ball(q, P(0, 1.10, .06), .50, (1, .95, 1), 4)
        ball(q, P(0, 1.04, .44), .24, (1.1, 1, .85), 4)
    o = koy("kostebek", body, mt("post", 0x6b4a38, .85, attr="Col"), 1000, .024, 8)
    def col(x, y, z):
        c = mix(lin(0x4a3226), lin(0x7d5a45), sm(y, .1, 1.5))
        c = mix(c, lin(0xc79a76), .95 * (1 - sm(math.hypot(x / .38, (y - .55) / .42), .8, 1.05)) * (1 if z > .2 else 0))
        return mix(c, lin(0xb58a6a), .85 * (1 - sm(math.hypot(x / .27, (y - 1.02) / .22), .75, 1.1)) * (1 if z > .45 else 0))
    paint(o, col); o["sinir"] = .07
    koy("burun", lambda q: ball(q, P(0, 1.13, .68), .125, (1.15, .85, .85)), mt("burun", 0xf28a94, .25), 100)
    yuz(o, 1.24, .235, .095, .90, .1, mt("kas", 0x33221a), mt("agiz", 0x33221a), sink=.2, bd=-.25)
    y = mt("baret", 0xffc531, .25, attr="Col")
    r = Euler((math.radians(-9), 0, 0))
    def helmet(q):
        lathe(q, [(.01, .0), (.50, .0), (.60, -.02), (.63, .01), (.60, .05), (.53, .07), (.52, .18), (.45, .32), (.30, .43), (.12, .475), (.01, .48)], sides=52, rot=r)
        tube(q, [Vector(v) for v in [(0, -.50, .16), (0, -.38, .38), (0, 0, .50), (0, .38, .38), (0, .50, .16)]], .055, steps=5)
    h = koy("baret", helmet, y, 520, .02, 3)
    h.location = P(0, 1.38, .08)
    paint(h, lambda x, yy, z: mix(lin(0xe09a18), lin(0xffd95e), sm(yy, -.05, .4)))
    koy("fener", lambda q: tube(q, [P(0, 1.60, .52), P(0, 1.62, .66)], .16, caps=False, steps=2, sides=24), mt("fener", 0x6b7280, .3), 90)
    koy("isik", lambda q: ball(q, P(0, 1.62, .655), .125, (1, .45, 1)), mt("isik", 0xfff3b0, .2), 80)
    for d in (-1, 1):
        a = koy("kol", lambda q: (tube(q, [P(d * .50, .84, .12), P(d * .68, .68, .30), P(d * .60, .48, .48)], .17, .19, steps=5), ball(q, P(d * .58, .46, .52), .20, (1.1, .9, .8))), mt("kol", 0x6b4a38, .85), 220, .02, 5)
        koy("pence", lambda q: [tube(q, [P(d * .58 + i * .125, .44, .66), P(d * .58 + i * .14, .36, .80), P(d * .58 + i * .145, .24, .86)], .058, .014, steps=4, sides=8) for i in (-1, 0, 1)], mt("pence", 0xf6e4c4, .3), 150)
    koy("ayak", lambda q: ayak(q, .28, .18, .16), mt("ayak", 0xb58a6a, .6), 180)
    stage(1.0, 6)


def tumsek():
    new_scene("Tumsek"); init_mats()
    import random
    R = random.Random(4)
    def body(q):
        ball(q, P(0, -.05, 0), .82, (1, 1, .5), 4)
        for i in range(26):
            a, r = i * 2.4, .28 + .62 * math.sqrt(i / 26)
            s = .13 + R.random() * .12
            ball(q, P(math.cos(a) * r, .30 * (1 - (r / 1.0) ** 2) + .04, math.sin(a) * r), s, (1, 1, .85), 2)
    o = koy("tumsek", body, mt("toprak", 0x6b4327, .95, attr="Col"), 800, .03, 2)
    for v in o.data.vertices: v.co.z = max(0, v.co.z)
    paint(o, lambda x, y, z: mix(lin(0x4a2c18), mix(lin(0x7a4e2e), lin(0x94643c), .5 + .5 * noise.noise(P(x, y, z) * 7)), sm(y, 0, .3)))
    stage(.3, 5)


OLCEK = {'kurut': .75, 'blend': .75, 'tost': .75, 'fisk': .75, 'fiskbas': .75, 'bicer': .75}  # int16 sınırına sığsın; oyunda geri büyütülür


def cek(name, low=None):
    """Küçük kontrol görüntüsü + oyun paketi."""
    sc = scene(); sc.render.resolution_x = sc.render.resolution_y = 520; sc.cycles.samples = 24
    render(name)
    r = pack(name, OLCEK.get(name, 1))
    save(name)
    return r


def levha(names, out, n=4, S=520):
    """Kontrol görüntülerini tek levhada toplar."""
    rows = -(-len(names) // n)
    A = np.zeros((rows * S, n * S, 4), 'f4')
    for i, k in enumerate(names):
        im = bpy.data.images.load(os.path.join(OUT, k + "_render.png"))
        a = np.empty(S * S * 4, 'f4'); im.pixels.foreach_get(a); bpy.data.images.remove(im)
        A[(i // n) * S:(i // n + 1) * S, (i % n) * S:(i % n + 1) * S] = a.reshape(S, S, 4)[::-1]
    im = bpy.data.images.new("levha", n * S, rows * S)
    im.pixels.foreach_set(A[::-1].ravel()); im.filepath_raw = out; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)


# ---------- bosslar ----------
def zs(bm, prof, z0=0, y=0, x=0, sides=56):
    """z ekseni boyunca dönel yüzey: prof [(yarıçap, z)]."""
    rings = [[bm.verts.new(P(x + math.sin(PI2 * i / sides) * r, y + math.cos(PI2 * i / sides) * r, z0 + z)) for i in range(sides)] for r, z in prof]
    for a, b in zip(rings, rings[1:]):
        for i in range(sides):
            bm.faces.new((a[i], a[(i + 1) % sides], b[(i + 1) % sides], b[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])


def kurut():
    new_scene("Kurut"); m = init_mats()
    Y = 2.12
    def body(q):
        zs(q, [(.01, -1.32), (.55, -1.28), (.86, -1.08), (1.04, -.72), (1.08, -.30), (1.02, .10), (.90, .45), (.78, .75), (.74, .95), (.01, .96)], 0, Y)
        tube(q, [P(0, 1.45, -.38), P(0, .95, -.36), P(0, .42, -.30)], .40, .36, flat=1.1, steps=6)
    o = koy("kurut", body, mt("pembe", 0xef7aa2, .22, attr="Col"), 1500, .03, 6)
    boya(o, 0xef7aa2, 0xffa9c4, 0xc24a78, .1, 3.2, .06)
    koy("huni", lambda q: zs(q, [(.72, .82), (.84, .84), (.92, .95), (.95, 1.25), (.95, 1.42), (.90, 1.47), (.76, 1.46), (.72, 1.40), (.70, 1.05), (.01, 1.04)], 0, Y), mt("huni", 0xd4608c, .25), 520)
    koy("ic", lambda q: zs(q, [(.01, 1.05), (.71, 1.05), (.71, 1.10), (.01, 1.10)], 0, Y), mt("ic", 0x6a1f12, .6), 60)
    # kızgın tel: çizimdeki gibi kıvrımlı
    pts = []
    for i in range(6):
        y = .45 - i * .18
        w = math.sqrt(max(0, .60 ** 2 - y * y)) * .8
        s = 1 if i % 2 else -1
        pts += [P(-s * w, Y + y, 1.22), P(s * w, Y + y, 1.22)]
    koy("tel", lambda q: tube(q, pts, .062, steps=4, sides=8), mt("tel", 0xff9a2e, .3), 520)
    koy("arka", lambda q: [zs(q, [(r - .05, -.03), (r, -.05), (r, .03), (r - .05, .05)], -1.30 + (.62 - r) * -.05, Y) for r in (.56, .40, .24)], mt("arka", 0x7a2a4a, .4), 260)
    koy("tetik", lambda q: rbox(q, P(0, 1.12, .06), (.24, .42, .16), .07), mt("tetik", 0x8a3358, .3), 110)
    dk = mt("kas", 0x8d1f4c)
    # gözler üst yanlarda: yukarıdan bakan kamerada hunının arkasında kalmasın
    for d in (-1, 1):
        n = Vector((d * .52, -.50, .80)).normalized()
        ok, p, nn, _ = o.ray_cast(P(0, Y, .30) + n * 3, -n)
        e = eye_black(p + nn * .02, d * .30, .27)
        side = Vector((math.cos(d * .42), math.sin(d * .42), 0))
        koy("kas", lambda q: tube(q, [p + side * d * u + Vector((0, 0, v)) + nn * w for u, v, w in ((-.28, .22, .12), (-.06, .32, .12), (.18, .44, .10), (.34, .50, .06))], .075, .10, steps=4), dk, 100)
    koy("ayak", lambda q: ayak(q, .40, .33, .02), mt("ayak", 0xc23f6b, .3), 300)
    koy("kablo", lambda q: tube(q, [P(0, .42, -.62), P(.05, .22, -1.0), P(-.25, .10, -1.35), P(.05, .09, -1.7)], .075, steps=5, sides=10), mt("kablo", 0x3a3f4a, .5), 130)
    stage(1.65, 11)


def blend():
    new_scene("Blend"); m = init_mats()
    teal = mt("govde", 0x2fa391, .28, attr="Col")
    b = koy("taban", lambda q: loft(q, [(.26, .95, .85, .3), (.30, 1.08, .98, .34), (.55, 1.10, 1.0, .34), (1.05, .98, .88, .32), (1.36, .84, .76, .32), (1.45, .74, .68, .32)], 8), teal, 560, .035, 5)
    boya(b, 0x2fa391, 0x62cdb9, 0x1c6f66, .2, 1.5, .06)
    for x, c in ((-.46, 0xe8433a), (0, 0xffc531), (.46, 0x3d86d8)):
        p, n = ray(b, x, .82)
        koy("dugme", lambda q: rbox(q, p, (.30, .38, .20), .08, Euler((math.atan2(n.z, -n.y) * -1, 0, 0))), mt("dugme", c, .2), 100)
    koy("yaka", lambda q: lathe(q, [(.01, 1.42), (.72, 1.42), (.80, 1.48), (.80, 1.58), (.74, 1.66), (.01, 1.66)], sides=48), mt("yaka", 0x4a5a66, .35), 200)
    # içecek (yüz burada) ve üstünde boş cam
    j = lambda y: .735 + (y - 1.62) * .135
    s = koy("icecek", lambda q: lathe(q, [(.01, 1.62), (j(1.62) - .03, 1.63), (j(1.75), 1.75), (j(2.1), 2.1), (j(2.5), 2.5), (j(2.80), 2.80), (.01, 2.84)], sides=72, mod=lambda a, y: 1), mt("icecek", 0xf07fa4, .3, attr="Col"), 700, .03, 1)
    def pink(x, y, z):
        a = math.atan2(x, z)
        c = mix(lin(0xd9577f), lin(0xf793b2), sm(y, 1.6, 2.5))
        c = mix(c, lin(0xffd0dd), sm(y, 2.60 + .05 * math.sin(a * 5), 2.66 + .05 * math.sin(a * 5)))
        return mix(c, lin(0xc94470), .6 * sm(noise.noise(P(x, y, z) * 5), .35, .5))
    paint(s, pink)
    g = koy("cam", lambda q: lathe(q, [(.80, 2.74), (j(2.8) + .01, 2.76), (j(3.1), 3.1), (j(3.38) + .02, 3.36), (j(3.40) + .07, 3.42), (j(3.40) + .02, 3.48), (.01, 3.48)], sides=56), mt("cam", 0xcdeee9, .08, attr="Col"), 380)
    paint(g, lambda x, y, z: mix(lin(0xb4e2dc), lin(0xf2fffd), .5 + .5 * math.sin(math.atan2(x, z) * 2 + 1.2)))
    koy("oluk", lambda q: tube(q, [P(-.86, 3.08, .30), P(-1.02, 3.28, .36), P(-1.14, 3.42, .41)], .16, .13, steps=4), mt("oluk", 0xdff5f2, .1), 130)
    koy("kulp", lambda q: tube(q, [P(.88, 3.15, 0), P(1.22, 3.18, 0), P(1.40, 2.95, 0), P(1.36, 2.35, 0), P(1.18, 2.08, 0), P(.76, 2.05, 0)], .115, steps=6), mt("kulp", 0xbfe6e0, .12), 320)
    lid = koy("kapak", lambda q: lathe(q, [(.01, 3.44), (.98, 3.44), (1.05, 3.50), (1.05, 3.62), (.98, 3.72), (.50, 3.78), (.44, 3.82), (.44, 3.94), (.36, 4.0), (.01, 4.01)], sides=60), mt("kapak", 0x2fa391, .28, attr="Col"), 420)
    boya(lid, 0x2fa391, 0x62cdb9, 0x1c6f66, 3.4, 4.0, .04)
    yuz(s, 2.28, .34, .19, 1.90, .2, mt("kas", 0x8a1f48), mt("agiz", 0x6a1236))
    koy("ayak", lambda q: [ball(q, P(x, .17, z), .24, (1, 1, .75)) for x in (-.72, .72) for z in (-.6, .62)], mt("ayak", 0x1c6f66, .4), 360)
    stage(2.05, 12.5, height=4)


def tost():
    new_scene("Tost"); m = init_mats()
    o = koy("govde", lambda q: rbox(q, P(0, 1.42, 0), (2.9, 1.9, 1.75), .48, seg=8), mt("krem", 0xf0e4c8, .3, attr="Col"), 760, .045, 4)
    boya(o, 0xf0e4c8, 0xfffaf0, 0xc9b48c, .5, 2.4, .06)
    koy("etek", lambda q: loft(q, [(.36, 1.40, .84, .34), (.42, 1.50, .92, .38), (.66, 1.53, .95, .40), (.86, 1.52, .94, .40), (.93, 1.44, .88, .40)], 7), mt("etek", 0xd9432f, .25), 420)
    koy("yarik", lambda q: [rbox(q, P(0, 2.36, z), (2.05, .08, .38), .035) for z in (-.36, .36)], mt("yarik", 0x2a2028, .5), 120)
    def dilim(q, z, dx, rz, k):
        r = Euler((math.radians(-4), math.radians(rz), 0))
        rbox(q, P(dx, 2.64, z), (1.42 * k, .95, .24 * (2 - k) ), .11, r)
        for d in (-1, 1):
            v = Vector((d * .42, 0, .42)); v.rotate(r)
            ball(q, P(dx, 2.64, z) + v, .33 * k, (1, .34, .85), 4)
    for i, (z, dx, rz) in enumerate(((-.36, .10, 3), (.36, -.08, -4))):
        t = koy("tost", lambda q: dilim(q, z, dx, rz, 1), mt("tost", 0xe0a050, .75, attr="Col"), 360, .03, 5)
        def crust(x, y, zz):
            f = sm(abs(zz - z) + .04 * (y - 2.6), .075, .10)
            e = max(abs(x - dx) / .66, (y - 2.6) / .47)
            return mix(mix(lin(0xb06a28), lin(0xc9823a), sm(y, 2.3, 3.1)), mix(lin(0xf4cd84), lin(0xe8b160), sm(noise.noise(P(x, y, zz) * 5), .1, .4)), f * (1 - sm(e, .80, .92)))
        paint(t, crust); t["sinir"] = .10
    koy("kol_yuva", lambda q: rbox(q, P(1.44, 1.55, .15), (.06, .95, .20), .03), mt("yuva", 0x3a2a28, .5), 60)
    koy("kol", lambda q: rbox(q, P(1.62, 1.82, .15), (.40, .24, .52), .10), mt("kol", 0xd9432f, .2), 140)
    yuz(o, 1.58, .46, .235, 1.12, .24, mt("kas", 0x7a3a22), mt("agiz", 0x4a2014))
    for d in (-1, 1):
        p, n = ray(o, d * .98, 1.24)
        koy("yanak", lambda q: ball(q, p - n * .02, .17, (1, .22, .62)), mt("yanak", 0xf0a08a, .5), 60)
    koy("ayak", lambda q: [ball(q, P(x, .18, z), .28, (1.05, 1.1, .72)) for x in (-.95, .95) for z in (-.5, .55)], mt("ayak", 0x7a4a2a, .5), 380)
    stage(1.65, 11)


def fisk():
    new_scene("Fisk"); m = init_mats()
    gr, ye = 0x3f9f49, mt("sari", 0xffc531, .22)
    o = koy("tas", lambda q: lathe(q, [(.01, .72), (.50, .74), (.88, .90), (1.08, 1.16), (1.10, 1.42), (1.0, 1.70), (.82, 1.96), (.60, 2.14), (.01, 2.20)], sides=72), mt("yesil", gr, .28, attr="Col"), 760, .03, 3)
    boya(o, gr, 0x74cc6a, 0x276b34, .8, 2.2, .06)
    koy("halka", lambda q: torus(q, (0, 2.12, 0), .60, .12, 10, 36), ye, 380)
    for i in range(3):
        a = i * PI2 / 3 + math.pi / 3 * 1
        c, s = math.sin(a), math.cos(a)
        koy("bacak", lambda q: tube(q, [P(c * .70, 1.12, s * .70), P(c * 1.12, 1.12, s * 1.12), P(c * 1.32, .72, s * 1.32), P(c * 1.36, .26, s * 1.36)], .20, .20, steps=6), mt("bacak", 0x3a9444, .3), 210)
        koy("eklem", lambda q: tube(q, [P(c * .98, 1.17, s * .98), P(c * 1.12, 1.11, s * 1.12)], .255, caps=False, steps=2, sides=20), ye, 90)
        koy("ayak", lambda q: lathe(q, [(.01, .0), (.31, .0), (.35, .05), (.33, .16), (.24, .27), (.01, .28)], (c * 1.36, 0, s * 1.36), sides=24), mt("ayak", 0x276b34, .35), 110)
    koy("boyun", lambda q: lathe(q, [(.01, 2.1), (.50, 2.1), (.46, 2.32), (.46, 2.45), (.01, 2.45)], sides=36), mt("boyun", 0x2b3f4a, .3), 110)
    yuz(o, 1.52, .38, .215, 1.08, .22, mt("kas", 0x1f4f28), mt("agiz", 0x16361c))
    stage(1.6, 11)


def fiskbas():
    new_scene("FiskBas"); m = init_mats()
    b = koy("kafa", lambda q: lathe(q, [(.01, 2.40), (.50, 2.41), (.60, 2.50), (.62, 2.72), (.56, 2.96), (.40, 3.14), (.18, 3.21), (.01, 3.22)], sides=8 * 7), mt("bas", 0x3f9f49, .28, attr="Col"), 420)
    boya(b, 0x3f9f49, 0x74cc6a, 0x276b34, 2.35, 3.2, .05)
    ye, dk = mt("sari", 0xffc531, .22), mt("delik", 0x33424c, .4)
    koy("tac", lambda q: lathe(q, [(.01, 3.18), (.20, 3.18), (.22, 3.24), (.18, 3.31), (.01, 3.33)], sides=24), ye, 90)
    for i in range(4):
        a = i * math.pi / 2
        c, s = math.sin(a), math.cos(a)
        A = lambda r, y: P(c * r, y, s * r)
        koy("boru", lambda q: tube(q, [A(.45, 2.78), A(.80, 2.86)], .19, .20, caps=False, steps=2, sides=20), mt("boru", 0x3a9444, .3), 60)
        koy("meme", lambda q: tube(q, [A(.76, 2.85), A(1.0, 2.905)], .27, .28, caps=False, steps=2, sides=22), ye, 90)
        koy("suzgec", lambda q: tube(q, [A(.98, 2.90), A(1.02, 2.91)], .21, .20, caps=False, steps=2, sides=18), dk, 60)
        koy("nokta", lambda q: [ball(q, A(1.025, 2.91) + Vector((s * u, c * u, 0)) + Vector((0, 0, v)), .035, sub=1) for u, v in ((0, 0), (.1, 0), (-.1, 0), (0, .1), (0, -.1))], mt("nokta", 0xbfe6f4, .2), 100)
    stage(2.8, 7)


def bicer():
    new_scene("Bicer"); m = init_mats()
    def body(q):
        rbox(q, P(0, 1.18, -.05), (2.5, 1.0, 2.9), .38, seg=7)
        rbox(q, P(0, .62, .20), (2.35, .42, 2.75), .18, seg=5)
        ball(q, P(0, 1.45, -.2), 1.05, (1.05, 1.15, .42), 4)
    o = koy("govde", body, mt("kirmizi", 0xd93a32, .22, attr="Col"), 1200, .045, 5)
    f = boya(o, 0xd93a32, 0xf5645a, 0x9a1f1c, .4, 1.9, .06)
    # ağız: önde geniş karanlık yarık
    def mouthcol(x, y, z):
        c = f(x, y, z)
        up, lo = .98 - .10 * (x / 1.0) ** 2, .52 + .05 * (x / 1.0) ** 2
        k = (1 - sm(abs(x), .98, 1.03)) * sm(y, lo - .03, lo) * (1 - sm(y, up, up + .03)) * (1 if z > 1.0 else 0)
        return mix(c, lin(0x3a0f12), k)
    paint(o, mouthcol); o["sinir"] = .13
    def teeth(q):
        for i in range(7):
            x = (i - 3) * .275
            y = .98 - .10 * x * x
            p, n = ray(o, x, y - .06)
            tube(q, [p + Vector((0, .02, .10)), p + Vector((0, -.05, -.02)), p + Vector((0, -.05, -.24))], .15, .025, steps=3, sides=12, flat=.7, caps=False)
        for i in range(6):
            x = (i - 2.5) * .275
            p, n = ray(o, x, .55 + .05 * x * x)
            tube(q, [p + Vector((0, .02, -.08)), p + Vector((0, -.05, .02)), p + Vector((0, -.05, .20))], .14, .025, steps=3, sides=12, flat=.7, caps=False)
    koy("dis", teeth, mt("dis", 0xfff0cc, .3), 620)
    # farlar göz gibi: sarı ışık, koyu bebek, kaş yerine kaporta
    dk = mt("kas", 0x7a1614, .3)
    for d in (-1, 1):
        p, n = ray(o, d * .62, 1.34)
        q0 = p - n * .05
        koy("far", lambda q: ball(q, q0, .27, (1.15, .55, .9), 4), mt("far", 0xffd84a, .15), 150)
        koy("bebek", lambda q: ball(q, q0 + Vector((d * -.05, -.10, -.02)), .12, (1, .6, 1.1), 3), MAT['black'], 70)
        koy("parilti", lambda q: ball(q, q0 + Vector((d * -.05 - .04, -.165, .045)), .035, sub=1), MAT['white'], 20)
        koy("kas", lambda q: tube(q, [p + Vector((d * u, -.06 + w, v)) for u, v, w in ((-.40, .10, 0), (-.10, .22, 0), (.18, .34, .02), (.42, .42, .10))], .085, .12, steps=4), dk, 120)
    # motor
    gy = mt("motor", 0x707b88, .3)
    koy("motor", lambda q: (rbox(q, P(0, 1.98, -.25), (1.35, .42, 1.25), .12), rbox(q, P(0, 2.22, -.25), (1.05, .20, .95), .07), rbox(q, P(0, 2.48, -.15), (.80, .40, .72), .12)), gy, 420)
    koy("izgara", lambda q: rbox(q, P(0, 2.49, .20), (.56, .20, .06), .025), mt("izgara", 0x2a2f38, .4), 50)
    koy("cizgi", lambda q: [rbox(q, P(d * .69, 1.98 , -.25 + i * .28), (.05, .28, .11), .02) for d in (-1, 1) for i in (-1, 0, 1)], mt("cizgi", 0x3a4350, .4), 160)
    # tekerlekler
    for x, z, r in ((-1.45, .95, .50), (1.45, .95, .50), (-1.42, -1.05, .56), (1.42, -1.05, .56)):
        def wheel(q):
            n0 = len(q.verts)
            lathe(q, [(.01, -.21), (r * .62, -.21), (r * .90, -.19), (r, -.10), (r, .10), (r * .90, .19), (r * .62, .21), (.01, .21)], sides=54, mod=lambda a, y: 1 + .03 * math.cos(a * 18) if abs(y) < .15 else 1)
            for v in q.verts[:]:
                v.co = P(x + v.co.z, r + v.co.x, z - v.co.y)
        koy("teker", wheel, mt("lastik", 0x2b2b33, .7), 330)
        s = 1 if x > 0 else -1
        koy("jant", lambda q: tube(q, [P(x + s * .17, r, z), P(x + s * .25, r, z)], r * .48, r * .40, caps=False, steps=2, sides=22), mt("jant", 0xaab4c0, .25), 70)
        koy("gobek", lambda q: ball(q, P(x + s * .25, r, z), r * .17, sub=2), mt("gobek", 0xffc531, .2), 40)
    # çim torbası (zayıf nokta) ve itme kolu
    t = koy("torba", lambda q: rbox(q, P(0, 1.28, -1.98), (1.9, 1.05, 1.15), .36, seg=6), mt("torba", 0x3f8d49, .7, attr="Col"), 380, .045, 4)
    boya(t, 0x3f8d49, 0x6fbf62, 0x255c30, .7, 1.9, .3)
    koy("cim", lambda q: [ball(q, P(x, 1.80, z), .20, (1.1, 1.1, .55), 2) for x in (-.55, -.1, .4, .7) for z in (-1.75, -2.2)], mt("cim", 0x8cca5c, .8), 200)
    koy("sap", lambda q: [tube(q, [P(d * .92, 1.35, -1.30), P(d * .92, 2.15, -2.05), P(d * .84, 2.86, -2.70), P(0, 2.95, -2.80)], .075, steps=6, sides=10) for d in (-1, 1)], mt("sap", 0x9aa3ad, .3), 360)
    koy("tutamak", lambda q: tube(q, [P(-.45, 2.95, -2.795), P(.45, 2.95, -2.795)], .12, steps=2, sides=14), mt("tutamak", 0x2a2a33, .6), 110)
    stage(1.35, 12.5, height=4.2)


def ekmek():
    new_scene("Ekmek"); m = init_mats()
    def body(q):
        rbox(q, P(0, -.04, 0), (1.08, 1.0, .28), .12, seg=5)
        for d in (-1, 1): ball(q, P(d * .32, .42, 0), .27, (1, .5, .8), 4)
    o = koy("ekmek", body, mt("ekmek", 0xe0a050, .75, attr="Col"), 420, .025, 4)
    paint(o, lambda x, y, z: mix(mix(lin(0xb06a28), lin(0xc9823a), sm(y, -.5, .6)), mix(lin(0xf4cd84), lin(0xe8b160), sm(noise.noise(P(x, y, z) * 5), .1, .4)), sm(abs(z), .09, .115) * (1 - sm(max(abs(x) / .54, abs(y) / .56), .78, .92))))
    o["sinir"] = .2
    stage(0, 4)


def topla(names):
    """Paketleri oyunun okuduğu yaratiklar.js dosyasında birleştirir: ad -> [ölçek, konum, normal, renk, üçgen]."""
    d = {n: [OLCEK.get(n, 1)] + json.load(open(os.path.join(OUT, n + "_paket.json"))) for n in names}
    with open(os.path.join(OUT, "..", "yaratiklar.js"), "w", encoding="utf8", newline="\n") as f:
        f.write("/* PROTOTYPE - NOT FOR PRODUCTION\n   Blender'da modellenen yaratıklar (modeller/dusmanlar2.py yazar, elle değiştirme) */\nwindow.EK_MODEL=" + json.dumps(d, separators=(",", ":")) + ";\n")
    return {k: sum(map(len, v[1:])) // 1024 for k, v in d.items()}
