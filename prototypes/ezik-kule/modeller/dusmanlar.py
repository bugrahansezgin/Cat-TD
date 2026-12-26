# PROTOTYPE - NOT FOR PRODUCTION
# ortak.py ile birlikte Blender'da çalışır; her fonksiyon bir düşmanı kendi sahnesinde kurar.


def face(b, brow_mat, eye_y=1.855, th=.44, r=.165, mouth_y=1.625, mouth_w=.2, mouth_d=1.7, mouth_mat=None, brow_dy=0, inset=.06):
    for d in (-1, 1):
        eye_black(b.surf(d * th, eye_y, -inset), d * th, r)
        k = th / .44
        brow([b.surf(d * t * k, eye_y + y + brow_dy, .024) for t, y in ((.11, .135), (.18, .15), (.30, .195), (.45, .25), (.60, .29), (.70, .30))], brow_mat)
    mouth([b.surf(t * mouth_w, mouth_y - (t * mouth_w) ** 2 * mouth_d, .003) for t in (-1, -.66, -.33, 0, .33, .66, 1)], mouth_mat)


def slash(o, segs, w=.018, depth=.016, dark=None):
    """Yara izi: yüzeye ince çizik oyar ve koyultur."""
    col = o.data.color_attributes["Col"]
    ns = [v.normal.copy() for v in o.data.vertices]
    for v in o.data.vertices:
        for a, b in segs:
            t = max(0, min(1, (v.co - a).dot(b - a) / (b - a).length_squared))
            q = (v.co - a - (b - a) * t).length
            ww = w * (1 - .75 * abs(2 * t - 1))
            if q < ww:
                k = max(0, 1 - q / ww)
                if k:
                    v.co -= ns[v.index] * depth * k
                col.data[v.index].color = mix(col.data[v.index].color, dark, .9 * min(1, k * 1.6))
                break


def skin_paint(b, base, dark, light, blush, bw=(.24, .15), bs=.75, limb=.08):
    def f(x, y, z):
        th, r = math.atan2(x, z), math.hypot(x, z)
        on = 1 if b.y0 <= y <= b.y1 and r <= b.radius(y) + limb else 0
        c = mix(base, dark, b.groove(th, y) * .75 * on)
        c = mix(c, blush, math.exp(-((abs(th) - b.cheek_a - .05) / bw[0]) ** 2 - ((y - b.cheek_y) / bw[1]) ** 2) * bs * on)
        n = noise.noise(P(x, y, z) * 5)
        return mix(c, dark if n < 0 else light, min(1, abs(n)) * .3)
    return f


def leaf(a, tip, w, up, mat):
    """Ortası çukur, damarlı, kalın yaprak."""
    bm = bmesh.new()
    ax = tip - a
    side = ax.cross(up).normalized()
    nrm = side.cross(ax).normalized()
    U, Vn = 16, 28
    grid = []
    for s in (1, -1):
        rows = []
        for j in range(Vn + 1):
            v = j / Vn
            hw = w * math.sin(math.pi * v ** .85) ** .8 + .004
            row = []
            for i in range(U + 1):
                u = i / U * 2 - 1
                vein = .012 * math.exp(-(u / .07) ** 2) + .006 * max(0, math.cos((v * 5.5 - abs(u) * 1.1) * 2 * math.pi)) ** 8 * (1 - abs(u))
                th = .02 * math.sqrt(max(0, 1 - u * u)) + .003
                h = .10 * math.sin(v * math.pi) + .28 * w * u * u + s * th - (vein if s > 0 else 0)
                row.append(bm.verts.new(a + ax * v + side * u * hw + nrm * h))
            rows.append(row)
        for p, q in zip(rows, rows[1:]):
            for i in range(U):
                bm.faces.new((p[i], p[i + 1], q[i + 1], q[i]))
        grid.append(rows)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005)
    top, bot = grid
    return part("yaprak", bm, mat, .009, 6, low=220)


def portakal():
    """Ayaksız ve kolsuz: oyunda yuvarlanır. Topun merkezi y=1.90, yarıçapı .95; paket bu noktaya ortalanır."""
    new_scene("Portakal")
    m = init_mats()
    C, R = 1.90, .95
    prof = [(max(.01, R * math.sin(math.pi * i / 18)), C - R * math.cos(math.pi * i / 18) * (.97 if i > 9 else 1)) for i in range(19)]
    b = Body(prof, cheek=.05, cheek_y=1.66, cheek_a=.66, frown=.028)
    bm = bmesh.new()
    b.add(bm)
    base, dark = lin(0xe6841f), lin(0xcf6a12)
    o = part("Portakal_govde", bm, material("kabuk", base, .42, "Col", .3, 34), .016, 6, low=1500)
    paint(o, skin_paint(b, base, dark, lin(0xf09a35), lin(0xdd551c), (.26, .19), .85))
    face(b, m['brow'], mouth_mat=material("agiz", lin(0x6a2c0c), .6))
    g = material("sap", lin(0x54883a), .45, bump=.15)
    bm = bmesh.new()
    tube(bm, [P(0, 2.76, 0), P(-.01, 2.86, 0), P(-.03, 2.93, 0)], .075, .085, caps=False)
    ball(bm, P(0, 2.82, 0), .13, (1, 1, .3))
    part("sap", bm, g, .012, 5, low=110)
    # yapraklar kabuğa yatık durur, yuvarlanırken dışarı taşmaz
    leaf(P(.03, 2.82, .02), P(.62, 2.62, .12), .2, P(.35, .9, .1), g)
    leaf(P(-.03, 2.82, -.02), P(-.50, 2.68, -.22), .16, P(-.3, .9, -.1), g)
    stage(1.9)


def dev_salatalik():
    new_scene("DevSalatalik")
    m = init_mats()
    chin = lambda a, y: .05 * math.exp(-(a / .30) ** 2 - ((y - 1.45) / .13) ** 2) - .03 * math.exp(-(a / .42) ** 2 - ((y - (1.60 - a * a * .75)) / .035) ** 2)
    b = Body([(.01, .22), (.34, .25), (.52, .34), (.69, .55), (.765, .82), (.77, 1.05), (.755, 1.30), (.745, 1.55), (.73, 1.80), (.69, 2.05), (.62, 2.28), (.54, 2.47), (.42, 2.62), (.2, 2.70), (.01, 2.72)],
             grooves=11, depth=.06, cheek=.05, cheek_y=1.50, cheek_a=.62, cheek_w=(.27, .20), frown_y=1.97, frown=.03, face=(1.05, 1.3, 2.1, 2.4), extra=chin)
    bm = bmesh.new()
    b.add(bm)
    for d in (-1, 1):
        arm(bm, d, (.66, 1.40, 0), 1.22, dx=.24, dy=.09, dz=.02)
        leg(bm, d, .36, .5, 1.12)
        ball(bm, b.surf(d * .66, 1.47, -.17), .29, (1.05, 1, .95), 4)
    base, dark = lin(0x44752c), lin(0x2f5a22)
    o = part("DevSalatalik_govde", bm, material("kil_yesil", base, .38, "Col", .2), .016, 14, low=2700)
    paint(o, skin_paint(b, base, dark, lin(0x558a3a), lin(0x76813a), (.24, .17), .8, .28))
    S = lambda a, y, c, z: (b.surf(math.radians(a), y), b.surf(math.radians(c), z))
    slash(o, [S(8, .62, 24, .80), S(-24, 1.18, -18, 1.03), S(52, 2.08, 60, 2.2), S(-4, 2.3, 1, 2.24), S(150, 1.6, 165, 1.35), S(-130, 1.0, -118, 1.2)], dark=lin(0x1f3a16))
    face(b, m['brow'], eye_y=1.80, th=.45, r=.15, mouth_y=1.62, mouth_w=.36, mouth_d=1.0, mouth_mat=material("agiz", lin(0x14240f), .6), inset=.05)
    bump = material("sivilce", lin(0xb4bd84), .4)
    for deg, y in ((-20, 2.33), (12, 2.27), (38, 2.32), (-52, 2.2), (66, 2.05), (78, 1.75), (92, 2.0), (10, .92), (38, 1.02), (62, 1.0), (-32, .80), (-48, 1.05), (36, .52), (-22, .50), (-75, .8), (100, .7), (125, 1.3), (150, 2.1), (180, 1.5), (-150, .9), (-120, 1.8), (165, .6), (-100, 1.3)):
        bm = bmesh.new()
        ball(bm, b.surf(math.radians(deg), y, .006), .038)
        part("sivilce", bm, bump, low=16)
    for d in (-1, 1):
        for x, y, z in ((.88, 1.38, .13), (1.10, 1.14, .16)):
            bm = bmesh.new()
            ball(bm, P(d * x, y, z), .035)
            part("sivilce", bm, bump, low=16)
    # gazoz kapağı: aşağı doğru derinleşen kıvrımlar
    prof = [(.001, .40), (.30, .40), (.44, .385), (.50, .345), (.53, .28), (.56, .20), (.585, .10), (.61, .02), (.60, -.005), (.57, .0), (.54, .10), (.50, .26), (.001, .30)]
    cv = [Vector((r, y)) for r, y in prof]
    dense = [(q.x, q.y) for q in catmull(cv[:9], 5)] + prof[9:]
    fl = lambda a, y: 1 + .075 * (1 - sm(y, .05, .33)) * math.cos(a * 21)
    bm = bmesh.new()
    lathe(bm, dense, sides=168, mod=fl, rot=Euler((math.radians(3), math.radians(5), 0)))
    cap = part("kapak", bm, material("kapak", lin(0xc07a35), .42, "Col", .12, 40, metal=.55), low=620)
    cap.location = P(0, 2.48, 0)

    def rust(x, y, z):
        a, r = math.atan2(x, z), math.hypot(x, z)
        n = noise.noise(Vector((x, y, z)) * 4.5) + .5 * noise.noise(Vector((x, y, z)) * 14)
        c = mix(lin(0xb8602a), lin(0xdba23f), sm(n, -.25, .35))
        c = mix(c, lin(0x7a3a1c), .6 * (1 - sm(y, .05, .33)) * sm(-math.cos(a * 21), .2, 1))
        return mix(c, lin(0x8a8070), sm(noise.noise(Vector((x, y, z)) * 3 + Vector((7, 1, 3))), .32, .5) * .7)
    paint(cap, rust)
    stage(1.5)


def slab(bm, prof, x0, x1, nx=1, mod=None):
    """Yandan görünüşü (z, y) verilen parçayı x boyunca uzatır. mod(x, y, z) -> (x, y, z)."""
    rows = []
    for i in range(nx + 1):
        x = x0 + (x1 - x0) * i / nx
        rows.append([bm.verts.new(P(*(mod(x, y, z) if mod else (x, y, z)))) for z, y in prof])
    n = len(prof)
    for a, b in zip(rows, rows[1:]):
        for i in range(n):
            bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])


def dense(prof, n=6):
    """Kapalı profilin kenarlarını sıklaştırır."""
    out = []
    for i, a in enumerate(prof):
        b = prof[(i + 1) % len(prof)]
        out += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
    return out


def fisfis():
    new_scene("Fisfis")
    m = init_mats()
    b = Body([(.01, .22), (.30, .25), (.46, .34), (.58, .52), (.625, .72), (.59, .95), (.52, 1.12), (.55, 1.22), (.67, 1.34), (.73, 1.52), (.70, 1.70), (.62, 1.87), (.48, 2.02), (.34, 2.10), (.28, 2.15), (.27, 2.22), (.01, 2.24)],
             cheek=.03, cheek_y=1.42, cheek_a=.66, frown_y=1.78, frown=.026)
    bm = bmesh.new()
    b.add(bm)
    for d in (-1, 1):
        arm(bm, d)
        leg(bm, d)
    base = lin(0x9bdbe5)
    o = part("Fisfis_govde", bm, material("saydam_mavi", base, .16, "Col", extra={"Transmission Weight": .68, "IOR": 1.18, "Coat Weight": .6, "Coat Roughness": .12}), .016, 6, low=2300)
    sp = skin_paint(b, base, lin(0x7cc6d6), lin(0xb4e6ec), lin(0xa5a6d0), (.2, .10), .55)

    def water(x, y, z):
        c = sp(x, y, z)
        c = mix(c, lin(0xc3dfe4), .8 * sm(y, 1.93, 1.95) * (1 if abs(x) < .6 else 0))
        c = mix(c, lin(0x4f9db6), .7 * math.exp(-((y - 1.935) / .014) ** 2))
        return mix(c, lin(0x5fb2cc), .55 * (1 - sm(y, .05, .45)))
    paint(o, water)
    face(b, m['brow'], eye_y=1.63, th=.45, r=.135, mouth_y=1.44, mouth_w=.2, mouth_d=1.8, mouth_mat=material("agiz", lin(0x255f78), .4), brow_dy=-.02, inset=.045)
    # içteki hortum
    bm = bmesh.new()
    tube(bm, [P(0, 2.2, .05), P(0, 1.5, .12), P(-.02, 1.05, .2), P(-.16, .48, .30)], .04, caps=False)
    h = part("hortum", bm, material("hortum", lin(0xd5e6e8), .4), low=40)
    red = material("kirmizi", lin(0xd23a35), .32)
    white = material("beyaz", lin(0xe6e4e2), .35)
    # tırtıklı halka
    bm = bmesh.new()
    lathe(bm, rounded_disc(.335, .27, .035, 2.19), sides=240, mod=lambda a, y: 1 - .07 * sm(math.cos(a * 24), .3, .8))
    lathe(bm, rounded_disc(.337, .05, .02, 2.185), sides=96)
    lathe(bm, rounded_disc(.337, .05, .02, 2.415), sides=96)
    part("halka", bm, red, low=380)
    bm = bmesh.new()
    lathe(bm, rounded_disc(.15, .3, .02, 2.42), sides=32)
    tube(bm, [P(0, 2.63, .02), P(0, 2.63, .2), P(0, 2.63, .32)], .1, caps=False)
    part("pompa", bm, white, low=100)
    bm = bmesh.new()
    slab(bm, dense([(.62, 3.12), (.05, 3.10), (-.22, 3.0), (-.42, 2.80), (-.52, 2.60), (-.50, 2.52), (-.42, 2.50), (-.24, 2.52), (-.19, 2.44), (.10, 2.44), (.18, 2.60), (.34, 2.76), (.62, 2.80)]), -.18, .18, 8,
         lambda x, y, z: (x * (1 - .25 * sm(y, 2.85, 3.12)), y, z))
    part("kafa", bm, red, .016, 16, low=300)
    bm = bmesh.new()
    rbox(bm, P(0, 2.96, .66), (.40, .37, .11), .035)
    part("bilezik", bm, red, low=90)
    bm = bmesh.new()
    rbox(bm, P(0, 2.965, .84), (.29, .28, .28), .05)
    part("agizlik", bm, red, low=100)
    bm = bmesh.new()
    for r0, z in ((.095, .985), (.045, .99)):
        ring = [P(math.cos(k / 24 * 2 * math.pi) * r0, 2.965 + math.sin(k / 24 * 2 * math.pi) * r0, z) for k in range(25)]
        tube(bm, ring, .016, sides=8, caps=False, steps=2)
    part("delik", bm, red, low=130)
    bm = bmesh.new()
    ball(bm, P(0, 2.965, .985), .028, (1, .4, 1))
    part("delik_ic", bm, m['black'], low=12)
    bm = bmesh.new()
    slab(bm, dense([(.36, 2.80), (.58, 2.80), (.62, 2.60), (.72, 2.38), (.88, 2.20), (.86, 2.14), (.76, 2.13), (.60, 2.32), (.46, 2.55)]), -.11, .11, 4)
    tube(bm, [P(0, 2.63, .28), P(0, 2.63, .40), P(0, 2.63, .52)], .055, caps=False)
    part("tetik", bm, red, .014, 6, low=170)
    stage()


def tirnak_makasi():
    new_scene("TirnakMakasi")
    m = init_mats()
    b = Body([(.01, .22), (.30, .25), (.46, .34), (.58, .52), (.625, .72), (.60, .95), (.54, 1.10), (.48, 1.2), (.01, 1.24)], cheek=0, frown=0)
    steel = material("celik", lin(0xb9bbbb), .30, "Col", metal=.85)
    dark, mid = lin(0x2c2e30), lin(0xb9bbbb)
    bm = bmesh.new()
    b.add(bm)
    for d in (-1, 1):
        arm(bm, d)
        leg(bm, d)
    o = part("Makas_govde", bm, steel, .016, 6, low=1700)
    paint(o, lambda x, y, z: mid)
    W = .60
    front = lambda x: .10 * (1 - (x / W) ** 2)
    taper = lambda x, y, z: (x * (1 - .20 * sm(-z, -.2, .8)), y, z + front(x) * sm(z, 0, .5))
    # üst çene: kaş arası kırışık ve hafif kavisli alt kenar
    bm = bmesh.new()
    slab(bm, dense([(.60, 1.60), (.63, 1.85), (.57, 2.10), (.44, 2.20), (0, 2.17), (-.70, 2.00), (-.84, 1.88), (-.84, 1.70), (-.72, 1.64), (0, 1.62)], 8), -W, W, 24,
         lambda x, y, z: taper(x, y + (.05 * math.cos(x / W * math.pi / 2) if y < 1.75 and z > 0 else 0), z - (.022 * math.exp(-((abs(x) - .075) / .03) ** 2) * math.exp(-((y - 1.98) / .1) ** 2) if z > .5 else 0)))
    u = part("ust_cene", bm, steel, .018, 20, low=560)
    paint(u, lambda x, y, z: mix(mid, dark, .85 * (1 - sm(y, 1.655, 1.70)) * (1 - sm(abs(x), .40, .50)) * (1 - sm(z, .42, .56))))
    # alt çene: içi oyuk ve koyu
    bm = bmesh.new()
    slab(bm, dense([(.58, 1.33), (.62, 1.18), (.50, 1.05), (.20, 1.0), (-.30, 1.12), (-.78, 1.52), (-.86, 1.68), (-.76, 1.74), (-.20, 1.45), (.20, 1.35)], 8), -W, W, 30,
         lambda x, y, z: taper(x, y, z))
    lo = part("alt_cene", bm, steel, .018, 20, low=560)
    top = lambda z: 1.34 + (.0 if z > .2 else (.2 - z) * .38)
    for v in lo.data.vertices:
        x, y, z = v.co.x, v.co.z, -v.co.y
        k = (1 - sm(abs(x), .36, .46)) * (1 - sm(z, .42, .54)) * sm(y, top(z) - .10, top(z) - .04) * sm(z, -.72, -.5)
        v.co.z -= .10 * k
    paint(lo, lambda x, y, z: mix(mid, dark, .92 * (1 - sm(abs(x), .38, .47)) * (1 - sm(z, .44, .55)) * sm(y, top(z) - .22, top(z) - .17)))
    # dişler: alt sıra ayrı parça, oyunda alt çeneyle birlikte açılır
    bm, b2 = bmesh.new(), bmesh.new()
    for i in range(6):
        x = -.49 + i * .196
        z = .55 + front(x)
        ball(bm, P(x, 1.60 + .045 * math.cos(x / W * math.pi / 2), z), .098, (.95, .62, 1.35))
        ball(b2, P(x * .98, 1.34, z - .03), .092, (.95, .62, 1.3))
    for d in (-1, 1):
        for z, r in ((.36, .075), (.17, .065)):
            ball(bm, P(d * .52, 1.60, z), r, (.6, .95, 1.35))
            ball(b2, P(d * .52, 1.36, z), r, (.6, .95, 1.35))
    for t in (part("dis", bm, steel, low=320), part("dis_alt", b2, steel, low=320)):
        paint(t, lambda x, y, z: lin(0xcacccc))
    # menteşe, mil, kol
    bm = bmesh.new()
    for d in (-1, 1):
        q = Euler((0, 0, 0))
        for r0, x0, x1 in ((.20, .44, .57), (.11, .55, .63)):
            tube(bm, [P(d * x0, 1.76, -.74), P(d * (x0 + x1) / 2, 1.76, -.74), P(d * x1, 1.76, -.74)], r0, sides=40, caps=False)
        ball(bm, P(d * .62, 1.76, -.74), .108, (.45, 1, 1))
    mt = part("mentese", bm, steel, .014, 4, low=300)
    paint(mt, lambda x, y, z: mid)
    bm = bmesh.new()
    lathe(bm, rounded_disc(.135, .38, .06, 2.12), (0, 0, .22), sides=40)
    for d in (-1, 1):
        tube(bm, [P(d * .165, 2.36, .22), P(d * .27, 2.36, .22), P(d * .38, 2.36, .22)], .14, sides=40, caps=False)
        ball(bm, P(d * .39, 2.36, .22), .07, (.6, 1, 1))
        slab(bm, dense([(.22, 2.48), (.08, 2.54), (-.12, 2.70), (-.22, 2.62), (-.02, 2.32), (.18, 2.24)]), min(d * .165, d * .38), max(d * .165, d * .38), 4)
    slab(bm, dense([(-.02, 2.60), (-.30, 2.86), (-.58, 3.04), (-.98, 3.08), (-1.04, 3.02), (-1.0, 2.95), (-.62, 2.88), (-.36, 2.68), (-.12, 2.42)]), -.38, .38, 16)
    k = part("kol", bm, steel, .017, 12, low=560)
    paint(k, lambda x, y, z: mid)
    zf = lambda x, y: .625 + front(x) - .10 * sm(y, 1.95, 2.18)
    for d in (-1, 1):
        eye_black(P(d * .29, 1.83, zf(.29, 1.83) - .055), d * .16, .145)
        brow([P(d * x, y, zf(x, y) + .02) for x, y in ((.10, 1.945), (.17, 1.955), (.28, 2.00), (.40, 2.055), (.52, 2.085))], m['brow'], .055, .072)
    stage()


def segment(bm, a, b, r0, r1, flat=1.0):
    """Zırh parçası: kenarları yuvarlak kısa silindir."""
    ax = b - a
    pts = [(0, .80), (.10, .95), (.25, 1.0), (.75, 1.0), (.90, .95), (1, .80)]
    n, sides = ax.orthogonal().normalized(), 28
    q = ax.normalized().cross(n)
    rings = []
    for t, k in pts:
        r = (r0 + (r1 - r0) * t) * k
        rings.append([bm.verts.new(a + ax * t + n * math.cos(2 * math.pi * i / sides) * r + q * math.sin(2 * math.pi * i / sides) * r * flat) for i in range(sides)])
    for u, v in zip(rings, rings[1:]):
        for i in range(sides):
            bm.faces.new((u[i], u[(i + 1) % sides], v[(i + 1) % sides], v[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])


def torus(bm, c, r, t, sides=10, n=48, a0=0, a1=2 * math.pi):
    """Yatay halka (veya yay)."""
    full = abs(a1 - a0) > 6.28
    pts = [P(c[0] + math.sin(a0 + (a1 - a0) * k / n) * r, c[1], c[2] + math.cos(a0 + (a1 - a0) * k / n) * r) for k in range(n + 1)]
    tube(bm, pts, t, sides=sides, caps=not full, steps=1)


def robot_supurge():
    new_scene("RobotSupurge")
    m = init_mats()
    blue, dk, band = lin(0x3f5870), lin(0x2a3c4e), lin(0x4b4654)
    prof = [(.01, .18), (.50, .19), (.80, .26), (1.0, .36), (1.09, .40), (1.145, .43), (1.15, .47), (1.14, .51), (1.10, .535), (1.095, .58), (1.11, .80), (1.10, 1.10), (1.06, 1.40), (1.03, 1.48), (.97, 1.51), (.92, 1.49), (.90, 1.44), (.87, 1.43), (.85, 1.46), (.80, 1.475), (.01, 1.48)]
    R = Body([q for q in prof if .53 < q[1] < 1.49 and q[0] > 1], cheek=0, frown=0)
    fine = []
    for u, v in zip(prof, prof[1:]):
        k = max(1, int(math.dist(u, v) / .04))
        fine += [(u[0] + (v[0] - u[0]) * i / k, u[1] + (v[1] - u[1]) * i / k) for i in range(k)]
    fine.append(prof[-1])
    bm = bmesh.new()
    lathe(bm, fine, sides=200)
    clay = material("lacivert", blue, .40, "Col", .15)
    o = part("Supurge_govde", bm, clay, .017, 5, low=2600)
    A = .80
    mt = lambda t: .82 + .19 * (t / A) ** 2
    mb = lambda t: .53 + .48 * (abs(t) / A) ** 2.6

    def inside(x, y, z, e=.014):
        th = math.atan2(x, z)
        if abs(th) > A + .03 or math.hypot(x, z) < .85:
            return 0
        return sm(mt(th) - y, -e, e) * sm(y - mb(th), -e, e) * sm(A - abs(th), -.01, .02)

    def seam(x, y, z):
        th, r = abs(math.atan2(x, z)), math.hypot(x, z)
        if r < .9 or y < .55:
            return 0
        return max(math.exp(-((th - 1.12) * 1.1 / .013) ** 2), math.exp(-((y - .93) / .013) ** 2) * sm(th, .84, .88) * (1 - sm(th, 1.10, 1.12)), math.exp(-((th - 2.4) * 1.1 / .013) ** 2))
    old = [(v.co.x, v.co.z, -v.co.y) for v in o.data.vertices]
    ins = [inside(*q) for q in old]
    sea = [seam(*q) for q in old]
    # kaş arası kırışık
    for v, (x, y, z), i, s_ in zip(o.data.vertices, old, ins, sea):
        r = math.hypot(x, z)
        if r > .85:
            th = math.atan2(x, z)
            f = .03 * math.exp(-((abs(th) - .085) / .04) ** 2 - ((y - 1.24) / .1) ** 2)
            k = 1 - (.13 * i + .018 * s_ + f) / r
            v.co.x *= k
            v.co.y *= k
    col = o.data.color_attributes.new("Col", 'FLOAT_COLOR', 'POINT')
    for n, (x, y, z) in enumerate(old):
        c = mix(blue, dk, .5 * sea[n])
        nn = noise.noise(P(x, y, z) * 4)
        c = mix(c, dk if nn < 0 else lin(0x4d6880), min(1, abs(nn)) * .35)
        if math.hypot(x, z) > .98 and .41 < y < .535:
            c = band
        col.data[n].color = mix(c, lin(0x15181c), min(1, ins[n] * 1.4))
    # dişler
    cream = material("dis", lin(0xe9e0cd), .42, bump=.08)
    bm = bmesh.new()

    def tooth(t0, t1, f, h, s_):
        tm = (t0 + t1) / 2
        g = -.006
        base = [(t0 + g, f(t0 + g)), (tm, f(tm)), (t1 - g, f(t1 - g))]
        tip = [(tm + .016, f(tm) + s_ * h), (tm - .016, f(tm) + s_ * h)]
        base = [(t, y - s_ * .03) for t, y in base]
        poly = base + tip
        lay = [[bm.verts.new(R.surf(t * (.985 if q == 0 else 1), y, q)) for t, y in poly] for q in (-.10, -.012)]
        c = [bm.verts.new(R.surf(tm, f(tm) + s_ * h * .3, .02))]
        for i in range(5):
            j = (i + 1) % 5
            bm.faces.new((lay[0][i], lay[0][j], lay[1][j], lay[1][i]))
            bm.faces.new((lay[1][i], lay[1][j], c[0]))
        bm.faces.new(lay[0][::-1])
    n = 7
    for i in range(n):
        t0, t1 = -A * .97 + i * A * 1.94 / n, -A * .97 + (i + 1) * A * 1.94 / n
        tm = abs(t0 + t1) / 2
        tooth(t0, t1, mt, min(.20, (mt(tm) - mb(tm)) * .62), -1)
    n = 6
    for i in range(n):
        t0, t1 = -.66 + i * 1.32 / n, -.66 + (i + 1) * 1.32 / n
        tm = abs(t0 + t1) / 2
        tooth(t0, t1, mb, min(.18, (mt(tm) - mb(tm)) * .52), 1)
    part("dis", bm, cream, .010, 5, low=520)
    yel = material("sari", lin(0xf0bd1c), .38)
    for d in (-1, 1):
        th = d * .39
        bm = bmesh.new()
        ball(bm, Vector(), .19, (1, .5, 1.02), 4)
        y = part("goz_sari", bm, yel, low=110)
        y.location = R.surf(th, 1.12, -.035)
        y.rotation_euler.z = th
        eye_black(R.surf(th - d * .015, 1.12, -.02), th, .148)
        brow([R.surf(d * t, y_, .035) for t, y_ in ((.13, 1.19), (.20, 1.205), (.33, 1.27), (.48, 1.34), (.62, 1.375))], material("kas_koyu", lin(0x54423d), .45, bump=.15), .07, .09)
    # düğme ve simgesi
    red = material("dugme", lin(0xd0383c), .38, bump=.1)
    bm = bmesh.new()
    lathe(bm, rounded_disc(.30, .16, .045, 1.46), (0, 0, .28), sides=64)
    torus(bm, (0, 1.62, .28), .125, .014, 8, 30, .55, 2 * math.pi - .55)
    tube(bm, [P(0, 1.62, .28), P(0, 1.62, .35), P(0, 1.62, .43)], .014, sides=8)
    part("dugme", bm, red, low=330)
    bm = bmesh.new()
    torus(bm, (0, 1.478, .28), .36, .018)
    torus(bm, (0, 1.478, .72), .085, .012, 8, 28)
    part("halka", bm, material("lacivert_duz", blue, .4), low=260)
    crm = material("krem", lin(0xe3dac6), .4)
    bm = bmesh.new()
    lathe(bm, rounded_disc(.25, .06, .02, 1.465), (.06, 0, -.52), sides=48)
    lathe(bm, rounded_disc(.235, .10, .045, 1.63), (.06, 0, -.52), sides=48)
    for k in range(5):
        a = k * 2 * math.pi / 5 + .25
        rbox(bm, P(.06 + math.sin(a) * .20, 1.57, -.52 + math.cos(a) * .20), (.045, .16, .045), .01)
    part("kule", bm, crm, low=330)
    bm = bmesh.new()
    lathe(bm, rounded_disc(.185, .14, .01, 1.50), (.06, 0, -.52), sides=32)
    part("kule_ic", bm, material("koyu", lin(0x15181c), .5), low=60)
    # kollar
    plain = material("lacivert_kol", blue, .38, bump=.12)
    joint = material("eklem", lin(0x1d242c), .5)
    for d in (-1, 1):
        X = lambda x, y, z=0: P(d * x, y, z)
        bm = bmesh.new()
        ball(bm, X(1.13, 1.12), .225, (.95, 1.05, 1.05), 4)
        segment(bm, X(1.18, 1.10), X(1.37, .90, .03), .20, .175)
        segment(bm, X(1.40, .87, .04), X(1.50, .66, .07), .185, .20)
        segment(bm, X(1.50, .66, .07), X(1.53, .47, .10), .195, .185)
        for z, L, q in ((.21, .92, .03), (.10, 1.0, .05), (-.01, .95, .05)):
            segment(bm, X(1.53 + q, .52, z), X(1.54 + q, .52 - .15 * L, z + .02), .072, .072)
            segment(bm, X(1.54 + q, .52 - .15 * L, z + .02), X(1.50 + q, .52 - .27 * L, z + .035), .07, .06)
            ball(bm, X(1.495 + q, .52 - .27 * L, z + .035), .055)
        segment(bm, X(1.44, .55, .20), X(1.34, .46, .27), .068, .068)
        segment(bm, X(1.34, .46, .27), X(1.31, .35, .28), .066, .058)
        ball(bm, X(1.31, .35, .28), .054)
        part("kol", bm, plain, .012, 3, low=620)
        bm = bmesh.new()
        tube(bm, [X(1.2, 1.05), X(1.38, .885, .035), X(1.46, .75, .05)], .15, caps=False)
        part("eklem", bm, joint, low=60)
        # dönen fırça ayak
        bx, bz = .80, .62
        bm = bmesh.new()
        lathe(bm, rounded_disc(.08, .25, .01, .28), (d * bx, 0, bz), sides=24)
        lathe(bm, rounded_disc(.185, .11, .03, .25), (d * bx, 0, bz), sides=40)
        lathe(bm, rounded_disc(.11, .16, .02, .11), (d * bx, 0, bz), sides=28)
        part("firca_govde", bm, plain, low=200)
        bm = bmesh.new()
        for k in range(9):
            a = k * 2 * math.pi / 9 + .1
            e = Euler((math.radians(-28), 0, a), 'XYZ')
            c = P(d * bx, .135, bz) + Vector((math.sin(a), -math.cos(a), 0)) * .24
            rbox(bm, c, (.085, .065, .27), .02, Euler((math.radians(26), 0, a), 'XYZ'), 3)
        part("firca", bm, yel, low=330)
    stage(.92, 8.4, 20, 2.9)


def loft(bm, rows, n=30):
    """Yuvarlatılmış dikdörtgen kesitlerden gövde: (y, yarı en, yarı derinlik, köşe)."""
    rings = []
    for y, hw, hd, c in rows:
        ring = []
        for sx, sz, a0 in ((1, 1, 0), (1, -1, 1), (-1, -1, 2), (-1, 1, 3)):
            for k in range(n + 1):
                a = (a0 + k / n) * math.pi / 2
                ring.append((sx * (hw - c) + math.sin(a) * c, sz * (hd - c) + math.cos(a) * c))
        rings.append([bm.verts.new(P(x, y, z)) for x, z in ring])
    for a, b in zip(rings, rings[1:]):
        for i in range(len(a)):
            j = (i + 1) % len(a)
            bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])


def tasima_kasasi():
    new_scene("TasimaKasasi")
    m = init_mats()
    teal, cream, peach, brown, night = lin(0x4f8d9c), lin(0xe8dcbc), lin(0xe5a288), lin(0x8a5a4a), lin(0x0e1c24)
    bm = bmesh.new()
    loft(bm, [(.33, .60, .36, .2), (.35, .70, .46, .24), (.42, .79, .54, .26), (.56, .85, .60, .26), (1.18, .95, .69, .24), (1.36, .95, .70, .24), (1.60, .93, .69, .25), (1.95, .87, .64, .27), (2.20, .80, .57, .28), (2.36, .71, .48, .28), (2.44, .58, .36, .26), (2.46, .45, .25, .2)])
    loft(bm, [(1.17, 1.0, .75, .22), (1.185, 1.03, .78, .24), (1.31, 1.03, .78, .24), (1.325, 1.0, .75, .22)])
    loft(bm, [(1.345, 1.0, .75, .22), (1.36, 1.03, .78, .24), (1.50, 1.02, .77, .24), (1.515, .98, .73, .22)])
    o = part("Kasa_govde", bm, material("plastik", cream, .42, "Col", .12), .018, 5, low=2300)
    inv = o.data.copy()
    fzc = {}

    def fz(x, y):
        """Gövdenin ön yüzünün derinliği."""
        k = (round(x, 3), round(y, 3))
        if k not in fzc:
            h = o.ray_cast(P(x, y, 3), Vector((0, 1, 0)))
            fzc[k] = -h[1].y if h[0] else .5
        return fzc[k]
    cy, hh, hw = 1.27, .74, .60

    def ring(k, n=48, lift=0):
        """Kapı çerçevesi: altta daralan süper elips."""
        out = []
        for i in range(n + 1):
            a = 2 * math.pi * i / n
            c, s_ = math.cos(a), math.sin(a)
            y = cy + hh * k * math.copysign(abs(c) ** .62, c)
            w = hw * k * (1 + .06 * (y - cy) / hh)
            out.append((w * math.copysign(abs(s_) ** .62, s_), y))
        return out

    def level(x, y):
        """1 kapı çerçevesinin üstü, <1 içi."""
        v = (y - cy) / hh
        return (abs(v) ** 3.2 + abs(x / (hw * (1 + .06 * v))) ** 3.2) ** (1 / 3.2)
    zdoor = lambda x, y: .74 - .02 * (y > 1.5) * (y - 1.5) / .5 - (.10 * sm(1.0 - y, 0, .55)) - (.12 * sm(y, 1.55, 2.05))
    # önce yüzey ölçümleri, sonra oyma
    brow_pts = {d: [P(d * x, y, fz(d * x, y) + .03) for x, y in ((.13, 2.10), (.20, 2.115), (.33, 2.17), (.47, 2.235), (.58, 2.26))] for d in (-1, 1)}
    old = [(v.co.x, v.co.z, -v.co.y) for v in o.data.vertices]
    vent = lambda y, z: max([math.exp(-((z - q) / .022) ** 4) for q in (-.34, -.22, -.10, .02, .14)]) * sm(y, 1.76, 1.79) * (1 - sm(y, 2.08, 2.11))
    col = o.data.color_attributes.new("Col", 'FLOAT_COLOR', 'POINT')
    for v, (x, y, z) in zip(o.data.vertices, old):
        c = teal if y < 1.335 else cream
        if 1.70 < y and -.45 < z < .25 and (abs(x) > .55 or y > 2.36):
            e = min(z + .45, .25 - z, (y - 1.70) if abs(x) > .7 else 9)
            c = mix(cream, peach, sm(e, 0, .015))
            if abs(x) > .6:
                k = vent(y, z)
                c = mix(c, lin(0x7a4a3c), .85 * k)
                v.co.x -= math.copysign(.05 * k, x)
        n = noise.noise(P(x, y, z) * 4)
        c = [q * (1 + .10 * n) for q in c]
        if z > .2:
            k = 1 - sm(level(x, y), .93, 1.0)
            if k:
                c = mix(c, night, min(1, k * 1.6))
                v.co.y += .55 * k * sm(z, .2, .45)
        col.data[v.index].color = (*c[:3], 1)
    # dış pervaz: üst şeftali, alt mavi
    for name, colr, test in (("pervaz_ust", peach, lambda y: y > 1.42), ("pervaz_alt", teal, lambda y: y < 1.42)):
        pts = [q for q in ring(1.115, 96)]
        # halkayı istenen yarıda kesintisiz sırala
        idx = [i for i, q in enumerate(pts[:-1]) if test(q[1])]
        if test is not None and idx and idx[0] == 0 and idx[-1] == 95:
            g_ = next(k for k in range(len(idx) - 1) if idx[k + 1] != idx[k] + 1)
            idx = idx[g_ + 1:] + idx[:g_ + 1]
        bm = bmesh.new()
        tube(bm, [P(pts[i][0], pts[i][1], zdoor(*pts[i]) - .03) for i in idx], .085, steps=2, caps=False)
        part(name, bm, material(name, colr, .42, bump=.1), .016, 4, low=260)
    # kapı: çerçeve ve parmaklık tek parça
    bm = bmesh.new()
    fr = ring(1.0, 64)
    tube(bm, [P(x, y, zdoor(x, y) + .03) for x, y in fr], .062, steps=2, caps=False)

    def span(f, lo, hi):
        """Çubuğun kapı içinde kalan aralığı."""
        s_ = [lo + (hi - lo) * i / 120 for i in range(121)]
        s_ = [q for q in s_ if f(q) < 1.0]
        return [s_[0] + (s_[-1] - s_[0]) * i / 8 for i in range(9)]
    for x in (-.36, -.12, .12, .36):
        tube(bm, [P(x, y, zdoor(x, y) + .035) for y in span(lambda q: level(x, q), .4, 2.1)], .043, steps=3, caps=False)
    for y in (.86, 1.44):
        tube(bm, [P(x, y, zdoor(x, y) + .035) for x in span(lambda q: level(q, y), -.8, .8)], .043, steps=3, caps=False)
    bmat = material("kahve", brown, .42, bump=.12)
    part("kapi", bm, bmat, .013, 5, low=1300)
    # kilit
    bm = bmesh.new()
    rbox(bm, P(.66, 1.30, .82), (.25, .33, .13), .04)
    part("kilit", bm, bmat, low=110)
    bm = bmesh.new()
    ball(bm, P(.66, 1.345, .88), .036, (1, .4, 1))
    ball(bm, P(.66, 1.25, .88), .036, (1, .4, 1))
    rbox(bm, P(.66, 1.30, .875), (.035, .1, .03), .008)
    part("delik", bm, material("koyu", night, .5), low=60)
    # içerideki canavar
    face_m = material("yuz_ic", lin(0x2c4c5a), .5, bump=.1)
    bm = bmesh.new()
    ball(bm, P(0, 1.74, .16), .5, (1, .55, .60), 4)
    for d in (-1, 1):
        tube(bm, [P(d * .09, 1.72, .47), P(d * .24, 1.80, .50), P(d * .44, 1.92, .42)], .06, .08)
    part("yuz_ic", bm, face_m, .018, 6, low=300)
    yel = material("sari", lin(0xf0c31c), .3, extra={"Emission Color": lin(0xf0b010), "Emission Strength": .25})
    for d in (-1, 1):
        bm = bmesh.new()
        ball(bm, Vector(), .165, (1, .75, .95), 4)
        e = part("goz_sari", bm, yel, low=110)
        e.location = P(d * .27, 1.68, .42)
        eye_black(P(d * .245, 1.685, .50), d * .05, .075)
        brow(brow_pts[d], material("kas_petrol", lin(0x2f5a66), .42, bump=.1), .062, .082)
    tm = material("dis", lin(0xeadfc4), .42)
    bm = bmesh.new()
    for x, h, r in ((-.29, .25, .085), (-.085, .16, .07), (.085, .16, .07), (.29, .25, .085)):
        for y, s_ in ((1.38, -1), (.60, 1)):
            z = .50 if s_ < 0 else .47
            tube(bm, [P(x, y, z), P(x, y + s_ * h * .5, z + .02), P(x, y + s_ * h * (.95 if s_ < 0 else .85), z + .01)], r, .018, 14)
    part("dis", bm, tm, .012, 5, low=300)
    # sap
    bm = bmesh.new()
    tube(bm, [P(-.42, 2.42, -.08), P(-.42, 2.62, -.08), P(-.39, 2.78, -.08), P(-.27, 2.86, -.08), P(0, 2.865, -.08), P(.27, 2.86, -.08), P(.39, 2.78, -.08), P(.42, 2.62, -.08), P(.42, 2.42, -.08)], .085, caps=False)
    part("sap", bm, bmat, .014, 3, low=240)
    bm = bmesh.new()
    for d in (-1, 1):
        for q in (-.125, .125):
            rbox(bm, P(d * .42 + q, 2.47, -.08), (.09, .27, .24), .044)
    part("sap_yuva", bm, material("seftali", peach, .42), low=320)
    # yan mandallar
    for d in (-1, 1):
        bm = bmesh.new()
        for z in (.36, -.36):
            rbox(bm, P(d * 1.055, 1.31, z), (.075, .44, .19), .03)
            rbox(bm, P(d * 1.0, 1.51, z), (.16, .07, .19), .025)
        part("mandal", bm, bmat, low=200)
        bm = bmesh.new()
        for z in (.36, -.36):
            rbox(bm, P(d * 1.095, 1.20, z), (.05, .08, .08), .015, None, 2)
        part("mandal_dugme", bm, material("petrol", teal, .4), low=60)
    # kollar ve bacaklar: dalgalı renk geçişi
    skin = material("deri", teal, .42, "Col", .1)
    for d in (-1, 1):
        bm = bmesh.new()
        arm(bm, d, (.86, 1.05, 0), 1.2, dx=.33, dy=-.17)
        q = part("kasa_kol", bm, skin, .016, 6, low=620)

        def arm_col(x, y, z):
            t = y + .35 * (1.05 - abs(x))
            w = .018 * math.sin(z * 34 + 1)
            c = mix(teal, peach, sm(t, .80 + w - .008, .80 + w + .008))
            return mix(c, peach, 1 - sm(y, .565 + w - .008, .565 + w + .008))
        paint(q, arm_col)
        bm = bmesh.new()
        leg(bm, d, .36, .45, 1.1)
        q = part("kasa_bacak", bm, skin, .016, 6, low=380)
        paint(q, lambda x, y, z: mix(cream, teal, sm(y, .225 + .016 * math.sin(math.atan2(x - d * .4, z) * 5) - .008, .225 + .016 * math.sin(math.atan2(x - d * .4, z) * 5) + .008)))
        bm = bmesh.new()
        lathe(bm, rounded_disc(.11, .12, .03, .25), (d * .66, 0, .30), sides=28)
        part("takoz", bm, material("petrol", teal, .42), low=80)
    stage(1.5)
